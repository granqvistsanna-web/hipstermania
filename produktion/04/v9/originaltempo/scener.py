from pathlib import Path
import json,re
D=Path(__file__).resolve().parent
src=D.parent/'arbetskopia'/'Scenbilder.html'
edits=json.loads((D.parents[3]/'renders/tempo04/klipp.json').read_text())
def newFrame(x):
 shift=0
 for a,b,i,j in edits:
  if x>=b:shift+=j-i-b+a
  elif x>=a:return a+shift+round((x-a)*(j-i)/(b-a))
 return x+shift
def button(m):
 t=newFrame(int(m[1]))
 return f'playAt({t},this)'+m[2]+f'{t//1440:02}:{t//24%60:02}'
s=src.read_text().replace('Toalettkon-04.mp4','Toalettkon-04-originaltempo.mp4').replace('src="bilder/','src="../arbetskopia/bilder/').replace('ARBETSKOPIA','ORIGINALTEMPO')
s=s.replace('href="Dorren-04.mp4"','href="Toalettkon-04-originaltempo.mp4#t=181,216"')
s=re.sub(r'playAt\((\d+),this\)(.*?<time>)\d\d:\d\d',button,s)
assert s.count('playAt(')==25
(D/'Scenbilder.html').write_text(s)
