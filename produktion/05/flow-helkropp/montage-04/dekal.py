"""Lägg den bifogade F!-dekalen på 003:s befintliga dörr i övriga utsnitt."""
from pathlib import Path
import os,json,subprocess as sp,sys
d=Path(os.environ['D'])
src='../montage-03/Balkongen-003.mp4'
# Samma kubiska inbromsning och 161 enheters öppning som johanFlow.
def smooth(u):return u*u*(3-2*u)
def movement(start,x):
 if start==2636:return f'{x}+161*({smooth_expr("clip((n-1)/12,0,1)")})*({smooth_expr("clip((73-n)/14,0,1)")})'
 if start==3040:return f'{x}+161*({smooth_expr("clip((n-1)/11,0,1)")})'
 return str(x)
def smooth_expr(v):return f'{v}*{v}*(3-2*{v})'
from klipp import dekal as positions
for start,end,x in positions:
 if sys.argv[1:] and str(start) not in sys.argv[1:]: continue
 name='fi'+str(start)
 path=d/f'film{name}.mp4'
 # Dra upp dekalen en pixel utanför den gamla kanten, också under dörrens förflyttning.
 px=f'({movement(start,x)})*1920/816-50'
 if start==3275:px='if(lt(n,67),'+px+',W)'
 fx="[1:v]scale=102:102:flags=lanczos:out_color_matrix=bt709,format=yuva444p,geq=lum='lum(X,Y)':cb='cb(X,Y)':cr='cr(X,Y)':a='255*clip(50.9-hypot(X-50.5,Y-50.5),0,1)',format=yuva420p[fi];[0:v][fi]overlay=x='"+px+"':y=138:format=yuv420:eval=frame[v]"
 if start==997:
  fx=fx.replace('102:102','150:150').replace('50.5','74.5').replace('50.9','74.9').replace('816-50','816-74').replace(':y=138',':y=2')
 sp.run(['ffmpeg','-nostdin','-v','error','-y','-ss',f'{start/24:.7f}','-threads','3','-i',src,'-i','FI.png','-filter_complex_threads','2','-filter_complex',fx,'-map','[v]','-frames:v',str(end-start),'-c:v','libx264','-preset','veryfast','-threads','3','-crf','12','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',str(path)],check=True)
 (d/f'data{name}.json').write_text(json.dumps([{'t':i,'dekal':x} for i in range(start,end)]))
 print(name,end-start,flush=True)
