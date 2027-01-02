from pathlib import Path
def edit(name,*pairs):
 p=Path('kod')/name
 s=p.read_text()
 for a,b in pairs:
  assert a in s,a
  s=s.replace(a,b)
 p.write_text(s)
edit('bygg.py',('new=os.environ', '''from kur import ingrids_point,lit,SIZE,ground
b5=bool(os.getenv('KUR'))
new=os.environ'''),('def setup(n,e):','''def setup(n,e):
 key,left,right,x,y,z,X,Y=original_setup(n,e)
 if b5 and not e and not os.getenv('EXTERIOR'):
  X,Y=ingrids_point(n,X,Y)
  z*=SIZE
 return key,left,right,x,y,z,X,Y
def original_setup(n,e):'''),(' v=byte(v.astype(\'f\')+rim',' if not b5:v=byte(v.astype(\'f\')+rim'),(' return np.dstack((v,byte(255*a)))',''' if b5:v=lit(v,a,cyan,hair if cyan else None)
 return np.dstack((v,byte(255*a)))'''),(' if new and not e:sc*=.909',''' if new and not e:sc*=.909
 if b5 and not e and not os.getenv('EXTERIOR'):sc*=SIZE'''),(' if n==14:over(pic,warp(load("steg"),-45,0))',''' if n==14:
  over(pic,warp(load("steg"),-45,0))
  if b5:ground(pic)'''),("cv.imwrite(f'prov/figur{n}.png',byte(255*mask))","cv.imwrite(f'prov/figur{n}.png' if not b5 else f'prov/kur/figur{n}.png',byte(255*mask))"),("if n not in (4,7,10) and (cache/f'glod{n}.png').exists():put(load('glod'+str(n)),0,0)","""if n not in (4,7,10) and (cache/f'glod{n}.png').exists():
  g=load('glod'+str(n))
  if b5 and n<13:
   put(g[:,:560],0,0)
   put(g[:,560:],*ingrids_point(n,280,0),SIZE)
  else:put(g,0,0)"""),('if new and n in (13,14):','if new and not b5 and n in (13,14):'),('outdir.mkdir(exist_ok=True,parents=True)',"if b5:outdir=cache/'kur'/'torr'\noutdir.mkdir(exist_ok=True,parents=True)"))
edit('spel004.py',('import json,zlib','import json,zlib,os'),('from bygg import over,cameras,setup','from bygg import over,cameras,setup,b5,SIZE'),(' x=round(540',' if b5 and not e:factor*=SIZE\n x=round(540'),("tmp/'infart.png'","tmp/('kur/infart.png' if b5 else 'infart.png')"))
edit('ute.py',('place(E,492','''if b5:
 if not os.getenv('ANKOMST'):place(load('glod1')[:,830:],574-(507-415)*s,834-724*s,s/2)
 pic=cv.warpAffine(pic,cv.getRotationMatrix2D((586,1253),0,SIZE),(1080,1920),flags=cv.INTER_CUBIC)
place(E,492'''),("\nif not os.getenv('ANKOMST'):place(load('glod1')","\nif not b5 and not os.getenv('ANKOMST'):place(load('glod1')"),('cv.imwrite("prov/par.png",pic)','cv.imwrite("prov/kur/par.png" if b5 else "prov/par.png",pic)'))
edit('vader.py',('from bygg import cameras','from bygg import cameras,b5,ingrids_point,SIZE'),("dry=temp/'torr'","space=temp/'kur' if b5 else temp\ndry=space/'torr'"),("version='B4' if acting","version='B5' if b5 else 'B4' if acting"),("temp/'gatapar.png'","space/'gatapar.png'"),("temp/f'figur{n}.png'","space/f'figur{n}.png'"),("temp/'gata.png'","space/'gata.png'"),("  X=(x-cx)","  if b5 and id:x,y=ingrids_point(n,x,y)\n  X=(x-cx)"),("points.append((X,Y,s,id))","points.append((X,Y,s*SIZE if b5 and id else s,id))"),("(604.8,1242.1,.22,1)","(606.9,1235.1,.22,1) if b5 else (604.8,1242.1,.22,1)"),(" for x,y,z,side in p:\n"," for x,y,z,side in p:\n  if b5 and n==0 and k>=2939 and side:continue\n"))
