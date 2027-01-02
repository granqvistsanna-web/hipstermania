"""Läs uttryckligen CC0-märkta effektinspelningar från Freesounds publika delningslänkar."""
from pathlib import Path
import subprocess as sp,re,json,os,html,hashlib
QA=Path(__file__).resolve().parents[1]
dst=QA/'Ljud-v01'
os.chdir(dst)
sources=[
 ('svingeln','robertigbg',486446),('mariaplatsen','jackinicku',831850),
 ('hundpust','qubodup',827670),('nos','mhtaylor67',126037),('halsband','AKFeniks',611827),
 ('plasttak','tsunchoo',711357),('regn','frenkfurth',650428),('vatgata','vhio',806064),
 ('hjul','RoxanneFelsner',837137)]
def download(url,p):
 if p.is_file():return
 assert not p.with_suffix('.tmp').is_file()
 f=p.with_suffix('.tmp')
 try:
  sp.run(['curl','-sfSL','--max-time','420','--max-filesize','30000000','-o',str(f),url],check=True)
  f.rename(p)
 finally:
  if f.exists():f.unlink()
def get(s):
 label,who,n=s
 url=f'https://freesound.org/people/{who}/sounds/{n}/'
 page=Path('underlag',label+'.html')
 download(url,page)
 txt=page.read_text()
 link=re.search(r'data-static-file-url="(https://cdn\.freesound\.org/previews/[0-9]+/'+str(n)+r'_[0-9]+-hq\.mp3)"',txt)
 assert link and 'creativecommons.org/publicdomain/zero/1.0/' in txt and 'Creative Commons 0</a>' in txt
 title=html.unescape(re.search(r'<title>(.*?)</title>',txt,re.S)[1].strip())
 dest=Path('kallor',label+'.mp3')
 download(link[1],dest)
 ff=json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','a','-show_entries','stream=duration,channels,sample_rate,bit_rate','-of','json',str(dest)]))['streams'][0]
 print(label,who,ff,flush=True)
 return dict(namn=label,tagning=title,upphov=who,id=n,sida=url,licens='CC0 1.0',medium='Freesound HQ MP3',fil=str(dest),sha256=hashlib.sha256(dest.read_bytes()).hexdigest(),data=ff)
if __name__=='__main__':
 picks=[]
 for source in sources:
  try:picks.append(get(source))
  except Exception as e:print(source,e,flush=True)
 Path('underlag/kallor.json').write_text(json.dumps(picks,ensure_ascii=False,indent=2)+'\n')
