"""Skapa 002:s alfakanaler till omtag 2. Inget ingrepp i originaltagningarna.

Kantslätning görs i tagningens koordinater, före kamerarörelse. Ändra bara
täckningen i en tunn remsa. Hudens, tygets och hårets tryckstruktur ligger kvar.
"""
from pathlib import Path
import cv2, numpy as np, json, os, sys, subprocess, zlib
cv2.setNumThreads(1)
root=Path(__file__).resolve().parent
cache=Path(os.environ['D'])
src=cache/'flow'
dest=cache/'lager'
dest.mkdir(exist_ok=True)
tracks=json.loads((cache/'tracks.json').read_text())['tracks']
def emit(folder,i,array):
    folder.mkdir(exist_ok=True)
    (folder/str(i)).write_bytes(zlib.compress(np.ascontiguousarray(array),1))

def contour(a,sigma=1.64):
    # 50-procentsisolinjen i den kontinuerliga alfakanalen. Smalare detaljer
    # som cigaretter och fingrar behöver en mindre radie än stora färgfält.
    blur=cv2.GaussianBlur(a,(0,0),sigma)
    narrow=cv2.GaussianBlur(a,(0,0),.88)
    keep=cv2.erode(cv2.dilate(a,np.ones((3,3),np.uint8)),np.ones((3,3),np.uint8))
    w=np.clip((np.abs(blur.astype('f')-narrow)-21)/31,0,1)
    w=np.maximum(w,(np.abs(keep.astype('f')-blur)>135)*.94)
    level=(blur.astype('f')-126)*sigma*1.52
    edge=(narrow.astype('f')-127)*1.24
    return np.clip(128+level+(edge-level)*w,0,255).astype('uint8')
def feather(f,alpha):
    # Extend only colours, never alpha. Prevent black / green fringes.
    a=f[:,:,3]
    fringe=(alpha>0)&(a<145)
    fill=cv2.GaussianBlur(cv2.multiply(f[:,:,:3].astype('f'),cv2.merge([a,a,a]).astype('f')),(5,5),1.08)
    norm=cv2.GaussianBlur(a.astype('f'),(5,5),1.08)
    f[:,:,:3][fringe]=np.clip(fill[fringe]/np.maximum(.01,norm[fringe,None]),0,255)
    f[:,:,3]=alpha
def portrait(k,j,frame):
    # Filtrera överkonturen utan att ändra texturen eller huvudets bana.
    hi,wi=frame.shape[:2]
    h=540 if wi==720 else hi
    f=frame[:h]
    alpha=contour(f[:,:,3],2.08 if k in ('F07','F06') else 1.91)
    feather(f,alpha)
    if k in ('Emma-bloss','Emma-paket','F05','F10','Emma-lutning'):
        # Den tecknade halsen sluter tätt mot polokragen. Skydda handen,
        # luggen och den ursprungliga silhuetten när Emma lutar sig framåt.
        if k!='Emma-lutning' or j<22:
            for y in range(430,454):
                x0=round(269-.526*(y-429))
                x1=round(344-.28*(y-429))
                f[y,234:x0,3]=0
                f[y,x1:359,3]=0
    if k not in ('F01','Ingrid-rokpaus','F03','Ingrid-mobil','F07'):return
    if k=='F07':return
    tj=(j if j<37 else max(36,j-17)) if k=='F03' else j
    fx,fy,rot,scale=tracks[k][min(tj,len(tracks[k])-1)]
    # Framtill ligger luggen på ett eget lager framför ögonen.
    # Lossa spetsarna från den ursprungliga färgnyckeln. Lämna öra,
    # kind och händer i fred. Plocka inte bort cigaretten framför håret.
    mask=np.zeros(f.shape[:2],dtype='uint8')
    C=cv2.getRotationMatrix2D((300,278),-rot,scale)
    C[:,2]+=(2*fx-300,2*fy-278)
    poly=[(82,-6),(264,-6),(264,153),(240,167),(229,138),(220,135),(210,139),(185,101),
          (164,76),(151,86),(122,116),(116,139),(115,153),(121,179),(126,199),
          (118,207),(112,207),(109,192),(86,170)]
    p=cv2.transform(np.array([np.array(poly,dtype='f')*2]),C)[0].round().astype('int32')
    cv2.fillPoly(mask,[p],255)
    r,g,b,a=np.moveaxis(f.astype('int16'),2,0)
    # I den yttre delen av huvudet finns bara hår, transparenta pixlar
    # och vid ett tillfälle en cigarett framför kinden.
    hair=((r>123)&(g-b>42)&(g>.602*r)&(b<149))
    hair=cv2.morphologyEx(hair.astype('uint8'),cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))
    shoulder=(mask>128)&(hair>0)
    # Låt den inre hårfärgen möta ansiktet. Endast lösa toppar tas bort.
    zone=np.zeros_like(mask)
    q=[(83,-8),(277,-8),(276,165),(239,165),(231,129),(222,104),(218,88),
       (148,80),(120,107),(111,135),(113,161),(118,178),(124,205),(100,207),(73,167)]
    cv2.fillPoly(zone,[cv2.transform(np.array([np.array(q,dtype='f')*2]),C)[0].round().astype('int32')],255)
    erase=(zone>0)&(shoulder|((a<220)&(b<153)))
    # Hårkanten vid himlen har även några avtonade pixlar ur färgnyckeln.
    outer=np.zeros_like(zone)
    u=[(79,20),(121,6),(200,1),(255,25),(260,112),(233,103),(226,82),
       (161,72),(120,103),(93,110)]
    cv2.fillPoly(outer,[cv2.transform(np.array([np.array(u,dtype='f')*2]),C)[0].round().astype('int32')],255)
    erase|=(outer>0)
    if k=='F03':
        tt=np.arange(h)[:,None]
        erase&=~((tt>326)&(b>135)&(r>163)&(g>162))
    # Ersätt smala rester av den gamla luggen över halsen med färgen
    # närmast till vänster om slingan. Halsens ytterkontur ligger kvar.
    strand=np.zeros_like(mask)
    strand_c=[(186,159),(202,159),(203,198),(199,241),(188,241),(190,207)]
    cv2.fillPoly(strand,[cv2.transform(np.array([np.array(strand_c,dtype='f')*2]),C)[0].round().astype('int32')],255)
    gold=(r>156)&(g-b>41)&(g>.632*r)&(b<149)&(a>8)&(strand>0)
    gold=cv2.dilate(gold.astype('uint8'),np.ones((3,3),'uint8'))>0
    Y,X=np.where(gold)
    f[Y,X,:3]=f[Y,X-19,:3]
    # Ta bort färgnyckelns ojämna små öglor. Örsnibb och ringar ritas
    # i ansiktslagrets koordinater, oberoende av kamerans avstånd.
    e=np.zeros_like(mask)
    ep=[(209,166),(216,161),(221,158),(224,154),(235,154),(237,178),(210,181)]
    cv2.fillPoly(e,[cv2.transform(np.array([np.array(ep,dtype='f')*2]),C)[0].round().astype('int32')],255)
    erase|=e>0
    f[erase,3]=0
