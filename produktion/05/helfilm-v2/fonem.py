"""Engångsanalys av befintlig dialog med lokalt lagrad XLSR. Bygget läser fonem.json."""
from pathlib import Path
import tempfile,json,subprocess,os
os.environ['HF_HUB_OFFLINE']='1'
import numpy as np,torch
torch.set_num_threads(5)
from transformers import Wav2Vec2ForCTC
hub=Path.home()/'.cache/huggingface/hub/models--facebook--wav2vec2-xlsr-53-espeak-cv-ft/snapshots'
with tempfile.TemporaryDirectory() as td:
 for file in ('config.json','model.safetensors','vocab.json'):
  (Path(td)/file).symlink_to(next(hub.glob('*/'+file)).resolve())
 vocab={v:k for k,v in json.loads((Path(td)/'vocab.json').read_text()).items()}
 model=Wav2Vec2ForCTC.from_pretrained(td,local_files_only=True).eval()
x=np.frombuffer(subprocess.check_output('ffmpeg -v error -i ../ljud/Balkongen-dialog.wav -ar 16000 -ac 1 -f f32le -'.split()),np.float32)
guide={}
with torch.no_grad():
 for row in json.load(open('../ljud/Tidslinje.json'))['clips']:
  a,b=row['start_sample']//3,row['end_sample_exclusive']//3
  y=np.pad(x[a:b],2400)
  t=torch.from_numpy((y-y.mean())/(y.std()+1e-6))[None]
  ids=model(t).logits[0].argmax(-1).tolist()
  out=[[round((a-2400+320*i+200)*.0015,2),vocab[v]] for i,v in enumerate(ids) if v!=model.config.pad_token_id and (not i or v!=ids[i-1])]
  guide[row['n']]=out
  print(row['n'],row['text'],' '.join(str(round(f))+p for f,p in out))
json.dump(guide,open('fonem.json','w'),ensure_ascii=False,indent=1)
