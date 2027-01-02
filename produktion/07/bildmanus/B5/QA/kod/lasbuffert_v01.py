"""Läs in arbetsmaterialet och håll dess filhandtag öppna under en större rendering.
Bara befintliga projektfiler behövs. Inget skrivs i originalkatalogerna.
"""
from underlag_v01 import *
import concurrent.futures,resource,time
def start():
 soft,hard=resource.getrlimit(resource.RLIMIT_NOFILE)
 if soft<1024:resource.setrlimit(resource.RLIMIT_NOFILE,(min(1024,hard),hard))
 keep=[]
 def incoming(p):
  f=p.open('rb')
  f.read(1);keep.append(f)
  return p
 extras=['kod/film.py','kod/rigg-v1.cjs','kod/bas/spel004.py','../../kod/prov/spel.json','kallor/v00/atelje.cjs','kallor/v00/spel.js','Ljud-v01/kallor/mariaplatsen.mp3','Ljud-v01/kallor/halsband.mp3']
 for more in ['../../kod/prov/vader.dylib','../../forlagor/*png','kallor/v00/matning/*','kallor/v00/lager/*','../../../../06/review-v10/kod/figurton.py','../../../../emmajaw.py','prov/v05/03.mp4','prov/v06/10.mp4','Ljud-v01/underlag/kallor.json','manus-v07/*.srt','kallor/v00/Kostymbyxorna-B5-Flow.*','kontroll/b5-v00.sha256','kod/*.html','kontroll/riggkallor-v00.sha256']:extras.extend(str(v) for v in Path('.').glob(more))
 files=list(dict.fromkeys([Path(n) for n in extras]+list(needs())))
 local=[f for f in files if f.is_file() and not getattr(f.stat(),'st_flags',0)&0x40000000]
 queue=[f for f in files if f.is_file() and f not in local]
 print(len(files),'filer varav',len(queue),'behöver hämtas till datorn',flush=True)
 with concurrent.futures.ThreadPoolExecutor(7) as pool:
  task=[pool.submit(incoming,k) for k in local+queue]
  for q in concurrent.futures.as_completed(task):
   try:
    f=q.result()
    if f in queue:print('Läst',f,flush=True)
   except Exception as e:print(e,flush=True)
 print('Redo',len(keep),flush=True)
 if 'behall' in sys.argv:sys.stdin.readline()
 for f in keep:f.close()
if __name__=='__main__':start()

