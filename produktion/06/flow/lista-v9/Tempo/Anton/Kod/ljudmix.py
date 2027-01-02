"""Bygg från okomprimerade originaltagningar, utan att flytta ett enda ord."""
from timing import *
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt
R=48000
def source(name):
 rate,data=wavfile.read(name+'/lista.wav');assert rate==R
 a=data.astype('f')/32768
 def stitch(x,y,n):
  t=np.linspace(0,np.pi/2,n,dtype='f')[:,None]
  return np.concatenate([x[:-n],np.cos(t)*x[-n:]+np.sin(t)*y[:n],y[n:]])
 b=stitch(a[:2025*2000],a[2031*2000:],4000)
 b=stitch(b[:(2513-8)*2000],b[(2506-8)*2000:],4000)
 assert len(b)==3239*2000
 return b
def db(x):return round(float(20*np.log10(1e-8+np.sqrt(np.mean(x*x)))),2)
def ramp(x,a,b):
 u=np.clip((x-a)/(b-a),0,1)
 return u*u*(3-2*u)
def band(x,lo,hi):
 return sosfiltfilt(butter(3,[lo,hi],btype='bandpass',fs=R,output='sos'),x,axis=0).astype('f')
def envelope(x,pts):
 a,b,c,d=pts;return ramp(x,a,b)*ramp(x,d,c)
def norm(x,target):return x*10**((target-db(x))/20)
def focus_bed(bed):
 # Spåren är separata fram till slutmixen. Ta ned enskilda röster i rummet
 # mellan orden och låt glas, spårvagn och rummets låga botten ligga kvar.
 diff=np.zeros_like(bed)
 def dip(start,hold,release,end,db,lo,hi):
  sl=slice(2000*start,2000*end)
  t=np.arange(2000*(end-start),dtype='f')/2000+start
  gain=10**(-db*envelope(t,(start,hold,release,end))/20)-1.
  diff[sl]+=gain[:,None]*band(bed[sl],lo,hi)
 for section in [
  (181,192,209,221,3.8,295,2470), # före Djungeltrumman
  (238,246,265,280,3.1,263,2100),
  (567,577,585,596,2.4,238,2160), # Emmas blick efter "står på dom"
  (994,1009,1020,1038,2.7,218,1620),
  (1911,1925,1937,1955,2.5,315,2260),
  (2435,2444,2450,2463,2.3,214,2240),
  (2705,2716,2728,2740,2.7,243,2480),
  (3011,3023,3027,3030,1.9,605,1905)
 ]:dip(*section)
 # Behåll Emmas röst precis där hon sitter. Vid varje citat glider bara
 # det närmaste bordet ur fokus. Två mansröster bryter igenom i returen.
 for start,end,down in [(1346,1394,3.6),(1546,1622,3.2),(2054,2139,2.5),(2765,2817,2.3)]:
  dip(start-5,start+4,end-3,end+7,down,194,3270)
 dip(1392,1403,1428,1440,4.2,231,1685)
 dip(1613,1621,1626,1637,2.5,232,1740)
 return diff

def arrival(bed):
 # En enda kort puls i samma mobil som vid 02:06. Samma 138 Hz,
 # fördelning L/R och övertoner som i review-v10/kod/ljud.py.
 # Låt den få lite fäste i träet men dö ut medan man läser.
 x=np.zeros_like(bed)
 t=np.arange(round(.208*R))/R
 rng=np.random.default_rng(3120)
 phase=2*np.pi*138*t
 buzz=np.sin(phase)+.43*np.sin(2*phase)+.37*np.sin(3*phase)
 grain=band(rng.standard_normal(len(t)),265,2700)
 y=(buzz+.38*grain)*envelope(t,(.004,.020,.132,.178))
 y+=.16*np.sin(phase*4.12)*envelope(t,(.003,.011,.036,.082))
 hit=norm(y,-32.3)
 v=np.column_stack([1.36*hit,.64*hit])
 i=ANDRA*2000
 x[i:i+len(t)]=v
 return x

def pause_and_listen(bed):
 # Ingrids mobil hörs i ursprungsmixen på ruta 2322,24. Anslaget föll
 # i bortklippta 2322–2328. Samma stereoljud frilagt ur review-v10/kod/ljud.py
 # vid 83,76 s, före talets duckning. Lägg det när vi ser Emma ensam.
 diff=np.zeros_like(bed)
 rate,tap=wavfile.read(code/'kallor/mobil-bord.wav')
 assert rate==R and tap.shape==(9600,2)
 at=2181*2000+240
 diff[at:at+len(tap)]=tap*.96
 # Grannbordets röst avtar när Ingrid lägger undan mobilen.
 # Låt rummet sjunka undan när Emma läst listfrågan. Behåll mobilen
 # och dialogen på egen nivå. Släpp tillbaka sorlet på Ingrids ”Åh”.
 for a,b,c,d,amount in [(2162,2173,2183,2193,3.8),(SLUT-4,SLUT+7,SLUT+18,3174,5.3)]:
  part=slice(a*2000,d*2000)
  t=np.arange((d-a)*2000,dtype='f')/2000+a
  e=envelope(t,(a,b,c,d))
  voices=band(bed[part],218,5080)
  diff[part]+=(10**(-amount*e/20)-1)[:,None]*(.82*voices+.18*bed[part])
 return diff

