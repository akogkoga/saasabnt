#!/usr/bin/env python3
"""Small file-based bridge; creative decisions remain with Codex and the pipeline."""
import argparse, array, hashlib, json, math, os, re, shutil, subprocess, sys, urllib.parse, urllib.request, wave
from pathlib import Path

DEFAULT_CONFIG = Path.home() / '.config/codex-av-studio/config.json'

def config(path=None):
    return json.loads(Path(path or DEFAULT_CONFIG).read_text())

def run(args, **kw):
    return subprocess.run([str(x) for x in args], check=True, **kw)

def write_json(path, value):
    Path(path).write_text(json.dumps(value, ensure_ascii=False, indent=2)+'\n')

def wav_info(path):
    with wave.open(str(path), 'rb') as w:
        return {'duration':w.getnframes()/w.getframerate(),'rate':w.getframerate(),'channels':w.getnchannels(),'samples':w.getnframes()}

def measured_phrase(path, ffmpeg):
    """Align the known synthesized phrase to detected non-silent audio, not word estimates."""
    duration=wav_info(path)['duration']
    r=subprocess.run([ffmpeg,'-hide_banner','-i',str(path),'-af','silencedetect=noise=-38dB:d=0.06','-f','null','-'],capture_output=True,text=True,check=True)
    spans=[];start=None
    for line in r.stderr.splitlines():
        a=re.search(r'silence_start: ([\d.]+)',line);b=re.search(r'silence_end: ([\d.]+)',line)
        if a:start=float(a.group(1))
        if b:spans.append((start or 0,float(b.group(1))));start=None
    if start is not None:spans.append((start,duration))
    left=spans[0][1] if spans and spans[0][0]<0.06 else 0
    right=spans[-1][0] if spans and duration-spans[-1][1]<0.06 else duration
    if right<=left:raise ValueError('The phrase is silent')
    return left,right

def checked_root(root, has_key):
    u=urllib.parse.urlsplit(root)
    loopback=u.hostname in {'127.0.0.1','localhost','::1'}
    if u.scheme not in {'http','https'} or not u.hostname or u.username or u.password or u.query or u.fragment:
        raise ValueError('Use a service-root HTTP(S) URL without embedded credentials')
    if u.scheme!='https' and not loopback:raise ValueError('Remote VoiceStudio requires HTTPS or a loopback SSH tunnel')
    if not loopback and not has_key:raise ValueError('Remote VoiceStudio requires an API key')
    if u.hostname in {'api.openai.com','api.elevenlabs.io'}:raise ValueError('This bridge only calls the configured VoiceStudio backend')
    return root.rstrip('/')

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise ValueError('VoiceStudio redirects are refused; configure the final service-root URL')

def remote_speech(cfg, text, output):
    v=cfg['voicestudio'];key=os.environ.get(v.get('api_key_env','VOICESTUDIO_API_KEY'),'')
    if not v.get('voice_authorized'):raise ValueError('Choose a licensed/consented voice and set voice_authorized explicitly')
    root=checked_root(v.get('service_root') or '',bool(key))
    model=v.get('model');voice=v.get('voice')
    if not model or not voice or model in {'tts-1','tts-1-hd','gpt-4o-mini-tts','default'}:
        raise ValueError('Specify an installed VoiceStudio engine id and an authorized voice; generic model aliases are refused')
    headers={'X-OmniVoice-Client-Id':'codex-av-studio'}
    if key:headers['Authorization']='Bearer '+key
    opener=urllib.request.build_opener(NoRedirect())
    def request(route, payload=None):
        h=headers.copy();data=None
        if payload is not None:h['Content-Type']='application/json';data=json.dumps(payload).encode()
        req=urllib.request.Request(root+route,headers=h,data=data)
        return opener.open(req,timeout=v.get('timeout_seconds',120))
    with request('/health') as response:json.load(response)
    with request('/v1/models') as response:models=json.load(response)
    ids={m['id'] for m in models.get('data',[])}
    if model not in ids:raise ValueError('Chosen engine is not advertised as installed; this bridge never downloads models')
    payload={'model':model,'voice':voice,'input':text,'response_format':'wav','speed':1.0}
    with request('/v1/audio/speech',payload) as response:
        data=response.read(50*1024*1024+1)
    if len(data)>50*1024*1024 or not data.startswith(b'RIFF') or data[8:12]!=b'WAVE':raise ValueError('VoiceStudio did not return a bounded WAV file')
    output.write_bytes(data);wav_info(output)
    return {'provider':'voicestudio','model':model,'voice':voice,'real_backend':v.get('contract_test_only') is not True}

