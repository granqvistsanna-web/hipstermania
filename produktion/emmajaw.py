"""Find Emma's jaw/neck junction on unshaded BGR frames. No timeline or episode IDs."""
from pathlib import Path
from typing import NamedTuple

import cv2 as cv
import numpy as np


class Jaw(NamedTuple):
    x: float
    y: float
    width: float  # signed for reversed poses
    tilt: float   # radians
    strength: float


# Green-channel appearance of the glasses, fringe and chin at 10 px per unit.
# Two occlusion examples compete with open necks to veto hand/shoulder poses.
with np.load(Path(__file__).with_name('ljus')/'emma.npz', allow_pickle=False) as data:
    BASE = data['features']
MODELS = np.vstack([BASE, BASE[:, :, ::-1]])
# Tilt, neck width relative to the reference scale. Zero means already covered.
POSES = [(0,1), (0,1), (-.49,1.22), (.42,1), (0,1),
         (0,1.2), (0,1.2), (.19,1.2), (0,0), (.28,0)]
assert BASE.shape == (len(POSES),49,61)
SMALL = [cv.resize(q,(25,20),interpolation=cv.INTER_AREA) for q in MODELS]
# Mirrored neutral poses suffice to locate a reversed head for registration.
SEARCH = (*range(len(BASE)),len(BASE),len(BASE)+1)


def candidates(green):
    # The origin in each 61 x 49 template is the jaw corner (30, 41).
    base = max(1., max(green.shape)/344)
    found = {}
    for step in range(15):
        a = base*1.173**step
        if min(green.shape)/a < 18:
            break
        d = cv.resize(green,None,fx=1/a,fy=1/a,interpolation=cv.INTER_AREA)
        d = cv.copyMakeBorder(d,1,1,6,6,cv.BORDER_REPLICATE)
        for i in SEARCH:
            scores = cv.matchTemplate(d,SMALL[i],cv.TM_CCOEFF_NORMED)
            _,score,_,(x,y) = cv.minMaxLoc(scores)
            if score > max(.73, found.get(i,(0,))[0]):
                found[i] = (score,(x+6.5)*a-.5,(y+15.95)*a-.5,4.1*a,i)
    return sorted(found.values(),reverse=True)[:3]


def glasses(image):
    # Compare fine lines in the upper face independently of the large
    # silhouette. A hand, jacket or Ingrid's hair can have a similar outline.
    image = image.astype('f')
    edges = cv.GaussianBlur(image,(3,3),.65)-cv.GaussianBlur(image,(11,11),2)
    return edges[5:29,8:53]


RIMS = [glasses(face) for face in MODELS]


def register(green, x, y, radius, index):
    # Refine translation, scale and rotation jointly on the original pixels.
    m = np.float32([[radius/10,0,x-radius*3],[0,radius/10,y-4.1*radius]])
    crop = cv.warpAffine(green,m,(61,49),flags=cv.WARP_INVERSE_MAP|cv.INTER_LINEAR,
                         borderMode=cv.BORDER_REPLICATE)
    warp = np.eye(2,3,dtype='f')
    try:
        score,warp = cv.findTransformECC(MODELS[index],crop,warp,cv.MOTION_AFFINE,
            (cv.TERM_CRITERIA_EPS|cv.TERM_CRITERIA_COUNT,15,.0005),None,5)
    except cv.error:  # no convergence on a cut or flat background
        return None
    if not np.isfinite(warp).all() or not score >= .81:
        return None
    u,v = warp @ np.float32([30,41,1])
    mat = warp[:,:2]
    scales = np.linalg.svd(mat,compute_uv=False)
    if min(scales)<.75 or max(scales)>1.3 or abs(u-30)>6 or abs(v-41)>6:
        return None
    aligned = cv.warpAffine(crop,warp,(61,49),flags=cv.WARP_INVERSE_MAP|cv.INTER_LINEAR,
                            borderMode=cv.BORDER_REPLICATE)
    rims = glasses(aligned)
    contrast = rims.std()
    likeness = cv.matchTemplate(rims,RIMS[index],cv.TM_CCOEFF_NORMED)[0,0]
    if contrast < 7 or likeness < .32 or (score < .84 and contrast < 12):
        return None
    angle = np.arctan2(mat[1,0]-mat[0,1],mat[0,0]+mat[1,1])
    x += (u-30)*radius/10
    y += (v-41)*radius/10
    return float(x),float(y),float(radius*scales.mean()),index,float(angle),score


def peak(values,k):
    if k==0 or k==len(values)-1:
        return 0
    a,b,c = values[k-1:k+2]
    return float(.5*(a-c)/(a-2*b+c-1e-8))


def corner(image, x, y, radius, side, tilt):
    # The bright cheek continues into the neck. Only the quadrant under
    # the chin and outside the neck should be dark.
    half = round(.4*radius)+2
    dx,dy = np.meshgrid(np.arange(-half,half+1)*side,np.arange(-half,half+1))
    c,s = np.cos(tilt),np.sin(tilt)
    u,v = dx*c+dy*s,-dx*s+dy*c
    shape = np.float32(1-np.clip(.5+(u+.28*v)/1.9,0,1)*np.clip(.5+(v+.02*u)/1.9,0,1))
    reach = round(radius*(.68 if side<0 else .34))
    x0,y0 = max(0,round(x)-half-reach),max(0,round(y)-half-reach)
    roi = image[y0:round(y)+half+reach+1,x0:round(x)+half+reach+1,2].astype('f')
    if min(roi.shape)<2*half+1:
        return None
    scores = cv.matchTemplate(roi,shape,cv.TM_CCOEFF_NORMED)
    _,score,_,(a,b) = cv.minMaxLoc(scores)
    return x0+half+a+peak(scores[b,:],a), y0+half+b+peak(scores[:,a],b), score


