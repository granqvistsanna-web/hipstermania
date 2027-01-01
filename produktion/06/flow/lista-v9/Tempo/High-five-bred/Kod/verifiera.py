"""Jämför samtliga bild- och ljudpaket med den färdiggranskade föregångaren."""
import subprocess as sp,json
from pathlib import Path
out=Path(__file__).resolve().parents[1]
old=out.parent/'Final-Polish'
def packets(path,kind):
 return json.loads(sp.check_output(['ffprobe','-v','error','-select_streams',kind,'-show_packets','-show_data_hash','sha256','-show_entries','packet=pts,duration,data_hash','-of','json',str(path)]))['packets']
def check(name):
 current=out/name
 origin=old/name
 before=packets(origin,'v')
 after=packets(current,'v')
 assert len(after)==len(before)==3242
 changed=[]
 before.sort(key=lambda x:x['pts'])
 after.sort(key=lambda x:x['pts'])
 assert [p['pts'] for p in after]==[512*n for n in range(3242)]
 for p,q in zip(before,after):
  assert (p['pts'],p['duration'])==(q['pts'],q['duration'])
  if p!=q:changed.append(p['pts']//512)
 assert all(2958<=x<3047 for x in changed) and 3009 in changed
 audio=packets(current,'a')
 assert audio==packets(origin,'a') and len(audio)>0
 sp.run(['ffmpeg','-v','error','-xerror','-threads','4','-i',str(current),'-f','null','-'],check=True)
 return dict(frames=len(after),changed=len(changed),range=[min(changed),max(changed)],identical_audio_packets=len(audio),original_timing=True)
assert (out/'003-Lista.srt').read_bytes()==(old/'003-Lista.srt').read_bytes()
result={name:check(name) for name in ['003-Lista.mp4','003-Lista-utan-text.mp4']}
result['same_srt']=True
print(json.dumps(result,indent=2))
