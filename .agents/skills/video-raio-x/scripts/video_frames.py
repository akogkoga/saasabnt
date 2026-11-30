#!/usr/bin/env python3
"""Inventory real frame timestamps, propose cuts and export exact scene anchors.

No downloads, ASR, network calls or dependencies beyond FFmpeg/FFprobe.
Pillow is optional for contact sheets. Scene interpretation remains manual.
"""
import argparse
import bisect
import csv
import json
import math
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile


def run(command):
    result = subprocess.run(command, capture_output=True, text=True)
    if result.returncode:
        raise ValueError(f"Falha em {command[0]}: {result.stderr[-3000:]}")
    return result.stdout


def dump(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def fresh(path):
    path = Path(path).resolve()
    if path.exists() and (not path.is_dir() or any(path.iterdir())):
        raise ValueError(f"Use um diretório de saída novo ou vazio: {path}")
    path.mkdir(parents=True, exist_ok=True)
    return path


def number(value):
    try:
        value = float(value)
        return value if math.isfinite(value) else None
    except (TypeError, ValueError):
        return None


def fingerprint(path):
    stat = path.stat()
    return {"size": stat.st_size, "mtime_ns": stat.st_mtime_ns}


def timestamp(seconds):
    millis = round(seconds * 1000)
    hours, rest = divmod(millis, 3600000)
    minutes, rest = divmod(rest, 60000)
    seconds, millis = divmod(rest, 1000)
    return f"{hours:02}:{minutes:02}:{seconds:02}.{millis:03}"


def scan(args):
    source = Path(args.video).resolve(strict=True)
    if not 0 < args.threshold < 1:
        raise ValueError("threshold precisa estar entre 0 e 1, exclusivo.")
    out = fresh(args.out)
    original_stat = fingerprint(source)
    print("Inventariando timestamps de todos os quadros...", flush=True)
    metadata = json.loads(run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(source)]))
    streams = [s for s in metadata["streams"] if s.get("codec_type") == "video"]
    if not streams:
        raise ValueError("Arquivo sem trilha de vídeo.")
    frames = json.loads(run([
        "ffprobe", "-v", "error", "-select_streams", "v:0", "-show_frames",
        "-show_entries", "frame=best_effort_timestamp_time,duration_time,pkt_duration_time", "-of", "json", str(source)
    ]))["frames"]
    pts = [number(f.get("best_effort_timestamp_time")) for f in frames]
    if not pts or any(p is None for p in pts):
        raise ValueError("Quadros ausentes ou sem timestamps: revisão especializada necessária.")
    if any(a >= b for a, b in zip(pts, pts[1:])):
        raise ValueError("Timestamps repetidos/não crescentes; não é seguro mapear limites automaticamente.")
    origin = pts[0]
    times = [p - origin for p in pts]
    last_duration = number(frames[-1].get("duration_time")) or number(frames[-1].get("pkt_duration_time"))
    duration_method = "last_frame_duration"
    if last_duration is None or last_duration <= 0:
        stream_duration = number(streams[0].get("duration"))
        stream_start = number(streams[0].get("start_time"))
        stream_end = (stream_start if stream_start is not None else origin) + (stream_duration or 0)
        if stream_duration and stream_end > pts[-1]:
            last_duration = stream_end - pts[-1]
            duration_method = "video_stream_end"
        elif len(pts) > 1:
            last_duration = pts[-1] - pts[-2]
            duration_method = "estimated_previous_frame_interval"
        else:
            raise ValueError("Não foi possível medir a duração do único quadro.")
    print("Propondo cortes visuais; ainda precisam de revisão...", flush=True)
    log = out / "deteccao.log"
    with log.open("w", encoding="utf-8") as handle:
        result = subprocess.run([
            "ffmpeg", "-nostdin", "-hide_banner", "-nostats", "-threads", "1", "-copyts", "-i", str(source),
            "-map", "0:v:0", "-an", "-sn", "-dn", "-filter_threads", "1",
            "-vf", f"select='gt(scene,{args.threshold})',settb=AVTB,showinfo", "-fps_mode", "vfr", "-f", "null", "-"
        ], stdout=subprocess.DEVNULL, stderr=handle)
    if result.returncode:
        raise ValueError(f"Falha na detecção. Consulte {log}")
    starts = {0}
    for line in log.read_text(encoding="utf-8").splitlines():
        if "showinfo" not in line:
            continue
        match = re.search(r"\bpts:\s*(-?\d+)", line)
        if match:
            raw = int(match.group(1)) / 1000000
            near = bisect.bisect_left(pts, raw)
            choices = [i for i in (near - 1, near) if 0 <= i < len(pts)]
            index = min(choices, key=lambda i: abs(pts[i] - raw))
            if abs(pts[index] - raw) > 0.002:
                raise ValueError("Detector e inventário divergiram no timestamp; revisar o arquivo.")
            starts.add(index)
    edges = sorted(starts) + [len(pts)]
    if fingerprint(source) != original_stat:
        raise ValueError("A mídia mudou durante o inventário.")
    dump(out / "inventario.json", {
        "source": str(source), "fingerprint": original_stat, "origin_pts_seconds": origin,
        "frame_times_seconds": times, "end_seconds": times[-1] + last_duration,
        "end_method": duration_method, "threshold": args.threshold,
        "metadata": metadata, "review_status": "automatic_candidates_unreviewed"
    })
    dump(out / "candidatos.json", [{"start_frame": a, "end_frame_exclusive": b} for a, b in zip(edges, edges[1:])])
    print(json.dumps({"frames": len(pts), "candidate_scenes": len(edges) - 1, "job": str(out)}, ensure_ascii=False))


