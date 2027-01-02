"""Teknisk kontroll på filen efter sista muxning, inklusive text och byggda skarvar."""
import json,sys,hashlib
from assemble import *
from scipy.io import wavfile
from scipy.signal import correlate
target=sys.argv[1] if len(sys.argv)>1 else 'ready.mp4'
def capture(*args):
 return sp.check_output(['ffprobe','-v','error',*args,target]).decode()
def data(q):return [v.split('SHA256:')[-1] for v in q]
def checkstreams():
 v,a=json.loads(capture('-show_streams','-of','json'))['streams']
 assert (v['width'],v['height'],v['r_frame_rate'],v['avg_frame_rate'],v['nb_frames'])==(1080,1920,'24/1','24/1',str(TOTAL))
 assert v['color_space']=='bt709' and v['pix_fmt']=='yuv420p'
 assert (a['sample_rate'],a['channels'])==('48000',2)
 assert float(v['start_time'])==float(a['start_time'])==0 and abs(float(a['duration'])-TOTAL/24)<2/48000
 packets=hashstream(target,'v')
 assert len(packets)==TOTAL and sorted([int(x.split(',')[0]) for x in packets])==list(range(0,TOTAL*512,512))
 assert [int(x.split(',')[1]) for x in packets]==list(range(-1024,(TOTAL-2)*512,512))
 a1=data(packets)
 orig=data(hashstream(f,'v'))
 keep=np.ones(TOTAL,bool)
 for l,r,k in ranges:keep[l:r]=False
 for lo,hi,source,k in segments():
  if source==f:assert a1[lo:hi]==orig[k:k+hi-lo],(lo,hi,k)
 assert a1[2891:2930]==orig[2894:2933]
 assert len(set(titles.values()))==62
 assert [(i,titles.get(i)) for i in [3161,3184,3185,3206,3207,3226,3227]]==[
         (3161,60),(3184,60),(3185,61),(3206,61),(3207,62),(3226,62),(3227,None)]
 print(f'PTS/DTS + {TOTAL} bilder + ljudlängd OK. Identiska videopaket utanför berörda grupper',sum(keep))
def audiocheck():
 ff('-xerror','-i',target,'-map','0:v','-f','null','-','-map','0:a','-f','f32le','export.raw')
 rate,a=wavfile.read('mix.wav')
 z=np.fromfile('export.raw','f').reshape(-1,2)[:len(a)]
 assert z.shape==a.shape==(TOTAL*2000,2)
 assert np.max(abs(z))<.995
 timings=[209,251,514,538,574,773,780,786,821,1077,1084,1090,1319,1346,1394,1424,1529,1546,1622,1764,2024,2054,2139,2181,2186,2246,2325,2334,2494,2504,2757,2765,2812,2817,2860,2996,3007,3021,3037,3044,3047,3066,mobil.ANDRA,3139,3147,3152,3156,3161,3185,3207,3223,AXEL,AXEL+10,AXEL+24,AXEL+38,AXEL+50,BLACK]
 timings=sorted(set(timings)|{n for pair in ringar.frames_in_scene for n in pair})
 vals=[]
 for k in timings:
  x=a[(k-4)*2000:(k+4)*2000].mean(1);y=z[(k-4)*2000:(k+4)*2000].mean(1)
  corr=np.corrcoef(x,y)[0,1]
  lag=np.argmax(correlate(y,x[300:-300],'valid'))-300
  vals.append((corr,k,lag))
  assert lag==0 and corr>.985,(k,corr,lag)
 print('Avkodning klar. Ljudets högsta topp %.2f dBFS. %d kontrollpunkter, lägsta korrelation %.6f, förskjutning 0 sampel.'%(20*np.log10(abs(z).max()),len(vals),min(vals)[0]))
def read(src):
 return sp.Popen(['ffmpeg','-v','error','-xerror','-threads','3','-i',src,'-an','-filter_threads','1','-vf','crop=1080:280:0:162,extractplanes=y','-pix_fmt','gray','-f','rawvideo','-'],stdout=sp.PIPE)
