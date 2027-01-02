"""Sex återanvändbara tagningar och motsvarande utsnitt i B5."""
from byggregi import *
green=dst/'greenscreen'
cuts=dst/'idle'
green.mkdir(exist_ok=True)
cuts.mkdir(exist_ok=True)
def greens():
 for code,ns,a,z,*_ in beats:
  print(code,flush=True)
  c=code[0];im=cv.imread(str(root/'start'/(c+'.png')))
  s=1920/(1672 if c=='B' else 1024)
  x=(X.astype('f')-(0 if c=='B' else 60))/s;y=Y.astype('f')/s
  dx,dy=motion(code,x,y,s)
  dx=dx+np.zeros_like(dy)
  proc=writer(green/(code+'.mp4'))
  prev=-1
  for k in range(96):
   w=moves[code][min(max(0,k-16),len(moves[code])-1)]
   if w!=prev:
    pic=im if w==0 else cv.remap(im,np.float32(X-dx*w),np.float32(Y-dy*w),cv.INTER_CUBIC,borderMode=cv.BORDER_REPLICATE)
    prev=w
   proc.stdin.write(memoryview(pic))
  proc.stdin.close();assert proc.wait()==0
def time(k):
 return '%.8f'%(k/24)
def cut():
 path=dst/'Kostymbyxorna-B5-Flow.mp4'
 order=[];lines=[]
 for code,ns,a,z,start,stop,label in sorted(beats):
  t0=a-15;t1=min(z+16,{1:202,8:2068}.get(ns[0],3476))
  out=cuts/(code+'.mp4')
  sp.run(['ffmpeg','-v','error','-y','-ss',time(t0),'-i',str(path),'-frames:v',str(t1-t0),'-an','-c:v','libx264','-preset','veryfast','-crf','13','-pix_fmt','yuv420p','-movflags','+faststart',str(out)],check=True)
  order.append("file '"+out.name+"'")
  lines.append(dict(id=code,shot=ns[0],start=a,end=z,inFrame=t0,outFrame=t1,source=[start,stop],action=label,amount=[round(float(t),5) for t in moves[code]]))
 (cuts/'lista.txt').write_text('\n'.join(order)+'\n')
 (cuts/'rorelser.json').write_text(json.dumps(lines,ensure_ascii=False,indent=2)+'\n')
 sp.run('ffmpeg -v error -y -f concat -safe 0 -i'.split()+[str(cuts/'lista.txt'),'-c','copy','-movflags','+faststart',str(dst/'Sex-vilororelser.mp4')],check=True)
if __name__=='__main__':
 if 'green' in sys.argv:greens()
 else:cut()
