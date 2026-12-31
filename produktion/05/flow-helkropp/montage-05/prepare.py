from pathlib import Path
import os,subprocess as sp,sys
d=Path(os.environ['D'])
for k in sys.argv[1:]:
 f,=Path('../prov/alfa-720p').glob(k+'-*-alfa.mov')
 dest=d/(k+'.rgba')
 if dest.is_file() and dest.stat().st_size==96*720*1280*4:continue
 tmp=d/(k+'.part')
 sp.run(['ffmpeg','-nostdin','-v','error','-y','-threads','2','-i',f,'-filter_threads','2','-pix_fmt','rgba','-threads','1','-f','rawvideo',tmp],check=True)
 assert tmp.stat().st_size==96*720*1280*4
 tmp.replace(dest)
 print(k,flush=True)
