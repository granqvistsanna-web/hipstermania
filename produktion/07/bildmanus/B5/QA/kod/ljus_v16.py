"""Regi 5. Rörligt ljus under taket. Ändra aldrig pos, profil, text eller ansiktsrytm."""
from gata_v15a import *
def addlight(pic,light,color):
 # Reflekterande matta ytor har färg även som ljusast. Låt filmens ursprungliga
 # ton stå kvar i djupa skuggor, begränsa höga nivåer i hår och kind.
 q=pic.astype('f')*(1/255.)
 e=np.float32(light)[:,:,None]*(np.float32(color)/255.)
 response=(1-q)*np.minimum(.27+q*1.5,1.08)
 pic[:]=byte(pic.astype('f')+255*response*e)
def platform(p,j):
 # Den bortre delen av blickfältet fångar fönsterljus och lyktornas kant.
 # Ljus från höger, kvar på andra sidan om vagnen. Lägg själva vagnen sist.
 if j<5:return
 x,z,g,lamps=geometry(j)
 win=Y[1030:1467].astype('f')
 u=X[:,318:820].astype('f')
 x0=lamps[0]-103*z
 y0=1343+43*ease((j-7)/15.)
 intensity=ease((j-4)/21.)
 above=gaussian((win-y0)/175)*gaussian((u-x0)/209)
 ground=gaussian((win-1392+.15*(u-700))/31)*gaussian((u-(x0-67))/167)
 pane=gaussian((win-1259)/111)*gaussian((u+.07*(win-1201)-(x0-105))/63)
 light=(.69*above+.69*ground+.38*pane)*intensity
 light*=ease((u-323)/56)*ease((818-u)/33)*ease((win-1032)/53)*ease((1465-win)/30)
 addlight(p[1030:1467,318:820],light,[21,63,100])
@lru_cache(1)
def shape():
 ink=cv.imread(str(v.space/'figur13.png'),0)
 alpha=ink.astype('f')/255.
 facing=np.zeros((H,W),'f')
 for dx,dy,weight in [(7,-1,.21),(21,-3,.29),(49,-8,.29),(120,-17,.21)]:
  occluded=cv.warpAffine(alpha,np.float32([[1,0,-dx],[0,1,-dy]]),(W,H),flags=cv.INTER_LINEAR)
  facing+=weight*alpha*cv.GaussianBlur(1.-occluded,(15,15),3.7)
 u=X.astype('f')
 y=Y.astype('f')
 # B5:s båda originalglas. Skydda själva bågen, ögonlock och pupill.
 a=((u-377)/43.)**2+((y-1090)/43.)**2
 b=((u-486)/38.)**2+((y-1073)/40.)**2
 lenses=ease((1-np.minimum(a,b))/.16)
 return alpha,facing,lenses
def canopy(p,j):
 # Mjuk spegling i glaset bakom dem. Låt de två varma fönsterkanterna
 # försvinna åt vänster medan glansen på axeln hinner avta.
 if j>=39:return
 alpha,facing,lenses=shape()
 t=float(sat(j/39))
 depth=1.-(1-t)**1.43
 center=1063.-1455.*depth
 q=(X.astype('f')-center)+.11*(Y.astype('f')-1088)
 amp=(1.-ease((j-17)/21.))*(.67+.33*ease((j+3)/8))
 vertical=gaussian((Y.astype('f')-1031)/436)*ease((Y.astype('f')-467)/184)
 soft=gaussian(q/389.)
 twin=.22*gaussian((q+71)/36)+.18*gaussian((q-78)/44)
 pane=amp*vertical*(1-alpha)*(.55*soft+twin)
 light=amp*vertical*gaussian((q+14)/342)
 edge=light*(.31*alpha+1.01*facing)
 broad=light*alpha*.15
 addlight(p,pane+edge+broad,[26,68,106])
 # I glasögonens välvning blir rörelsen mindre, och kortare än i rutan.
 # Mjuk kant på båda. Ingen blekning av de mörka pupillerna.
 if 4<=j<=25:
  ux=X[:,285:552].astype('f');uy=Y[996:1162].astype('f')
  d=(ux-435)+.365*(uy-1087)+19*(j-13)
  streak=(.29*gaussian(d/14)+.13*gaussian((d+22)/5))*lenses[996:1162,285:552]
  rim=p[996:1162,285:552]
  weight=ease((rim[:,:,2].astype('f')-128)/57)
  addlight(rim,weight*streak,[107,141,163])
def scene(n,k,t):
 assert n==13 and 2939<=k<3012
 if k<2966:return weather(arrival(k,platform),k,t)
 # Basbilden i 13 har redan fått originalets korta halsskugga.
 p=v.still(13).copy()
 sp4.faces(p,13,k)
 canopy(p,k-2966)
 return v.weather(p,13,k,t)
def proof(tag):
 for k in (2954,2962,2965,2966,2971,2975,2980,2983,2987,2997,3005):
  n,t=cue(k)
  pic=scene(n,k,t);ref=globals()['scene0'](n,k,t)
  if k>=2966:assert not np.any(cv.absdiff(pic[:440],ref[:440]))
  d=cv.absdiff(pic,ref)
  print(k,round(cv.mean(d)[2],2),d[:,:,2].max(),cv.boundingRect(np.uint8(d[:,:,2]>11)),flush=True)
  cv.imwrite(str(out('kontroll/'+tag+'-%04d.png'%k)),pic)
def scene0(n,k,t):
 if k<2966:return weather(arrival(k),k,t)
 return a.scene(n,k,t)
def write(ver):
 for i,lo,hi in [(11,2939,2966),(12,2966,3012)]:
  render('prov/%s/%02d.mp4'%(ver,i),lo,hi,scene,15)
if __name__=='__main__':
 if 'prov' in sys.argv:proof('strimma')
 else:write('v16')
