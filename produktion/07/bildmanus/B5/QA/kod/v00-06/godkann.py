"""Montera om godkända delar och kör hela filmen utan uppehåll."""
from montage import *
def check(v):
 manifest_v=manifest(v)
 tmp=safe(path(v).with_name('.kontrollerad-'+v+'.mp4'))
 ff('-f','concat','-safe',0,'-i',path(v).with_name('montage.txt'),'-map','0:v:0','-an','-c:v','copy','-movflags','+faststart',tmp)
 verify(tmp)
 h=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
 assert h(tmp)==h(path(v))
 assert h(path(v).with_suffix('.srt'))==h(REF.with_suffix('.srt'))
 if tmp.is_file() and tmp.name.startswith('.kontrollerad-'):tmp.unlink()
 print('Ommontering och SRT stämmer',v,h(path(v)),flush=True)
 return h(path(v))
def hel(v,test=None):
 code=check(v)
 name=test or 'hel-'+v
 sp.run(['node','kod/visa-v1.cjs',name,str(path(v))+'|1|24'],check=True)
 info=json.loads(Path('visning',name,'00.json').read_text())
 assert info['total']==3476 and info['muted'] and info['speed']==1 and info['view']==[360,640]
 stalls=[e[0] for e in info['events'] if e[0] in ('seeking','stalled') or (e[0]=='waiting' and e[2]>.01)]
 assert not info['errors'] and not stalls and info['dropped']==0,(info['errors'],stalls,info['dropped'])
 assert code==hashlib.sha256(path(v).read_bytes()).hexdigest()
 Path('visning',name,'godkand.sha256').write_text(code+'  '+str(path(v))+'\n')
if __name__=='__main__':hel(*sys.argv[1:])
