"""Mät rörelsen i APNG, jämför den punktvis mot motsvarande monterade
ProRes-lager på samma PNG. Läs färg från sRGB-bilden, Rec.709 från filmen."""
import cv2 as cv,numpy as np,subprocess as sp,json
from pathlib import Path
from montage_v21 import QA
folder=QA/'prov/Karaktar-v03'
head=folder/'Ansiktslager-24fps.mov'
full=folder/'Studenten-loop.png'
raw=QA/'prov/Studenten-ny-v01/Sociologistudenten-utan-ansikte.png'
def decode(path):
 args=['ffmpeg','-v','error','-xerror','-threads','2','-i',str(path),'-an','-filter_threads','1']
 if path==head:args+=['-vf','scale=in_color_matrix=bt709:in_range=tv:out_range=pc']
 args+=['-fps_mode','passthrough','-pix_fmt','bgra','-f','rawvideo','-']
 p=sp.Popen(args,stdout=sp.PIPE)
 while True:
  d=p.stdout.read(1190*1322*4)
  if not d:break
  yield np.frombuffer(d,'uint8').reshape((1322,1190,4))
 p.stdout.close();assert p.wait()==0
def check():
 src=cv.imread(str(raw),-1)
 assert src.shape==(1322,1190,4)
 assert np.min(src[321:475,460:630,3])>248
 z=np.s_[186:620,324:760];data=[]
 outer=np.zeros((1322,1190),'uint8')
 inside=np.zeros_like(outer)
 seq=decode(full);layer=decode(head)
 for k in range(84):
  f,g=next(seq),next(layer)
  if not k:first=f.copy();begin=g.copy()
  assert np.max(g[:140,:,3])==0 and np.max(g[680:,:,3])==0
  cv.bitwise_or(outer,cv.absdiff(g[:,:,3],begin[:,:,3]),outer)
  cv.bitwise_or(inside,cv.cvtColor(cv.absdiff(first,f),cv.COLOR_BGRA2GRAY),inside)
  m=g[z][:,:,3:4].astype('f')/255.
  model=src[z][:,:,:3].astype('f')*(1.-m)+g[z][:,:,:3].astype('f')*m
  measured=f[z][:,:,:3].astype('f')
  err=np.abs(model-measured)[m[:,:,0]>.4]
  data.append([k,round(float(np.mean(err)),3),round(float(np.percentile(err,99)),3),round(float(np.max(err)),3),int(np.sum(m>.9))])
 assert next(seq,None) is None and next(layer,None) is None
 assert np.array_equal(f,first)
 x,y,w,h=cv.boundingRect(inside)
 assert x>=450 and x+w<694 and y>=260 and y+h<=540 and h>150 and w>100
 assert max(r[1] for r in data)<2.5
 print('84 rutor för båda lagren, rörelse',cv.boundingRect(inside),cv.boundingRect(outer),'fel',np.amax(data,0))
 np.savetxt(QA/'kontroll/student-alfa-v24.csv',np.array(data),fmt=['%d','%.3f','%.3f','%.3f','%d'],delimiter=',',header='ruta,snitt_RGB,p99,max,alfa',comments='')
if __name__=='__main__':check()