def measure(image, face):
    x,y,r,index,angle,confidence = face
    pose = index % len(BASE)
    tilt,scale = POSES[pose]
    if not scale or (r < 10 and confidence < .92):
        return None
    side = 1 if index<len(BASE) else -1
    tilt += angle*side
    location = corner(image,x,y,r,side,tilt)
    if location is None:
        return None
    u,v,quality = location
    if quality < .77 and confidence < .93:
        return None
    # If a prop clips the corner, rely more on the fit of the glasses.
    weight = np.clip((quality-.8)/.13,0,1)
    covered = False
    if side < 0 and quality > .84:
        weight = 1.
    elif abs(u-x) > .21*r:
        # A red packet may cover the outer edge. A turn reveals more
        # cheek instead, so follow the visible corner in that case.
        patch = cv.getRectSubPix(image[:,:,:3],(3,3),(float(x),float(y+.15*r)))
        # Warm painted skin can be as dark as a prop in green alone.
        # Its red channel stays bright when the head turns.
        if np.mean(patch[:,:,1]) < 105 and np.mean(patch[:,:,2]) < 175:
            covered = True
            weight = 0.
    if abs(v-y)>.18*r and quality>.82:
        weight = 1.
    x,y = x+(u-x)*weight,y+(v-y)*weight
    c,s = np.cos(tilt),np.sin(tilt)
    dy,dx = np.mgrid[-.26:.29:.03,-.57:-.16:.03]
    if covered:
        dx -= .13
    dy += .23*dx+.055*dx*dx
    X,Y = x+(dx*c-dy*s)*r*side,y+(dx*s+dy*c)*r
    sample = cv.remap(image,X.astype('f'),Y.astype('f'),cv.INTER_LINEAR)
    cheek = np.median(sample[:6,:,:3],axis=(0,1))
    # Discard the dark lid or sleeve if it hides only part of the neck.
    neck_pixels = sample[11:,:,:3].reshape(-1,3)
    exposed = neck_pixels[neck_pixels[:,1]>100]
    if len(exposed)<len(neck_pixels)*.32:
        return None
    neck = np.median(exposed,axis=0)
    if neck[2]<150 or neck[2]-neck[1]<26 or cheek[2]<165:
        return None
    # Suppress a second band on painted skin and during the shoulder lean.
    drop = .65*(cheek[2]-neck[2]) + .35*(cheek[1]-neck[1])
    strength = float(np.clip((23-drop)/15,0,1))
    # On a head turn the painted wedge is wider than the fitted corner.
    # Check below the edge as well, including when it crosses the face centre.
    if side < 0:
        chin = cv.getRectSubPix(image[:,:,:3],(3,3),(float(x+.45*r),float(y-.46*r)))
        under = cv.getRectSubPix(image[:,:,:3],(3,3),(float(x+.45*r),float(y+.22*r)))
        if np.mean(under[:,:,2]) > 155 and np.mean(chin[:,:,1:]-under[:,:,1:].astype('f')) > 17:
            return None
        # In a frontal pose the corner can be level with the mouth.
        lip = cv.getRectSubPix(image[:,:,:3],(3,3),(float(x+.45*r),float(y-.1*r)))
        low = cv.getRectSubPix(image[:,:,:3],(3,3),(float(x+.45*r),float(y+.31*r)))
        if np.mean(low[:,:,2]) > 155 and np.mean(lip[:,:,1:]-low[:,:,1:].astype('f')) > 23:
            return None
    if pose in (5,6,7):
        strength *= float(np.clip((.26-tilt)/.16,0,1))
    if strength < .08:
        return None
    return Jaw(float(x),float(y),side*r*scale,tilt*side,strength)


def search(green):
    for _,x,y,r,i in candidates(green):
        face = register(green,x,y,r,i)
        if face is not None:
            return face
    return None


def locate(image):
    """Stateless search, safe for out-of-order frame renders and new shots."""
    face = search(cv.extractChannel(image,1))
    return measure(image,face) if face is not None else None


class Tracker:
    """One instance per ordered stream. Recheck the face on every tracked frame."""

    def __init__(self):
        self.face = self.absent = None

    def locate(self, image):
        green = cv.extractChannel(image,1)
        if self.face is not None:
            # Always refit the original reference. Never extrapolate across a cut.
            face = register(green,*self.face[:4])
            # Keep a confident fit through the gap between upright and
            # tilted references. The corner is measured on this frame.
            if face is not None and face[-1] >= .92 and abs(face[4]) < .23:
                jaw = measure(image,face)
                if jaw is not None:
                    self.face = face
                    return jaw
        # Reuse a negative decision only on visually unchanged frames.
        small = cv.resize(green,(96,96),interpolation=cv.INTER_AREA)
        if self.absent is not None and cv.norm(self.absent, small, cv.NORM_INF)<20:
            return None
        self.face = search(green)
        jaw = measure(image,self.face) if self.face is not None else None
        self.absent = small if jaw is None else None
        if not jaw:
            self.face = None
        return jaw
