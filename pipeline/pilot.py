"""VT01 pilot: original CPU visuals, measured Vietnamese captions and ambient mixing."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess as sp
import wave

import numpy as np
from PIL import Image, ImageDraw
from engine.canvas import font
from assets.m87 import overlay_ring

W,H,FPS,SR=1280,720,24,48000

def run(*args):
    sp.run(args,check=True)

def ff(*args):
    run('ffmpeg','-hide_banner','-loglevel','error','-y','-filter_threads','2',*map(str,args))

def draw_scene(kind,headline,label,output):
    yy,xx=np.ogrid[:H,:W]
    rng=np.random.default_rng(509)
    halo=np.exp(-(((xx-W*.57)/540)**2+((yy-H*.40)/360)**2))*11
    a=np.broadcast_to(np.array([6.,10.,22.]),(H,W,3)).copy()
    a+=halo[:,:,None]*np.array([.38,.75,1.4])
    im=Image.fromarray(a.astype('uint8'))
    d=ImageDraw.Draw(im)
    for x,y,b in zip(rng.integers(20,W-20,450),rng.integers(30,625,450),rng.integers(1,73,450)):
        d.point((int(x),int(y)),fill=(int(b*.63),int(b*.78),int(b)))
    if kind!='array':
        cx,cy,r={'arrival':(688,330,146),'ring':(656,322,183),'shadow':(654,325,164),'closing':(653,321,136)}[kind]
        im=overlay_ring(im,cx,cy,r,dim=.58 if kind=='closing' else 1.)
        d=ImageDraw.Draw(im)
        if kind=='shadow':
            d.line([(cx-15,cy),(cx+18,cy+25),(cx+263,cy+25)],fill=(178,203,224),width=2)
            d.text((cx+258,cy-8),'VÙNG TỐI',font=font(17,True),fill=(217,232,247))
    else:
        d=ImageDraw.Draw(im)
        nodes=[(382,308),(580,214),(801,237),(919,360),(791,481),(513,430)]
        for u,v in [(0,1),(0,4),(1,2),(1,4),(2,3),(2,5),(3,4),(4,5),(0,5)]:
            d.line([nodes[u],nodes[v]],fill=(49,102,138),width=2)
        for x,y in nodes:
            d.ellipse((x-12,y-12,x+12,y+12),fill=(209,236,246),outline=(87,164,185),width=2)
        d.text((760,403),'Dữ liệu kết hợp',font=font(24),fill=(183,209,227))
    d.rounded_rectangle((55,63,246,97),9,fill=(18,38,60))
    d.text((70,70),'PHÒNG LAB VŨ TRỤ',font=font(15,True),fill=(199,225,247))
    d.text((59,541),headline,font=font(44,True),fill=(228,237,248))
    d.text((61,603),label,font=font(24),fill=(172,199,217))
    im.save(output)

def sr_seconds(seconds):
    return round(seconds*SR)

def load_audio(path,speed):
    args=['ffmpeg','-hide_banner','-loglevel','error','-i',str(path),'-af',f'atempo={speed}','-ac','1','-ar',str(SR),'-f','f32le','-']
    return np.frombuffer(sp.check_output(args),dtype='<f4').copy()

def wav(path, signal):
    stereo=signal if signal.ndim==2 else np.repeat(signal[:,None],2,axis=1)
    with wave.open(str(path),'wb') as f:
        f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR)
        f.writeframes(np.rint(np.clip(stereo,-.999,.999)*32767).astype('<i2').tobytes())

def bed(seconds, style):
    chords=[(73.42,110,146.83,220),(65.41,98,130.81,196),(55,82.41,110,164.81)]
    t=np.arange(sr_seconds(seconds),dtype='float64')/SR
    result=[]
    for c in (0,1):
        y=np.zeros_like(t)
        for j,f in enumerate(chords[style]):
            v=(.65+.35*np.sin(2*np.pi*t/(17+3*j)+j))*np.sin(2*np.pi*f*(1+(.0006*c))*t+.4*j+.24*c)
            y+=v*(.22/(1+j*.42))
            y+=np.sin(2*np.pi*2*f*t)*(.027/(1+j*.3))
        roll=np.clip(t/4,0,1)*np.clip((seconds-t)/5,0,1)
        result.append(y*roll*.026)
    return np.stack(result,axis=1).astype('float32')

def srt_stamp(i):
    i=round(i*1000/SR); h,r=divmod(i,3600000);m,r=divmod(r,60000);s,ms=divmod(r,1000)
    return f'{h:02}:{m:02}:{s:02},{ms:03}'

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--root',type=Path,default=Path('build/VT01'))
    p.add_argument('--spec',type=Path,default=Path('episodes/VT01/pilot.json'))
    p.add_argument('--mute',action='store_true',help='Visual smoke test only; no caption or voice claims')
    args=p.parse_args()
    root=args.root.resolve();root.mkdir(parents=True,exist_ok=True)
    spec=json.loads(args.spec.read_text())
    inputs={'lines':[],'voice':None} if args.mute else json.loads((root/'voice/cues.json').read_text())
    cues={(x['shot'],x['cue']):x for x in inputs['lines']}
    entries=[];pieces=[];caps=[];t=0;n=0
    for shot in spec['shots']:
        start=t
        initial=sr_seconds(.55)
        pieces.append(np.zeros(initial,dtype=np.float32));t+=initial
        for i,(line,_) in enumerate(shot['lines']):
            if args.mute:
                y=np.zeros(sr_seconds(2.5),dtype=np.float32)
            else:
                src=cues[shot['id'],i]
                assert src['caption']==line
                y=load_audio(root/'voice'/src['file'],spec['speed'])
                n+=1
                caps.append(f'{n}\n{srt_stamp(t)} --> {srt_stamp(t+len(y))}\n{line}\n')
            pieces.append(y);t+=len(y)
            gap=sr_seconds(.65)
            pieces.append(np.zeros(gap,dtype=np.float32));t+=gap
        extra = sr_seconds(5.1 if shot is spec['shots'][-1] else .75)
        pieces.append(np.zeros(extra,dtype=np.float32));t+=extra
        snap=(-t)%(SR//FPS)
        pieces.append(np.zeros(snap,dtype=np.float32));t+=snap
        entries.append({**shot,'start':start/SR,'end':t/SR,'frames':(t-start)//(SR//FPS)})
    words=np.concatenate(pieces)
    if not args.mute and not 60<=len(words)/SR<=120:
        raise SystemExit(f'Pilot ngoài mốc 60–120 giây: {len(words)/SR:.2f}')
    room=bed(len(words)/SR,0)
    narration=np.repeat(words[:,None],2,axis=1)
    # Duck the music only under narration. 100ms smoothing prevents cue-edge pops.
    grid=np.arange(0,len(words),int(.1*SR))
    rms=np.array([np.sqrt(np.mean(words[i:i+int(.1*SR)]**2)) for i in grid])
    gain=np.interp(np.arange(len(words)),grid,1-.42*np.clip(rms/.06,0,1))
    wav(root/'mix-raw.wav',narration*.83+room*gain[:,None])
    for j in range(3):
        wav(root/f'MUS00{j+1}-prototype.wav',bed(45,j))
    paths=[]
    for shot in entries:
        id=shot['id']; png=root/f'{id}.png'; clip=root/f'{id}.mp4'
        draw_scene(shot['frame'],shot['headline'],shot['label'],png)
        frames=shot['frames']
        filt=(f"scale=2560:1440,zoompan=z='1.0+0.032*on/{max(1,frames-1)}':"
              f"x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={frames}:s=1280x720:fps={FPS},"
              f"fade=t=in:st=0:d=0.40,fade=t=out:st={frames/FPS-.45:.3f}:d=0.45,format=yuv420p")
        ff('-i',png,'-vf',filt,'-frames:v',frames,'-an','-c:v','libx264','-threads','2','-preset','veryfast','-crf','18',clip)
        paths.append(clip)
    (root/'concat.txt').write_text(''.join(f"file '{p.name}'\n" for p in paths))
    stem='VT01-visual-smoke' if args.mute else 'VT01-Bong-Xinh-Pilot'
    out=root/f'{stem}.mp4'
    ff('-f','concat','-safe','0','-i',root/'concat.txt','-i',root/'mix-raw.wav','-map','0:v:0','-map','1:a:0',
       '-af','loudnorm=I=-17:TP=-1.5:LRA=8,aresample=48000','-c:v','copy','-c:a','aac','-b:a','160k',
       '-movflags','+faststart','-metadata','comment=AI narration: VieNeu v3 Turbo trial (if voiced); Scientific illustration, not observational footage',out)
    if not args.mute:
        (root/f'{stem}.srt').write_text('\n'.join(caps),encoding='utf-8')
    (root/f'{stem}.json').write_text(json.dumps({'title':spec['title'],'shots':entries,'duration':t/SR,
        'voice':inputs['voice'],'pilot':True,'publish':False,'sha256':hashlib.sha256(out.read_bytes()).hexdigest()},ensure_ascii=False,indent=2)+'\n')
    print(out,t/SR)

if __name__=='__main__':
    main()
