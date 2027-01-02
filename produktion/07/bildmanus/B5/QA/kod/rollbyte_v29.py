"""Ingrid tar rollen, Lovisa byter gehör när Emma sagt ja. Inget tidshopp.
   Papperslagren byts i en böjd kant, utanför övergångarna används enbart
   det ena ansiktet. Samma Flow-gest och bildvinklar som i den tysta v24."""
from figur_lovisa_v28 import *
from functools import lru_cache as memo
# En framåtrullande silhuett, övergång från hår till tyg. Den vänder
# under originalblinket. Båda pupillerna ska bytas på samma ruta.
# Den ljusa vänstervristen i E ska också ha hunnit kläs om
# när första textrutan står uppe. Avsluta i den bortre sulan.
ENTER={3013:416,3014:462,3015:484,3016:693,3017:923,3018:1206,3019:1505,3020:1898}
EXIT={3302:1749,3303:1465,3304:1244,3305:760,3306:627,3307:490}
@memo(2)
def phase(tight):
 u=X.astype('f')-(813 if tight else 740)
 q=1.94 if tight else 1.
 # Korta vågor i papperskanten följer mössans och ärmens båge.
 y=Y.astype('f')
 bend=q*(.00135*(u/q)**2+.162*(u/q)+6.5*np.sin((u/q)/23.5))
 angle=(1.-np.minimum(1.,np.abs((y-(885. if tight else 530.))/(97.*q))))
 # Rulla förbi kragen längs de båda axlarna. Vid väskan börjar
 # övergången på den sida som annars skulle ge en lös bit tyg.
 band=ease((y-(1160 if tight else 620))/(166.*q))
 sway=(36.*q*np.cos((u/q+64)/56.)+14.*q*np.sin((y/q+u/q)*.027))
 if not tight:
  bend=bend-264.*ease((u-77.)/66.)*ease((y-716.)/428.)
 return y+bend*(1.-.88*angle)+band*sway
def change(k,old,new,mask):
 tight=k>=3098
 level=(EXIT if tight else ENTER)[k]
 d=level-phase(tight)
 # Silhuetten och de bärande ansiktsdragen hör till samma pappersbit.
 # Infästningen av en fläta får aldrig visa två munnar eller två par ögon.
 if tight:
  assert (d[790:1145,673:973].min()>5 if k<=3304 else d[790:1145,673:973].max()<-5)
 else:
  assert (d[501:626,682:837].max()<-2 if k<=3015 else d[501:626,682:837].min()>1)
 w=ease(.5+d/(5.2 if tight else 3.2))
 pic=cv.blendLinear(new,old,w,1.-w)
 # Bara papprets kant får en kort reflex, aldrig kameran eller Emma.
 inside=(np.abs(d)<(23 if tight else 13))&(mask>70)
 if inside.any():
  df=d[inside]/(1.94 if tight else 1.)
  ink=pic[inside].astype('f')
  fold=np.exp(-((df-2.7)/2.6)**2)[:,None]*.32
  shade=np.exp(-((df+3.4)/6.7)**2)[:,None]*.15
  pic[inside]=byte((1.-fold-shade)*ink+fold*np.float32([174.,205.,241.]))
 return pic
def titles(p,t):
 if t is not None:p[:440]=cv.blendLinear(t[0],p[:440],t[1],t[2])
 return p
def shower(p,n,k,mask):
 # Återställ B5:s delade regnyta inför nästa prov.
 clip=v.control(n)[0];keep=clip.copy()
 try:
  clip[:]=mask
  return gold.weather(p,n,k,None)
 finally:clip[:]=keep
@memo(1)
def still():
 dry,emask,old=backing()
 rh=v.control(15)[0].copy()
 oldspace=cv.dilate(old,np.ones((4,4),'uint8'))
 # Stolpen är utanför bild 15. Regn bara i den nu tomma mörka glipan.
 rh=cv.max(rh,oldspace)
 rh=cv.min(rh,255-cv.dilate(emask,np.ones((3,3),'uint8')))
 return dry,emask,old,rh
def paper14(k,record=None):
 j=k-3012
 dry,mat,cam,shield,emma=mov.setup()
 if k==3012:return text.scene(True)(14,k,None)
 actor=wide(k)
 actor[:,:,3]=cv.multiply(actor[:,:,3],255-emma,scale=1./255.)
 alpha=actor[:,:,3]
 rain=cv.min(shield,255-cv.dilate(alpha,np.ones((3,3),'uint8')))
 new=dry.copy()
 over(new,actor)
 a.playface(new,14,k,True)
 new=shower(new,14,k,rain)
 if record is not None:inspect(k,actor,emma,rain,record)
 if k not in ENTER:return new
 prior,m,track,_,orig=mov.plate(j,mov.source.get(j))
 a.playface(prior,14,k,False,track)
 a.playface(prior,14,k,True)
 prior=shower(prior,14,k,m)
 return change(k,prior,new,cv.max(alpha,orig[:,:,3]))
