"""Matcha avkodningsordning och bildinnehåll i Bas med de bevarade H.264-paketen."""
from pathlib import Path
import os,json,subprocess as sp,hashlib
qa=Path(__file__).resolve().parents[1]
os.chdir(qa)
base=Path('kallor/v00')
def packets(filename):
 packets=json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_packets','-show_data_hash','sha256','-show_entries','packet=pts,data_hash','-of','json',str(base/filename)]))['packets']
 return [p['data_hash'] for p in sorted(packets,key=lambda p:int(p['pts']))]
full=packets('Kostymbyxorna-B5-Flow.mp4')
first=packets('forsta-visningen-60a4dc53.mp4')
out={}
for name,a,z in [('del0',0,2068),('del1',2068,2473),('nara',2068,2473),('del2',2473,3476)]:
 p=packets(name+'.mp4')
 assert len(p)==z-a
 out[name]={'start':a,'out':z,'equal':sum(x==y for x,y in zip(p,full[a:z])),'diff':[a+j for j,(x,y) in enumerate(zip(p,full[a:z])) if x!=y]}
 print(name,out[name]['equal'],'/',z-a,'diff',out[name]['diff'][:6])
for j,(lo,hi) in enumerate([(0,2068),(2068,2473),(2473,3476)]):
 assert (full[lo:hi]==first[lo:hi]) == (j!=1)
Path('kontroll/skarvar-v00.json').write_text(json.dumps(out,indent=2))
