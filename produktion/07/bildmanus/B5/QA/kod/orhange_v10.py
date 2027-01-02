from rutor import *
def check(v):
 coords=np.load(QA/'kallor/v00/matning/D3aff.npy')[:,0]
 u,g=2.3590512,np.float32([-123.22321,379.52283])
 region=np.float32([451,323,1.])
 area=coords@region*u+g
 stats=[]
 for j,im in enumerate(read('prov/'+v+'/08.mp4',range(96))):
  x,y=area[j]
  pix=cv.getRectSubPix(im,(9,8),(float(x),float(y)))
  stats.append([2068+j,*np.mean(pix,axis=(0,1)).round(2).tolist()])
 data=np.float32(stats)
 print(v,'rödkanal',data[:,-1].min(),data[:,-1].max(),'lägst vid',int(data[np.argmin(data[:,-1]),0]))
 return stats
if __name__=='__main__':
 report={v:check(v) for v in ['v07','v10']}
 (QA/'kontroll/orhange-v10.json').write_text(json.dumps(report))

