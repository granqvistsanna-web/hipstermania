"""Kontinuerlig tagning A 9–68. Rör den tecknade skallen som ett styvt stycke.
Nosen mäter riktning, halsbandets mitt mäter läge. Tassarna går direkt genom
från tagningen. Koppel och reflexer läggs efteråt i gata-v01.cjs.
"""
from underlag_hund_v01 import *
import math
H0,W0=600,491
TY,TX=np.ogrid[:H0,:W0]
loc=folder/'hund'
G=np.load(QA/'kontroll/spar-A-v01.npz')
P=G['original']
A=G['A']
S=.59635
M=np.float32([[S,0,P[9]-S*A[9,9]],[0,S,P[3]-S*A[9,3]]])
def ang(row):
 x,y=row[4:6]-row[9:11]
 return np.arctan2(y,x)
@lru_cache(1)
def head():
 src=cv.imread(str(folder/'hund.png'),-1)[1050:1650,450:].copy()
 y=TY-(296+.193*(TX-274)-.0012*(TX-274)**2)
 r,g=src[:,:,2],src[:,:,1]
 # Allt över det röda bandet är huvud. Behåll öron, nos, tecknat öga, polisonger.
 chin=1-ease((y+5)/8)
 chin=np.minimum(chin,1-ease((178.-g.astype('f'))/72)*ease((y+24)/8))
 src[:,:,3]=byte(src[:,:,3]*chin)
 return cv.cvtColor(src,cv.COLOR_RGBA2mRGBA)
def build(j,raw):
 q=A[j]
 m=M.copy()
 cn=m@np.float32([q[9],q[10],1])
 shift=float(ang(q)-ang(A[9]))
 co,si=math.cos(shift),math.sin(shift)
 rot=np.float32([[co,-si],[si,co]])
 # Följ det riktiga lyftet med stadig vinkel, aldrig med förvrängd nos.
 d=(m@np.float32([q[4],q[5],1]))-(cn+rot@(P[4:6]-P[9:11]))
 pos=cn+.48*d
 T=np.column_stack([rot,pos-rot@P[9:11]]).astype('f')
 h=cv.warpAffine(head(),T,(W0,H0),flags=cv.INTER_CUBIC)
 # Städad greenscreen i premultiplicerat ljus. Trimma i den rörliga pälskanten.
 body=cv.warpAffine(a.key(raw),m,(W0,H0),flags=cv.INTER_AREA)
 y=TY-cn[1]-.196*(TX-cn[0])
 body[:,:,3]=byte(body[:,:,3]*ease((y+33)/13))
 body=cv.cvtColor(body,cv.COLOR_RGBA2mRGBA)
 final=cv.cvtColor(byte(h+body*(1-h[:,:,3:4].astype('f')/255)),cv.COLOR_mRGBA2RGBA)
 # Färgspillet tas endast i halvtonen.
 red=final[:,:,2].astype('f')
 final[:,:,1]=byte(np.minimum(final[:,:,1],red*.88+5.))
 # Infästningen ligger på bandets vänstra tredjedel, 38 originalpixlar åt vänster.
 point=cn+np.float32([-38,-4])+np.float32([450,1050])
 nose=T@np.float32([*P[4:6],1])
 return final,[float(point[0]),float(point[1]),float(nose[0]),float(nose[1]),shift*180/math.pi]
def main():
 loc.mkdir(exist_ok=True)
 lines=[];ymax=[]
 for j,raw in a.read('A'):
  if j not in range(9,69):continue
  outimg,values=build(j,raw)
  yy,xx=np.nonzero(outimg[:,:,3]>150)
  feet=yy.max()
  assert abs(feet-P[3])<=1
  ymax.append(int(feet))
  lines.append(dict(id=j-9,j=j,x=values[0],y=values[1],nose=values[2:4],deg=values[-1],tass=int(feet)))
  assert cv.imwrite(str(out(loc/f'h{j-9}.png')),outimg)
 out(loc/'linje.json').write_text(json.dumps(lines,indent=2))
 assert [r['j'] for r in lines]==list(range(9,69))
 print('Pälsens nederkant',min(ymax),max(ymax))
 for k in (0,20,30,50,59):print(lines[k])
if __name__=='__main__':main()
