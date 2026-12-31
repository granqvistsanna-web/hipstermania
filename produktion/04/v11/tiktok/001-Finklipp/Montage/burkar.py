"""Två händer kan ligga framför samma burk. Mät i den stora gröna tagningen.
Använd greppets läge, fönster i originalets bildrutor och gemensamt tryck.
"""
import cv2 as cv,numpy as np
from math import sin,cos,radians
# t, x och y vid lockets mitt, lutning. Följ sekundhanden till dess att greppet är övertaget.
B={
 'T39':[
 [(0,481,293,0),(11,481,293,0),(17,485,292,-1),(22,491,292,0),(28,495,291,0),(60,495,292,0),(77,493.8,292,0),(95,493.8,292,0)],
 [(0,419,294,0),(8,419,294,0),(9,420,293,-1),(10,425,291,-1),(11,429,290,-2),(12,437,288,-3),(13,445,286,-5),(14,455,284,-6),(15,466,280,-8),(16,480,278,-10),(17,492,276,-11),(18,506,274,-10),(19,521,274,-9),(21,543,276,-7),(24,578,288,-4),(27,596,295,0),(30,598,296,1),(39,597,297,1),(45,601,302,0),(55,600,302,0),(60,601,302,0),(61,604,302,0),(62,617,305,0),(63,623,306,0),(64,644,310,0),(65,652,312,0),(66,668,314,-1),(67,676,316,-1),(68,701,319,-2),(69,713,322,-2),(70,736,324,-2),(71,747,325,-2),(72,776,329,-3),(73,785,329,-3),(74,814,330,-3),(75,821,330,-3),(76,835,330,-3),(77,849,329,-3),(78,859,324,-4),(79,864,318,-4),(80,873,312,-3),(81,881,307,-2),(84,894,299,-1),(89,901,294,0),(95,901,294,0)]],
 'T09':[
 [(0,434,301,0),(26,434,301,0),(36,439,301,0),(43,439,301,0),(55,434,301,0),(95,434,301,0)],
 [(0,603,286,0),(25,603,286,0),(27,607,286,1),(30,618,284,4),(31,627,282,4),(33,634,279,5),(36,643,275,4),(37,654,278,3),(39,666,285,1),(41,675,298,1),(43,688,310,1),(45,708,317,0),(47,731,323,0),(49,756,326,0),(51,778,330,1),(53,796,331,1),(55,814,335,1),(57,829,338,0),(59,848,341,0),(61,863,339,0),(65,872,337,0),(95,876,337,0)]],
 'T45':[
 [(0,434,302,0),(11,434,302,0),(15,443,300,0),(18,456,296,0),(21,473,293,0),(24,492,287,1),(27,516,281,2),(30,535,277,3),(33,556,274,3.8),(36,577,271,5),(39,593,269,6.3),(42,605,268,7.2),(45,614,269,8.2),(49,620,270,8.6),(53,620,269,8.6),(57,611,272,8),(60,598,273,6.3),(63,581,275,5),(66,559,279,4.2),(69,535,283,3.2),(72,509,287,1.8),(75,487,293,.8),(78,468,297,0),(87,434,301,0),(95,434,301,0)],
 [(0,876,339,0),(11,876,339,0),(15,868,333,0),(18,855,326,0),(21,838,317,0),(24,815,307,0),(27,794,298,-.4),(30,770,286,-.8),(33,748,279,-1),(36,724,273,-2),(39,705,269,-3.3),(42,690,267,-4.3),(45,680,266,-5.7),(49,673,266,-6),(54,673,266,-6),(57,680,267,-5.3),(60,694,270,-4),(63,713,277,-3),(66,737,284,-2),(69,758,293,-1),(72,785,304,0),(75,810,315,0),(78,834,322,0),(87,876,338,0),(95,876,338,0)]]
}
def original(k,t):
 for n,list_ in enumerate(B[k]):
  a=np.array(list_)
  x,y,r=[np.interp(t,a[:,0],z)for z in a.T[1:]]
  w,h=(56.7,99.) if k=='T39' else (54.4,101.) if k=='T09' else (56.1,102.)
  if k=='T39' and n:
   w=57.8
   h=np.interp(t,[0,8,17,28,58,65,75,83],[99,99,97,102.5,102.5,105,106,100])
  if k=='T09' and n:
   # Dubbelexponerade poser i originalet. Fäst locket vid handen också på den andra rutan.
   xy={21:(603,285),23:(603,285),25:(603,285),27:(606,284),29:(616,282),31:(624,280),33:(632,277),35:(642,274),37:(655,277),39:(665,286),41:(675,298),43:(686,309),45:(708,317),47:(729,323),49:(751,326),51:(773,329),53:(793,332),55:(813,335),57:(830,339),59:(846,341),61:(866,339)}
   if 21<=t<=61:x,y=xy[t if t%2 else t-1]
   w=54.8
   h=np.interp(t,[0,23,36,45,56,62],[96,96,98,103,103,102])
  if k=='T45' and n:
   # Ena kanten av locket träffar den andra först. Håll isär de bredaste delarna.
   h=110.5
   w=57.8
   x+=.84
  yield x,y,w,h,r
