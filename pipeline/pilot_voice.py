"""Generate offline licensed-preset trial audio, one WAV per caption cue."""
import argparse
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path

import numpy as np
import soundfile as sf


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--model', type=Path, required=True)
    p.add_argument('--voice', default='Ngọc Linh')
    p.add_argument('--out', type=Path, required=True)
    p.add_argument('--spec', type=Path, default=Path('episodes/VT01/pilot.json'))
    args = p.parse_args()
    os.environ['HF_HUB_OFFLINE'] = '1'
    os.environ['TRANSFORMERS_OFFLINE'] = '1'
    import onnxruntime
    from vieneu import Vieneu
    onnxruntime.disable_telemetry_events()
    spec = json.loads(args.spec.read_text())
    if not (args.model / 'onnx_update').is_dir():
        p.error('Cần thư mục model VieNeu v3 Turbo đã tải và xác minh')
    if args.voice in {'Binh','Tuyen','Vinh','Doan','Ly','Ngoc'}:
        p.error('Không dùng giọng v2')
    m = Vieneu(mode='v3turbo', backbone_repo=str(args.model), onnx_dir=str(args.model/'onnx_update'),
               device='cpu', backend='onnx', threads=2)
    v = m.get_preset_voice(args.voice)
    args.out.mkdir(parents=True, exist_ok=True)
    stamp = importlib.metadata.version('vieneu')
    model_hash = hashlib.sha256((args.model/'onnx_update'/'config.json').read_bytes()).hexdigest()
    lines = []
    for shot in spec['shots']:
        for i, (caption, spoken) in enumerate(shot['lines']):
            spoken = spoken or caption
            key = hashlib.sha256(json.dumps([stamp,model_hash,args.voice,spoken],ensure_ascii=False).encode()).hexdigest()[:20]
            file = args.out / (key + '.wav')
            if not file.exists():
                np.random.seed(int(key[:8],16))
                signal = np.asarray(m.infer(spoken,voice=v),dtype=np.float32).reshape(-1)
                assert np.isfinite(signal).all() and len(signal)>m.sample_rate*.3
                peaks = np.flatnonzero(np.abs(signal)>.003)
                assert len(peaks)>0, 'Không có lời thoại'
                signal = signal[max(0,peaks[0]-int(.07*m.sample_rate)):min(len(signal),peaks[-1]+int(.15*m.sample_rate))]
                fade = int(.012*m.sample_rate)
                signal[:fade] *= np.linspace(0,1,fade)
                signal[-fade:] *= np.linspace(1,0,fade)
                temp = file.with_suffix('.tmp.wav')
                sf.write(temp,np.clip(signal,-.98,.98),m.sample_rate,subtype='PCM_16')
                temp.replace(file)
            lines.append({'shot':shot['id'],'cue':i,'caption':caption,'file':file.name})
            print(shot['id'], i, round(sf.info(file).duration,2),flush=True)
    (args.out/'cues.json').write_text(json.dumps({'voice':args.voice,'model_config_sha256':model_hash,'vieneu':stamp,'lines':lines},ensure_ascii=False,indent=2)+'\n')


if __name__ == '__main__':
    main()
