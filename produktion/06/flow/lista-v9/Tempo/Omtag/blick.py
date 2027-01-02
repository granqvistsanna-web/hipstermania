"""Bygg D med öppna ögon i sista tvåbilden. Ljud och klipptider kommer från C."""
from pathlib import Path
import tempfile,sys,os,shutil,subprocess
here=Path(__file__).resolve().parent
root=here.parent
code=root/'Anton/Kod'
sys.path.insert(0,str(code))
from polish import cut,join,encode,hashstream,frames,srt,ff
src=root/'003-Lista-C.mp4'
def make():
 srt()
 import axel,ringar
 from timing import AXEL,BLACK,TOTAL
 extra=106  # Den längre frågerepliken i C
 first=AXEL+extra
 end=BLACK+extra
 length=TOTAL+extra
 assert (first,end,length)==(3337,3395,3403)
 # Samma sista tvåbild, med exakt samma blickförflyttning och leende.
 # Läs den färdiga bilden med telefonerna som ankare för bordet.
 Path(cut(first-70,first,src)).replace('sista.mp4')
 def more():
  for i,img in enumerate(axel.continue_shot(),AXEL):
   yield ringar.apply(i,img)
 encode('blick.mp4',more())
 join('D',[cut(0,first,src),'blick.mp4',cut(end,length,src)],src)
 assert hashstream('D.mp4','a')==hashstream(src,'a')
 prev=hashstream(src,'v')
 now=hashstream('D.mp4','v')
 assert len(now)==len(prev)==length and prev[:first]==now[:first] and prev[end:]==now[end:]
 import numpy as np
 white=[]
 for a,b in zip(frames('D.mp4',first,end),frames(src,first,end)):
  y=a[:1920]
  white.append([np.count_nonzero(y[651:752,x:x+93]>181) for x in (677,770)])
  delta=np.abs(y.astype('f')-b[:1920])
  delta[640:767,646:921]=0
  assert delta.mean()<1
 print('Synlig ögonvita, minsta antal pixlar per öga',np.min(white,axis=0))
 assert np.min(white)>60
 ff('-xerror','-i','D.mp4','-f','null','-')
 ff('-ss',3267/24,'-i','D.mp4','-map','0:v','-map','0:a','-c:v','copy','-af','afade=t=in:d=0.02','-b:a','320k','-movflags','+faststart','Slut.mp4')
def main():
 output=Path(sys.argv[1]).resolve()
 targets=[output,output.with_suffix('.srt'),output.with_name(output.stem+'-slut.mp4')]
 if output.suffix!='.mp4' or any(t.exists() for t in targets):raise ValueError('Välj ett nytt MP4-namn')
 with tempfile.TemporaryDirectory(prefix='ListaD-') as tmp:
  os.chdir(tmp)
  subprocess.run([sys.executable,'-B',code/'axellager.py','axel','--oppna-ogon'],check=True)
  make()
  for f,t in zip(['D.mp4',src.with_suffix('.srt'),'Slut.mp4'],targets):
   with open(f,'rb') as old,open(t,'xb') as new:shutil.copyfileobj(old,new)
  os.chdir(here)
if __name__=='__main__':main()
