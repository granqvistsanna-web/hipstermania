import os,json,sys,subprocess as sp
from pathlib import Path
os.chdir(Path(__file__).parent)
ref=Path('../helfilm-hybrid/slut-johan')
master=ref/'Hipstermania-Balkongen.mp4'
file=Path(sys.argv[1] if len(sys.argv)>1 else 'Balkongen-Flow.mp4')
cuts=json.loads((ref/'klipp.json').read_text())['cuts']
def frames(f):
 data=sp.check_output(['ffmpeg','-xerror','-v','error','-i',f,'-map','0:v','-vf','scale=256:144','-pix_fmt','yuv420p','-f','framemd5','-'])
 return [l.split(b',')[-1] for l in data.splitlines() if not l.startswith(b'#')]
def audio(f):
 return sp.check_output(['ffmpeg','-xerror','-v','error','-i',f,'-map','0:a','-c:a','copy','-f','hash','-'])
a,b=frames(master),frames(file)
assert len(a)==len(b)==3184
assert audio(master)==audio(file)
for i,(x,y) in enumerate(zip(cuts,cuts[1:]),1):
 different=sum(m!=n for m,n in zip(a[x:y],b[x:y]))
 assert different==(y-x if i in (2,3,5,6,8,9,12,14,15,18) else 0),(i,different)
print('3184 bildrutor, samma ljud och 14 oförändrade bilder. Tio nya bilder i rätt intervall.')