def afterword():
 # I originalet tonas publiken ut under de åtta svarta rutorna. Fortsätt
 # i samma obrutna stereotagning från första samplet i källruta 3434.
 rate,raw=wavfile.read('room/mix.wav')
 assert rate==R and raw.shape==(3636*2000,2)
 start=ids[AXEL]*2000
 out=raw[start:start+(TOTAL-AXEL)*2000].astype('f')/32768
 # Ett närliggande sällskap blir märkbart högre tolv rutor in. Behåll
 # rummets avstånd till tjejerna och låt det klinga ut strax in i svart.
 t=np.arange(len(out),dtype='f')/2000
 presence=band(out,215,3200)
 u=ramp(t,0.,10.)
 out-=((1.-10**(-5.1/20))*u[:,None])*(.62*presence+.38*out)
 out*=10**((-1.4*ramp(t,6.,17.)/20)[:,None])
 out*=ramp(t,BLACK-AXEL+2.4,BLACK-AXEL-2.8)[:,None]
 return out

def mix():
 a=source('aud');bed=source('room')
 # Sänk bara rummet 3 dB över tolv bildrutor, släpp under Du skojar.
 musicless=np.zeros_like(a);msg=np.zeros_like(a);street=np.zeros_like(a);laugh=np.zeros_like(a)
 start=2246;end=2361
 section=slice(start*2000,end*2000)
 t=np.arange(start*2000,end*2000,dtype='f')/2000
 u=envelope(t,[start,start+12,2334,end])
 musicless[section]=bed[section]*(10**(-3*u/20)-1)[:,None]
 rng=np.random.default_rng(1098)
 # Avlägsen vagn, en andra passage genom det stängda fönstret.
 start=197*2000;length=round(3.35*R);t=np.arange(length)/R
 roll=norm(band(rng.normal(size=len(t)),90,375),-42)
 s=norm(band(rng.normal(size=len(t)),410,800),-54)
 rail=roll+s
 for at in [.31,.44,1.05,1.18,1.97,2.1,2.94,3.07]:
  v=t-at
  wheel=.063*band(rng.standard_normal(len(t)),152,1210)+.022*np.sin(v*2*np.pi*198)
  rail+=wheel*np.exp(-np.abs(v)*43)
 hum=2*np.pi*np.cumsum(704-28*t+3.4*np.sin(21*t))/R
 rail+=.0027*np.sin(hum)+.0018*np.sin(1.619*hum)
 pan=.37-.19*t
 v=np.column_stack([rail*(.94-pan),np.roll(rail,25)*(.94+pan)])
 v*=np.sin(t*np.pi/t[-1])[:,None]**1.5
 street[start:start+len(v)]=norm(v,-43.1)
 # Ett kort skratt från ett annat bord i den riktiga pubtagningen, flyttat ut ur
 # luckan för Ingrid. Behåll tappljud och klirr i respektive originalögonblick.
 win=slice(1072*2000,1094*2000)
 loc=bed[win].copy()
 t=np.arange(len(loc))/2000+1072
 vocal=band(loc,397,1420)
 scr=envelope(t,(1074,1079.7,1085.8,1088.6))[:,None]
 laugh[win]-=scr*(vocal*.77+loc*.08)
 excerpt=band(loc,402,2450)*envelope(t,(1078,1080.1,1084.1,1089.2))[:,None]
 excerpt*=np.array([.76,1.22])
 excerpt=norm(excerpt,-43.0)
 ix=round(73.30*R)
 laugh[ix:ix+len(excerpt)]+=excerpt
 # En kort skickad-pust som ligger före Okej. Ingen ringsignalmelodi.
 n=round(.292*R);t=np.arange(n)/R
 hurry=envelope(t,(0,.053,.092,.221))
 click=.009*np.exp(-t*83)*band(rng.normal(size=n),900,5200)
 # Tonen hörs under ett mjukt svep, kvar i mono på en liten högtalare.
 air=norm(band(rng.normal(size=n),395,1640),-40.9)*hurry
 hiss=norm(band(rng.normal(size=n),1440,2840),-47.4)
 air+=hiss*envelope(t,(.027,.108,.13,.243))
 phase=2*np.pi*np.cumsum(386+421*ramp(t,.008,.163))/R
 glide=(np.sin(phase)+.14*np.sin(2.04*phase))*.0155*hurry
 x=(glide+air+click)*ramp(t,0,.005)
 x+=.09*np.roll(x,int(R*.051))
 pos=round(1077.72*2000)
 msg[pos:pos+n]=np.column_stack([x*.83,np.roll(x,6)*1.12])
 print('skickat',db(x),'dämpning',db((bed+musicless)[2260*2000:2334*2000])-db(bed[2260*2000:2334*2000]))
 # Ett högt tillrop på grannbordet sticker upp 12 dB i den enda luckan före svaret.
 # Dämpa tillropets mellanregister med rummets eget spår, lämna rösterna ifred.
 win=slice(2750*2000,2772*2000)
 t=np.arange(2750*2000,2772*2000,dtype='f')/2000
 u=envelope(t,(2754.5,2758.4,2764,2768))[:,None]
 wave=bed[win]
 shout=band(wave,318,2250)
 musicless[win]-=u*(.61*shout+.10*wave)
 changes=musicless+street+msg+laugh+focus_bed(bed)+arrival(bed)+pause_and_listen(bed)
 z=a+changes
 assert np.max(np.abs(z))<.992
 print('peak',abs(z).max(),'dB',db(z),'samples',len(z),flush=True)
 rest=afterword()
 for name,u in [('eff',changes),('mix',z),('pub',bed+changes)]:
  ending=np.zeros_like(rest) if name=='eff' else rest
  result=np.concatenate((u[:AXEL*2000],ending))
  assert len(result)==TOTAL*2000
  wavfile.write(name+'.wav',R,result.astype('<f4'))
 ff('-i','mix.wav','-c:a','aac','-b:a','320k','audio.m4a')
if __name__=='__main__':mix()
