"""Knyt uppspelningsproven till de exporterade bildrutorna."""
from pathlib import Path
import cv2 as cv,numpy as np,subprocess as sp,sys,json,hashlib,shutil,csv
out=Path(__file__).resolve().parents[1]
w=Path(sys.argv[1]).absolute()
dest=out/'Kontroll'
dest.mkdir(exist_ok=True)
def playback(logs,rate):
 data={}
 for log in logs:
  for line in log.read_text().splitlines():
   k,s=line.split(' ',1)
   rec=json.loads(s)
   assert rec['rate']==rate and (rec['w'],rec['h'])==(1080,1920)
   data[int(k)]=rec
 assert sorted(data)==list(range(57))
 return data
def shotgrid(rate):
 pics=[]
 for k in range(57):
  paths=list(w.glob(f'play{rate}-{k}-*.jpg'))
  assert paths,k
  image=cv.imread(str(paths[0]))
  pics.append(cv.resize(image,(180,320),interpolation=cv.INTER_AREA))
 for i in [0,30]:
  tiles=pics[i:i+30]
  while len(tiles)<30:tiles.append(np.full_like(tiles[0],[35,20,33]))
  cv.imwrite(str(dest/('Klipp-%02d-%02d.jpg'%(i+1,min(i+30,57)))),np.vstack([np.hstack(tiles[j:j+6]) for j in range(0,30,6)]),[1,96])
if __name__=='__main__':
 normal=playback([w/'normal.log',*w.glob('intro.log'),*w.glob('normal-retry*.log')],1)
 half=playback([*w.glob('half-*.log'),*w.glob('slow-retry*.log')],.5)
 report=json.loads((w/'hash.json').read_text())
 for tag,suffix in [('t',''),('c','-utan-text')]:
  path=out/f'003-Lista{suffix}.mp4'
  assert hashlib.sha256(path.read_bytes()).hexdigest()==report[path.name]['final']
  def decoded(opts):
   return sp.check_output(['ffmpeg','-v','error','-xerror','-threads','3',*opts,'-map','0:v','-fps_mode','passthrough','-pix_fmt','yuv420p','-f','hash','-']).decode().strip()
  if '--cached' in sys.argv:
   a=(w/f'{tag}-pieces.sha').read_text().strip()
   b=(w/f'{tag}-file.sha').read_text().strip()
  else:
   a=decoded(['-f','concat','-safe','0','-i',str(w/f'final-{tag}.txt')])
   b=decoded(['-i',str(path)])
  assert a==b and a.startswith('SHA256=') and len(a)==71
  report[path.name]['avkodad_bild']=a
  print('Bild OK',tag,flush=True)
 with open(w/'rutor.csv') as table:
  shots=[int(line['Klipp'])-1 for line in csv.DictReader(table)]
 for k in range(57):
  assert normal[k]['frames']==half[k]['frames']==shots.count(k)
 report['uppspelning']={'normal':normal,'halv':half}
 print('Tappade',sum(r['dropped'] for r in normal.values()),sum(r['dropped'] for r in half.values()))
 (dest/'Verifiering.json').write_text(json.dumps(report,indent=2,ensure_ascii=False))
 shutil.copyfile(w/'rutor.csv',dest/'Bildrutor.csv')
 shotgrid('0.5')
