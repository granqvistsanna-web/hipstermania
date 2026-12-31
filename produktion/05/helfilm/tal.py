"""Ljudstyrda visem. Frasankare i bildrutor, B = båda läpparna, F = undertand."""
from tider import *
from scipy.signal import butter,sosfilt
# Förenklade synliga uttalsföljder. Korta obetonade stavelser delar munform.
guide={
1:'73 du 86 oBjoanFrogarseedoBslut',2:'138 B',3:'169 Ferdusajudesist 198 osen 204 eBnaduBake tet 229 oFisadehurFoduhadekFar',
4:'290 jatrodehanskul eFata',5:'432 altsohelterlit 459 BajaskileFord eBas ej 487 jakt enerBejtyB intetr yher',
6:'551 Fild u go',7:'576 ne 584 jaharjusitkul 615 Bendebliraltisona diskusoner',
8:'664 oFarFerFortseterhanseja 704 eskiBoer 727 nerjaharretatho noB 761 asojaFatarinte 796 edesFortat F ar a antirasist',
9:'856 sistagongenjordehanjusoher',10:'923 jaFet 933 jaFikhola hans el',11:'988 harinteBasisten sFarat en',12:'1038 hanreBar',
13:'1080 ne 1090 doBerjuBo Feg hit 1124 BajaFisadeenBildhanla uB 1159 Boins tagraB nerdoBsatBoelFan',14:'1213 jaha',
15:'1246 duhade lajkatden',16:'1282 jaso ginteatdeFarBoensBorFagn',17:'1368 skuleja skiBat Frogeteknet',18:'1411 Fa',
19:'1430 koBerdu til Baja sen 1465 deloter jus oBat jaundrar',20:'1506 duundrarju',21:'1539 jaBendeFetjuintehan',
22:'1610 FetduFaBajasa tilBejsen 1647 Benkan inted usika nonlenktilhono Bdo 1706 Ferhantykerjuatu 1731 ers ohiBlaBra Bo atFerk lara',
23:'1791 oFyFan',24:'1833 elerhur 1860 skajasitaBoBin led i gati d 1898 oFolkBilda en 1920 sugo ota or i g F itsisBan 1964 FerathonskaFoligaBe d enFeBinist',
25:'2019 Fadsikade du',26:'2046 engrejFronruBet',27:'2102 osohitade ja etjeteBra 2130 BetrekliB 2153 BotyB FyraBinuter 2182 Ferhonsaat oB de e Ferlongt 2226 soBlideathanintel eser',
28:'2281 gudFaduholerBo',29:'2327 ja',30:'2396 serduoBhanhakoBit',34:'2790 jo 2797 han',35:'2867 elerdu 2876 hankanFelkoBa 2893 ut 2900 otadensjelF',
36:'2936 nej',37:'3001 Farsogud',38:'3051 du',39:'3100 hel 3107 s 3110 a'}
lib={'a':[7.6,9,.31,.89],'e':[5.7,10,.63,.54],'i':[3.7,10,.81,.2],'y':[4.3,5.3,.28,.21],'o':[6.4,5.4,.16,.41],'u':[4.8,4.7,.12,.19],'B':[0,7,0,0],'F':[1.8,8,1,.04],'s':[1.7,9,1,0],'t':[2.6,8.4,.66,.28]}
def analyze():
 rms=voice.reshape(-1,2000).std(1)
 high=sosfilt(butter(3,3600,fs=48000,btype='high',output='sos'),voice[:,0]).reshape(-1,2000).std(1)
 result={}
 for a in clips:
  n=a['n']
  if n not in guide:continue
  start=a['voice_frame'];end=round(a['end_sample_exclusive']/2000)
  while rms[end-1]<.006 and end>start+1:end-=1
  keys=[]
  for t in guide[n].split():
   if t.isdigit():keys.append([int(t),''])
   else:keys[-1][1]+=t
  for (u,s),(v,_) in zip(keys,keys[1:]+[[end,'']]):
   lengths=np.array([1.7 if c in 'aeiouy' else 1.15 if c in 'BsF' else .7 for c in s])
   pos=(lengths.cumsum()-.5*lengths)/lengths.sum()*(v-u)+u-.5
   for f in range(u,v):
    c=s[np.argmin(abs(pos-f))]
    amp=.8*rms[f]+.2*rms[f+1]
    if high[f]>.51*amp and c!='B':c='s'
    h,w,d,l=lib.get(c,lib['t'])
    h*=np.clip(.6+amp*4,.6,1.12)
    if amp<.004:h=0
    if c=='t' and amp>.095:h+=1.3
    result[str(f)]=[a['role'][0],round(float(h),2),w,d,l]
 # Slutna läppar, rundning och lugn utgång på slutord.
 for f,s in [(73,'tuuu'),(138,'BBBBBBBBBBB'),(551,'Fiiittuuutoooo'),(2327,'taaaa'),(2936,'tneeei'),(3051,'tuuuuuu'),(3100,'teeeellssstaaaa')]:
  for j,c in enumerate(s):
   key=str(f+j)
   if key in result:result[key][1:]=lib.get(c,lib['t'])
 Path('mun.json').write_text(json.dumps(result,separators=(',',':')))
analyze()
