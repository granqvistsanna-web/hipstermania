"""Lägg klippen på den befintliga mixen. Samma sampel flyttas som bilden.
Alla nya ljudeffekter ligger på ett separat lager med egen kontroll av nivå.
"""
from schema import *
from ljud import read as pcm, measure
from scipy import signal
from scipy.io import wavfile
sr=48000
sp=2000
def klipp():
    data=pcm(cache/'Balkongen.wav')
    assert len(data)==sp*len(base)
    track=data.reshape(-1,sp,2)[source].copy().reshape(-1,2)
    joins=np.where(np.diff(source)!=1)[0]+1
    # 6 ms till och från rumston. Inga ord kortas eller flyttas in i varandra.
    rain=pcm(here/'../oppning/Balkongton.wav')
    n=288
    w=np.sin(np.linspace(0,np.pi/2,n))[:,None]**2
    for j in joins:
        pos=j*sp
        assert np.max(abs(track[pos-2*n:pos+2*n]))<.102,(j,order[j],np.max(abs(track[pos-2*n:pos+2*n])))
        env=np.r_[w,1-w]
        bed=rain[(j%96)*sp:(j%96)*sp+2*n]
        gain=min(.85,np.std(track[pos-2*n:pos+2*n])/.004)
        dst=track[pos-n:pos+n]
        dst+=env*(gain*bed-dst)
    return data,track

def effects(track):
    # Hänvisningarna nedan är till den tecknade bilden, före omklippningen.
    # Återanvänd Dela-studions torra foley för papper, tyg, metall och mekanik.
    import ljud
    layer=ljud.reel=np.zeros_like(track)
    ljud.rng=np.random.default_rng(2029002)
    def frame(i):return out[int(i)]+i%1
    def tap(i,*params):ljud.tap(frame(i),*params)
    def brush(i,*params):ljud.brush(frame(i),*params)
    def room(i,d,lo,hi,level,pan,delay=.015):
        t=ljud.ticks(d)
        env=ljud.smooth(t,0,min(d*.4,.116))*ljud.smooth(t[::-1],0,min(d*.37,.186))
        noise=ljud.hiss(t,lo,hi)*env
        noise*=.63+.37*np.cos(2*np.pi*(1.71*t+.03*np.sin(t*7)))
        ljud.mix(frame(i),noise,level,pan)
        ljud.mix(frame(i)+24*delay,noise,.5*level,-pan)
    # Två pauser sänks för skämtet i föregående mix. Behåll lite luft i
    # rummet även när rösten tystnar helt. Använd samma verkliga balkongton.
    ambience=pcm(here/'../oppning/Balkongton.wav')
    for raw,stop,strength in [(689,736,.41),(2716,2744,.45)]:
        start=out[raw]*sp
        length=out[stop]*sp-start
        tone=ambience[56*sp:56*sp+length]
        assert len(tone)==length
        w=ljud.smooth(np.arange(length),0,4700)
        layer[start:start+length]+=tone*(strength*w*w[::-1])[:,None]
    # Det tysta sms:et och Ingrids axel när hon tittar upp.
    brush(588,.23,284,1744,.027,-.13)
    brush(682,.24,310,1670,.024,.18)
    brush(748,.225,274,1440,.025,-.12)
    # Johans arm. Kort låsklick i trapphuset och våta sulor på mattan.
    brush(966,.278,146,1530,.048,-.18)
    brush(981,.62,197,2264,.043,.15)
    brush(1013,.266,161,990,.037,.13)
    tap(1207.6,713,.061,-.22,.041,1.81)
    tap(1208.8,243,.087,-.29,.032,2.1)
    room(1208,1.94,240,1434,.027,-.35)
    t=ljud.ticks(.41)
    squeak=np.sin(2*np.pi*(709*t-194*t*t+.109*np.sin(52*t)))
    ljud.mix(frame(1209),squeak*np.sin(t/t[-1]*np.pi)**1.17*(1+.28*np.cos(t*121)),.0071,-.28)
    for i,lev,pan in [(1216,.034,-.25),(1224,.051,.23),(1230,.048,-.21),(1235,.034,-.13),(1264,.048,-.26)]:
        brush(i-1,.154,168,1234,lev,pan)
        tap(i+.86,116,lev*1.14,pan,.034,.42)
    brush(1232,.41,250,2310,.046,.16)
    brush(1250,.19,164,831,.029,-.19)
    brush(1253,.352,356,2260,.037,-.3)
    # Fångsten ligger på klirret i grundmixen. Två små droppar följer efter.
    brush(1485,.264,230,1520,.029,.27)
    for i,level in [(1508,.041),(1510.7,.023)]:
        t=ljud.ticks(.065)
        y=np.sin(2*np.pi*734*(t+12*t**2))*np.exp(-t/.015)*ljud.smooth(t,0,.002)
        ljud.mix(frame(i),y,level,-.16)
    # Elvan. Två klockslag finns redan i grundmixen. Behåll stråket av regn
    # i stereo och låt hjulskarvarna gå från höger till vänster.
    room(1646,1.406,64,365,.062,.36)
    room(1647,1.28,691,4529,.033,-.31)
    for i in [1649,1657,1667,1674]:
        pan=.32-(i-1648)*.026
        for offset in (0,1.48):
            tap(i+offset,174,.043,pan,.068,.34)
    brush(1674,.276,259,2274,.044,-.23)
    tap(1908.3,714,.034,.15,.019,1.25)
    tap(1914.3,704,.041,.14,.02,1.22)
    brush(2036,.151,371,2263,.032,.13)
    tap(2044.65,519,.035,.16,.026,1.09)
    # Tyst gård. Bygg dammet av droppar med olika svep i höger och vänster.
    room(2199,2.85,780,5200,.023,.47)
    room(2200,2.85,92,671,.021,-.45,.03)
    brush(2237,.198,120,949,.034,.01)
    # En enda kort, låg duvkuttring när hon tittar upp.
    t=ljud.ticks(.408)
    air=ljud.hiss(t,268,559)
    phase=2*np.pi*(361*t-128*t**2+.081*np.sin(80*t))
    env=np.sin(t/t[-1]*np.pi)**1.44*(.73+.27*np.sin(t*82))
    bird=env*(np.sin(phase)+.29*np.sin(2.07*phase)+.56*air)
    ljud.mix(frame(2241.65),bird,.0092,-.38)
    # Handen på bröstet, en rodnad tystnad och Johans ena sekund av tålamod.
    brush(2365,.6,183,1810,.029,-.23)
    tap(2381,157,.036,-.1,.023,1.83)
    brush(2531,.26,230,2020,.033,-.22)
    brush(2729,.318,304,1373,.032,-.36)
    brush(2803,.239,202,2100,.038,.06)
    brush(2908,.245,317,2110,.034,-.08)
    for i in (2949.18,2982.1):
        tap(i,553,.067,.095,.023,1.48)
        brush(i-.72,.054,813,3325,.022,.03)
    brush(2999,.41,281,1965,.035,.15)
    tap(3008,714,.034,.12,.021,1.92)
    # Var sin fimp. Handen lägger sig på glaset mellan de två ljuden av tyg.
    for i,volume,pan in [(3148.7,.082,.14),(3157.64,.073,-.16)]:
        tap(i,865,volume,pan,.071,.86)
        tap(i+.55,432,volume*.63,pan,.046,.94)
        brush(i+.29,.167,1263,6214,volume*.53,pan)
    brush(3162,.282,122,1690,.054,.03)
    tap(3166,166,.042,.08,.04,1.25)
    brush(3165,.48,640,2810,.045,.086)
    brush(3180,.532,438,2571,.039,-.05)
    brush(3194,.392,368,2506,.034,.07)
    # Skydda starka konsonanter även om någon byter tagning i framtiden.
    active=np.abs(track).max(axis=1)
    headroom=np.clip((.891-active)/np.maximum(1e-5,np.abs(layer).max(axis=1)),0,1)
    layer*=headroom[:,None]
    return layer

