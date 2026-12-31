"""Ljud till Dela. Samma klocka som bilden, 2 000 sampel per filmruta.

Rösterna spelas i sina inspelade hastigheter. Rummets befintliga regn, dörr,
burk, zoomljud och mobil får sällskap av små synkrona prassel och knack.
"""
import json
import os
import subprocess as sp
from pathlib import Path
import numpy as np
from scipy import signal
from scipy.io import wavfile
from klipp import cache, here, films, playlist

SR, SP = 48000, 2000
def read(p):
    sr,x=wavfile.read(p)
    assert sr==SR and x.ndim==2 and x.shape[1]==2 and x.dtype==np.int16
    return x.astype('f')/32768
def ticks(seconds):
    return np.arange(round(seconds*SR))/SR
def sample(f):
    return round(f*SP)
def smooth(t,a,b):
    v=np.clip((t-a)/(b-a),0,1)
    return v*v*(3-2*v)
def hiss(t,lo,hi):
    return signal.sosfilt(signal.butter(2,[lo,hi],fs=SR,btype='bandpass',output='sos'),rng.normal(size=len(t)))
def mix(f,x,pk,pan=0):
    a=sample(f)
    src=x*(pk/max(abs(x)))
    reel[a:a+len(src)]+=src[:,None]*np.sqrt([1-pan,1+pan])
def room(a,b,x):
    dst=reel[sample(a):sample(b)]
    k=np.minimum(smooth(np.arange(len(dst)),0,1240),smooth(np.arange(len(dst))[::-1],0,1240))
    dst+=k[:,None]*(x[:len(dst)]-dst)
def brush(f,d,lo,hi,v,pan=0):
    t=ticks(d)
    m=np.sin(t*np.pi/d)**1.85
    mix(f,hiss(t,lo,hi)*m,v,pan)
def tap(f,root,v,pan=0,tail=.036,hardness=1):
    t=ticks(tail*5)
    y=sum(np.sin(2*np.pi*t*root*r)*a*np.exp(-t/(tail*e))
          for r,a,e in [(1,1,1),(1.72,.42,.71),(2.93,.36,.33),(4.34,.24,.68)])
    y+=hiss(t,500,6800)*hardness*np.exp(-t/.008)
    mix(f,y*smooth(t,0,.0013),v,pan)
def ping(f,hz,v,pan=0):
    t=ticks(.16)
    phase=2*np.pi*hz*(t+.67*.023*(np.exp(-t/.023)-1))
    mix(f,(np.sin(phase)+.29*np.sin(phase*2.15))*np.exp(-t/.031)*smooth(t,0,.005),v,pan)
def paper(f,v):
    # Kartong mot tyg, spänningen i vecket, sen det lilla stoppet.
    brush(f-3,.17,280,5100,v*.42,-.22)
    tap(f,427,v*.81,-.15,.027,2.4)
    brush(f+.15,.09,1150,7700,v*.66,-.16)
    tap(f+1.6,772,v*.75,-.12,.021,1.9)
