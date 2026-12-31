"""Kopiera verifierade nedladdningar och skapa arbetskopior med alfa."""
import time,subprocess as sp,shutil,sys,json
from pathlib import Path
src=Path.home()/'Downloads'
out=Path('../prov')
matches={'F01':'fe814153','F02':'deaeffa6','F03-T2':'56014f5e','F04':'85461ffa','F05':'84b4d0f6','F06-T2':'2da6b368','F07':'577742af','F08':'4afd2305','F09':'4d905378','F10-T2':'7bd26657','F11':'be352e30','Emma-bloss':'da734b22','Emma-paket':'b070eab1','Emma-lutning':'e97e9f6a','Ingrid-rokpaus':'d54a4ef0','Ingrid-mobil':'edf67780'}
pending=dict(matches)
for step in range(510):
 for k,id in list(pending.items()):
  files=list(src.glob('*'+id+'_720p.mp4'))
  if not files:continue
  f=files[0]
  base=next(x for x in out.glob(k+'-*.mp4') if '720p' not in x.name) if k.startswith('F') else Path('../klipp')/(k+'.mp4')
  new=out/(base.stem+'-720p.mp4')
  v=json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_streams','-of','json',f]))['streams'][0]
  assert v['r_frame_rate']=='24/1' and int(v['nb_frames'])==96 and sorted([v['width'],v['height']])==[720,1280],k
  if not new.exists():shutil.copyfile(f,new)
  assert f.read_bytes()==new.read_bytes()
  print(k,f.name,'->',new.name,flush=True)
  dst=out/'alfa-720p'/(new.stem+'-alfa.mov')
  if not dst.exists():sp.run([sys.executable,'frilagg.py',k],check=True)
  del pending[k]
 if not pending or '--once' in sys.argv:break
 time.sleep(3)
print('Återstår',pending)