@lru_cache(None)
def template(idx):
 pl=plate(idx)
 return (pl[:,:,3]>250)&(pl[:,:,1]>230),(pl[:,:,3]>225)&(pl[:,:,1]<35)
def texts():
 a,b=read(target),read(p/'003-Lista-utan-text.mp4')
 err=[];stats=[];missing=[]
 for i in range(TOTAL):
  x=np.frombuffer(a.stdout.read(302400),np.uint8).reshape(280,1080)
  if AXEL<=i<BLACK:
   # Den rörliga knuten når de nedersta raderna av kontrollområdet.
   # All text ligger ovanför. Resterande del ska följa den rena plattan.
   assert i not in titles and np.count_nonzero(cv.absdiff(x[:213],y[:213])>32)<200
   continue
  if i==2024:b.stdout.read(8*302400)
  if not 2504<=i<2509:y=np.frombuffer(b.stdout.read(302400),np.uint8).reshape(280,1080)
  if 3066<=i<3139:continue
  if i in titles:
   id=titles[i];lighter,darker=template(id);mean=x[lighter].mean();dm=x[darker].mean()
   stats.append((mean,dm,i))
   if mean<203 or dm>69:missing.append((i,id,round(mean),round(dm)))
  if not visit(i) and (np.count_nonzero(cv.absdiff(x,y)>42)>1200)!=(i in titles):err.append(i)
 assert a.wait()==b.wait()==0
 print('Antal textskyltar',len(set(titles.values())),'Tidfel',err[:10],'Läsfel',missing[:10],min(stats)[0],max(k[1] for k in stats))
 assert not err and not missing
def messages_check():
 # Jämför avkodade meddelanden med originalritningen. Ta med övergångsrutorna
 # och kontrollera att texten verkligen når de två små projicerade skärmarna.
 a,k,b=mobil.START,mobil.ANDRA,mobil.SLUT
 assert (k-a,b-k,3161-b)==(40,33,22)
 assert not any(i in titles for i in range(a,3161))
 shots=frames(target,3031,3231)
 board=full=0
 for n,pic in enumerate(shots,3031):
  y=pic[:1920]
  if a<=n<b:
   part=np.s_[682:1446,88:950]
   want=mobil.dissolve(min(3,max(0,n-k+1)))[part]
   err=cv.absdiff(y[part],want)
   assert np.mean(err)<2 and np.mean(err[want>193])<5,(n,err.mean())
   full+=1
  proj=mobil.projected(n)
  if proj is not None:
   reg,mask,art=proj[0]
   err=cv.absdiff(y[reg],art)[mask>.99].mean()
   assert err<4,(n,err)
   board+=1
 assert full==73 and board==83
 print('Två sms. Första ensamt',k-a,'båda',b-k,'Emma',3161-b,'bordsbilder',board)
def gold_check(i,img):
 # Mät färgen separat på båda metallbågarna i den avkodade filmen.
 # De ljusaste reflexerna får ligga närmare varmvit än resten av guldet.
 p=ringar.pose(i)
 l,t,channels=ringar.sprite(tuple(p))
 y,x=np.where(channels[0][0]>.93)
 u=np.linalg.inv(p[2:].reshape(2,2))[0]@np.array([x+l-p[0],y+t-p[1]])
 pixels=img[y+t,x+l].astype('i')
 for side in (-1,1):
  ring=pixels[u*side>1]
  assert len(ring)>110,(i,side)
  b,g,r=ring.T
  assert np.median(r-b)>76 and np.median(g-b)>49,(i,side)
  assert np.quantile(g-b,.02)>16,(i,side)
  assert np.percentile(g,94)>200 and np.percentile(g,10)<190,(i,side)

