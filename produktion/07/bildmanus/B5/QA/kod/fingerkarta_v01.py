from grepp_v05 import *
def views():
 # I hela källrutan. Utsnitt från exakt samma greppunkt för alla efterföljande rutor.
 _,_,m,_,raw=source()
 a0=v0=0
 wide,high,S=150,135,3
 anchor=[]
 cells=[]
 for k in range(499,521):
  xc,yc=map(round,HAND[k-499,:2])
  x,y=xc-50,yc-30
  anchor.append([k,x,y])
  chunk=raw[k-486][y:y+high,x:x+wide]
  b0,g,r=cv.split(chunk.astype('f'))
  key=np.float32(ease((g-np.maximum(r,b0)-36)/76))
  clean=byte(chunk*(1-key[:,:,None])+np.float32([46,32,55])*key[:,:,None])
  pic=cv.resize(clean,(wide*S,high*S),interpolation=cv.INTER_CUBIC)
  base=pic.copy()
  for i in range(0,wide,10):cv.line(base,(i*S,0),(i*S,high*S),(247,235,229),1,cv.LINE_AA)
  for j in range(0,high,10):cv.line(base,(0,j*S),(wide*S,j*S),(240,233,202),1,cv.LINE_AA)
  pic=cv.addWeighted(pic,.65,base,.35,0)
  for i in range(0,wide,20):cv.putText(pic,str(i),(i*S+1,12),cv.FONT_HERSHEY_SIMPLEX,.39,(230,238,240),1,cv.LINE_AA)
  for j in range(20,high,20):cv.putText(pic,str(j),(1,j*S+3),cv.FONT_HERSHEY_SIMPLEX,.39,(230,238,240),1,cv.LINE_AA)
  cv.circle(pic,(50*S,30*S),5,(183,226,228),1,cv.LINE_AA)
  cv.putText(pic,str(k),(15,high*S-10),cv.FONT_HERSHEY_SIMPLEX,.71,(253,240,240),2,cv.LINE_AA)
  cells.append(pic)
 for s in range(0,len(cells),6):
  sel=cells[s:s+6]
  while len(sel)<6:sel.append(np.zeros_like(pic))
  z=np.vstack([np.hstack(sel[:3]),np.hstack(sel[3:])])
  cv.imwrite(str(out('kontroll/knogar-%03d.jpg'%(499+s))),z,[cv.IMWRITE_JPEG_QUALITY,96])
 out('kontroll/knogar-v01.json').write_text(json.dumps(anchor))
if __name__=='__main__':views()