def narration(args):
    cfg=config(args.config);out=Path(args.out).resolve();out.mkdir(parents=True,exist_ok=False)
    lines=[s.strip() for s in Path(args.script).read_text().splitlines() if s.strip()]
    if not lines:raise ValueError('Provide one short phrase per line')
    provider=args.provider;records=[];chunks=[];cursor=0;gap=args.gap
    for i,text in enumerate(lines,1):
        part=out/f'phrase-{i:02}.wav'
        if provider=='piper':
            params={'text':text,'model':cfg['piper_model'],'length_scale':1.0,'sentence_silence':0,'output_path':str(part)}
            result=local_tool(cfg,'piper_tts',params)
            provenance={'provider':'piper','model':cfg['piper_model'],'license_source':cfg['piper_license_source']}
        else:provenance=remote_speech(cfg,text,part)
        # Convert all sources to a common PCM WAV for sample-exact concatenation.
        pcm=out/f'phrase-{i:02}-pcm.wav'
        run([cfg['ffmpeg'],'-hide_banner','-loglevel','error','-i',part,'-ar','22050','-ac','1','-c:a','pcm_s16le',pcm])
        with wave.open(str(pcm),'rb') as w:raw=w.readframes(w.getnframes());rate=w.getframerate()
        silence=b'\0\0'*round(gap*rate);chunks.extend([raw,silence])
        left,right=measured_phrase(pcm,cfg['ffmpeg'])
        count=len(raw)//2
        records.append({'text':text,'start':cursor/rate+left,'end':cursor/rate+right,'clip_start':cursor/rate,'clip_end':(cursor+count)/rate,'source':str(pcm),'sample_count':count})
        cursor+=count+len(silence)//2
    path=out/'narration.wav'
    with wave.open(str(path),'wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(rate);w.writeframes(b''.join(chunks))
    write_json(out/'narration.lines.json',[{'text':r['text'],'start':r['start'],'end':r['end']} for r in records])
    write_json(out/'alignment.json',{'granularity':'phrase','method':'sample-exact concatenation plus FFmpeg silencedetect -38dB/60ms','word_timestamps':False,'phrases':records,'audio':wav_info(path),'provenance':provenance})
    print(json.dumps({'output':str(path),'alignment':str(out/'alignment.json'),**wav_info(path)},ensure_ascii=False))

def local_tool(cfg, name, params):
    allowed={'piper_tts','audio_mixer','audio_probe','video_compose','video_stitch'}
    if name not in allowed:raise ValueError('Local bridge tool not allowed')
    if name!='audio_probe':
        output=params.get('output_path')
        if not output or not Path(output).is_absolute():raise ValueError('Provide an explicit absolute output_path for the project')
        if Path(output).exists():raise ValueError('Refusing to overwrite an existing tool output')
    repo=Path(cfg['openmontage']);sys.path.insert(0,str(repo))
    os.environ['PATH']=str(repo/'.venv/bin')+os.pathsep+str(Path(cfg['ffmpeg']).parent)+os.pathsep+os.environ['PATH']
    os.environ.setdefault('OMP_NUM_THREADS','1');os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
    from tools.tool_registry import registry
    registry.discover()
    tool=registry._tools[name]
    result=tool.execute(params)
    if not result.success:raise RuntimeError(result.error)
    return {'success':True,'data':result.data,'artifacts':result.artifacts}

def tool_cmd(args):
    value=local_tool(config(args.config),args.name,json.loads(Path(args.input).read_text()))
    if args.result:write_json(args.result,value)
    print(json.dumps(value,ensure_ascii=False,default=str))

def import_audio(args):
    cfg=config(args.config);out=Path(args.out)
    if out.exists():raise ValueError('Refusing to overwrite audio')
    out.parent.mkdir(parents=True,exist_ok=True)
    if not args.license:raise ValueError('Record the authorization/license of imported audio')
    run([cfg['ffmpeg'],'-hide_banner','-loglevel','error','-i',args.input,'-ar','22050','-ac','1','-c:a','pcm_s16le',out])
    write_json(out.with_suffix('.provenance.json'),{'source':str(Path(args.input).resolve()),'sha256':hashlib.sha256(Path(args.input).read_bytes()).hexdigest(),'license':args.license,'provider':args.provider,'word_timestamps':False,'audio':wav_info(out)})
    print(out)

def sync_words(args):
    cfg=config(args.config);raw=json.loads(Path(args.input).read_text());words=raw if isinstance(raw,list) else raw.get('words')
    if not words or any(x.get('est') for x in words):raise ValueError('Provide real word alignments; estimates and phrase-only files are refused')
    if args.provenance not in {'transcription','forced-alignment','synthesis-alignment'}:raise ValueError('Record the measured timing source')
    last=0
    for w in words:
        if not isinstance(w.get('word'),str) or len(w['word'].split())!=1 or not 0<=w['start']<w['end'] or w['start']<last:raise ValueError('Invalid word timing')
        last=w['start']
    run(['node',Path(cfg['motionmaxxing'])/'scripts/sync.mjs',args.input,'--fps',args.fps,'--out',args.out])
    write_json(Path(args.out).with_suffix('.provenance.json'),{'granularity':'word','source':args.provenance,'input_sha256':hashlib.sha256(Path(args.input).read_bytes()).hexdigest()})

def music(args):
    """An original simple synthesis cue; no samples, API, or downloaded model."""
    out=Path(args.out)
    if out.exists():raise ValueError('Refusing to overwrite music')
    out.parent.mkdir(parents=True,exist_ok=True);rate=22050;samples=array.array('h')
    notes=[220,277.1826,329.6276,440,329.6276,277.1826,246.9417,329.6276]
    for n in range(round(args.duration*rate)):
        t=n/rate;beat=int(t/0.5);phase=t%0.5;f=notes[beat%len(notes)]
        envelope=(1-math.exp(-phase*150))*math.exp(-phase*8)*min(1,t/0.08,max(0,(args.duration-t)/0.6))
        signal=(math.sin(2*math.pi*f*t)+0.25*math.sin(2*math.pi*f*2*t))*envelope*0.08
        samples.append(round(signal*32767))
    if sys.byteorder!='little':samples.byteswap()
    with wave.open(str(out),'wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(rate);w.writeframes(samples.tobytes())
    write_json(out.with_suffix('.provenance.json'),{'method':'original procedural sine synthesis','samples_from_third_parties':False,'license':'CC0-1.0 dedication of this generated test cue','duration':args.duration})
    print(out)

def export_video(args):
    cfg=config(args.config);out=Path(args.out)
    if out.exists():raise ValueError('Refusing to overwrite export')
    out.parent.mkdir(parents=True,exist_ok=True)
    run([cfg['ffmpeg'],'-hide_banner','-loglevel','error','-i',args.input,'-map','0:v:0','-map','0:a:0','-c:v','copy','-c:a','aac','-b:a','128k','-ar','48000','-ac','2','-movflags','+faststart',out])
    print(out)

def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--config');sub=parser.add_subparsers(required=True)
    p=sub.add_parser('narrate');p.add_argument('--script',required=True);p.add_argument('--out',required=True);p.add_argument('--provider',choices=['piper','voicestudio'],default='piper');p.add_argument('--gap',type=float,default=0.16);p.set_defaults(fn=narration)
    p=sub.add_parser('tool');p.add_argument('name');p.add_argument('--input',required=True);p.add_argument('--result');p.set_defaults(fn=tool_cmd)
    p=sub.add_parser('import-audio');p.add_argument('--input',required=True);p.add_argument('--out',required=True);p.add_argument('--license',required=True);p.add_argument('--provider',default='external');p.set_defaults(fn=import_audio)
    p=sub.add_parser('sync-words');p.add_argument('--input',required=True);p.add_argument('--out',required=True);p.add_argument('--fps',type=int,default=30);p.add_argument('--provenance',required=True);p.set_defaults(fn=sync_words)
    p=sub.add_parser('music-test');p.add_argument('--out',required=True);p.add_argument('--duration',type=float,default=10);p.set_defaults(fn=music)
    p=sub.add_parser('export');p.add_argument('--input',required=True);p.add_argument('--out',required=True);p.set_defaults(fn=export_video)
    args=parser.parse_args();args.fn(args)

if __name__=='__main__':main()
