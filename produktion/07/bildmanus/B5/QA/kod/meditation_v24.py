"""Morgon på mattan vid 01:33,458. Samma färgrymd, figurinställning
och typografi som i kuren. Lås huvud och kropp. Endast ansiktets öppna
ytor har egna spår. Kontrollera alla alfagränser innan bilden beskärs."""
from film import *
import page_v19 as hair
P=QA/'prov/Meditation-v04';DIAL=QA/'prov/Meditation-v03';BASE=QA/'prov/Meditation-v02'
FIRST,END=2243,2287
RECT=np.s_[618:856,360:624]
STATES=json.loads((P/'Blick.json').read_text())
assert STATES['rate']==24 and STATES['range']==[0,44] and STATES['face']==[360,618,264,238] and STATES['body']=='locked'
assert [s['k'] for s in STATES['track']]==list(range(44))
assert all(0<=s[p]<=1 for s in STATES['track'] for p in ['down','open','brow','smile'])
xx=np.float32(X);yy=np.float32(Y)
def read(q): 
 im=cv.imread(str(q),-1)
 assert im is not None, q
 return im
def reduce(q,w,h):
 layer=cv.cvtColor(read(q),cv.COLOR_RGBA2mRGBA)
 z=cv.resize(layer,(w,h),interpolation=cv.INTER_AREA)
 return cv.cvtColor(z,cv.COLOR_mRGBA2RGBA)
def cloud(x,y,w,h):
 return np.exp(-((xx-x)/w)**2-((yy-y)/h)**2)
@lru_cache(1)
def paper():
 rng=np.random.default_rng(411223)
 m=rng.standard_normal((1920,1080),dtype='f')
 f=cv.resize(rng.standard_normal((86,51),dtype='f'),(1080,1920),interpolation=cv.INTER_CUBIC)
 # Platsen har långa pappersfibrer. Figuralfan får egen matt struktur.
 room=m*3.48+cv.GaussianBlur(m,(0,0),1.32)*10.25+cv.GaussianBlur(m,(0,0),4.4)*24.+f*1.49
 n=rng.standard_normal((1920,1080),dtype='f')
 u=cv.resize(rng.standard_normal((142,90),dtype='f'),(1080,1920),interpolation=cv.INTER_CUBIC)
 figure=n*1.96+cv.GaussianBlur(n,(0,0),1.2)*5.74+cv.GaussianBlur(n,(0,0),4.4)*12.6+u*1.18
 return room,figure*.69  # Förlagan har eget korn även efter nedskalning.
@lru_cache(1)
def room():
 q=read(BASE/'Rummet.png')[:,:,:3]
 q=cv.resize(q,(1080,1920),interpolation=cv.INTER_AREA)
 # Skärpan faller svagt mot fönstret och väggen. Trycket på affischen
 # ska förbli läsbart och palettbladens sågtandade kanter ska synas.
 d=cv.GaussianBlur(q,(0,0),2.24)
 near=np.float32(np.maximum(.39*cloud(920,563,213,303),ease((yy-852.)/516.)))
 q=cv.blendLinear(cv.GaussianBlur(q,(0,0),.78),d,near,1.-near)
 # Kuddens skugga mot mattan, fötter mot kudden, varmt fönster från vänster.
 q=q.astype('f')
 contact=cloud(532,1490,322,67)*.31+cloud(515,1448,374,102)*.195
 contact+=cloud(562,1638,359,23)*.42+cloud(826,1500,96,46)*.26
 q*=1.-np.minimum(.78,contact)[:,:,None]
 q+=cloud(425,1562,550,107)[:,:,None]*np.float32([5.5,12.,16.8])
 q+=cloud(115,471,408,564)[:,:,None]*np.float32([2.2,9.,17.])
 edge=1.-.103*((xx-509.)/533.)**2-.045*((yy-975.)/961.)**2
 edge-=.14*ease((yy-1670.)/287.)+.13*ease((430.-yy)/361.)
 q*=edge[:,:,None]
 return q
@lru_cache(3)
def objects(i):
 base=room().copy()
 if i>=0:
  icon=reduce(DIAL/f'Tid-{i}.png',376,196)
  rect=np.s_[1569:1765,85:461]
  a0=icon[:,:,3].astype('f')/255.
  base[rect]=(1.-a0[:,:,None])*base[rect]+icon[:,:,:3].astype('f')*a0[:,:,None]
 return byte(base+paper()[0][:,:,None])
