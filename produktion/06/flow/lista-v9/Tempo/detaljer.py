"""Lokala korrigeringar av originalriggarna i 003."""
from functools import lru_cache
import cv2 as cv
import numpy as np
from scipy.interpolate import PchipInterpolator, CubicSpline
from montage import clamp,blend,smooth

def install(f):
 original_face=f.expression
 @lru_cache(None)
 def expression(j,gaze,brow,mouth):
  raw=original_face(j,gaze,brow,mouth)
  if not j:return raw
  if gaze=='down':
   # Frilägg den målade pupillen, fyll under den från andra sidan
   # av samma öga och låt det nedre locket skymma dess underkant.
   raw=raw.copy()
   for x1,x2,mid in [(21,38,75),(96,117,237)]:
    patch=raw[60:80,x1:x2]
    pupil=patch[5:].copy()
    patch[5:]=raw[65:80,mid-np.arange(x1,x2)]
    opacity=clamp((200-pupil[:,:,2].astype('f'))/73)*clamp((patch[1:16,:,1].astype('f')-181)/40)
    patch[1:16,:,:3]=blend(patch[1:16,:,:3],pupil[:,:,:3],opacity)
  a=raw.copy()
  # Flytta isär de två kompletta ögonlagren. Lämna näsrygg och fräknar fria.
  a[:78,:,3]=0
  a[:78,:68]=raw[:78,2:70]
  a[:78,72:152]=cv.resize(raw[:78,70:],(80,78),interpolation=cv.INTER_AREA)
  a[76:135,:12,3]=0
  return a
 f.expression=expression
 f.INGRID[0]+=5
 palm=f.on_palm
 @lru_cache(None)
 def clean():
  v,a=palm()
  a=a.copy()
  # Håll bålens nederkant bakom bordet. Följ den främre ärmen
  # hela vägen ner till stödpunkten, även i skuggans alfamask.
  line=PchipInterpolator([0,202,210,220,230,240,250,260,271,281,300],
                         [941,941,943,956,965.5,973.5,980,984,986.4,986,986])(np.arange(300))
  a[:,:300]=np.minimum(a[:,:300],clamp(.5+(line-np.arange(1152)[:,None])*.62))
  return v,a
 f.on_palm=clean
 # Utgå från samma målade mobilpose utan det gamla rekvisitalagret.
 original=f.reading
 asset=f.asset_cache
 @lru_cache(None)
 def grip():
  v,a=bare
  v=v.copy()
  # Låt telefonen vila några millimeter djupare i handflatan.
  p=asset('emma-held')
  m=cv.getRotationMatrix2D((75,120),1.6,.956)
  m[:,2]+=[9,7]
  p=cv.warpAffine(p,m,(176,260),flags=cv.INTER_CUBIC)
  x0,y0=385,600
  area=v[y0:y0+260,x0:x0+176]
  # En enda kant runt hela handen följer originalets målade kontur.
  # Kontrollpunkterna mättes på ett trefaldigt utsnitt från (360,580).
  path=np.float32([(527,374),(472,312),(402,272),(339,263),(286,270),
   (269,285),(271,300),(292,310),(345,310),(390,320),(422,340),
   (387,333),(324,324),(256,332),(235,345),(234,363),(255,374),
   (309,371),(334,378),(309,381),(265,386),(243,398),(245,415),
   (259,424),(293,426),(279,433),(265,443),(271,458),(304,472),
   (353,486),(384,510),(393,545),(389,619),(390,631),(446,650),
   (519,639),(532,575),(527,374)])
  t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(path,axis=0),axis=1))]
  edge=CubicSpline(t,path,bc_type='periodic')(np.linspace(0,t[-1],700))
  mask=np.zeros((260*6,176*6),'uint8')
  cv.fillPoly(mask,[np.int32((edge-[75,60])*2)],255)
  fg=smooth(cv.resize(mask,(176,260),interpolation=cv.INTER_AREA).astype('f')/255,.52)
  hand=area.copy()
  contact=cv.dilate(area,np.ones((3,3),'uint8'))
  hand=blend(hand,contact,clamp((1-fg)*2))
  # Neutralisera grön reflex precis i vecket mellan pek- och långfingret.
  cv.line(hand,(113,92),(119,96),(92,100,221),2,cv.LINE_AA)
  cv.line(hand,(112,92),(120,97),(85,81,197),1,cv.LINE_AA)
  alpha=p[:,:,3].astype('f')/255
  shadow=smooth(np.roll(alpha,(6,3),(0,1)),4)*.36*(1-fg)
  area[:]=blend(area,np.full_like(area,[32,10,26]),shadow)
  shade=(.21*smooth(np.roll(fg,(5,0),(0,1)),4)+
         .23*smooth(np.roll(fg,(1,-1),(0,1)),1.6))
  case=np.uint8(p[:,:,:3]*(1-shade[:,:,None]))
  area[:]=blend(area,blend(case,hand,fg),alpha)
  return v,f.include(a,p,x0,y0)
 def blank(name):
  p=asset(name)
  return np.zeros_like(p) if name=='emma-held' else p
 # Det äldre lagret byggs en gång före rendertrådarna.
 f.asset_cache=blank
 try:bare=original()
 finally:f.asset_cache=asset
 f.reading=grip
