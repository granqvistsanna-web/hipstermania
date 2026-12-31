from compare import *
from exportTempo import paint,dest
def still(file,n):
 a=dec(file,n)
 ok,img=a.read();a.release()
 return img
def stills():
 q=dest(974)
 old=still(src,q)
 after=still(new,q)if Path(new).is_file() and len(sys.argv)>1 else paint(q)
 ref=still('../../../../../002-TikTok-Dela-kort.mp4',288)
 imgs=[old[418:1508,18:956],after[418:1508,18:956],ref[393:1483,0:938]]
 top=Image.new('RGB',(1407,86),'#201827')
 d=ImageDraw.Draw(top)
 for i,label in enumerate(['001   Före','001   Ny version','002   Balkongen']):
  d.text((235+469*i,44),label,anchor='mm',font=ImageFont.truetype('/System/Library/Fonts/HelveticaNeue.ttc',30,index=1),fill='#fff5df' if i==1 else '#fff5df')
 res=np.vstack([cv.cvtColor(np.array(top),cv.COLOR_RGB2BGR),np.hstack([cv.resize(z,(469,545),interpolation=cv.INTER_AREA)for z in imgs])])
 cv.imwrite('tempo/Ljus-001-002.jpg',res,[cv.IMWRITE_JPEG_QUALITY,96])
if __name__=='__main__':stills()
