from pathlib import Path
import subprocess as sp,numpy as np, cv2 as cv
import os
code=Path(__file__).resolve().parent
p=code.parents[1].resolve()
f=p/'003-Lista.mp4';s=p/'Balkongen/Antons-sms.mp4'
def ff(*args,**opt):return sp.run(['ffmpeg','-nostdin','-v','error','-y',*map(str,args)],check=True,**opt)
def cut(a,b,source=f):
 out=f'{source.stem}-{a}-{b}.mp4'
 if not Path(out).exists():ff('-ss','%.8f'%(a/24),'-i',source,'-map','0:v','-c','copy','-frames:v',b-a,out)
 return out
def join(tag,parts,src):
 Path(tag+'.txt').write_text(''.join(f"file '{x}'\n" for x in parts))
 ff('-f','concat','-safe',0,'-auto_convert',0,'-i',tag+'.txt','-i',src,'-map','0:v','-map','1:a','-c','copy','-bsf:v','setts=pts=N*512+PTS-DTS-1024:dts=N*512-1024:duration=512:time_base=1/12288','-video_track_timescale',12288,'-movflags','+faststart',tag+'.mp4')
def hashstream(src,track):
 return sp.check_output(['ffprobe','-v','error','-select_streams',track,'-show_entries','packet=pts,dts,duration,data_hash','-show_data_hash','sha256','-of','csv=p=0',src]).decode().splitlines()
def frames(src,a,b):
 r=sp.Popen(['ffmpeg','-v','error','-ss',str(a/24),'-i',str(src),'-an','-frames:v',str(b-a),'-pix_fmt','yuv420p','-f','rawvideo','-'],stdout=sp.PIPE)
 for i in range(a,b):yield np.frombuffer(r.stdout.read(3110400),np.uint8).reshape(2880,1080).copy()
 assert r.wait()==0
if __name__=='__main__':
 join('B',[cut(0,3069),cut(111,184,s),cut(3142,3242)],f)
 v=hashstream(f,'v');b=hashstream('B.mp4','v');t=hashstream(s,'v')
 print(len(v),len(b),len(t),b[:3069]==v[:3069],b[3142:]==v[3142:],hashstream(f,'a')==hashstream('B.mp4','a'),flush=True)
 assert [i.split('SHA256:')[-1] for i in b]==[i.split('SHA256:')[-1] for i in v[:3069]+t[111:184]+v[3142:]]
