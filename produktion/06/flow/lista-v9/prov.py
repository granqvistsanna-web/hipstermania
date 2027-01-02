"""Två fristående inskott i ljusversionen av v9. Originalet lämnas orört."""
from pathlib import Path
import tempfile,sys,subprocess
here003=Path(__file__).resolve().parent
episode=here003.parents[1]
src003=episode/'review-v9/kod'
sys.path[:0]=[str(src003),str(episode.parent)]
from characterlook import polish
assert polish
demo='samples' in sys.argv
cache003=tempfile.TemporaryDirectory(prefix='Lista-klipp-')
work003=Path(sys.argv[1]).absolute() if len(sys.argv)>1 else Path(cache003.name)
work003.mkdir(exist_ok=True,parents=True)
sys.argv[1:]=[str(work003)]
for task,file,expected in [('node','grafik.cjs','cell1dark.png'),('node','sms.cjs','phone-text.png'),('python3','ljud.py','mun.json'),('node',str(here003/'mobiler.cjs'),'lit0.png')]:
 if not (work003/expected).exists():subprocess.run([task,file,str(work003)],cwd=src003,check=True)
from film import *

@lru_cache(None)
def take(name):
 cap=cv.VideoCapture(str(here003/name))
 assert cap.get(cv.CAP_PROP_FPS)==24 and cap.get(cv.CAP_PROP_FRAME_COUNT)==96
 return cap
def get(name,k):
 cap=take(name)
 if cap.get(1)!=k:cap.set(1,k)
 ok,v=cap.read()
 assert ok
 return v

def shade(b,a,r,dx,dy,p):
 s=cv.warpAffine(a,np.float32([[1,0,dx],[0,1,dy]]),(a.shape[1],a.shape[0]))
 b[:]=blend(b,np.full_like(b,[29,9,29]),smooth(s,r)*float(p))
