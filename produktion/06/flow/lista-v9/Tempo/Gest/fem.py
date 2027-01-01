"""Sammanhängande tvåbild. Behåll Ingrids sittande kropp och yttre hand."""
from functools import lru_cache
import cv2 as cv
import numpy as np
import bygg as b
from bygg import f,blend,smooth,clamp
import bred,ingrid,figurton
from bred import X,Y,ease

face=f.expression
@lru_cache(None)
def expression(j,gaze,brow,mouth):
    if not j or mouth!='smile':return face(j,gaze,brow,mouth)
    art=face(j,gaze,brow,mouth).copy()
    # Behåll läpparnas fyllighet när Ingrid ler. Följ originalets målade
    # munbåge, med samma mitt som i vilomunnen och en mörk läpplinje.
    lip=art[144:169,54:110].copy()
    art[139:,:,3]=0
    a=lip[:,:,3].astype('f')/255
    body=cv.dilate(a,cv.getStructuringElement(cv.MORPH_ELLIPSE,(3,7)))
    body=smooth(body,.74)
    lip[:,:,:3]=blend(np.full_like(lip[:,:,:3],(116,89,211)),
                      np.full_like(lip[:,:,:3],(84,39,155)),a*.91)
    lip[:,:,3]=np.rint(255*np.maximum(a,body*.94))
    art[141:166,48:104]=lip
    return art
f.expression=expression

# Övre kropp och huvud följs åt. Rotera runt midjan och behåll
# bordskontakten under den bortre underarmen.
@lru_cache(12)
def seated(api,k,g,h,m):
    v,a=ingrid.sitting(k,g,h,m)
    return api.light_layer(figurton.polished(v),a,1),a

