"""Render the camera clips and SFX, measure them, and build review media."""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
from time import perf_counter
import wave

import numpy as np
from PIL import Image, ImageDraw

from assets.sound import CUES, RATE, synthesize
from engine.camera import DURATION, pose
from engine.canvas import ICE, WHITE, font
from engine.studio import NAMES, render
from pipeline.studio import BUILD, atomic_image, fingerprint

MEDIA = BUILD / 'review'
FPS = 12
CLIP_SIZE = (400, 224)


def command(arguments, data=None):
    result=subprocess.run(arguments,input=data,capture_output=True,check=False)
    if result.returncode:
        raise RuntimeError(result.stderr.decode(errors='replace'))
    return result


def make_wav(path, samples, rate=RATE):
    with wave.open(str(path),'wb') as file:
        file.setnchannels(2)
        file.setsampwidth(2)
        file.setframerate(rate)
        file.writeframes(samples.astype('<i2').tobytes())


def probe(path):
    data=command(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(path)]).stdout
    return json.loads(data)


def cache(key, suffix):
    import PIL
    digest=hashlib.sha256(Path(__file__).read_bytes())
    digest.update(np.__version__.encode())
    digest.update(PIL.__version__.encode())
    digest.update(fingerprint(key).encode())
    base=MEDIA/f'{key}.{suffix}'
    metrics=base.with_suffix('.json')
    revision=digest.hexdigest()
    try:
        old=json.loads(metrics.read_text())
        if old['inputs']==revision and old['sha256']==hashlib.sha256(base.read_bytes()).hexdigest():
            return base,metrics,revision,old
    except (OSError,KeyError,ValueError):
        pass
    return base,metrics,revision,None


def metrics_write(path, result, file, revision, start):
    result.update(file=file.name,inputs=revision,seconds=round(perf_counter()-start,4),
                  sha256=hashlib.sha256(file.read_bytes()).hexdigest())
    temp=path.with_suffix('.part')
    temp.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    os.replace(temp,path)
    return result


def sound(n):
    key=f'SFX{n:03d}'
    wav,metrics,revision,old=cache(key,'wav')
    if old:
        return old
    start=perf_counter()
    samples=synthesize(n)
    temp=wav.with_suffix('.part.wav')
    make_wav(temp,samples)
    metadata=probe(temp)
    stream=metadata['streams'][0]
    peak=max(1,int(np.max(np.abs(samples.astype(np.int32)))))
    rms=np.sqrt(np.mean((samples.astype(float)/32768)**2))
    measured=command(['ffmpeg','-hide_banner','-nostats','-i',str(temp),'-af','ebur128=peak=true',
                      '-f','null','-']).stderr.decode()
    loud=re.findall(r'\bI:\s+(-?\d+(?:\.\d+)?)\s+LUFS',measured)
    true=re.findall(r'\bPeak:\s+(-?\d+(?:\.\d+)?)\s+dBFS',measured)
    if not loud or not true:
        raise ValueError(f'Missing FFmpeg loudness results for {key}')
    true_peak=float(true[-1])
    assert stream['sample_rate']==str(RATE) and stream['channels']==2 and stream['codec_name']=='pcm_s16le'
    assert abs(float(stream['duration'])-CUES[n-1].duration)<.002
    assert peak<32767 and rms>.002 and true_peak < -8 and not np.any(samples[[0,-1]])
    windows=np.array_split(samples.astype(np.float64)/32768,20)
    assert max(np.sqrt(np.mean(x*x)) for x in windows) > .007
    os.replace(temp,wav)
    return metrics_write(metrics,dict(id=key,engine='CPU NumPy FFT',sample_rate=RATE,channels=2,
                         seed=1343+n,duration=CUES[n-1].duration,
                         sample_peak_dbfs=round(20*np.log10(peak/32768),2),
                         true_peak_dbtp=true_peak,rms_dbfs=round(20*np.log10(rms),2),
                         lufs=float(loud[-1]),clipped_samples=0),wav,revision,start)


