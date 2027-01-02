"""Följ upp de sex grönaste proven i bild 14 i både bearbetat lager och avkodad MP4."""
from rollbyte_v25 import *
import subprocess
def check():
 activate()
 data=[]
 for k in (3065,3070,3075,3077):
  actor=wide(k)
  emma=mov.setup()[4]
  actor[:,:,3]=cv.multiply(actor[:,:,3],255-emma,scale=1./255.)
  blue,green,red,alpha=cv.split(actor.astype('i'))
  area=(green>np.maximum(red,blue)+12)&(alpha>130)
  mat=QA/'prov/v25/Kostymbyxorna-004-v25.mp4'
  raw=subprocess.check_output(['ffmpeg','-v','error','-xerror','-threads','2','-ss',str(k/24),'-i',str(mat),'-frames:v','1','-an','-filter_threads','1','-vf','scale=in_color_matrix=bt709:in_range=tv:out_range=pc,format=rgb24','-f','rawvideo','-'])
  img=np.frombuffer(raw,'uint8').reshape((1920,1080,3))
  for y,x in zip(*np.where(area)):
   r,g,b=map(int,img[y,x])
   data.append([k,x,y,red[y,x],green[y,x],blue[y,x],alpha[y,x],r,g,b,g-max(r,b)])
  print(k,len(data),flush=True)
 assert len(data)==6
 names='ruta,x,y,figur_r,figur_g,figur_b,alfa,film_r,film_g,film_b,gron_overvikt'
 print(names,*data,sep='\n')
 np.savetxt(out('kontroll/oliv-v25.csv'),np.asarray(data),header=names,comments='',fmt='%d',delimiter=',')
if __name__=='__main__':check()
