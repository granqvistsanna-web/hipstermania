from pathlib import Path
import numpy as np,subprocess as sp,json,os
from scipy.io import wavfile
os.chdir(Path(__file__).parent)
def read(p,sr=48000):
 return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(p),'-f','f32le','-ac','1','-ar',str(sr),'-']),'<f4')
# Replik, tagning, sekunder från och till, start i källklippet, stavelser och ljudankare.
takes=[
(1,195817,.961,4.70,73,'du 1.58 oBjoanFrogar 3.32 doerd oBslutnu'),
(3,195948,1.462,5.84,169,'Ferdusajudesist 2.67 os enoBnaduBaketet 4.12 oFisahuFoduhadekFar'),
(5,195948,7.15,11.56,432,''),
(7,195948,13.15,17.24,576,'nejjaharjusitkul 14.89 BendeBliraltesonadiskusoner'),
(8,195948,18.16,26.78,692,'oFarFerFortseterhanaseja 19.96 eskiBoer 21.16 nerjaharretatho noB 23.08 asojaFatarinte 24.50 edesFortoFaenantirasist'),
(10,195717,32.38,34.12,923,'jaFet 33.05 jaFikhola hans el'),
(11,195717,35.77,37.42,985,'harinteBasistensFaraten'),
(13,195717,46.31,50.9,1081,''),
(15,195717,52.11,53.36,1241,''),
(18,195717,54.60,54.89,1438,''),
(20,195717,56.35,57.41,1506,'jaBenduundrarju'),
(22,195717,61.65,69.07,1609,'FetduFaBajasatilBejsen 64.45 Benkanintedusika nonlenktilhono Bdo 66.64 FerhantykerduersohiBlaBraBoatFerklara'),
(24,195717,70.30,77.71,1831,'elerhur 71.06 skajasitaBoBinledigatid 72.62 oFolkBildaensugo otaori gFitsisBan 75.58 Ferathon ska FoligaBe denFeBinist'),
(26,195717,78.91,80.26,2044,'nejBenengrejFronruBet'),
(27,195717,81.34,88.64,2100,'oso hitajanonjeteBra 82.96 e Ber kliB 84.41 BotyBFyraBinuter 85.94 Ferhonsaat 86.54 oB de e FerlongtsoBlideath aninteleser'),
(29,195717,90.23,90.56,2327,'ja'),
(32,195717,91.79,92.10,2520,'nej'),
(34,195717,94.31,94.78,2778,'joan'),
(35,195717,95.78,98.00,2815,'elerdu 96.39 hankanFelkoBautsjelo taden'),
(37,195717,99.48,100.00,3065,'')]
audio={t:read(f'Emma-1-{t}.mp3') for t in {v[1] for v in takes}}
def take(t,a,b):
 x=audio[t][round((a-.055)*48000):round((b+.072)*48000)].copy()
 x[:1200]*=np.linspace(0,1,1200);x[-1920:]*=np.linspace(1,0,1920)
 return x
if __name__=='__main__':
 lib={'a':[7.6,9,.31,.89],'e':[5.7,10,.63,.54],'i':[3.7,10,.81,.2],'o':[6.4,5.4,.16,.41],'u':[4.8,4.7,.12,.19],'B':[0,7,0,0],'F':[1.8,8,1,.04],'s':[1.7,9,1,0],'y':[4.3,5.3,.28,.21]}
 Path('repliker').mkdir(exist_ok=True)
 mouth={}
 for n,t,a,b,f,s in takes:
  x=take(t,a,b)
  wavfile.write(f'repliker/{n:02}-Emma.wav',48000,np.rint(x*32767).astype('<i2'))
  if not s:continue
  keys=[[0,'']]
  for word in s.split():
   if word[0].isdigit():keys.append([round((float(word)-a)*24),''])
   else:keys[-1][1]+=word
  for (u,p),(v,_) in zip(keys,keys[1:]+[[round((b-a)*24),'']]):
   lengths=np.array([1.7 if c in 'aeiouy' else 1.1 if c in 'BsF' else .7 for c in p])
   pos=(lengths.cumsum()-.5*lengths)/lengths.sum()*(v-u)+u
   for j in range(u,v):
    c=p[np.argmin(abs(pos-j-.5))]
    h,w,d,l=lib.get(c,[2.6,8.4,.66,.28])
    amp=x[2640+j*2000:4640+j*2000].std()
    h*=min(1.13,.6+amp*6) if amp>.003 else 0
    key=f+j+({1:10000,7:20000,8:20000,32:30000,34:12,35:52}.get(n,0))
    mouth[key]=['E',round(float(h),2),w,d,l]
 Path('mun.json').write_text(json.dumps(mouth,separators=(',',':')))