def load_job(path):
    job = json.loads((Path(path) / "inventario.json").read_text(encoding="utf-8"))
    source = Path(job["source"])
    if fingerprint(source) != job["fingerprint"]:
        raise ValueError("A mídia mudou desde o inventário. Faça novo scan.")
    return job


def selection_expr(indices):
    # FFmpeg's parser has a recursion limit: a long left-associated sum fails.
    terms = [f"eq(n,{i})" for i in indices]
    if not terms:
        raise ValueError("Seleção de quadros vazia.")
    while len(terms) > 1:
        terms = [f"({terms[i]}+{terms[i + 1]})" if i + 1 < len(terms) else terms[i]
                 for i in range(0, len(terms), 2)]
    return terms[0]


def extract(job, indices, out):
    """One sequential decode; filter file avoids shell/argument-size escaping issues."""
    indices = sorted(set(indices))
    temporary = Path(tempfile.mkdtemp(prefix=".quadros-", dir=out))
    filters = temporary / "selecao.txt"
    expr = selection_expr(indices)
    filters.write_text(f"[0:v:0]select='{expr}'[frames]", encoding="utf-8")
    try:
        run([
            "ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", job["source"],
            "-filter_complex_threads", "1", "-filter_complex_script", str(filters),
            "-map", "[frames]", "-an", "-sn", "-dn", "-fps_mode", "vfr", "-threads", "1",
            str(temporary / "quadro-%08d.png")
        ])
        files = sorted(temporary.glob("quadro-*.png"))
        if len(files) != len(indices):
            raise ValueError(f"Esperados {len(indices)} quadros, recebidos {len(files)}.")
        return temporary, dict(zip(indices, files))
    except BaseException:
        shutil.rmtree(temporary)
        raise


