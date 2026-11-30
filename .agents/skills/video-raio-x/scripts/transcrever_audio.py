#!/usr/bin/env python3
"""Transcrição local com faster-whisper e modelo já instalado; sem rede."""
import argparse
from importlib.metadata import version
import json
from pathlib import Path
import subprocess
import tempfile
import wave


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('media')
    parser.add_argument('--model-dir', required=True, help='Cache local do modelo já baixado')
    parser.add_argument('--model', default='tiny')
    parser.add_argument('--language', help='Código do idioma; omita para detecção automática')
    parser.add_argument('--out', required=True, help='JSON de trabalho, ainda não revisado')
    args = parser.parse_args()
    media = Path(args.media).resolve(strict=True)
    model_dir = Path(args.model_dir).resolve(strict=True)
    out = Path(args.out).resolve()
    if out.exists():
        raise SystemExit('Arquivo de saída já existe; escolha outro nome.')
    out.parent.mkdir(parents=True, exist_ok=True)

    import numpy as np
    from faster_whisper import WhisperModel

    with tempfile.TemporaryDirectory(prefix='video-raio-x-audio-', dir=out.parent) as tmp:
        audio_file = Path(tmp) / 'audio.wav'
        subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-threads', '1', '-i', str(media),
                        '-map', '0:a:0', '-ac', '1', '-ar', '16000', '-c:a', 'pcm_s16le', str(audio_file)], check=True)
        with wave.open(str(audio_file), 'rb') as audio:
            if audio.getnchannels() != 1 or audio.getframerate() != 16000 or audio.getsampwidth() != 2:
                raise ValueError('O áudio temporário não está em PCM mono de 16 kHz.')
            samples = np.frombuffer(audio.readframes(audio.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
        model = WhisperModel(args.model, device='cpu', compute_type='int8', cpu_threads=1,
                             num_workers=1, download_root=str(model_dir), local_files_only=True)
        segments, info = model.transcribe(samples, language=args.language, beam_size=5,
                                          word_timestamps=True, vad_filter=True, condition_on_previous_text=False)
        rows = []
        for s in segments:
            rows.append({'start': s.start, 'end': s.end, 'text': s.text, 'avg_logprob': s.avg_logprob,
                         'no_speech_prob': s.no_speech_prob,
                         'words': [{'start': w.start, 'end': w.end, 'word': w.word,
                                    'probability': w.probability} for w in (s.words or [])]})
            print(f'Segmento {len(rows)}: {s.start:.2f}–{s.end:.2f}', flush=True)
        result = {'engine': 'faster-whisper', 'version': version('faster-whisper'), 'model': args.model,
                  'compute_type': 'int8', 'language': info.language, 'duration': info.duration,
                  'status': 'automatic_unverified', 'segments': rows}
        with out.open('x', encoding='utf-8') as handle:
            json.dump(result, handle, ensure_ascii=False, indent=2)
            handle.write('\n')
    print(f'Resultado automático, não revisado: {out}')


if __name__ == '__main__':
    main()