def save():
    src,track=klipp()
    layer=effects(track)
    audio=track+layer
    assert np.isfinite(audio).all()
    assert abs(audio).max()<.89,abs(audio).max()
    wavfile.write(cache/'Tempo.wav',sr,np.rint(audio*32768).astype('<i2'))
    # Mät faktiskt tal efter alla omklipp. Spara hela kontrollen i byggmappen.
    new=pcm(cache/'Tempo.wav').reshape(-1,sp,2)
    original_audio=src.reshape(-1,sp,2)
    check=[]
    for number,((oldA,oldB,lines),(a,b,newlines)) in enumerate(zip(original,cues),1):
        assert lines==newlines and oldA<=source[a]<=source[b-1]<oldB
        ref=original_audio[source[a:b]]
        part=new[a:b]
        active=np.std(ref,axis=(1,2))>.018
        strength=np.sqrt(np.mean(part**2))
        corr=np.corrcoef(ref.ravel(),part.ravel())[0,1]
        loud=int(active.sum())
        assert corr>.965 and loud>=1,(number,lines,corr,loud)
        check.append([number,oldA,oldB,a,b,loud,round(corr,6),' '.join(lines)])
    (cache/'orden.json').write_text(json.dumps(check,ensure_ascii=False,indent=1))
    print(len(check),'textblock',len(track)/sr,'sekunder, lägsta korrelation',min(j[6] for j in check),flush=True)
    stats=measure(cache/'Tempo.wav')
    print(stats,flush=True)
if __name__=='__main__':save()
