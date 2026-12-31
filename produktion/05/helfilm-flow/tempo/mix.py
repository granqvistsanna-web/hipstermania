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

def omtag(track):
    # Samma regn och inspelningsavstånd som i omtag 5. Ersätt sammanhängande
    # från en tyst ruta till nästa. Även det gamla klirret försvinner.
    import ljud
    x=ingrid()
    start=first*sp
    end=(last+6)*sp
    new=pcm(here/'../oppning/Balkongton.wav')[:end-start].copy()
    new[:len(x)]+=x[:,None]
    for ch,delay in enumerate((765,1132)):
        new[delay:delay+len(x),ch]+=.029*x
    old=track[start:end]
    w=ljud.smooth(np.arange(len(new)),0,2352)
    old+=(new-old)*(w*w[::-1])[:,None]
    # Tidigare Ingrid 1-tagning. Börja under klippet till Ingrids närbild.
    reply=repar()
    old=track[repfirst*sp:replast*sp]
    room=pcm(here/'../oppning/Balkongton.wav')[50*sp:(50+replast-repfirst)*sp]*.83
    assert len(room)==len(old)==len(reply)
    room+=reply[:,None]
    for ch,delay in enumerate((765,1132)):
        room[delay:,ch]+=.029*reply[:-delay]
    w=ljud.smooth(np.arange(len(old)),0,1480)
    old+=(room-old)*(w*w[::-1])[:,None]
    # Instagram. Bevara först fotots egna två små klick. Lägg repliken
    # i obruten balkongton fram till ”Vänta”, utan att återanvända gammalt tal.
    question=instagram()
    old=track[igfirst*sp:iglast*sp]
    room=pcm(here/'../oppning/Balkongton.wav')[32*sp:32*sp+len(old)]*.81
    room+=question[:,None]
    for ch,delay in enumerate((765,1132)):
        room[delay:,ch]+=.029*question[:-delay]
    w=ljud.smooth(np.arange(len(old)),0,1270)
    old+=(room-old)*(w*w[::-1])[:,None]
    # Två röster i kör, +2,6 dB precis över ansatsen och vokalen. Lämna
    # avstånd till dörrslaget så att reaktionen först får en egen tystnad.
    a=out[3300]*sp
    b=out[3313]*sp
    u=ljud.smooth(np.arange(b-a),0,1660)
    track[a:b]*=1+(10**(2.6/20)-1)*(u*u[::-1])[:,None]
    # Samma korta dörrslag som förut, men 13 extra rutor balkongton
    # medan Johan tittar mellan dem. Lägg tillbaka surret i sin helhet.
    a=out[3315]*sp
    b=out[3321]*sp
    door=track[a:b].copy()
    length=out[3339]*sp-a
    assert length==24*sp
    tone=pcm(here/'../oppning/Balkongton.wav')[:length]*.46
    buzz=track[out[3339]*sp:out[3349]*sp].copy()
    assert len(door)==6*sp and len(buzz)==10*sp
    dst=np.concatenate([tone,door,buzz])
    seg=track[a:a+len(dst)]
    u=ljud.smooth(np.arange(len(seg)),0,720)
    seg+=(dst-seg)*(u*u[::-1])[:,None]
    # En enda ordlös körklang. Samma start som första plinget. Andra
    # svaret landar i klangen. Svansen tonas ut innan harpan tar vid.
    choir=pcm(here/'omtag/Anglakor.wav')
    assert len(choir)==129600 and len(choir)<=(out[3458]-out[3386])*sp
    start=out[3386]*sp
    n=np.arange(len(choir))
    level=1.44*ljud.smooth(n,0,180)*ljud.smooth(n[::-1],0,6200)
    track[start:start+len(choir)]+=choir*level[:,None]

