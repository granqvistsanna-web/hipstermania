import os
os.environ['VERSION']='B2'
from bygg import *
outdoor=os.environ.get('VADER')
pic=np.zeros((1920,1080,4),'uint8') if outdoor else load('exterior')[:,:,:3].copy()
mask=np.zeros((1920,1080),'f')
def place(src,x,y,z):
 im=scale(src,round(src.shape[1]*z),round(src.shape[0]*z))
 X,Y=round(x),round(y)
 a=im[:,:,3].astype('f')/255
 part=mask[Y:Y+len(a),X:X+a.shape[1]];part[:]+=a*(1-part)
 over(pic,im,X,Y)
# Två befintliga Ingridposer möts under jackan utan nyritade kläder.
I=actor(13 if os.getenv('ANKOMST') else 1,False)[0];legs=paper('Ingrid-gest-ficka',627,1254)
E=actor(14,True)[0]
# Ange huvuden i samma skala och med samma höjdskillnad som i tvåbilden.
s=.396
legs=scale(legs[1390:],round(legs.shape[1]*1.2),legs.shape[0]-1390)
legs[:,:,:3]=byte(legs[:,:,:3]*(.88+.12*sat(np.arange(len(legs))[:,None,None]/400)))
place(legs,587-301*s*1.065*1.2,1253-(1192-695)*s*1.065,1.065*s/2)
I[1810:1880,:,3]=byte(I[1810:1880,:,3]*np.linspace(1,0,70)[:,None])
place(I[:1880],574-207*.89*s,834-220*.89*s,.89*s/2)
if os.environ.get('SPEL'):
 pic=proportions(pic,[904,1036,1080,1203],[904,1057,1101,1203])
if b5:
 if not os.getenv('ANKOMST'):place(load('glod1')[:,830:],574-(507-415)*s,834-724*s,s/2)
 pic=cv.warpAffine(pic,cv.getRotationMatrix2D((586,1253),0,SIZE),(1080,1920),flags=cv.INTER_CUBIC)
place(E,492-537*.73*s,1254-1598*.73*s,.73*s/2)
if not b5 and not os.getenv('ANKOMST'):place(load('glod1')[:,830:],574-(507-415)*s,834-724*s,s/2)
place(load('glod14')[:,:508],492-309*s,1254-(1598-206)*.73*s-767*s,s/2)
if outdoor:
 cv.imwrite("prov/kur/par.png" if b5 else "prov/par.png",pic)
 sys.exit()
else:over(pic,load('regnute'))
y,x=np.ogrid[:1920,:1080]
vign=np.float32(1-.15*((x-539)/540)**2-.22*((y-883)/971)**2)
grain=np.random.default_rng(42).standard_normal(mask.shape,dtype='f')*4.9
papertex=(grain+cv.GaussianBlur(grain,(0,0),2)*3)*(1-mask)
pic=byte(pic.astype('f')*vign[:,:,None]+papertex[:,:,None])
cv.imwrite(str(outdir/'00.jpg'),pic,[cv.IMWRITE_JPEG_QUALITY,97])
cv.imwrite('prov/ute.jpg',scale(pic,540,960))
