"""Byt bara klippen mellan sms och handöverlämning. Behåll de övriga bildrutorna från hybriden."""
import json,subprocess as sp
from pathlib import Path
from export import ff,d,name,probe,n,edit,sub
plan=json.load(open('plan.json'))
def part(k,*args):
 dst=d/(k+'.mp4')
 sp.run(ff+list(args)+['-map','0:v','-c:v','copy',dst],check=True)
 return dst
def assemble():
 master='../'+name+'.mp4'
 assert int(probe(master)[0]['nb_frames'])==3108
 head=part('fore','-i',master,'-frames:v','2700')
 tail=part('efter','-ss','124.5','-i',master)
 clips=[(head,2700)]+[(d/f'film{k}.mp4',v-u) for k,u,v,_ in plan['units']]+[(tail,120)]
 for f,length in clips:
  assert int(probe(f)[0]['nb_frames'])==length,(f,probe(f)[0]['nb_frames'],length)
 (d/'list.txt').write_text(''.join(f"file '{f}'\n" for f,_ in clips))
 sp.run(ff+['-f','concat','-safe','0','-i',d/'list.txt','-i',name+'.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','224k','-ar','48000','-movflags','+faststart',d/'huvud.mp4'],check=True)
 (d/'huvud.mp4').replace(name+'.mp4')
def finish():
 start=edit['cuts'][16]
 sp.run(ff+['-ss',str(start/24),'-i',name+'-textad.mp4','-c:v','libx264','-preset','veryfast','-crf','14','-threads','5','-c:a','aac','-b:a','224k','-movflags','+faststart','Balkongen-5C.mp4'],check=True)
 assert int(probe('Balkongen-5C.mp4')[0]['nb_frames'])==n-start
 text=Path('../spelare.mall').read_text().replace('__DATA__',json.dumps({k:edit[k] for k in ('cuts','names')},ensure_ascii=False))
 note='Johans nya svar visas som text i väntan på inspelning. ' if not plan['voice'] else ''
 text=text.replace('Hybrid','Nytt slut').replace('Byt version för att jämföra samma ruta. ',note).replace('hidden=end!==3108','hidden=true')
 if note:
  text=text.replace('cc=false','cc=true').replace('Text av</button>','Text på</button>').replace('src="Hipstermania-Balkongen.mp4"','src="Hipstermania-Balkongen-textad.mp4"')
 Path('Balkongen.html').write_text(text)
if __name__=='__main__':
 assemble()
 sub()
 finish()