def ref_omtag():
    def stereo(x):return np.repeat(x.reshape(-1,sp,1),2,axis=2)
    voice=stereo(ingrid())
    return {**{n:voice[a:b] for n,(a,b,_) in revised.items()},
            36:stereo(repar())[cues[35][0]-repfirst:cues[35][1]-repfirst],
            41:stereo(instagram())[cues[40][0]-igfirst:cues[40][1]-igfirst]}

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
    # Luftcitaten sitter på två olika stavelser i Ingrids nya tagning.
    for i in [1445,1467]:
        tap(i,924,.047,-.36,.017,1.05)
        tap(i+.31,1050,.039,.34,.016,1.13)
    brush(1481,.32,164,1710,.036,.16)
    # Elvan. Två klockslag finns redan i grundmixen. Behåll stråket av regn
    # i stereo och låt hjulskarvarna gå från höger till vänster.
    room(1646,1.406,64,365,.062,.36)
    room(1647,1.28,691,4529,.033,-.31)
    for i in [1649,1657,1667,1674]:
        pan=.32-(i-1648)*.026
        for offset in (0,1.48):
            tap(i+offset,174,.043,pan,.068,.34)
    brush(1674,.276,259,2274,.044,-.23)
    # Ge n-ljudet i ”elvan” plats när rälsen skramlar. Bara de nya
    # hjul- och regnljuden duckas. De båda plingen hör till grundmixen.
    foley=layer[out[1665]*sp:out[1676]*sp]
    duck=ljud.smooth(np.arange(len(foley)),0,3.8*sp)
    foley*=1-.51*(duck*duck[::-1])[:,None]
    tap(1908.3,714,.034,.15,.019,1.25)
    tap(1914.3,704,.041,.14,.02,1.22)
    brush(2036,.151,371,2263,.032,.13)
    tap(2044.65,519,.035,.16,.026,1.09)
    # Tyst gård. Bygg dammet av droppar med olika svep i höger och vänster.
    room(2199,2.85,780,5200,.023,.47)
    room(2200,2.85,92,671,.021,-.45,.03)
    brush(2237,.198,120,949,.034,.01)
    # Handen på bröstet, en rodnad tystnad och Johans ena sekund av tålamod.
    brush(2365,.6,183,1810,.029,-.23)
    tap(2381,157,.036,-.1,.023,1.83)
    brush(2531,.26,230,2020,.033,-.22)
    brush(2729,.318,304,1373,.032,-.36)
    brush(2908,.245,317,2110,.034,-.08)
    for i in (2949.18,2982.1):
        tap(i,553,.067,.095,.023,1.48)
        brush(i-.72,.054,813,3325,.022,.03)
    brush(2999,.41,281,1965,.035,.15)
    tap(3008,714,.034,.12,.021,1.92)
    # Källan har egna burkslag i den gamla takten. Lägg tillbaka enbart regnet
    # i luckan mellan stavelserna. Behåll upptakten till ”Ser du” vid 3166.
    a,b=out[3140]*sp,out[3166]*sp
    dst=track[a:b]
    env=ljud.smooth(np.arange(b-a),0,440)
    bed=ambience[30*sp:30*sp+b-a]
    assert len(bed)==len(dst) and max(abs(dst.reshape(-1)))<.18
    dst+=(bed*.0045/bed.std()-dst)*(env*env[::-1])[:,None]
    # Två träffar på innerkanten. Den första snuddar vid fliken,
    # den andra försvinner djupare i burken med ett litet fräs.
    for i,pk,pan,hz in [(3146.85,.084,.14,812),(3160.82,.076,-.16,747)]:
        tap(i,hz,pk,pan,.035,1.6)
        tap(i+.63,398,pk*.52,pan,.032,1.33)
        t=ljud.ticks(.217)
        fizz=ljud.hiss(t,1840,8400)*np.exp(-t/.077)
        fizz*=ljud.smooth(t,0,.011)*ljud.smooth(t[::-1],0,.052)
        ljud.mix(frame(i)+.99,fizz,.044 if pan>0 else .056,pan)
    brush(3170,.235,122,1690,.043,.03)
    tap(3172,166,.042,.08,.04,1.25)
    brush(3170,.48,640,2810,.045,.086)
    brush(3183,.532,438,2571,.039,-.05)
    brush(3195,.392,368,2506,.034,.07)
    # Två torra knogar på samma ruta. Stommen, det korta knogljudet och
    # glastonens högre partialer klingar av olika fort. Den andra är ivrigare.
    brush(3564,.244,240,2010,.024,-.15)
    for i,lev,pan,hz in [(3572,.163,-.17,191),(3584,.142,-.12,198)]:
        t=ljud.ticks(.206)
        # En ruta ger ett bredare, dovare ljud än ett dricksglas. Låt det
        # korta anslaget exciteras av knogen och låt karmen ta efterklangen.
        modes=sum(s*np.sin(2*np.pi*f*t+phi)*np.exp(-t/d) for f,s,d,phi in
                  [(hz*.68,1.27,.024,.1),(hz,.73,.027,1.1),(274,.62,.019,.4),
                   (322,.46,.017,.1),(411,.43,.018,1.25),(709,.25,.015,2.1),
                   (1011,.22,.019,.3),(1781,.10,.018,.56),(2263,.12,.021,1.2)])
        skin=ljud.hiss(t,460,4430)
        knock=(modes+2.35*skin*np.exp(-t/.0054)+.44*skin*np.exp(-t/.022))*ljud.smooth(t,0,.00115)
        ljud.mix(frame(i),knock,lev,pan)
        ljud.mix(frame(i)+.51,knock,.109*lev,-pan)
    brush(3589,.207,221,1574,.021,-.11)
    # Det sista lilla stoppet när dörrbladet är öppet.
    tap(3257,131,.071,.28,.044,.74)
    tap(3688,146,.044,.21,.038,.66)
    # Skydda starka konsonanter även om någon byter tagning i framtiden.
    active=np.abs(track).max(axis=1)
    headroom=np.clip((.891-active)/np.maximum(1e-5,np.abs(layer).max(axis=1)),0,1)
    layer*=headroom[:,None]
    return layer