def motion():
 cap=cv.VideoCapture(str(target))
 cuts=[];hold=[];green=[];dark=[];last=None;prev=None
 gold_count=0
 for i in range(TOTAL):
  ok,img=cap.read();assert ok
  t=cv.resize(img,(162,288),interpolation=cv.INTER_AREA)
  if i>0:
   change=cv.absdiff(prev,t).mean()
   if change>13:cuts.append(i)
   if change<.03:hold.append(i)
  if i in ringar.visible:
   gold_check(i,img)
   gold_count+=1
  if visit(i) or AXEL-1<=i<BLACK:
   b,g,r=cv.split(img.astype('int16'))
   pixels=(g-np.maximum(r,b)>42)&(g>120)
   if i==AXEL-1:
    # Notisikonerna är gröna redan i den orörda mobilbilden.
    icon=np.zeros_like(pixels)
    roi=np.s_[1604:1640,284:360]
    icon[roi]=cv.dilate(pixels[roi].astype('uint8'),np.ones((3,3),'uint8'))>0
    assert 20<=pixels[roi].sum()<=70
   if i>=AXEL-1:
    assert not np.any(pixels & ~icon),i
    assert 20<=pixels[roi].sum()<=70,i
   elif pixels.sum()>15:green.append((i,int(pixels.sum())))
  if t.max()<24:dark.append(i)
  prev=t
 cap.release()
 assert gold_count==len(ringar.visible)==1653+BLACK-AXEL
 print('Båda guldörhängena kontrollerade i',gold_count,'rutor.')
 print('Klippgränser',cuts)
 assert 2757 not in cuts and 3021 not in cuts
 print('Svart',dark,'grönt',green[:10])
 print('Inklipp i bildrutor',[(l,r,r-l) for _,_,l,r in dates])
 assert all(q in cuts for _,_,l,r in dates for q in (l,r)) and not green
 assert not [q for q in dark if q not in list(range(5))+list(range(BLACK,TOTAL))]
 assert dark[-8:]==list(range(BLACK,TOTAL))
 assert not [q for q in cuts if AXEL<=q<BLACK]
 assert not [q for q in cuts if any(l<q<r for _,_,l,r in dates)]
