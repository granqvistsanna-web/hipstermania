"""Läs lokala repliker och hitta fonemtoppar på ljudklockan, utan omsyntes."""
import json, subprocess
from pathlib import Path
import numpy as np
import torch
from transformers import Wav2Vec2ForCTC

root = Path(__file__).resolve().parent
cache = Path.home()/'.cache/huggingface/hub/models--facebook--wav2vec2-xlsr-53-espeak-cv-ft/snapshots'
config = next(cache.glob('*/config.json'))
weights = next(cache.glob('*/model.safetensors'))
from transformers import Wav2Vec2Config
from safetensors.torch import load_file
torch.set_num_threads(4)
model = Wav2Vec2ForCTC(Wav2Vec2Config.from_json_file(str(config)))
state = model.load_state_dict(load_file(str(weights)),strict=False)
print(state)
assert len(state.missing_keys)<4
model.eval()
tokens = {i:x for x,i in json.loads(config.with_name('vocab.json').read_text()).items()}
peaks = {}
with torch.inference_mode():
    for path in sorted((root.parent.parent/'v5/repliker').glob('*.wav')):
        raw = subprocess.check_output(['ffmpeg','-v','error','-i',path,'-ar','16000','-f','f32le','-'])
        x = np.frombuffer(raw,'<f4')
        x = torch.tensor(np.pad((x-x.mean())/(x.std()+1e-6),1600))
        logits = model(x[None]).logits[0]
        ids = logits.argmax(-1).tolist()
        hits = [[round((j*.02+.0125-.1)*24,2),tokens[i]] for j,i in enumerate(ids)
                if i>3 and (not j or ids[j-1]!=i)]
        n = int(path.name[:2])
        peaks[n]=hits
        print(n,' '.join(str(round(t))+c for t,c in hits),flush=True)
(root/'fonem.json').write_text(json.dumps(peaks,ensure_ascii=False)+'\n')