def save():
    src,track=klipp()
    omtag(track)
    layer=effects(track)
    audio=track+layer
    assert np.isfinite(audio).all()
    assert abs(audio).max()<.89,abs(audio).max()
    wavfile.write(cache/'Tempo.wav',sr,np.rint(audio*32768).astype('<i2'))
    # Mät faktiskt tal efter alla omklipp. Spara hela kontrollen i byggmappen.
    new=pcm(cache/'Tempo.wav').reshape(-1,sp,2)
    original_audio=src.reshape(-1,sp,2)
    check=[]
    fresh=ref_omtag()
    for number,(a,b,newlines) in aktiva.items():
        oldA,oldB,lines=original[number-1]
        if number in fresh:
            assert kalltid(number)[0].startswith('Ingrid 1')
            ref=fresh[number]
        else:
            assert lines==newlines and oldA<=source[a]<=source[b-1]<oldB
            ref=original_audio[source[a:b]]
        part=new[a:b]
        active=np.std(ref,axis=(1,2))>.018
        strength=np.sqrt(np.mean(part**2))
        corr=np.corrcoef(ref.ravel(),part.ravel())[0,1]
        loud=int(active.sum())
        assert corr>.965 and loud>=1,(number,newlines,corr,loud)
        check.append([number,oldA,oldB,a,b,loud,round(corr,6),' '.join(newlines)])
    (cache/'orden.json').write_text(json.dumps(check,ensure_ascii=False,indent=1))
    print(len(check),'replikdelar',len(track)/sr,'sekunder, lägsta korrelation',min(j[6] for j in check),flush=True)
    stats=measure(cache/'Tempo.wav')
    print(stats,flush=True)
if __name__=='__main__':save()