@memo(10)
def actor15(idstr,k0):
 dry,emma,old,shield=still()
 actor=polish(close(k0))
 actor[:,:,3]=cv.multiply(actor[:,:,3],255-emma,scale=1./255.)
 alpha=actor[:,:,3]
 pic=dry.copy()
 over(pic,actor)
 rain=cv.min(shield,255-cv.dilate(alpha,np.ones((3,3),'uint8')))
 pic=shower(pic,15,3098,rain)
 return pic,alpha,rain
@memo(1)
def firsts():
 index={}
 for k in range(3098,3308):index.setdefault(MIN[str(k)],k)
 return index
def paper15(k,record=None):
 if k>=3308:return gold.roles.scene(15,k,None)
 key=MIN[str(k)]
 base,alpha,rain=actor15(key,firsts()[key])
 dry,emma,old,shield=still()
 if record is not None:still_check(k,base,alpha,rain,emma,record)
 new=base.copy()
 a.playface(new,15,k,True)
 if k not in EXIT:return new
 prior=gold.roles.scene(15,k,None)
 return change(k,prior,new,cv.max(old,alpha))
def scene(n,k,t=None,record=None):
 if k>=3308:return gold.roles.scene(n,k,t)
 if 3020<=k<3062:t=text.title()
 return titles(paper14(k,record) if k<3098 else paper15(k,record),t)
def inspect(k,actor,emma,rain,record):
 j=k-3012;alpha=actor[:,:,3]
 b0,g0,r0=cv.split(actor[:,:,:3].astype('i'))
 outside=np.count_nonzero((rain>3)&(alpha>252))
 bleed=np.count_nonzero((g0>np.maximum(r0,b0)+12)&(alpha>130))
 labels,_,stats,_=cv.connectedComponentsWithStats(np.uint8(alpha>127))
 specks=np.count_nonzero(stats[1:,4]<10)
 wrist=[]
 for hx,hy in mov.HAND[j]:
  u,v0=map(round,point(mov.setup()[2],hx,hy))
  roi=np.s_[v0-9:v0+10,u-9:u+10]
  wrist.append(np.count_nonzero(((r0-b0)>50)[roi]))
 mask=np.count_nonzero((alpha>130)&(emma>130))
 record.append([k,*cv.boundingRect(alpha),int(outside),int(bleed),int(specks),*wrist,int(mask),0])
baseline=None
def still_check(k,pic,alpha,rain,emma,record):
 global baseline
 if baseline is None:baseline=pic.copy()
 region=cv.absdiff(pic,baseline)
 # Täcker alla nio reglage, även den höjda läppen. Ingen annan del får röra sig.
 change=cv.boundingRect(cv.cvtColor(region,cv.COLOR_BGR2GRAY))
 region[752:1104,643:1004]=0
 move=cv.countNonZero(cv.cvtColor(region,cv.COLOR_BGR2GRAY))
 outside=np.count_nonzero((rain>3)&(alpha>252))
 mask=np.count_nonzero((alpha>130)&(emma>130))
 record.append([k,*cv.boundingRect(alpha),int(outside),0,0,-1,-1,int(mask),int(move)])
def write(log,path):
 hdr='ruta,x,y,b,h,regn,gronspill,sma_delar,hud_v,hud_h,over_Emma,rorelse_utanfor_min'
 out(path).write_text(hdr+'\n'+''.join(','.join(map(str,row))+'\n' for row in log))
 x=np.array(log)
 print(len(log),np.min(x,axis=0),np.max(x,axis=0),flush=True)
def sample(name):
 logs=[]
 for prefix,steps,rect,width in [
  ('in',[3012,3013,3014,3015,3016,3017,3018,3019,3020,3021,3022,3042],np.s_[328:1360,460:1060],232),
  ('ut',[3300,3301,3302,3303,3304,3305,3306,3307,3308,3309,3319,3322],np.s_[414:1698,493:1080],238)]:
  cells=[]
  for k in steps:
   n,t=cue(k)
   p=scene(n,k,t,logs)
   if k in [3015,3016,3019,3042,3304,3305,3307,3309]:
    cv.imwrite(str(out('kontroll/'+name+'-'+str(k)+'.jpg')),p,[cv.IMWRITE_JPEG_QUALITY,96])
   q=p[rect];h,w=q.shape[:2]
   cells.append(cv.resize(q,(width,round(width*h/w)),interpolation=cv.INTER_AREA))
  photo=np.vstack([np.hstack(cells[i:i+4]) for i in [0,4,8]])
  cv.imwrite(str(out('kontroll/'+name+'-'+prefix+'.jpg')),photo,[cv.IMWRITE_JPEG_QUALITY,97])
  print(prefix,'klar',flush=True)
 write(logs,'kontroll/'+name+'-yta.csv')
def build(v):
 logs=[]
 def render_one(n,k,t):return scene(n,k,t,logs)
 for index in (13,14):
  p=QA/'prov'/v/('%02d.mp4'%index)
  if p.is_file():continue
  start,end=gold.CUTS[index]
  flags=('-force_key_frames','expr:eq(n,210)+eq(n,366)') if index==14 else ()
  render(p,start,end,render_one,14,extra=flags)
  name='kontroll/ytor-L5-'+v+'-%02d.csv'%index
  write(logs,name)
  logs.clear()
if __name__=='__main__':
 activate()
 if sys.argv[1]=='prov':sample(sys.argv[2])
 else:build(sys.argv[1])



