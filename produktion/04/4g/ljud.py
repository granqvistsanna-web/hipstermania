"""Ljud, klipplista och undertexter för 4G. Alla bildintervall är halvöppna."""
import numpy as np
from pathlib import Path
import json,subprocess,wave
here=Path(__file__).resolve().parent
rate=44100
sample=lambda f:round(f*rate/24)
def read(file):
    return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',file,'-ac','1','-ar',str(rate),'-f','f32le','-']),'<f4').astype(float)
def normal(x):return x/np.sqrt(np.mean(x*x))
def smooth(x,w):return np.convolve(x,np.ones(w)/w,'same')
street=36
# The two new recordings share the same performance and clock.
lead=24
pub=lead+125
reveal=lead+187  # m onset at 7.80 s in the uncut Emma take
black=lead+258
total=black+12
rng=np.random.default_rng(4114)
t=np.arange(sample(total))/rate
f=t*24
noise=rng.normal(size=len(t))
# Night traffic, footsteps in two different shoes and the heavy entrance door.
air=normal(smooth(noise,190))
road=.006*air+.0018*normal(smooth(noise,28))
road+=np.exp(-((f-82)/26)**2)*(.005*normal(smooth(noise,16))+.004*np.sin(6.283*(115*t-3.1*t*t)))
room=read(here.parents[2]/'scenes/film/korridor.wav')
road+=normal(room[:len(t)])*np.interp(f,[0,8,14,15,17,50],[.022,.019,.011,.002,.001,.0002])
mix=np.where(f<pub,road,.015*normal(smooth(room[sample(205):sample(205)+len(t)],10)))
def hit(frame,amp,modes,decay=20,width=0):
    a=sample(frame)
    u=t[:min(rate,len(t)-a)]
    env=np.exp(-u*decay)*np.minimum(1,1800*u)
    x=sum(g*np.sin(2*np.pi*hz*u) for hz,g in modes)
    if width:x+=normal(smooth(noise[a:a+len(u)],width))*.44
    mix[a:a+len(u)]+=amp*env*x
for k in range(13):
    for j in range(2):
        a=4+11*k+4*j
        hit(a,.025 if j else .032,[(104+30*j,.84),(268,.28)],42,21)
        hit(a+1.4,.009,[(380,.45)],69,5)
hit(14,.15,[(66,1),(107,.67),(183,.4),(362,.22)],17,38)
hit(14.55,.084,[(577,.75),(1450,.31),(2425,.18)],54,7)
hit(15.7,.036,[(126,1),(211,.6)],26,21)
# A glass elsewhere in the room. Keep the punchline and the hum clear.
hit(pub+3,.017,[(1203,1),(2974,.48),(4614,.15)],7)
hit(pub+6,.012,[(1198,1),(2904,.39)],10)
mix+=.004*air*np.exp(-((f-(reveal-6))/11)**2)
# In and out points are on the source frame grid. Only the quieter,
# falling second "Mm" moves, to the response slot of the first one.
source={role:read(here/'roster'/file) for role,file in [
    ('Ingrid','Ingrid-1-152500.mp3'),('Emma','Emma-2-152513.mp3')]}
edits=[('Ingrid',13,62,13,.097),('Emma',78,125,78,.104),
       ('Emma',151,217,151,.096),('Ingrid',260,279,231,.063)]
for role,a,b,at,rms in edits:
    x=source[role][sample(a):sample(b)].copy()
    # Lift the softer second halves without shortening the vowels.
    pos=np.arange(len(x))/rate*24+a
    if a==78:x*=np.interp(pos,[88,100,107,116,124],[.85,1.22,1.72,1.27,1.57])
    if a==151:x*=np.interp(pos,[157,171,184,199,210],[1,.85,1,1.42,1.56])
    active=x[np.abs(x)>.008]
    x*=min(rms/np.std(active),.78/np.max(abs(x)))
    x[:260]*=np.linspace(0,1,260)
    x[-260:]*=np.linspace(1,0,260)
    for lag,gain in [(0,1),(.029,.053),(.067,.029),(.107,.013)]:
        off=sample(at+lead)+round(lag*rate)
        mix[off:off+len(x)]+=x*gain
cues=[[lead+a,lead+b,line] for a,b,line in [
    (17,56,'Jaha, Sejdeln då?'),
    (82,124,'Alltså, jag går hellre hem än att gå till Sejdeln.'),
    (167,211,'Alltså, det är ändå mysigt här.'),
    (235,249,'Mm.')]]
mix*=np.interp(f,[0,.8,black-1,black+3],[0,1,1,0])
assert np.max(abs(mix))<1
with wave.open(str(here/'mix.wav'),'wb') as w:
    w.setparams((1,2,rate,0,'NONE','NONE'))
    w.writeframes(np.rint(mix*32767).astype('<i2').tobytes())
def stamp(n):
    ms=round(n*1000/24)
    return f'00:00:{ms//1000:02},{ms%1000:03}'
(here/'Sejdeln.srt').write_text('\n'.join(f'{i}\n{stamp(a)} --> {stamp(b)}\n{s}\n' for i,(a,b,s) in enumerate(cues,1)))
(here/'tider.json').write_text(json.dumps(dict(total=total,street=street,pub=pub,black=black,reveal=reveal,lead=lead,edits=edits,subs=cues),ensure_ascii=False,indent=2)+'\n')
