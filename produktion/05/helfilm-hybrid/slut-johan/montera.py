"""Byt bara återklippet där Johan svarar. Återanvänd resten från den sparade arbetskopian."""
import json,subprocess as sp
from pathlib import Path
from export import ff,d,name,probe,n,edit,sub
plan=json.load(open('plan.json'))
def part(k,*args):
 dst=d/(k+'.mp4')
 sp.run(ff+list(args)+['-map','0:v','-c:v','copy',dst],check=True)
 return dst
def assemble():
 master='../nytt-slut/'+name+'.mp4'
 assert int(probe(master)[0]['nb_frames'])==n==3184
 ((k,u,v,_),)=plan['units']
 head=part('fore','-i',master,'-frames:v',str(u))
 tail=part('efter','-ss',str(v/24),'-i',master)
 clips=[(head,u),(d/f'film{k}.mp4',v-u),(tail,n-v)]
 for f,length in clips:
  assert int(probe(f)[0]['nb_frames'])==length,(f,probe(f)[0]['nb_frames'],length)
 (d/'list.txt').write_text(''.join(f"file '{f}'\n" for f,_ in clips))
 sp.run(ff+['-f','concat','-safe','0','-i',d/'list.txt','-i',name+'.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','224k','-ar','48000','-movflags','+faststart',d/'huvud.mp4'],check=True)
 (d/'huvud.mp4').replace(name+'.mp4')
def excerpt():
 start=edit['cuts'][16]
 sp.run(ff+['-ss',str(start/24),'-i',name+'.mp4','-ss',str(start/24),'-i',name+'.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','224k','-movflags','+faststart','Balkongen-5C.mp4'],check=True)
 assert int(probe('Balkongen-5C.mp4')[0]['nb_frames'])==n-start
def closeup():
 ((k,u,v,_),)=plan['units']
 af=f'[0:v]crop=720:900:1200:0[v];[1:a]atrim=start_sample={2000*u}:end_sample={2000*v},asetpts=PTS-STARTPTS[a]'
 sp.run(ff+['-i',d/f'film{k}.mp4','-i',name+'.wav','-filter_complex',af,'-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','13','-threads','3','-c:a','aac','-b:a','224k','-movflags','+faststart','Johan-36.mp4'],check=True)
 assert int(probe('Johan-36.mp4')[0]['nb_frames'])==v-u
def player():
 text=Path('../spelare.mall').read_text().replace('__DATA__',json.dumps({k:edit[k] for k in ('cuts','names')},ensure_ascii=False))
 text=text.replace('Hybrid','5C · Johan').replace('Byt version för att jämföra samma ruta. ','').replace('hidden=end!==3108','hidden=true')
 text=text.replace('<button id="full">','<button id="johan">Johans svar</button><button id="full">')
 text=text.replace('show(0);tick()',"""$('#johan').onclick=()=>go(2876)
show(0);tick()
if(location.hash==='#johan'){
 if(v.readyState)go(2876)
 else v.addEventListener('loadedmetadata',()=>go(2876),{once:true})
}""")
 Path('Balkongen.html').write_text(text)
if __name__=='__main__':
 assemble()
 excerpt()
 closeup()
 player()
 sub()
