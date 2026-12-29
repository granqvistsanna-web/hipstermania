"""Bygg dialog, separata tagningar och klipplista för Toalettkön 5, 24 b/s."""
from pathlib import Path
import argparse, json, math, re, subprocess, wave
import numpy as np

here = Path(__file__).resolve().parent
board = here.parent/'storyboard'
rate = 44100
sample = lambda f: round(f*rate/24)
def read(path):
    raw = subprocess.check_output(['ffmpeg','-v','error','-i',path,'-ac','1','-ar',str(rate),'-f','f32le','-'])
    return np.frombuffer(raw,'<f4').astype(float)
def save(path,x):
    assert np.isfinite(x).all() and max(abs(x.min()),abs(x.max())) < 1
    with wave.open(str(path),'wb') as w:
        w.setparams((1,2,rate,0,'NONE','NONE'))
        w.writeframes(np.rint(32767*x).astype('<i2').tobytes())
def ramp(x,ms=7):
    n=min(len(x)//2,round(rate*ms/1000))
    u=np.sin(np.linspace(0,np.pi/2,n))**2
    x[:n]*=u
    x[-n:]*=u[::-1]
    return x
def rms(x):
    return np.sqrt(np.mean(x*x))

# Intervall i originalens sekunder. Extra tider anger frasstarter inom en tagning.
# Ingen uppsnabbning, ordningen i 4B följer Facebook-samtalet i manus 5.
files={'A':'Emma-135553','B':'Emma-135615','C':'Emma-140511','I':'Ingrid-140802'}
parser=argparse.ArgumentParser()
parser.add_argument('--byt-roller',action='store_true',help='Elin i basker och Anna med kortet')
swap=parser.parse_args().byt_roller
files.update(V='Vakten-141533',D='elin141222' if swap else 'anna141204',K='anna141206' if swap else 'elin141224')
sources={k:read(here/'roster'/(name+'.mp3')) for k,name in files.items()}
takes={
 2:('A',.74,5.04,'Femtiofem kronor för en utspädd Norrlands?|Nej tack.',3.82),
 3:('I',.46,3.83,'Eh, du köpte en tröja för niohundra i torsdags.'),
 4:('A',5.9,9.48,'Ja, men det var en investering.|Det här är bara smart.',7.96),
 5:('C',12.76,17.74,'Asså, var du tvungen att gilla hans svar på min kommentar?'),
 6:('I',5.58,6.39,'Vadå?'),
 7:('B',17.72,27.42,'När Majas kille skrev ”Tråkigt att du känner så”.|På eventet.|När jag skrev att det var problematiskt|att de hade bokat fyra indieband och inte en enda tjej.',21.06,22.41,24.38),
 8:('I',8.05,14.73,'Men jag gillar den ju ironiskt.|Det var ju konstigt skrivet.|Alltså, på ett roligt sätt typ.',10.71,12.92),
 9:('I',16.54,22.58,'Jag gillade ju båda dina.|Även det jättelånga om att du saknade|en intersektionell analys.',18.5,20.56),
 10:('B',31.96,39.04,'Jag hade 86 likes och han hade en.|Från dig, min bästa kompis.|Blir inte det lite weird?',34.87,37.34),
 11:('I',23.96,25.49,'Ja, men jag kan ta bort den.'),
 12:('C',45.91,52.03,'Hörde du förresten att han sa att han röstade|på Folkpartiet för att han gillar satsningar på skolan?',48.23),
 14:('C',53.55,61.16,'Och han har skägg!|Man får inte ha skägg och vara socialliberal.|Det är typ kulturell appropriering av vänstern.',55.11,58.01),
 15:('I',39.29,43.85,'Och hon som röstar på Fi i EU-valet.|Hur ligger man ens med varandra efter det?',41.77),
 16:('C',62.54,67.1,'Ja, det värsta är att de ligger säkert jättebra med varandra.|Det är så jävla sjukt.',65.43),
 17:('C',69.39,71.8,'Har det varit låst där hela tiden?'),
 18:('I',45.57,47.94,'Hallå? Det är kö!'),
 19:('I',49.12,56.78,'Hur lång tid tar det att dra en lina?|Hallå?! Vissa av oss känner faktiskt|basisten i bandet som spelar snart.',51.92,54.64),
 20:('B',70.19,74.39,'Ingrid. Tänk om…|Tänk om hen har svimmat?',72.48),
 21:('I',57.97,59.24,'Men gud.'),
 22:('B',75.7,82.88,'Tänk om det är typ en överdos?|Eller en panikattack?|Det var jättemycket ångest i luften under förbandet.|Kände du inte det?',77.55,79.07,81.79),
 23:('I',62.7,66.84,'Hej, vi är inte arga.|Vi vill bara veta om du lever.',65.03),
 24:('D',.5,1.98,'Eh, vad händer?'),
 26:('D',4.47,7.19,'Jag läser på andra terminen av sjuksköterskeutbildningen.'),
 29:('K',.76,3.0,'Jag har ett sånt här plastkort!'),
 25:('B',85.27,87.33,'Det är någon där inne som inte svarar.'),
 27:('I',71.77,75.31,'Är det helt låst? Har du en hårnål?'),
 28:('A',65.01,69.64,'Jag har en halv påse mandlar och…|Försvarets läppbalsam!',67.85),
 30:('I',77.74,81.6,'Genialt. Emma, håll min öl.|Och lyssna efter andetag.',80.34),
 32:('C',104.14,108.65,'Jag hör ingenting. Det är helt tyst!|Herregud, vi måste rädda den här personen!',106.65),
 33:('V',1.97,8.26,'Nej, ni behöver inte försöka bryta er in där.|Låset hakade sig för en timme sen.|Den är ur funktion.',4.66,6.97),
 35:('V',9.36,13.3,'Ja, ingen har kollapsat.|Använd de andra toaletterna.',11.3),
 36:('V',14.46,17.65,'Eh, var har ni fått ölen ifrån?'),
 38:('V',18.7,20.73,'Ja, vi säljer inte SLOTS på burk.'),
 40:('V',22.15,23.51,'Ni får följa med här.'),
 42:('V',24.52,25.39,'Mm.'),
 44:('V',26.09,27.28,'Mm.'),
 46:('V',28.71,30.18,'Jackorna också. Kom här.'),
 34:('C',110.97,113.86,'Vi… vi trodde att någon hade kollapsat.'),
 37:('C',116.47,117.82,'Eh… baren?'),
 39:('I',93.91,95.18,'Vad konstigt.'),
 41:('C',120.25,122.11,'Men vi försökte ju hjälpa någon?'),
 43:('C',123.06,126.6,'Alltså, det hade faktiskt kunnat ligga en död människa där inne.'),
 45:('B',120.34,123.67,'Och då hade vi varit de enda som gjorde någonting.')
}
old={1:5,13:18,31:83}
ref=json.loads((board/'tider.json').read_text())
words=json.loads((board/'repliker.json').read_text())
script=(here/'manus.txt').read_text().strip().split('\n\n')
roles=['EMMA','INGRID','TJEJ I BASKER','TJEJ I KÖN','KILLE 1','ORDNINGSVAKT']
parts=[(p.split(' (')[0],script[k+1]) for k,p in enumerate(script) if p.split(' (')[0] in roles and 'singel' not in p]
assert len(parts)==46 and set(takes)|set(old)==set(range(1,47))
assert {n for n,(role,_) in enumerate(parts,1) if role=='EMMA'}=={n for n,t in takes.items() if t[0] in 'ABC'}
# Paus efter varje replik. Bilden får plats för skålen, låset och vaktens vändning.
gaps=[0,5,6,8,174,3,5,5,37,5,17,13,5,30,7,5,67,32,36,23,6,5,14,17,4,16,16,7,13,20,6,4,18,24,5,49,21,6,19,11,4,4,3,4,3,7,32]
cues=[]; audio=[]; lines={}; frame=96+86
out=here/'repliker'
out.mkdir(exist_ok=True)
def shapes(x,steps):
    # Fördela språkljud inom de manuella fraserna, med liten vikt för tystnad.
    count=math.ceil(len(x)*24/rate)
    amp=np.array([rms(x[sample(i):sample(i+1)]) for i in range(count)])
    env=np.clip((amp/(np.percentile(amp,83)+1.e-7))**.61,0,1)
    chars=[]
    for a,b,txt in steps:
        w=np.cumsum(.045+env[a:b]**.66)
        phon=re.sub('[^a-zåäö ]','',txt.lower().replace('86','åttiosex')).strip()
        lengths=np.array([1.55 if ch in 'aeiouyåäö' else .45 if ch==' ' else 1 for ch in phon])
        for pos,ch in zip(np.cumsum(lengths)-lengths,phon):
            chars.append([a+int(np.searchsorted(w,w[-1]*pos/sum(lengths))),ch])
    return env.round(3).tolist(),chars
for n,(role,_) in enumerate(parts,1):
    if n in takes:
        key,start,stop,said,*splits=takes[n]
        assert role=={'I':'INGRID','D':'TJEJ I BASKER','K':'TJEJ I KÖN','V':'ORDNINGSVAKT'}.get(key,'EMMA')
        x=sources[key][round(start*rate):round(stop*rate)].copy()
        source=[files[key],start,stop]
        offsets=[0]+[round((s-start)*24) for s in splits]
        label=said.split('|')
        assert len(label)==len(offsets)
    else:
        j=old[n]; stem=str(j)
        x=read(board/'roster'/(stem+'.wav'))
        label=[words[str(j)]['text']];offsets=[0]
        source=['storyboard',stem]
    x=ramp(x)
    x*=min(.85/np.max(abs(x)),(.087 if n in [20,23,34,37,42,44] else .109)/rms(x))
    audio.append((frame,x))
    save(out/f'{n:02d}-{role.split()[0].title()}.wav',x)
    length=math.ceil(len(x)*24/rate)
    steps=list(zip(offsets,offsets[1:]+[length],label))
    env,chars=shapes(x,steps)
    if n in old:chars=next(v for v in ref['voices'] if v['i']==old[n])['chars']
    for a,b,w in steps:cues.append([frame+a,frame+b,w])
    lines[n]=dict(n=n,role=role,source=source,who=dict(zip(roles,'EIBKGV'))[role],f=frame,end=frame+length,env=env,chars=chars,text=' '.join(label))
    frame+=length+gaps[n]
assert all(a<b<=c for (a,b,_),(c,d,_) in zip(cues,cues[1:]))
S=lambda n:lines[n]['f']
E=lambda n:lines[n]['end']
# Pustervik, 4A, den senare 4B-riggen och originalets 4C/4F har var sin klocka.
# Raderna anger första rutan och första utelämnade rutan i respektive klipp.
cuts=[]
def cut(f,rig,a,b):
    if cuts:assert cuts[-1][0]<f
    cuts.append([f,rig,a,b])
cut(0,'intro',0,96)
cut(96,'a',0,86)
for n,a,b in [(1,86,119),(2,119,173),(3,173,244),(4,244,340)]:
    cut(S(n),'a',a,b)
cut(E(4),'a',340,514)
for n,a,b in [(5,380,464),(6,464,483),(7,483,762),(8,762,860),(9,906,1038),(10,1038,1224),
              (11,1224,1312),(12,1312,1466),(13,1466,1537),(14,1575,1714),(15,1857,1956),(16,1956,2066)]:
    cut(S(n),'b',a,b)
    if n==8:cut(E(8),'b',860,906)
    if n==13:cut(E(13),'b',1537,1575)
def story(f,a,b):cut(f,'s',a,b)
story(E(16),1636,1697)
story(S(17),1697,1748)
story(E(17),1748,1778)
story(S(18),1778,1824)
story(E(18),2225,2251)
story(S(19),1824,1854)
story(S(19)+47,2324,2342)
story(S(19)+72,2342,2473)
for n,a,b in [(20,2473,2585),(21,2585,2613),(22,2613,2836),(23,2836,2979),(24,2979,3023),
              (25,3086,3188),(26,2979,3023),(27,3331,3404),(28,3404,3492),(29,3492,3599),
              (30,3599,3717),(31,3717,3807),(32,3807,3966),(33,3966,4135),(34,4135,4196),
              (35,4196,4332),(36,4332,4376),(37,4376,4420),(38,4420,4512),(39,4512,4569),
              (40,4569,4601),(41,4601,4661),(42,4661,4688),(43,4688,4788),(44,4788,4802),
              (45,4802,4886),(46,4886,4943)]:story(S(n),a,b)
cuts.append([frame,'end',0,0])

# Håll ljudläggningen på bildens tidslinje även när rollerna har olika repliker.
mix=np.zeros(sample(frame))
def add(f,x,vol=1):
    i=sample(f)
    mix[i:i+len(x)]+=x*vol
hall=read(here.parents[2]/'scenes/film/korridor.wav')
hall*=.011/rms(hall)
for i in range(0,len(mix),len(hall)-rate):
    x=hall[:len(mix)-i].copy()
    if i:x[:rate]*=np.linspace(0,1,rate)
    if i+len(x)<len(mix):x[-rate:]*=np.linspace(1,0,rate)
    mix[i:i+len(x)]+=x
intro=read(here.parent/'4a/mix-pustervik.wav')[:sample(170)]
t=np.clip((np.arange(len(intro))-sample(133))/sample(37),0,1)
mix[:len(intro)]=np.cos(t*np.pi/2)*intro+np.sin(t*np.pi/2)*mix[:len(t)]
for f,x in audio:
    for delay,vol in [(0,1),(.031,.055),(.057,.037),(.081,.022),(.116,.012)]:
        add(f+delay*24,x,vol)
# Samma överlämning och skål i 4A. Klipp efter repliken, före burköppningen.
opening=read(here.parent/'4a/mix.wav')
end=opening[sample(346):sample(514)].copy()
at=sample(E(4)+6)
fade=np.clip(np.minimum(np.arange(len(end)),np.arange(len(end))[::-1])/sample(6),0,1)
mix[at:at+len(end)]=end*fade+mix[at:at+len(end)]*(1-fade)
sigh=ramp(sources['B'][round(28.98*rate):round(30.28*rate)].copy())
add(E(8)+2,sigh,.062/rms(sigh))
rng=np.random.default_rng(411)
def hit(f,hz,vol):
    u=np.arange(sample(6))/rate
    x=np.sin(2*np.pi*u*hz)+.36*np.sin(2*np.pi*u*hz*2.7)+.13*rng.normal(size=len(u))
    add(f,x*np.exp(-30*u),vol)
for f,level in [(S(18)-11,.17),(S(18)-6,.15),(S(19)+55,.25),(S(19)+64,.29)]:
    hit(f,151,level);hit(f,422,level*.48)
for f in [E(16)+2,E(23)+6,S(27)+8,S(27)+11,S(30)+28]:
    hit(f,633,.061);hit(f+1,126,.067)
for f in [E(16)+9,E(16)+18,S(33)-17,S(33)-8,E(35)+10,E(35)+21]:
    hit(f,94,.037)
mix[-sample(18):]*=np.linspace(1,0,sample(18))
print('Längd',frame,'rutor',frame/24,'s, topp',abs(mix).max(),flush=True)
save(here/'mix.wav',mix)
def stamp(f):
    m,ms=divmod(round(f*1000/24),60000)
    return f'00:{m:02}:{ms//1000:02},{ms%1000:03}'
(here/'Toalettkon-v5.srt').write_text(''.join(f'{i}\n{stamp(a)} --> {stamp(b)}\n{txt}\n\n' for i,(a,b,txt) in enumerate(cues,1)).rstrip()+'\n')
data=dict(total=frame,cuts=cuts,lines=list(lines.values()),subs=cues)
(here/'tider.json').write_text(json.dumps(data,ensure_ascii=False)+'\n')
subprocess.run(['ffmpeg','-v','error','-y','-i',here/'mix.wav','-c:a','libmp3lame','-b:a','192k',here/'Toalettkon-v5.mp3'],check=True)
