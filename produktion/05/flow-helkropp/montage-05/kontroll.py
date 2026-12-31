"""Kontrollera tagningarnas format, bildantal och källbild för varje omrenderat utsnitt."""
from pathlib import Path
import json,os,subprocess as sp
d=Path(os.environ['D'])
src=Path('../prov')
files=sorted(src.glob('*-720p.mp4'))
assert len(files)==16
def video(f):
 return json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height,nb_frames,r_frame_rate,pix_fmt,duration','-of','json',f]))['streams'][0]
def check(f):
 s=video(f)
 assert sorted([s['width'],s['height']])==[720,1280] and s['r_frame_rate']=='24/1' and int(s['nb_frames'])==96,(s,f)
 return s
inventory=[]
for f in files:
 a=src/'alfa-720p'/(f.stem+'-alfa.mov')
 v=check(f);w=check(a)
 assert w['width']==v['width'] and w['pix_fmt'].startswith('yuva444')
 inventory.append([f.name,v['width'],v['height'],a.name])
print('Format och bildantal verifierade för alla 16 källor och alfafiler')
Path('kallor.json').write_text(json.dumps(inventory,indent=2,ensure_ascii=False)+'\n')
