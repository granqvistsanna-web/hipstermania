from kontroll import dec,QA
from montage import path
import cv2 as cv,numpy as np,sys,json
def test(ver):
 cols={'panel':[976,730,1050,954],'axel':[881,1220,926,1273],'hår':[766,758,841,824],'kindI':[743,1022,769,1059],
 'högerruta':[458,1060,509,1090],'hårE':[258,1037,308,1130],'kindE':[405,1150,428,1165],
 'handE':[102,1285,132,1324],'jackaE':[293,1385,329,1460],'jackaI':[785,1240,828,1333],
 'text':[122,248,873,362]}
 def sample(u,v):
  return [float(np.mean(v[y:y1,x:x1].astype('f')-u[y:y1,x:x1])) for x,y,x1,y1 in cols.values()]
 data=[]
 for i,((_,u,c),(_,v,d)) in enumerate(zip(dec(path('v15a'),2966,3012),dec(path(ver),2966,3012))):
  data.append([i+2966,*sample(u,v)])
 r=np.array(data);name=list(cols)
 for k,x in enumerate(name,1):print(x,'topp vid',int(r[r[:,k].argmax(),0]),round(r[:,k].max(),2),'sista',round(r[-1,k],2))
 np.savetxt(QA/('kontroll/ljus-'+ver+'.csv'),r,fmt='%.3f',delimiter=',',header='bild,'+','.join(name),comments='')
if __name__=='__main__':test(sys.argv[1])
