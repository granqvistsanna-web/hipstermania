"""Klipp v5 mot de befintliga bildnumren. Matcha nivåer utan tidsstretch."""
import json, os, subprocess as sp
from pathlib import Path
import numpy as np
from scipy.io import wavfile

d=Path(os.environ['D'])
def read(p): return wavfile.read(p)[1].astype('f')/32768
mix=read(d/'mix.wav')
bed=read('Balkongton.wav')
ed=json.loads((d/'redigering.json').read_text())
cuts=json.loads(Path('../dialog-v3/klipp.json').read_text())['cuts']
# Gammal källruta per ruta i arbetsmixen, med de tidigare pauserna.
frames=list(range(1640))+list(range(1671,2592))+[2591]*9+list(range(2592,3777))+[3776]*24+list(range(3777,3784))
assert len(frames)*2000==len(mix)
voices={}
for name in ['Emma','Ingrid']:
    src=Path('../../ljud/002-v5')/(name+'.mp3')
    sp.run(['ffmpeg','-nostdin','-v','error','-y','-i',src,'-ar','48000','-ac','1',d/(name+'.wav')],check=True)
    voices[name[0]]=read(d/(name+'.wav'))
def line(role,*parts):
    def part(a,b):
        x=voices[role][round(a*48000):round(b*48000)].copy()
        ramp=np.linspace(0,1,650)
        x[:650]*=ramp
        x[-650:]*=ramp[::-1]
        return x
    return np.concatenate([part(a,b) for a,b in parts])
# Början och slut i omtagsmixen, nytt antal rutor, ljud, målnivå och text.
takes=[
 ('11',1079,1146,204,'E',line('E',(2.55,7.81),(8.38,11.16)),.113,[
    (3,30,'Och nu har han sagt'),(30,84,'”Man får inte säga eskimåer längre”'),
    (84,128,'typ nio gånger.'),(128,163,'Han gick ut i hallen och sa det'),(163,197,'till två som precis kom.')]),
 ('17',1542,1566,34,'I',line('I',(3.06,3.55),(4.13,4.84)),.106,[(2,31,'Va? Var då?')]),
 ('19',1700,1730,51,'I',line('I',(7.01,8.94)),.112,[(2,48,'Men han sitter ju inte själv.')]),
 ('32',2570,2630,137,'E',line('E',(13.39,18.86)),.115,[
    (2,50,'Jag messade honom en grej från Rummet.'),(50,84,'Han sa ”Jaha,'),(84,132,'är det dom som bestämmer vad man får säga?”')]),
 ('39b',3247,3300,53,'I',line('I',(10.07,11.86)),.074,[(2,51,'Jävlar va söt han är.')]),
 ('46',3755,3779,64,'E',line('E',(20.27,21.56)),.089,[(2,36,'Ska vi dela på den sista?')])
]
from fonem import shapes
rows=[]; audio=[]; cues=[]; prev=0
def original(a,b):
    if b<=a:return
    rows.extend([[t] for t in frames[a:b]])
    audio.append(mix[a*2000:b*2000])
for key,a,b,size,role,x,rms,sub in takes:
    original(prev,a)
    x*=min(rms/x.std(),.80/max(abs(x)))
    length=size*2000
    assert len(x)<=length
    y=np.pad(x,(0,length-len(x)))
    # Behåll spårvagnen, telefonens ljudeffekter och kökets rumston.
    if key in ['19','39b']:
        z=mix[a*2000:b*2000]
        z=np.concatenate((np.tile(bed,(2,1))[:length-len(z)],z))
    else:
        z=np.tile(bed,(2,1))[:length].copy()
        f=np.linspace(0,1,1500)[:,None]
        z[:1500]=mix[a*2000:a*2000+1500]*(1-f)+z[:1500]*f
        z[-1500:]=z[-1500:]*(1-f)+mix[b*2000-1500:b*2000]*f
    z=z+y[:,None]
    for j,k in enumerate([765,1132]):z[k:,j]+=.029*y[:-k]
    if key=='46':z[-28000:]*=np.linspace(1,0,28000)[:,None]
    audio.append(z)
    offset=len(rows)
    print(key,offset,size,round(x.std(),3),flush=True)
    cues.extend([[offset+l,offset+r,text] for l,r,text in sub])
    for j,mouth in enumerate(shapes(y)):
        t=frames[a+min(b-a-1,j*(b-a)//size)]
        rows.append([t,key,j,role,mouth])
    prev=b
original(prev,len(frames))
for a,b,text in ed['subs']:
    if a in [1082,1544,2592]:continue
    ix=[j for j,row in enumerate(rows) if len(row)==1 and a<=row[0]<b]
    assert ix and ix[-1]-ix[0]+1==len(ix),text
    cues.append([ix[0],ix[-1]+1,text])
bounds=[next((j for j,row in enumerate(rows) if row[0]>=t),len(rows)) for t in cuts]
cues.sort()
assert all(x[1]<=y[0] for x,y in zip(cues,cues[1:]))
out=np.concatenate(audio)
out[-7*2000:]=0
assert len(out)==len(rows)*2000 and abs(out).max()<1
wavfile.write(d/'v5.wav',48000,np.rint(out*32767).astype('<i2'))
(d/'v5.json').write_text(json.dumps(dict(rows=rows,subs=cues,cuts=bounds),ensure_ascii=False))
print(len(rows),len(cues),bounds)