def bodies(n,unused,api):
    k=min(78,int(b.pos[n])-2967)
    v,a,skin=bred.shot(k)
    dx,dy,_,_=bred.motion(k).astype("f")
    # Emma. Samma start- och slutpose som vid bordet, med en kort
    # tyngdförskjutning genom handflatornas kontakt.
    em,alpha=api.painted(0,b.cast,0,False,*f.act(n,0))
    amount=ease((870-Y)/366)
    xx=X+35-amount*dx
    yy=Y+72-amount*dy
    head=cv.remap(em,xx,yy,cv.INTER_CUBIC)
    al=cv.remap(alpha,xx,yy,cv.INTER_LINEAR)
    upper=clamp((565-X)/10)*clamp((564-Y)/21)*(1-skin)
    outer=np.where(Y>=869,(X<354).astype('f'),ease((325-X)/52))
    gate=np.maximum(outer,upper)
    if k>=68:gate=np.maximum(gate,clamp((540-X)/10)*ease((Y-750)/78))
    v=blend(v,head,gate)
    a=a*(1-gate)+al*gate

    # Fortsätt på samma sittande tagning tills den inre handen lyfts.
    # Håll kvar den sista fria posen under hela gesten.
    pose=max(28,55-k)
    still,alpha=seated(api,pose,*f.act(n,1))
    u=ease((k-28)/12)*ease((70-k)/15)
    angle=np.float32(np.deg2rad(1.42*u))
    w=ease((992-X)/123)*ease((930-Y)/147)
    xx=X-475+w*((X-805)*(np.cos(angle)-1)+(Y-851)*np.sin(angle))
    yy=Y+72+w*((Y-851)*(np.cos(angle)-1)-(X-805)*np.sin(angle))
    still=cv.remap(still,xx,yy,cv.INTER_CUBIC)
    alpha=cv.remap(alpha,xx,yy,cv.INTER_LINEAR)
    if 29<=k<68:
        # Frilägg den främre ärmen längs axelsömmen. Jackans slag,
        # fickor och båda axlarna är samma lager före och efter gesten.
        # Följ överarmens ytterkant från axeln till armbågen. Ärmen
        # i tvåbilden börjar längre in mot kroppen än i sittposen.
        # Låt den möta sittposen ovanför uppviket, utan att flytta handen.
        shift=np.float32(np.interp(k,[29,32,34,35,36,60,62,63,65,67],
                                  [31,27,17,10,0,0,8,24,32,33]))
        if shift>0:
            limit=np.float32(np.interp(k,[29,32,35,62,63,65,67],
                                       [842,755,684,670,700,797,833]))
            factor=ease((limit-Y)/(limit-612))*ease((X-538)/43)*ease((655-X)/52)
            factor*=ease((Y-502)/62)
            # Frilagda händer behåller sin egen geometri även framför armen.
            factor*=1-smooth(cv.dilate(skin,np.ones((25,25),'uint8')),5)
            mx=X+shift*factor
            v=cv.remap(v,mx,Y,cv.INTER_CUBIC)
            a=cv.remap(a,mx,Y,cv.INTER_LINEAR)
        seam=np.minimum(675,601+.30*(Y-598))
        weight=ease((Y-565)/76)*ease((seam-X)/12)
        # Lägg endast manschett och fingrar över fickan. Avgränsa
        # mot den ljusa fickkanten, som annars får dubbla sömmar.
        B,G,R=cv.split(v.astype('f'))
        wrist=clamp((B-86)/34)*clamp((R-98)/36)*clamp((G-85)/28)
        palm=clamp((R-166)/29)*clamp((R-B-48)/25)
        end=653+ease((Y-802)/18)*49
        cuff=wrist*clamp((end-X)/5)*clamp((Y-626)/13)
        front=np.maximum(cuff,skin*clamp((765-X)/15))
        if k in (30,31,32,63,64,65):
            # Den ljusa halvmånen över handleden slutar före fickans kant.
            front=np.maximum(front,wrist*ease((697-X)/12)*ease((Y-718)/15)*ease((792-Y)/12))
        front=smooth(cv.dilate(front,np.ones((7,7),'uint8')),.85)
        weight=np.maximum(weight,front)
        weight=np.maximum(weight,clamp((551-X)/8))
        # Täck stödarmens uppvik där handen lämnar bordet.
        # Ta tyget från jackan precis under fickan, före handlagret.
        sel=(Y>=836)&(Y<869)&(X>=651)&(X<703)
        patch=still[835:868,701:730].copy()
        still[sel]=patch[(Y[sel]-836).astype(int),(X[sel]-651).astype(int)%29]
        alpha[sel]=1
        weight=np.maximum(weight,(Y>=869)*ease((784-X)/19))
        # Låt den blå ärmen behålla sitt bläck när handleden passerar.
        denim=clamp((B-R)/16)*clamp((X-540)/20)*clamp((670-X)/18)*ease((Y-560)/60)
        v[:,:,1]=np.rint(G-np.maximum(0,G-.78*B)*denim).astype('uint8')
    else:
        weight=clamp((542-X)/4)
        weight=np.maximum(weight,skin*clamp((606-X)/9))
    # Neutralisera spill även i fingervecken och före Ingrids ansats.
    hands=skin*ease((Y-502)/42)*ease((787-X)/49)
    B,G,R=cv.split(v.astype('f'))
    excess=np.maximum(0,G-(.33*R+.67*B-7))*hands
    v[:,:,1]=np.clip(np.rint(G-.85*excess),0,255).astype('uint8')
    v[:,:,0]=np.clip(np.rint(B+.27*excess),0,255).astype('uint8')
    # Undvik en kant genom axeln när ärmen är på väg upp.
    keep=ease((X-547)/14)*ease((723-Y)/70)*ease((Y-521)/32)
    weight*=1-keep*clamp(alpha-a)
    # Blanda med respektive figurlagers täckning i den mjuka övergången.
    cover=alpha*(1-weight)+a*weight
    v=blend(still,v,clamp((weight*a)/np.maximum(.0001,cover)))
    a=cover
    a[:35]=0
    return v,a
bred.bodies=bodies