def sheets(rows, out, stem):
    try:
        from PIL import Image, ImageDraw, ImageFont, ImageOps
    except ImportError:
        print("Pillow ausente: mostrar os PNGs individuais; folhas não geradas.", file=sys.stderr)
        return []
    font_path = Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
    font = ImageFont.truetype(str(font_path), 15) if font_path.exists() else ImageFont.load_default()
    # Two scenes per row, each with start/end. Portrait and landscape both fit.
    cols, per_page = 4, 24
    width, height, header = 240, 280, 48
    outputs = []
    for page, offset in enumerate(range(0, len(rows), per_page), 1):
        chunk = rows[offset:offset + per_page]
        canvas = Image.new("RGB", (cols * width, math.ceil(len(chunk) / cols) * (height + header)), "#171717")
        draw = ImageDraw.Draw(canvas)
        for cell, row in enumerate(chunk):
            x, y = (cell % cols) * width, (cell // cols) * (height + header)
            with Image.open(out / row["file"]) as image:
                thumb = ImageOps.contain(image.convert("RGB"), (width - 12, height - 8))
                canvas.paste(thumb, (x + (width - thumb.width) // 2, y + header + (height - thumb.height) // 2))
            draw.text((x + 6, y + 5), row["label"], font=font, fill="white")
            draw.text((x + 6, y + 26), timestamp(row["seconds"]), font=font, fill="#cccccc")
        filename = f"{stem}-{page:03}.jpg"
        canvas.save(out / filename, quality=90)
        outputs.append(filename)
    return outputs


def export(args):
    job = load_job(args.job)
    times = job["frame_times_seconds"]
    scenes = json.loads(Path(args.scenes).read_text(encoding="utf-8"))
    if not isinstance(scenes, list) or not scenes:
        raise ValueError("A lista de cenas precisa ser não vazia.")
    previous = 0
    for scene in scenes:
        a, b = scene["start_frame"], scene["end_frame_exclusive"]
        if type(a) is not int or type(b) is not int or a != previous or not a < b <= len(times):
            raise ValueError("Limites inválidos: exigidos inteiros e cobertura contínua, sem sobreposição.")
        previous = b
    if previous != len(times):
        raise ValueError("A lista não cobre o vídeo até seu último quadro.")
    out = fresh(args.out)
    anchors = out / "ancoras"
    anchors.mkdir()
    temporary, files = extract(job, [i for s in scenes for i in (s["start_frame"], s["end_frame_exclusive"] - 1)], out)
    rows, contacts, gallery = [], [], ["# Galeria de âncoras", "", "Limites medidos; revisão visual e análise de áudio/narrativa devem ser documentadas no relatório.", ""]
    try:
        for scene_id, scene in enumerate(scenes, 1):
            a, b = scene["start_frame"], scene["end_frame_exclusive"]
            start, end = times[a], times[b] if b < len(times) else job["end_seconds"]
            row = {"id": f"cena-{scene_id:04}", "start_frame": a, "end_frame_exclusive": b,
                   "start_seconds": start, "end_seconds_exclusive": end, "duration_seconds": end - start,
                   "last_frame_seconds": times[b - 1]}
            gallery += [f"## Cena {scene_id:04} — {timestamp(start)} → {timestamp(end)} (fim exclusivo)", ""]
            for role, index in (("inicio", a), ("fim", b - 1)):
                filename = f"ancoras/cena-{scene_id:04}-{role}.png"
                shutil.copyfile(files[index], out / filename)
                row[f"{role}_image"] = filename
                contacts.append({"file": filename, "seconds": times[index], "label": f"Cena {scene_id:04} | {role}"})
                gallery += [f"{role.title()} — {timestamp(times[index])}, quadro {index}", "", f"![Cena {scene_id:04} {role}]({filename})", ""]
            rows.append(row)
    finally:
        shutil.rmtree(temporary)
    pages = sheets(contacts, out, "ancoras")
    dump(out / "manifesto.json", {
        "source": job["source"], "fingerprint": job["fingerprint"], "origin_pts_seconds": job["origin_pts_seconds"],
        "end_method": job["end_method"], "time_basis": "decoded_frame_pts_relative_to_first_displayed_frame",
        "review_status": "requires_agent_visual_review", "scenes": rows, "contact_sheets": pages
    })
    with (out / "cenas.csv").open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    (out / "galeria.md").write_text("\n".join(gallery), encoding="utf-8")
    print(json.dumps({"scenes": len(rows), "anchors": len(contacts), "contact_sheets": pages, "out": str(out)}, ensure_ascii=False))


def sample(args):
    job = load_job(args.job)
    times = job["frame_times_seconds"]
    a, b = args.start_frame, args.end_frame if args.end_frame is not None else len(times)
    if not 0 <= a < b <= len(times) or not math.isfinite(args.every) or args.every <= 0:
        raise ValueError("Intervalo de quadros ou passo temporal inválido.")
    if args.every_frame is not None:
        if args.every_frame <= 0:
            raise ValueError("every-frame precisa ser positivo.")
        indices = set(range(a, b, args.every_frame))
    else:
        indices = {a}
        target = times[a] + args.every
        for index in range(a + 1, b):
            if times[index] >= target:
                indices.add(index)
                steps = math.floor((times[index] - times[a]) / args.every) + 1
                target = times[a] + steps * args.every
    indices.add(b - 1)
    out = fresh(args.out)
    temporary, files = extract(job, indices, out)
    rows = []
    try:
        for index in sorted(indices):
            filename = f"quadro-{index:08}.png"
            shutil.copyfile(files[index], out / filename)
            rows.append({"index": index, "seconds": times[index], "file": filename, "label": f"Quadro {index}"})
    finally:
        shutil.rmtree(temporary)
    pages = sheets(rows, out, "amostras")
    dump(out / "amostras.json", {"frames": rows, "contact_sheets": pages})
    print(json.dumps({"samples": len(rows), "contact_sheets": pages, "out": str(out)}, ensure_ascii=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    p = commands.add_parser("scan", help="Inventariar PTS e propor cortes visuais.")
    p.add_argument("video")
    p.add_argument("--out", required=True)
    p.add_argument("--threshold", type=float, default=0.30)
    p.set_defaults(func=scan)
    p = commands.add_parser("export", help="Exportar primeiro/último quadro de cada cena.")
    p.add_argument("--job", required=True)
    p.add_argument("--scenes", required=True)
    p.add_argument("--out", required=True)
    p.set_defaults(func=export)
    p = commands.add_parser("sample", help="Extrair amostras para revisar cortes e movimento.")
    p.add_argument("--job", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--every", type=float, default=1.0)
    p.add_argument("--every-frame", type=int)
    p.add_argument("--start-frame", type=int, default=0)
    p.add_argument("--end-frame", type=int)
    p.set_defaults(func=sample)
    args = parser.parse_args()
    try:
        for tool in ("ffmpeg", "ffprobe"):
            if shutil.which(tool) is None:
                raise ValueError(f"Ferramenta ausente: {tool}. Não instale automaticamente.")
        args.func(args)
    except (ValueError, KeyError, OSError) as error:
        print(f"Erro: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
