"""Bygg E med dämpad denim i de fyra inklippen. Ljud och klipptider kommer från D."""
from pathlib import Path
import tempfile,sys,os,shutil,subprocess
here=Path(__file__).resolve().parent
root=here.parent
code=root/'Anton/Kod'
sys.path.insert(0,str(code))
from polish import cut,join,encode,hashstream,frames,ff
src=root/'003-Lista-D.mp4'
# Första nyckelruta, första och sista ruta med Anton (slut exklusivt),
# därefter förskjutningen från bildnumren i hans ursprungliga ansiktsrigg.
ranges=[(1346,1346,1394,0),(1529,1546,1622,0),(2054,2054,2139,0),(2863,2871,2923,106)]
def make():
 import date
 from edit import yuv,caption
 date.refine_denim=True
 date.moving.cache_clear()
 def shot(a,b,c,offset):
  if a<b:yield from frames(src,a,b)
  for n in range(b-offset,c-offset):
   yield caption(n,yuv(date.scene(n)))
 pieces=[]
 cursor=0
 for a,b,c,offset in ranges:
  print('Anton',b,c,flush=True)
  pieces.append(cut(cursor,a,src))
  name=f'jacka-{b}.mp4'
  encode(name,shot(a,b,c,offset))
  pieces.append(name)
  cursor=c
 pieces.append(cut(cursor,3403,src))
 join('E',pieces,src)
 check()
def check():
 import numpy as np
 assert hashstream('E.mp4','a')==hashstream(src,'a')
 old=hashstream(src,'v')
 now=hashstream('E.mp4','v')
 assert len(now)==len(old)==3403
 assert sorted(int(row.split(',')[0]) for row in now)==list(range(0,3403*512,512))
 for i,x in enumerate(now):
  if not any(a<=i<c for a,b,c,_ in ranges):assert x==old[i],i
 for a,b,c,_ in ranges:
  diff=[]
  for i,(before,after) in enumerate(zip(frames(src,a,c),frames('E.mp4',a,c)),a):
   delta=abs(before[:1920].astype('f')-after[:1920])
   assert delta[:930].mean()<1.2,(i,delta[:930].mean())
   if i>=b:
    # Den sista bilden är en närbild med kragen längst ned.
    top,bot={1346:(1100,1580),1546:(1080,1490),2054:(1220,1650),2871:(1540,1910)}[b]
    diff.append(delta[top:bot,255:1040].mean())
  print(b,'ändring i jackhöjd',round(float(np.mean(diff)),2),flush=True)
  assert len(diff)==c-b and min(diff)>.45
 ff('-xerror','-i','E.mp4','-f','null','-')
def main():
 output=Path(sys.argv[1]).resolve()
 if output.suffix!='.mp4' or output.exists() or output.with_suffix('.srt').exists():raise ValueError('Välj ett nytt MP4-namn')
 with tempfile.TemporaryDirectory(prefix='ListaE-') as tmp:
  os.chdir(tmp)
  for job in ['plate','track']:subprocess.run([sys.executable,'-B',code/(job+'.py')],check=True)
  make()
  for f,t in [('E.mp4',output),(src.with_suffix('.srt'),output.with_suffix('.srt'))]:
   with open(f,'rb') as old,open(t,'xb') as new:shutil.copyfileobj(old,new)
  os.chdir(here)
if __name__=='__main__':main()
