"""Mät tagning E från Flow, 720p. Matrisen gäller hela pappershuvudet inklusive håret.
   Fasta innermått mot startbilden. Alla siffror i 720 x 1280, före kamerans utsnitt.
"""
from pathlib import Path
import cv2 as cv,numpy as np,sys,json
QA=Path(__file__).resolve().parents[1]
P=QA/'prov/Lovisa-v01'
cv.setNumThreads(3)
calib=np.float32([[.9772918,0,8.175],[0,.9772918,13.933]])
def frames():
 v=cv.VideoCapture(str(P/'E-720p.mp4'))
 assert v.isOpened() and v.get(cv.CAP_PROP_FPS)==24 and v.get(cv.CAP_PROP_FRAME_COUNT)==96
 for j in range(96):
  ok,q=v.read();assert ok
  yield cv.warpAffine(q,calib,(720,1280),borderMode=cv.BORDER_REPLICATE,flags=cv.INTER_CUBIC)
 v.release()
def start():
 return cv.resize(cv.imread(str(P/'E-Ingrid-Flow.png')),(720,1280),interpolation=cv.INTER_AREA)
def alpha(pic):
 b,g,r=cv.split(pic.astype('f'))
 return np.clip((165-(g-np.maximum(r,b)))/139,0,1)
def hair(pic):
 b,g,r=cv.split(pic[:343].astype('f'))
 x=(g-r<36)*(r>151)
 hair=x*(g>r*.764)
 return cv.GaussianBlur(np.float32(113*x+132*hair),(5,5),1.25)
def shirt(pic):
 # Ljusa band på blå jacka ger rotation och rot för väskan. Inga huvuddrag.
 b,g,r=cv.split(pic[:715].astype('f'))
 s=(g<r+52)*(g<b+14)*(b>=r-16)
 return cv.GaussianBlur(np.float32(s*(g+56.*(b-r>=16))),(5,5),1.25)
def cuff(p,y1,y2,x1,x2):
 b,g,r=cv.split(p[y1:y2,x1:x2].astype('i'))
 y,x=np.nonzero((r>=140)&(r>g+26)&(r>b+55))
 assert len(y)>280,len(y)
 return [x.mean()+x1,y.mean()+y1]
def sole(p,l):
 g=alpha(p[1050:])>.5
 y,x=np.nonzero(g[:,:375] if l else g[:,375:])
 return np.float32((x.mean()+(0 if l else 375),1050+y.mean(),1050+max(y)))
def register(prior,img,mat):
 return cv.findTransformECC(prior,img,mat.copy(),cv.MOTION_EUCLIDEAN,(cv.TERM_CRITERIA_COUNT | cv.TERM_CRITERIA_EPS,22,1.e-5),None,5)
def transform(hm,x,y):return np.array(hm)@np.float32([x,y,1])
def smooth(q,s=.84):
 t=np.array(q,'f')
 return cv.GaussianBlur(t.reshape(96,-1),(1,5),s,borderType=cv.BORDER_REPLICATE).reshape(t.shape)
def filterrigid(q,xy):
 m=[]
 for u in q:m.append([*transform(u,*xy),np.arctan2(u[1,0],u[0,0])])
 r=[]
 for x,y,t in smooth(m):
  c=np.cos(t);s=np.sin(t)
  r.append([[c,-s,x-c*xy[0]+s*xy[1]],[s,c,y-s*xy[0]-c*xy[1]]])
 return np.float32(r)
def run():
 p=start();h=hair(p);s=shirt(p)
 hc=np.eye(2,3,dtype='f');sc=hc.copy()
 heads=[];coats=[];feet=[];hands=[];scores=[]
 for j,p in enumerate(frames()):
  r,hc=register(h,hair(p),hc)
  t,sc=register(s,shirt(p),sc)
  heads.append(hc);coats.append(sc)
  feet.append([sole(p,True),sole(p,False)])
  hands.append([cuff(p,550,735,85,294),cuff(p,520,720,325,523)])
  scores.append([r,t])
  if j%8==0 or j==95:
   print(j,np.round([r,t],3),np.round(transform(hc,323,259),1),np.round(np.degrees(np.arctan2(hc[1,0],hc[0,0])),1),np.round(transform(sc,418,314),1),np.round(hands[-1][1],1),np.round(feet[-1][1],1),flush=True)
 a=filterrigid(heads,(358,211));b=filterrigid(coats,(375,418));c=smooth(hands,.74)
 print('minima',np.min(scores,0),'Uppbärande sula',np.ptp(np.array(feet)[:,0],axis=0),'fri tå',np.ptp(np.array(feet)[:,1],axis=0))
 np.savez_compressed(P/'E-matning-v21.npz',head=a,coat=b,hand=c,foot=feet,score=scores)
 lines=['kalla,huvud_x,huvud_y,vinkel,axel_x,axel_y,hand_vx,hand_vy,hand_hx,hand_hy,stod_x,stod_y,stod_mark,ta_x,ta_y,ta_mark,pass_huvud,pass_tröja']
 for j in range(96):
  values=[*transform(a[j],325,194),np.degrees(np.arctan2(a[j,1,0],a[j,0,0])),*transform(b[j],418,314),*c[j].flatten(),*np.array(feet[j]).flatten(),*scores[j]]
  lines.append(str(j)+','+','.join(f'{v:.4f}' for v in values))
 (QA/'kontroll/spar-E-v21.csv').write_text('\n'.join(lines)+'\n')
if __name__=='__main__':run()
