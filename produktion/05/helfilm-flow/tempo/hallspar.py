"""Mät gästernas rörelse i F12 utan att ändra källklippet eller någon referens."""
from pathlib import Path
import cv2, os, numpy as np, json, zlib
cv2.setNumThreads(1)
D=Path(os.environ['D'])
src=D/'lager/F12-bas'
def img(j):
    raw=zlib.decompress((src/str(j)).read_bytes())
    return np.frombuffer(raw,np.uint8).reshape((1280,720,4))

def profile(A,woman):
    x0,y0=(497,341) if woman else (234,217)
    q=A[y0:y0+92,x0:x0+98,:].astype(int)
    r,g,b,a=np.moveaxis(q,2,0)
    mask=((g<99)&(g>21)&(r>99)&(r<214)&(b<86)&(a>140)).astype(np.uint8)
    cnts=cv2.findContours(mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0]
    pts=max(cnts,key=cv2.contourArea)+np.array([x0,y0],dtype=np.int32)
    assert 605<cv2.contourArea(pts)<832
    m=cv2.moments(pts)
    cx=m['m10']/m['m00']+.5
    cy=m['m01']/m['m00']+.5
    # Följ lutningen när han nickar. De två yttre hörnen har mjuk kant.
    x,y,w,h=cv2.boundingRect(pts)
    assert 34<=w<=47 and 35<=h<=44
    bottom=np.array([pts[pts[:,0,0]==i,0,1].max() for i in range(x+4,x+w-5)])
    angle=np.arctan(np.polyfit(np.arange(len(bottom)),bottom,1)[0])
    # Övre och nedre fästpunkten på kinden ligger på var sin sida om
    # den gamla profilspetsen. Hos henne syns håret, hos honom trapphuset.
    def edge(y):
        row=A[y,x+24:x+79,0 if woman else 3].astype(float)
        cutoff=130 if woman else 127.5
        i=np.flatnonzero(row>cutoff)[-1]
        return x+24+i+.5+(row[i]-cutoff)/(row[i]-row[i+1])
    top,base=round(cy-19),round(cy+24)
    def anchor(s):
        return [np.median([edge(r) for r in range(s-1,s+2)]),s+.5]
    # Behåll konturen vid ögat, även under blinkningen.
    return dict(p=[cx,cy,angle],cheek=anchor(top)+anchor(base),line=cv2.approxPolyDP(pts,1.05,True).reshape((-1,2)).tolist())

# En stel rörelse för hela uppviket. Spåra sömmarna, märkets hörn och
# nederkanten i varje ruta från samma startbild så att felet inte växer.
def lum(A):
    return cv2.cvtColor(A[10:290,60:370,:3],cv2.COLOR_RGB2GRAY)
first=img(0)
a=lum(first)
m=np.zeros_like(a)
cv2.fillPoly(m,[np.int32([(44,160),(103,99),(205,93),(253,134),(263,179),(150,190),(49,213)])],255)
features=cv2.goodFeaturesToTrack(a,110,.003,6,mask=m,blockSize=5)

def beanie(A):
    b=lum(A)
    opt=dict(winSize=(21,21),maxLevel=2,criteria=(3,24,.02))
    v,ok,err=cv2.calcOpticalFlowPyrLK(a,b,features,None,**opt)
    back,valid,_=cv2.calcOpticalFlowPyrLK(b,a,v,None,**opt)
    keep=(ok*valid).ravel().astype(bool)&(err.ravel()<23)&(np.linalg.norm(back-features,axis=2).ravel()<1.7)
    offset=np.array([60.,10.])
    affine,fit=cv2.estimateAffinePartial2D(features[keep,0]+offset,v[keep,0]+offset,
        ransacReprojThreshold=2,refineIters=25)
    assert fit.sum()>15,(keep.sum(),fit.sum())
    # Den nya mössans mitt vid uppviket ligger här i tagningens koordinater.
    center=affine@np.array([211.,182.,1.])
    rot=np.arctan2(affine[1,0],affine[0,0])
    size=np.hypot(*affine[:,0])
    assert abs(rot)<.22 and .93<size<1.07
    return [*center,rot,size]

def build():
    tracks=[]
    for j in range(96):
        A=img(j)
        tracks.append(dict(hat=beanie(A),heads=[profile(A,False),profile(A,True)]))
    # Bryt bort små kompressionsryck. Låt hastiga blickar och nickar vara kvar.
    for n in range(3):
        get=lambda r:r['hat'] if n==2 else r['heads'][n]['p']
        vals=np.array([get(r) for r in tracks])
        for j,row in enumerate(tracks):
            v=vals[j]
            prev=vals[max(j-1,0)]-v
            nxt=vals[min(j+1,len(vals)-1)]-v
            correction=lambda d:d*.215*np.exp(-(np.linalg.norm(d[:2])/1.65)**2)
            v=v+correction(prev)+correction(nxt)
            get(row)[:]=v.round(5).tolist()
    (D/'hallspar.json').write_text(json.dumps(tracks,separators=(',',':')))
    print('F12, 96 rutor med en mössa och två huvudspår')
if __name__=='__main__':build()