def shoulder():
 # Prova skarven och varje ruta fram till svart mot den sista bild som
 # redan fanns. Kontrollera de fasta delarna oberoende av mätningen av ögonen.
 serial=frames(target,AXEL-1,BLACK)
 origin=next(serial)
 ref=origin[:1920]
 previous=ref
 # Kontrollera tyget i den färdiga bilden. Mät mot samma referens i
 # varje ruta för att inte räkna små spårfel som töjning i jackan.
 crop=np.s_[951:1230,654:1070]
 patch=np.ascontiguousarray(ref[crop])
 seams=np.float32([(704,1030),(788,1064),(914,1077),(985,1031),(933,1157),(1010,1157)])
 seams-=np.float32([654,951])
 points=[seams]
 collar=[ref[926:940,785:792].mean()]
 score=[]
 for n,img in enumerate(serial,AXEL):
  y=img[:1920]
  parts=[np.s_[0:360,:],np.s_[1356:1526,:],np.s_[1570:1760,140:934]]
  static=max(cv.absdiff(y[box],ref[box]).mean() for box in parts)
  assert static<1,(n,static)
  if n==AXEL:
   for j,(a,b) in enumerate(zip(planes(img),planes(origin))):
    k=1 if not j else 2
    delta=a[:1520//k].astype('f')-b[:1520//k]
    assert abs(delta.mean())<.18 and np.abs(delta).mean()<1.1,(j,delta.mean())
  diff=cv.absdiff(y[370:1348],previous[370:1348]).mean()
  assert diff<12,(n,diff)
  # Följ mörk pappersyta där Emmas lugg kommer in under Ingrids hår.
  contact=y[728:822,527:591].mean()
  score.append((diff,static,contact))
  q,ok,_=cv.calcOpticalFlowPyrLK(patch,np.ascontiguousarray(y[crop]),seams,
            points[-1].copy(),winSize=(23,23),maxLevel=2,flags=cv.OPTFLOW_USE_INITIAL_FLOW)
  assert ok.all(),n
  points.append(q)
  collar.append(y[926:940,785:792].mean())
  previous=y
 # Ytter- och innerhörn på slagen, därefter bröstfickan till höger.
 pts=np.stack(points)
 distance=np.linalg.norm(pts[:,[0,1,4]]-pts[:,[3,2,5]],axis=-1)
 variation=np.ptp(distance,axis=0)
 step=np.linalg.norm(np.diff(pts,axis=0),axis=-1).max()
 assert variation.max()<.85 and step<1,(variation,step)
 assert np.all((seams[:4,0]-pts[-1,:4,0]>3)&(seams[:4,0]-pts[-1,:4,0]<9))
 assert np.abs(np.diff(collar)).max()<8,collar
 print('Jackslag och ficka, variation i pixlar',variation.round(2),'största steg',round(float(step),2))
 scores=np.array(score)
 assert len(scores)==BLACK-AXEL
 assert scores[0,2]>109 and scores[-1,2]<70
 assert np.max(scores[:,0])>1.8 and max(scores[-3:,0])<.90
 assert np.max(scores[-20:,2])<75
 print('Axeln',len(scores),'rutor', 'fast bildyta',round(scores[:,1].max(),2),
       'största bildsteg',round(scores[:,0].max(),2),'sista',round(scores[-1,0],2))

def levels():
 # Testa den verkliga nivåskillnaden i orörda områden mot motsvarande källruta.
 # Urvalet inkluderar båda sidor om varje skarv som har en fortsatt bild.
 checks=[(209,209,0,500),(230,230,0,500),(514,514,520,910),(553,553,520,910),(584,584,520,910),
         (773,773,0,876),(783,783,1080,1900),(820,820,0,876),
         (1345,1345,0,386),(1394,1394,0,386),(1529,1529,0,386),(2019,2019,0,386),
         (2024,2032,0,386),(2053,2061,0,386),(2504,2511,0,900),(2508,2511,0,900),
         (2757,2759,0,870),(2764,2759,0,870),(2817,2820,760,1920),(2859,2862,0,1920),(3021,3024,0,380),(3038,3041,0,380),
         (3161,3164,444,1920),(3185,3188,444,1920),(3207,3210,0,380),(3220,3223,0,380)]
 worst=0
 for i,j,ya,yb in checks:
  dst=list(frames(target,i,i+1))[0];ref=list(frames(f,j,j+1))[0]
  for k,(u,v) in enumerate(zip(planes(dst),planes(ref))):
   step=1 if not k else 2
   a=u[ya//step:yb//step].astype('f')-v[ya//step:yb//step]
   if i in ringar.visible:
    # Undanta endast den målade metallen och en smal kodningsmarginal.
    left,top,channels=ringar.sprite(tuple(ringar.pose(i)))
    y,x=np.where(channels[k][0]>.005)
    changed=np.zeros_like(u,dtype='uint8')
    changed[top//step+y,left//step+x]=1
    change=cv.dilate(changed,np.ones((7,7),dtype='uint8'))
    a=a[change[ya//step:yb//step]==0]
   worst=max(worst,float(abs(a.mean())))
   assert abs(a.mean())<.6 and np.abs(a).mean()<2.4,(i,k,a.mean(),np.abs(a).mean())
 print('Luma och färg i orörda partier. Största medelfel',round(worst,4),'kodsteg')

def hand_check():
 # Jämför varje teckning med rätt ruta i filmen, fram till bordskanten.
 # Punkten (0, 0) på handplattan motsvarar (0, 564) i Gest med vänstermarginal.
 transform=tr(1.54,600,798,331+36,414)
 start=dates[1][2]-4+38
 for k,frame in enumerate(frames(target,start,start+26),38):
  art=cv.imread(f'hand/{k}.png',cv.IMREAD_UNCHANGED)
  def sample(mask):
   y,x=np.where(mask & (art[:,:,3]>246))
   ix,iy=np.rint(transform@np.array([x,y+564,np.ones_like(x)])).astype('i')
   return frame[iy,ix]
  row=np.arange(320)[:,None]
  skin_y=sample((art[:,:,2]>191)&(row<300))
  assert len(skin_y)>750 and np.mean(skin_y>115)>.98,(k,'hand')
  if 48<=k<=56:
   ink=sample((art[:,:,2]<110)&(row>=244)&(row<296))
   assert len(ink)>185 and np.median(ink)<85,(k,'blixt')
 print('Antons hand i 26 rutor. Blixten följer handleden under hela den öppna gesten.')

def story_check():
 # Avläs rörelsen i den färdiga bilden. Ögonlocken före brynen, därefter tal.
 aperture=[];brows=[]
 for f1 in frames(target,2323,2343):
  aperture.append(np.count_nonzero(f1[987:1049,213:493]>182))
  roi=cv.cvtColor(f1,cv.COLOR_YUV2BGR_I420)[899:960,365:479].astype('i')
  b,g,r=cv.split(roi)
  brows.append(np.where((g>b+45)&(g>171)&(r>210))[0].mean())
 assert 1.18<aperture[6]/aperture[0]<1.32 and abs(aperture[-1]-aperture[0])<55,aperture
 lift=brows[0]-np.array(brows)
 assert 10<lift[8]<14 and abs(lift[2])<.6 and lift[4]>3,lift
 assert np.max(np.diff(lift[12:]))<.65,lift
 # Mät läpplinjens mitt mot mungiporna. En rak min ska ligga nära noll.
 def curve(y):
  row,col=np.where(y<106)
  assert len(col)>170
  edge=(col<col.min()+7)|(col>col.max()-7)
  return np.median(row[abs(col-col.mean())<4])-np.median(row[edge])
 for pic in frames(target,2493,2509):
  assert abs(curve(pic[889:928,337:418]))<1.6
 rise=[curve(pic[805:868,667:772]) for pic in frames(target,3044,3052)]
 assert abs(rise[0])<1.5 and 1<rise[3]<5 and rise[-1]>6 and np.min(np.diff(rise))>=-1,rise
 read=[];fall=[]
 for pic in frames(target,3139,3161):
  read.append(np.where(pic[811:828,540:643]<90)[1].mean())
  fall.append(curve(pic[920:978,647:758]))
 assert np.flatnonzero(np.abs(np.diff(read))>14).tolist()==[7,16],read
 assert min(fall[:9])>6 and max(abs(np.array(fall[13:])))<1.5,fall
 assert 1<fall[11]<5 and max(np.diff(fall))<1.5,fall
 print('Ingrid lyssnar före repliken. Emma väntar vid Pustervik. Blick på ruta 3147 och 3156, rak mun från 3152.')

def reactions():
 # Mät den slutkodade bilden. Ingrids bryn ska röra sig i sex rutor,
 # komma tillbaka till viloläget och ha samma tecknade bredd.
 heights=[];widths=[]
 for frame in frames(target,779,787):
  img=cv.cvtColor(frame,cv.COLOR_YUV2BGR_I420)
  b,g,r=cv.split(img[921:997,268:363].astype('f'))
  y,x=np.where((g>b+45)&(g>171)&(r>210))
  heights.append(y.mean());widths.append(int(x.max()-x.min()))
 shift=heights[0]-np.array(heights)
 assert np.allclose(shift,[0,4.5,12.5,15,15,9.2,3,0],atol=1.1),shift
 assert max(widths)-min(widths)<=4
 # Mät pupillen under övre ögonlocket och den efterföljande blinkningen.
 pupils=[];white=[]
 for n,frame in enumerate(frames(target,2809,2829),2809):
  y=frame[:1920]
  if n<2817:
   iy,ix=np.where(y[985:1013,545:681]<70)
   pupils.append(ix.mean()+545)
  else:white.append(np.count_nonzero(y[689:725,710:867]>187))
 assert pupils[0]-pupils[3]>21 and np.ptp(pupils[3:])<1.5,pupils
 assert np.min(white[:5])>640 and np.max(white[6:10])<30 and white[-1]>640,white
 print('Bryn, bildrutor 780–785. Uppmätt lyft',np.round(shift[1:-1],1))
 print('Anton håller blicken i fem rutor. Tvåbilden börjar med öppna ögon.')
if __name__=='__main__':
 checkstreams();shoulder();messages_check();hand_check();story_check();reactions();audiocheck();texts();levels();motion()