def prepare():
    global rng,reel
    rng=np.random.default_rng(9002)
    src=read(cache/'v5.wav')
    assert len(src)==4071*SP
    rain=read(here/'../oppning/Balkongton.wav')
    reel=np.zeros((SP*4096,2),'f')
    reel[:4000*SP]=src[:4000*SP]
    # ”Hälsa.” följt av en pust, locket, rösten och ett ordlöst svar.
    reel[4000*SP:]=rain[:96*SP]
    room(3999,4002,rain[:3*SP])
    room(4026,4070,src[4000*SP:4044*SP])
    # Ingrids enskilt inspelade "Nu" har en ren vokal. Behåll telefonens
    # vibration som hörs precis före och tona över till samma balkong.
    raw=sp.check_output(['ffmpeg','-nostdin','-v','error','-i',
        here/'../../ljud/repliker/33-Ingrid.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'])
    nu=np.frombuffer(raw,'<f4')[2*SP:12*SP].astype('f')
    assert len(nu)==10*SP
    nu*=smooth(np.arange(len(nu)),0,890)*smooth(np.arange(len(nu))[::-1],0,1250)
    nu*=min(.72/max(abs(nu)),.114/nu.std())
    room(3365,3378,rain[:13*SP]*.82)
    a=3366*SP
    reel[a:a+len(nu)]+=nu[:,None]
    for k,j in enumerate((765,1132)):reel[a+j:a+j+len(nu),k]+=.031*nu
    # Öppningen går direkt på glöden. Behåll luft före "om Johan frågar".
    brush(72,.22,3210,9040,.095,-.17)
    for f,hz,pk in [(72.45,1540,.076),(73.7,2570,.05),(76,2370,.031),(80.5,1980,.025),(89,2180,.018)]:
        tap(f,hz,pk,-.23,.009,2)
    brush(87,.21,250,1340,.035,.23)
    # Ett lågfrekvent knäpp efter ”Mm” ligger utanför själva svaret.
    room(167.95,171.5,rain[:4*SP])
    paper(284,.157)
    tap(289.5,1130,.077,-.18,.042,.56)
    tap(292.5,1420,.066,.19,.031,.6)
    # Osänt meddelande, tre tecken och radering.
    brush(518.8,.29,320,2900,.054,.21)
    for f in (531,534,537):tap(f,1320,.063,.15,.014,1.8)
    for f in (550.5,552,553.4):tap(f,802,.044,.14,.012,1.4)
    tap(564,590,.092,.22,.035,1.9)
    # Imitationen, ett streck per gång och det övertydliga citattecknet.
    for j,f in enumerate((1164,1166,1168,1170,1172,1176,1178,1180,1186)):
        t=ticks(.089 if j==4 else .06)
        y=hiss(t,1500,6600)*np.sin(np.pi*t/t[-1])**.8*(1+.48*np.cos(410*t))
        mix(f,y,.061 if j in (4,8) else .043,.17+.018*j)
    for f in (1434,1445):
        tap(f,966,.052,-.37,.017,1.1)
        tap(f+.45,1095,.043,.37,.017,1.1)
    brush(1497,.31,180,1670,.06,.22)
    tap(1506,924,.078,.19,.168,.67)
    # Två spårvagnsslag ur den mellanbild som har kortats.
    a,b=1789,1806
    chime=src[a*SP:b*SP].copy()
    chime*=smooth(np.arange(len(chime)),0,450)[:,None]*smooth(np.arange(len(chime))[::-1],0,2900)[:,None]
    reel[1661*SP:1678*SP]+=chime*.74
    brush(1678,.23,270,2340,.065,.09)
    tap(1866,760,.042,.24,.017,1.4)
    tap(1873,760,.038,.24,.017,1.4)
    ping(2757,621,.056,-.12)
    ping(2915,621,.05,-.12)
    # Två svenska "Nej!" i kör. Inget ljud täcker konsonanterna.
    brush(3242,.18,111,1180,.06,.3)
    brush(3297,.136,178,1800,.049,-.27)
    tap(3318,350,.065,-.08,.044,1.2)
    # Det första, svagare surret motiverar handen precis när mobilen åker upp.
    buzz=src[3356*SP:3365*SP].copy()
    h=np.linspace(0,1,len(buzz))
    buzz*=(smooth(h,0,.12)*(1-smooth(h,.72,1)))[:,None]
    reel[3340*SP:3349*SP]+=buzz*.66
    ping(3386,883,.118,.18)
    ping(3420,934,.123,.14)
    # Harpan svarar på sms:et och stråkarna klipps före "Johan!".
    # Dämpa fönstrets sus och ge Ingrids tal plats i mitten.
    score=read(here/'Koksfonstret.wav')
    assert len(score)==268800
    time=3458+np.arange(len(score))/SP
    dst=reel[3458*SP:3458*SP+len(score)]
    dst*=1-.56*(smooth(time,3474,3479)-smooth(time,3490,3494))[:,None]
    env=.69*(.94-.55*smooth(time,3485,3495)+.2*smooth(time,3530,3544))
    dst+=score*(env*(1-smooth(time,3549,3552)))[:,None]
    brush(3553,.205,220,1700,.048,-.22)
    brush(3897,.24,420,4360,.033)
    # Dörren glider igen efter "Hälsa". Ett enda klick speglar första paketet.
    brush(3993,.409,180,1480,.065,.26)
    tap(4000.4,166,.093,.37,.095,.78)
    tap(4001.6,529,.05,.31,.033,1.22)
    paper(4008,.119)
    tap(4013.5,1090,.061,-.12,.047,.55)
    brush(4036,.36,260,1340,.034,-.2)
    brush(4076,.531,350,3750,.021,-.08)
    assert np.isfinite(reel).all() and np.abs(reel).max()<1

def measure(p):
    # Läs både programnivå och översamplad topp före AAC-kodning.
    r=sp.run(['ffmpeg','-nostdin','-nostats','-hide_banner','-i',p,'-vn',
          '-af','loudnorm=I=-16:LRA=12:TP=-1.9:print_format=json','-f','null','-'],
          check=True,capture_output=True,text=True)
    stats,_=json.JSONDecoder().raw_decode(r.stderr[r.stderr.rindex('{'):])
    return {key:float(stats['input_'+key]) for key in ('i','lra','tp')}

def write(name):
    parts=[]
    last=None
    for _,_,a,b in playlist(name):
        x=reel[sample(a):sample(b)].copy()
        if last!=a:
            # 9 ms endast på nya klipp. Låt sammanhängande ljud passera.
            ramp=np.sin(.5*np.pi*np.linspace(0,1,432))[:,None]
            x[:432]*=ramp
            if parts:parts[-1][-432:]*=ramp[::-1]
        parts.append(x)
        last=b
    y=np.concatenate(parts)
    y[-14400:]*=np.cos(.5*np.pi*np.linspace(0,1,14400))[:,None]
    out=cache/(name+'.wav')
    def save(z):
        assert np.isfinite(z).all() and abs(z).max()<1
        wavfile.write(out,SR,np.rint(z*32767).astype('<i2'))
    save(y)
    levels=measure(out)
    g=min(-16-levels['i'],-1.65-levels['tp'])
    save(y*10**(g/20))
    print(name,len(y)//SP,'rutor',levels,'dB-justering',round(g,2),flush=True)

if __name__=='__main__':
    prepare()
    for name in reversed(films):write(name)