def poses(k,t):
 if k=='T09' or k=='T39' and t<50:
  from overlamna import guide
  for n in range(2):yield guide(k,t,n)
 else:yield from original(k,t)

def hands(k,t,z):
 # Avgränsa hud, tecknade veck och ärm. Ingen text från rörelseunderlaget.
 b,g,r=cv.split(z.astype('int16'))
 rgb=((r>169)&(r>g+42)&(g>88)&(b>58)&(g>b-8)&(r<g+137)&(g>r*.476))
 if k in ['T09','T39']:
  # Gul rörelseoskärpa förekommer vid överlämningarna.
  rgb|=(r>169)&(r>g+30)&(g>100)&(g>b-15)&(g>b+11)&(r<g+112)&(b>77)
 def main(mask,minsize):
  mask=cv.morphologyEx(mask.astype('uint8'),cv.MORPH_CLOSE,cv.getStructuringElement(cv.MORPH_ELLIPSE,(6,6)))
  n,labels,stat,pts=cv.connectedComponentsWithStats(mask)
  keep=stat[:,4]>minsize;keep[0]=False
  return np.take(keep,labels).astype('uint8')
 m=main(rgb,125 if k!='T45' else 300)
 if k=='T39':
  # Främre röda ärmen döljer underdelen på Emmas bakre burk.
  sleeve=main((r>58)&(r>g*1.93)&(g<66)&(b<87)&(r<164),3000)
  sleeve[:334]=0;m|=sleeve
 m=cv.morphologyEx(m,cv.MORPH_CLOSE,cv.getStructuringElement(cv.MORPH_ELLIPSE,(9,9)))
 m=cv.dilate(m,cv.getStructuringElement(cv.MORPH_ELLIPSE,(3,3)))
 return cv.GaussianBlur(m.astype('float32'),(5,5),.9)
def draw(im,k,t,scale,dx,dy,z,stamp,which=None):
 s=scale*.5
 m=hands(k,t,z)
 if k in ('T39','T09') and t<90:
  for x,y,w,h,r in poses(k,t):
   left,top=round(x),round(y)
   # Den röda logotypen får aldrig ingå i fingermasken.
   m[top-9:top+27,left-21:left+21]=0
  from overlamna import ingrid,times,I
  _,i=times(k,t)
  f=ingrid(i)[1][:,-I[0]:]
  m[:,:f.shape[1]]=np.maximum(m[:,:f.shape[1]],f)
 M=np.float32([[s,0,dx],[0,s,dy]])
 m=cv.warpAffine(m,M,(im.shape[1],im.shape[0]))
 for n,(x,y,w,h,a)in enumerate(poses(k,t)):
  if which is not None and n!=which:continue
  if k=='T39' and n and t==95 and scale>4.5:continue
  stamp(im,'slots',dx+s*x,dy+s*y,w*s,h*s,a,m)