def hall():
    # F12 skapades i 720p med grön bakgrund. Beräkna alfavärdet ur
    # färgöverskottet och dra av reflekterat grönt vid ullens kant.
    folder=dest/'F12'
    with subprocess.Popen(['ffmpeg','-nostdin','-v','error','-threads','2','-i',root/'hallen-flow'/'F12-Hallen.mp4','-filter_threads','1','-an','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE) as p:
        for i in range(96):
            im=np.frombuffer(p.stdout.read(720*1280*3),np.uint8).reshape((1280,720,3))
            r,g,b=np.moveaxis(im.astype('f'),2,0)
            spill=g-np.maximum(r,b)
            matte=np.clip((spill-13)/201,0,1)
            a=contour(np.round(255*(1-matte)).astype('uint8'),1.03)
            # Mjuk övergång vid fingrarna, ingen grön linje vid mössan.
            band=cv2.dilate(matte,np.ones((5,5),'uint8'))>0.04
            g[band]=np.minimum(g[band],np.maximum(r,b)[band]*.909+1.6)
            f=cv2.merge([r,g,b,a.astype('f')]).astype('uint8')
            feather(f,a)
            emit(folder,i,f)
        assert not p.stdout.read(1) and p.wait()==0
    print('F12',len(list(folder.iterdir())),'rutor',flush=True)
def instagram():
    # Oändrade referenser. Endast ordmärket och den nedre menyremsan
    # läses sedan ut av projektorn i instagram.js.
    for key,src,w,h in [('IgMeny','02-Menyn.png',500,719),('IgOrd','03-Logotyp.png',447,447)]:
        raw=subprocess.check_output(['ffmpeg','-nostdin','-v','error','-i',root/'instagram-2014'/src,
                                     '-f','rawvideo','-pix_fmt','rgba','-'])
        assert len(raw)==w*h*4
        emit(dest/key,0,np.frombuffer(raw,'uint8'))
def photo():
    data=subprocess.check_output(['ffmpeg','-nostdin','-v','error','-i',root/'sparvagn'/'Pa-elvan.png','-f','rawvideo','-pix_fmt','rgba','-'])
    assert len(data)==1254**2*4
    emit(dest/'Elvan',0,np.frombuffer(data,'uint8'))
if __name__=='__main__':
    args=set(sys.argv[1:])
    if not args or 'Elvan' in args:photo()
    if not args or 'Instagram' in args:instagram()
    if not args or 'F12' in args:hall()
    for k in ['Emma-bloss','F01','Ingrid-rokpaus','F03','F07','Ingrid-mobil','Emma-paket','Emma-lutning','F05','F10','F04','F06','F09','F02','F11','F08']:
        if args and k not in args:continue
        w=1280 if k in ('F02','F04','F06','F09','F11') else 720
        for i in range(96):
            img=np.frombuffer(zlib.decompress((src/k/str(i)).read_bytes()),np.uint8).reshape((-1,w,4)).copy()
            portrait(k,i,img);emit(dest/k,i,img)
        print(k,'klar',flush=True)