def clips(n):
    key=f'CAM{n:03d}'
    file,metrics,revision,old=cache(key,'mp4')
    if old:
        return old
    start=perf_counter()
    count=FPS*DURATION[n-1]
    samples=[]
    differences=[]
    last=None
    temp=file.with_suffix('.part.mp4')
    proc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pixel_format','rgb24',
                           '-video_size',f'{CLIP_SIZE[0]}x{CLIP_SIZE[1]}','-framerate',str(FPS),
                           '-i','pipe:0','-c:v','libx264','-preset','veryfast','-threads','2',
                           '-pix_fmt','yuv420p','-movflags','+faststart',str(temp)],stdin=subprocess.PIPE)
    try:
        for frame in range(count):
            fraction=frame/(count-1)
            im=render(key,CLIP_SIZE,fraction)
            if frame in (0,count//2,count-1):
                samples.append(im.copy())
            gray=np.asarray(im.convert('L'),dtype=np.int16)
            if last is not None:
                differences.append(float(np.mean(abs(gray-last))))
            last=gray
            proc.stdin.write(im.tobytes())
        proc.stdin.close()
        if proc.wait()!=0:
            raise RuntimeError(f'FFmpeg failed: {key}')
    except BaseException:
        if proc.poll() is None:
            proc.kill()
            proc.wait()
        raise
    meta=probe(temp)['streams'][0]
    assert int(meta['nb_frames'])==count and meta['codec_name']=='h264'
    assert abs(float(meta['duration'])-DURATION[n-1])<.015
    motion=np.asarray(differences)
    assert max(motion)<35
    if n not in (1,21,22,23,28,29):
        assert np.count_nonzero(motion>.015)>count*.20,(key,motion.max())
    for time in np.linspace(0,1,21):
        config=pose(n,time)
        assert np.linalg.norm(np.asarray(config.target)-config.eye)>config.near*3
        assert 15<=config.fov<=60
    out=Image.new('RGB',(600,112))
    for i,im in enumerate(samples):
        out.paste(im.resize((200,112),Image.Resampling.LANCZOS),(200*i,0))
    atomic_image(out,MEDIA/f'{key}-triptych.jpg')
    os.replace(temp,file)
    return metrics_write(metrics,dict(id=key,engine='CPU Pillow/NumPy',size=CLIP_SIZE,frames=count,
        duration=DURATION[n-1],fps=FPS,mean_frame_delta=round(float(motion.mean()),3),
        max_frame_delta=round(float(motion.max()),3)),file,revision,start)


def camera_sheets(target):
    for k in range(3):
        sheet=Image.new('RGB',(1200,34+112*5),(13,24,42))
        draw=ImageDraw.Draw(sheet)
        draw.text((13,8),'Camera · Đầu / giữa / cuối',fill=WHITE,font=font(17,True))
        for i in range(10):
            n=k*10+i+1
            with Image.open(MEDIA/f'CAM{n:03d}-triptych.jpg') as im:
                sheet.paste(im,((i%2)*600,34+(i//2)*112))
        atomic_image(sheet,target/f'CAM-motion-{k+1:02d}.jpg')


def audio_sheets(target):
    timeline={}
    for i in range(4):
        signals=[]
        cursor=0
        for j in range(10):
            n=i*10+j+1
            key=f'SFX{n:03d}'
            with wave.open(str(MEDIA/f'{key}.wav'),'rb') as wav:
                a=np.frombuffer(wav.readframes(wav.getnframes()),'<i2').reshape(-1,2)
            timeline[key]=dict(file=f'SFX-listen-{i+1:02d}.mp3',start=round(cursor/RATE,3),
                               end=round((cursor+len(a))/RATE,3))
            gap=np.zeros((RATE//4,2),dtype='<i2')
            signals.extend((a,gap))
            cursor+=len(a)+len(gap)
        joined=np.concatenate(signals)
        command(['ffmpeg','-v','error','-y','-f','s16le','-ar',str(RATE),'-ac','2','-i','pipe:0',
                 '-codec:a','libmp3lame','-b:a','64k',str(target/f'SFX-listen-{i+1:02d}.mp3')],joined.tobytes())
    (target/'SFX-timecodes.json').write_text(json.dumps(timeline,indent=2)+'\n')
    for i in range(4):
        audio_analysis_sheet(target,i)


def audio_analysis_sheet(target, group):
    sheet=Image.new('RGB',(1020,664),(13,24,42))
    g=ImageDraw.Draw(sheet)
    g.text((12,11),'SFX · Dạng sóng và phổ 0–6000 Hz',fill=WHITE,font=font(17,True))
    for j in range(10):
        n=group*10+j+1
        key=f'SFX{n:03d}'
        x0,y0=10+(j%2)*506,42+(j//2)*121
        with wave.open(str(MEDIA/f'{key}.wav'),'rb') as wav:
            a=np.frombuffer(wav.readframes(wav.getnframes()),'<i2').reshape(-1,2).mean(axis=1)/32768
        metrics=json.loads((MEDIA/f'{key}.json').read_text())
        g.text((x0+4,y0),f'{key}  {NAMES[key]}',fill=WHITE,font=font(12,True))
        g.text((x0+4,y0+98),f"{metrics['duration']:.2f} s   {metrics['true_peak_dbtp']:.1f} dBTP   {metrics['rms_dbfs']:.1f} dBFS RMS",
               fill=ICE,font=font(10))
        width=485
        lines=np.array_split(a,width)
        for k,v in enumerate(lines):
            g.line((x0+k,y0+38-58*v.max(),x0+k,y0+38-58*v.min()),fill=ICE)
        columns=[]
        for k in np.linspace(0,len(a)-1024,220,dtype=int):
            power=abs(np.fft.rfft(a[k:k+1024]*np.hanning(1024)))[:129]
            columns.append(20*np.log10(np.maximum(power,1e-6)))
        view=np.flipud(np.array(columns).T)
        b=np.clip((view+55)/75,0,1)
        rgb=np.uint8(np.stack((12+210*b**2,23+168*b,43+118*b),axis=-1))
        sheet.paste(Image.fromarray(rgb).resize((width,40),Image.Resampling.BILINEAR),(x0,y0+53))
    atomic_image(sheet,target/f'SFX-analysis-{group+1:02d}.jpg')


def main():
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('type',choices=('CAM','SFX'))
    parser.add_argument('--id',type=int)
    parser.add_argument('--evidence',type=Path)
    args=parser.parse_args()
    MEDIA.mkdir(parents=True,exist_ok=True)
    count=30 if args.type=='CAM' else 40
    action=clips if args.type=='CAM' else sound
    if args.id and not 1<=args.id<=count:
        parser.error('ID nằm ngoài phạm vi')
    for n in ([args.id] if args.id else range(1,count+1)):
        data=action(n)
        print(f"{data['id']} kỹ thuật OK ({data['seconds']} giây)",flush=True)
    if args.evidence and not args.id:
        args.evidence.mkdir(parents=True,exist_ok=True)
        (camera_sheets if args.type=='CAM' else audio_sheets)(args.evidence)


if __name__=='__main__':
    main()