def device(j,x,y,angle,width,depth,side,zoom=1):
 # Cylindrisk kant när glasytan går genom profil.
 c,s=np.cos(np.deg2rad(angle)),np.sin(np.deg2rad(angle))
 M=np.float32([[c*width,-s],[s*depth*width,c*depth]])*zoom/3
 tile=asset_cache(side+str(j))
 mat=np.column_stack([M,[300,300]-M@np.float32([180,360])])
 plate=cv.warpAffine(tile,mat,(600,600),flags=cv.INTER_CUBIC)
 a=plate[:,:,3].astype('f')/255
 rim=round(zoom*(3+7*(1-width*depth)))
 edge=cv.dilate(a,np.ones((rim*2+1,rim),'uint8'),anchor=(rim//2,rim*2))
 rgb=blend(np.full_like(plate[:,:,:3],(66,52,55) if j else (126,149,173)),plate[:,:,:3],a)
 return rgb,edge,round(x)-300,round(y)-300

def put(b,obj,height):
 rgb,a,x,y=obj
 area=b[y:y+600,x:x+600]
 shade(area,a,3+height*10,4+10*height,6+height*20,.76-height*.35)
 paste(b,rgb,x,y,a)

# Klipp 17. Råtagningen går direkt uppåt. För fram ärmen till greppunkten
# de första sju rutorna med fast axel och låt rörelsen möta råfilmen igen.
track=PchipInterpolator([0,2,4,6,7,8,10,12,14,16,18,20,22],
 [(0,0),(0,10),(-13,82),(-36,164),(-42,208),(-54,218),(-61,204),
  (-55,153),(-39,98),(-21,45),(-8,14),(0,0),(0,0)])
def pickup(k, captions=True):
 def compose(b,mask):
  frame=finish(b,(351,258,729),mask=mask)
  return sub(frame,n) if captions else frame
 n=1182+k
 b=interior(True,2,'dark','dark').copy()
 # Återställ träet där det tidigare låg en stilla skugga av armbågen.
 b[1185:1338,475:1080]=asset_cache('table')[1185:1338,475:1080,:3]
 if k>=22:
  # Samma målade slutgrepp och ansikte som efter klippet till tvåbild.
  b=interior(True,2,'dark','dark').copy()
  v,a=painted(performer,1,True,*act(n,1))
  v=v.copy()
  stroke=sum(np.exp(-((k-u)/2.1)**2) for u in (33,46))
  # Bara tummens ytterkant skymtar bakom skärmen.
  patch=v[645:730,324:388]
  thumb=np.zeros(patch.shape[:2],'uint8')
  cv.ellipse(thumb,(25,round(46-13*stroke)),(11,19),-9,0,360,255,-1,cv.LINE_AA)
  thumb[asset_cache('held')[106:191,149:213,3]>15]=0
  patch[:]=blend(patch,np.full_like(patch,[113,145,219]),smooth(thumb.astype('f')/255,.7))
  mask=np.zeros_like(grain)
  figurton.cover(mask,a,475,244)
  paste(b,v,475,244,a)
  return compose(b,mask)
 v,a=performer(1,False,*act(n,1))
 v=v.copy();a=a.copy()
 # Lås greppet när det stannat. Flow pekar annars med hela handen.
 raw=get('17-Ingrid.mp4',min(24,k))
 f,alpha=keyed(cv.resize(raw,(648,1152),interpolation=cv.INTER_AREA))
 y,x=np.ogrid[:1152,:648]
 f=np.uint8(np.clip(f*(1.-.094*((x-345)/400)**2-.075*clamp((y-680)/420))[:,:,None]*[.982,.978,.986]+[3.,0.,3.],0,255))
 finger=cv.morphologyEx(cv.bitwise_and(m.skin(f),np.uint8(f[:,:,2].astype('f')-f[:,:,0]>66)*255),cv.MORPH_CLOSE,np.ones((5,5),'uint8')).astype('f')/255
 # Spåra rundningen under armbågen och manschetten i källans koordinater.
 finger[f[:,:,2]<188]=0
 finger[(y<674)|(x>=394)|((x>=330)&(y>991))]=0
 _,labels,stats,_=cv.connectedComponentsWithStats(np.uint8(finger))
 finger=(labels==1+stats[1:,4].argmax()).astype('f')
 poses=[
 [980,1023,1039,1041,1035,1026,1010,991,976],
 [980,1015,1028,1037,1032,1023,1007,993,976],
 [980,994,1016,1024,1027,1018,1008,989,971],
 [980,988,1005,1010,1012,1012,1004,987,970],
 [978,987,991,996,997,997,996,988,972],
 [975,984,987,987,984,981,979,967,945],
 [973,980,982,980,974,967,960,946,914],
 [972,978,979,974,966,957,944,930,897],
 [971,978,978,971,958,949,935,915,884],
 [970,976,976,967,957,938,923,906,873],
 [969,975,974,966,951,931,913,892,862],
 [969,975,974,966,951,929,909,885,859]]
 line=np.interp(np.arange(648),[80,100,120,140,160,180,200,220,232],poses[min(k//2,11)])
 # Använd endast tyget på ärmsidan av bröstsömmen.
 sleeve_x=np.minimum(198,151+.173*(y-700))
 top=np.array([919,913,904,891,875,861,845,827,810,797,789,783])[min(k//2,11)]
 cuff_x=[225,225,225,229,229,229,230,232,231,228,224,220][min(k//2,11)]
 right=np.maximum(sleeve_x,np.minimum(cuff_x,184+np.sqrt(np.maximum(0,51**2-(y-top-51)**2)))*(y>=top))
 arm=(x<np.where(y>=top+40,cuff_x,right))&(y<line)
 arm=np.maximum(arm.astype('f'),finger)
 alpha=alpha*smooth(arm,.83)*clamp((y-643)/48)
 dx,dy=track(min(k,22))
 yy,xx=np.mgrid[:1380,:648].astype('f')
 # Håll handen stel. Lägg förlängningen i den blå överärmen.
 join=888-min(k*3,59)
 sy=np.interp(yy,[0,680,join+dy,1380+dy],[0,680,join,1380]).astype('f')
 sx=xx-dx*clamp((sy-680)/(join-680))
 def mapped(z):return cv.remap(z,sx.astype('f'),sy,cv.INTER_LINEAR)
 moving=mapped(f); ma=mapped(alpha)
 va=cv.copyMakeBorder(a,0,228,0,0,cv.BORDER_CONSTANT)
 vv=cv.copyMakeBorder(v,0,228,0,0,cv.BORDER_CONSTANT)
 # Frilägg den stilla motstående handen. Ersätt vilande ärmen med jackans tyg.
 va[(yy>=941)&(xx<324)]=0
 va[(yy>710)&(xx<np.minimum(125,119+.15*(yy-710)))]=0
 # Håll en ren inre jeanskant när armbågen lämnar kroppen.
 vv[898:941,176:235]=cv.resize(v[809:852,198:244],(59,43))
 va[(yy>770)&(yy<941)&(xx>=125)&(xx<=155)]=1.
 vv[856:941,125:190]=cv.resize(v[792:856,193:242],(65,85))
 vv[856:941,182:194]=cv.resize(v[804:864,173:185],(12,85))
 vv=blend(vv,moving,ma)
 va+=ma*(1-va)
 front=mapped(finger)*ma
 vv=figurton.polished(vv)
 mask=np.zeros_like(grain)
 figurton.cover(mask,va,475,244)
 local=mask[1185:1590,450:1080]
 shade(b[1185:1590,450:1080],local,8,4,8,.64)
 paste(b,vv,475,244,va)
 u=ease((k-7)/14)
 if k<=7:paste(b,asset_cache('cell1dark'),0,0)
 else:
  angle=-46+39*u
  z=ease((k-7)/8)
  obj=device(1,702+73*ease((k-7)/6),1464-531*u,angle,max(.075,abs(np.cos(z*np.pi))),.42+.58*u,'dark' if z<.5 else 'back')
  put(b,obj,.18+.18*np.sin(u*np.pi))
 if k>=5:paste(b,vv,475,244,smooth(front*va,.55))
 return compose(b,mask)

# Klipp 51. Separata halvor, en källruta per filmruta. Långsidan är gångjärnet.
@lru_cache(None)
def oak():
 table=asset_cache('table')[1191:,:,:3]
 return cv.resize(table[:,222:858],(1080,1920),interpolation=cv.INTER_CUBIC)
def hands(k):
 b=oak().copy()
 mask=np.zeros_like(grain)
 z=1080/636
 for j,impact,offset in [(0,27,23),(1,12,18)]:
  age=k-impact
  source_frame=k+offset
  raw=get('51-Tva-hander.mp4',source_frame)[:,640*j:640*(j+1)]
  f,a=keyed(raw.copy())
  f=figurton.polished(cv.transform(f,np.float32([[.92,0,0,1],[0,.91,0,0],[0,0,.96,2]])))
  # Skärmljuset försvinner precis när glaset vänds ner.
  u=ease((age+11)/11)
  th=np.pi*u
  nx,ny=(.37,.929) if not j else (-.43,.903)
  angle=68.3 if not j else -64.5
  bx,by=((378,1436),(702,1464))[j]
  px,py=(bx-222)*z,894+(by-1436)*z
  shift=53*z*(1-np.cos(th))
  obj=device(j,px+nx*shift,py+ny*shift,angle,max(.065,abs(np.cos(th))),1,'lit' if u<.43 else 'dark' if u<.5 else 'back',z)
  rgb,aa,ox,oy=obj
  # Dölj inga delar när ett utsnitt sträcker sig utanför bild.
  canvas=cv.copyMakeBorder(b,0,0,320,320,cv.BORDER_REPLICATE)
  put(canvas,(rgb,aa,ox+320,oy),np.sin(th)*.94)
  b=canvas[:,320:-320].copy()
  # Landmärken i respektive halva. Följ tumgreppet fram till släpp.
  points=([(23,262,449),(28,313,447),(34,327,442),(46,335,446),(50,344,452)]
           if not j else [(18,238,445),(23,222,445),(27,215,444),(30,214,445)])
  ti,tx,ty=zip(*points)
  ix,iy=np.interp(source_frame,ti,tx),np.interp(source_frame,ti,ty)
  scale=1.16
  retreat=ease((age-1)/10)
  gx=px+nx*shift+(-26 if j else 26)+(-1 if not j else 1)*39*retreat
  gy=py+ny*shift-24+3*np.sin(th)-82*retreat
  # Förläng ärmarnas överkant ut ur bilden längs samma söm.
  yy,xx=np.mgrid[:1170,:1080].astype('f')
  sy=(yy-gy)/scale+iy
  sx=(xx-gx)/scale+ix+np.maximum(-sy,0)*(.28 if not j else -.44)
  # Fortsätt väven utan att upprepa den yttre konturen.
  ext=sy<0
  sy=np.where(ext,np.abs(np.mod(sy+36,72)-36),sy).astype('f')
  sx+=np.where(ext,sy*(.28 if not j else -.44),0)
  hand=cv.remap(f,sx.astype('f'),sy,cv.INTER_CUBIC)
  alpha=cv.remap(a,sx.astype('f'),sy,cv.INTER_LINEAR)
  shade(b[:1170],alpha,7+7*np.sin(th),5,12+21*np.sin(th),.63)
  paste(b,hand,0,0,alpha)
  figurton.cover(mask,alpha,0,0)
 return finish(b,mask=mask)

if __name__=='__main__':
 if demo:
  for name,fn,frames in [('a',pickup,[0,5,7,10,12,15,18,22,32,91]),('b',hands,[0,6,10,12,15,20,23,26,27,39])]:
   imgs=[cv.resize(fn(k),(234,416),interpolation=cv.INTER_AREA) for k in frames]
   cv.imwrite(str(temp/(name+'.jpg')),np.vstack([np.hstack(imgs[:5]),np.hstack(imgs[5:])]),[1,96])
 else:
  master=episode/'ljus-003/003-Lista.mp4'
  for name,fn,start,count,pre,post in [('17-Okej',pickup,1182,92,28,30),('51-Svaren',hands,3190,40,54,78)]:
   cap=cv.VideoCapture(str(master))
   cap.set(1,start-pre)
   ff=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-s','1080x1920','-pix_fmt','bgr24','-r','24','-i','-','-ss',str((start-pre)/24),'-t',str((count+pre+post)/24),'-i',str(master),'-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','veryfast','-crf','14','-c:a','aac','-b:a','256k','-movflags','+faststart',str(here003/(name+'.mp4'))],stdin=subprocess.PIPE)
   for k in range(-pre,count+post):
    ok,img=cap.read()
    assert ok
    if 0<=k<count:img=fn(k)
    ff.stdin.write(img.tobytes())
   ff.stdin.close()
   assert ff.wait()==0
   cap.release()
