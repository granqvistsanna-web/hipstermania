"""Alla kamerabyten, gestbyten och ljudskarvar. En sekund på varje sida."""
import numpy as np, cv2 as cv, subprocess as sp, csv, os, sys, json, tempfile
from pathlib import Path
src=Path(sys.argv[1]).resolve();d=Path(sys.argv[2]).resolve();d.mkdir(exist_ok=True,parents=True)
os.chdir(Path(__file__).resolve().parents[1]/'Montage');sys.path.insert(0,str(Path.cwd()))
from typotempo import dest,timeline,N,gaps,ms,sm,cues
from meta import rows,shots
cv.setNumThreads(2)
base={dest(int(r[3])) for r in rows}
edit={dest(a) for a,b in gaps}
regi={dest(j) for j in [589,737,807,867,891,1174,1296,1539,1763,1987,2027,2201,2689,3090,3160,3195,3473,3501,3840,5426]}
if (d.parent/'extra.json').exists() and d.name!='Kalla':regi.update(map(dest,json.loads((d.parent/'extra.json').read_text())))
# Komplettera basens utsnitt med varje faktiskt byte av kropp, riktning och bildstorlek.
from cache import root
from poser import read_poses
poses={q:items for q,j,items in read_poses(d)}
units={}
for q,items in poses.items():
 units[q]=[k for k,t,r,z,x,y in items]
for q,last in sorted(poses.items()):
 if q-1 not in poses:continue
 prev=poses[q-1]
 if units[q]!=units[q-1] or any(abs(c[3]-d[3])>.1 or abs(c[4]-d[4])>26 or abs(c[1]-d[1])>9 for c,d in zip(last,prev)):base.add(q)
w,h=324,576
vid=sp.Popen(f'ffmpeg -v error -threads 3 -i'.split()+[src]+f'-an -filter_threads 2 -vf scale={w}:{h}:flags=area -pix_fmt bgr24 -f rawvideo -'.split(),stdout=sp.PIPE)
temp=tempfile.TemporaryFile()
frames=np.memmap(temp,dtype='uint8',mode='w+',shape=(N,h,w,3))
diff=[0.];prev=None
for q in range(N):
 im=np.frombuffer(vid.stdout.read(w*h*3),np.uint8).reshape(h,w,3)
 frames[q]=im
 if q:diff.append(float(cv.absdiff(im[122:],prev[122:]).mean()))
 prev=im
assert not vid.wait()
signal=sp.check_output(['ffmpeg','-v','error','-i',src,'-vn','-ar','24000','-ac','1','-f','s16le','-'])
cuts=(base|edit|regi)-{0}
unknown={q for q in range(1,N) if diff[q]>5.2 and diff[q]>max(1.9*np.median(diff[q-5:q]+diff[q+1:q+6]),3.4) and q not in cuts}
print(len(cuts),'hållpunkter. Övriga',[(q,timeline[q],round(diff[q],1)) for q in sorted(unknown)],flush=True)
cuts.update(unknown);cuts=sorted(cuts)
with open(d/'Bildandringar.csv','w') as f:
 for q,v in enumerate(diff):f.write(f'{q};{timeline[q]};{v:.3f}\n')
print('antal',len(cuts),flush=True)
with open(d/'Skarvar.csv','w',encoding='utf-8-sig')as f:
 wri=csv.writer(f,delimiter=';',lineterminator='\n');wri.writerow(['Nr','Film','Ruta','Källruta','Replik','Märkning','Bildskillnad','Skarvrulle 1×','Skarvrulle ½×'])
 for n,q in enumerate(cuts):
  j=timeline[q];cue=next((str(a) for a,u,v,_ in cues if u<=q<v),'')
  wri.writerow([n+1,ms(q),q,j,cue,' '.join(x for p,x in [(base,'bild'),(edit,'ljud'),(regi,'regi'),(unknown,'rörelse')] if q in p),round(diff[q],2),ms(n*48+24),ms(n*96+48)])
with tempfile.TemporaryDirectory() as td:
 wav=Path(td)/'montage.raw'
 with wav.open('wb') as f:
  for q in cuts:f.write(signal[2000*(q-24):2000*(q+24)].ljust(96000,b'\0'))
 out=sp.Popen(f'ffmpeg -y -v error -f rawvideo -s {w}x{h} -r 24 -pix_fmt bgr24 -i - -f s16le -ar 24000 -ac 1 -i'.split()+[wav]+' -c:v libx264 -threads 3 -preset veryfast -crf 15 -pix_fmt yuv420p -g 48 -c:a aac -b:a 88k -movflags +faststart'.split()+[d/'Skarvar.mp4'],stdin=sp.PIPE)
 W,H=114,202
 for n,q in enumerate(cuts):
  if n%7==0:sheet=np.zeros((7*(H+17),W*8+5,3),np.uint8)
  y=n%7*(H+17)
  cv.putText(sheet,f'{n+1:03d}    {ms(q)[3:]}    q{q}    j{timeline[q]}    {",".join(shots[timeline[q]])}   {diff[q]:.1f}',(3,y+13),0,.41,(184,221,255),1,cv.LINE_AA)
  for t in range(-24,24):
   fq=min(q+t,N-1);im=frames[fq].copy()
   if t in [-24,-12,-4,-1,0,4,12,23]:
    x=[-24,-12,-4,-1,0,4,12,23].index(t)*W+5*(t>=0)
    sheet[y+17:y+17+H,x:x+W]=cv.resize(im,(W,H),interpolation=cv.INTER_AREA)
   head=f'{n+1:03}  {ms(fq)[3:]}  {timeline[fq]}   {t:+}'
   cv.rectangle(im,(0,0),(w,18),(22,18,23),-1)
   cv.putText(im,head,(5,14),0,.425,(218,242,250) if t<0 else (138,212,255),1,cv.LINE_AA)
   out.stdin.write(im.data)
  if n%7==6 or n==len(cuts)-1:cv.imwrite(str(d/f'K{1+n//7:02}.jpg'),sheet[:y+17+H],[cv.IMWRITE_JPEG_QUALITY,90])
 out.stdin.close();assert out.wait()==0
del frames;temp.close()
for rate in ['1','0.5']:
 print('Visning',rate,flush=True)
 sp.run(['ffmpeg','-v','error','-stats_period','30','-progress',d/('visning-'+rate+'.log'),'-readrate',rate,'-i',d/'Skarvar.mp4','-f','null','-'],check=True)