@lru_cache(1)
def student():
 layer=reduce(P/'Studenten.png',W,H)
 alf=layer[:,:,3]
 assert cv.connectedComponents(np.uint8(alf>128))[0]==2
 x,y,w,h=cv.boundingRect(alf)
 assert x>=22 and x+w<=W-22 and y>=384 and y+h<=1565
 # Ett tunt, varmt kantljus ovanför kurvan på axel, kind och hand.
 mask=alf.astype('f')/255.
 left=cv.warpAffine(mask,np.float32([[1,0,9],[0,1,7]]),(W,H))
 soft=cv.GaussianBlur(left,(19,19),3.3)
 rim=(1-soft)*mask*ease((825.-xx)/685.)*.26
 lighting=.974-.057*ease((xx-462.)/574.)-.087*ease((yy-1210.)/389.)
 warmth=cloud(298,792,486,575)*np.float32(.042)
 print('Hela figuren',x,y,w,h,'Rörelseområde',STATES['face'],flush=True)
 return layer,lighting,rim,warmth
def polish(q,lamp,glint,lit,noise):
 v0=q.astype('f')*lamp[:,:,None]
 v0+=lit[:,:,None]*(np.float32([135.,194.,255.])-v0)
 v0+=glint[:,:,None]*(np.float32([88.,166.,255.])-v0)
 return byte(v0+noise[:,:,None])
@lru_cache(3)
def fixed(i):
 layer,l,r,w=student()
 bg=objects(i).copy()
 layer=layer.copy()
 layer[:,:,:3]=polish(layer[:,:,:3],l,r,w,paper()[1])
 over(bg,layer)
 return bg
@lru_cache(44)
def expression(j):
 layer,l,r,w=student()
 q=layer[RECT].copy()
 m=reduce(P/'Ansikten'/('M-%02d.png'%j),264,238)
 assert not np.any((m[:,:,3]>0)&(q[:,:,3]<250))
 over(q,m)
 body=polish(q[:,:,:3],l[RECT],r[RECT],w[RECT],paper()[1][RECT])
 return body,m[:,:,3]
def picture(j,i):
 assert 0<=j<44
 q=fixed(i).copy()
 sub,mask=expression(j)
 dst=q[RECT]
 dst[mask>0]=sub[mask>0]
 return q
def tilted(j,t,mode='glimt'):
 p=picture(j if mode!='still' else 0,0 if j<20 else 1)
 # Vertikal placering i själva klippet. 47 bildpunkter mellan rubrik och hårknut.
 p=cv.copyMakeBorder(p[:-40],40,0,0,0,cv.BORDER_REFLECT_101)
 if t is not None:p[:440]=cv.blendLinear(t[0],p[:440],t[1],t[2])
 return p
def sample(tag):
 wide=[];narrow=[]
 for j in [0,14,16,19,24,32,34,41]:
  q=tilted(j,cue(FIRST+j)[1])
  wide.append(cv.resize(q,(261,464),interpolation=cv.INTER_AREA))
  narrow.append(q[608:950,351:636])
  if j in [0,24]:cv.imwrite(str(out('kontroll/'+tag+'-%02d.jpg'%j)),q,[cv.IMWRITE_JPEG_QUALITY,97])
 for a0,name in [(wide,'-hel.jpg'),(narrow,'-min.jpg')]:
  cv.imwrite(str(out('kontroll/'+tag+name)),np.vstack([np.hstack(a0[j:j+4]) for j in [0,4]]),[cv.IMWRITE_JPEG_QUALITY,97])
def anime(ver):
 folder=QA/'prov'/ver
 folder.mkdir(exist_ok=True,parents=True)
 cv.imwrite(str(checkpath(folder/'Sociologistudenten.png')),picture(0,1))
 def single(n,k,t):
  return picture(max(0,min(43,k-19)),1)
 # 3,5 sekunder med handtag. Varje originalpixel utanför ansiktet är låst.
 render(folder/'Sociologistudenten-ansikte.mp4',0,84,single,13)
 pics=[picture(j,1) for j in [0,43]]
 assert np.array_equal(*pics)
 mask=np.zeros((H,W),np.uint8)
 for j in range(1,44):
  q=picture(j,1)
  mask|=cv.cvtColor(cv.absdiff(q,pics[0]),cv.COLOR_BGR2GRAY)
 x,y,w,h=cv.boundingRect(mask)
 assert x>=360 and y>=618 and x+w<=624 and y+h<=856 and w>124 and h>80
 print('Rörelse före komprimering',x,y,w,h)
def make(ver):
 hair.register()
 a.plan[10]=[('B3',END,0,95)]
 a.staged.cache_clear()
 def scene(n,k,t):
  if k<END:return tilted(k-FIRST,t)
  return hair.e.scene(n,k,t)
 render(f'prov/{ver}/09.mp4',FIRST,2473,scene,15,extra=('-force_key_frames','expr:eq(n,44)'))
if __name__=='__main__':
 op=sys.argv[1]
 if op=='prov':sample(sys.argv[2])
 elif op=='ansikte':anime(sys.argv[2])
 else:make(op)

