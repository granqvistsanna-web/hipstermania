from pathlib import Path
import cv2,json,sys,numpy as np,subprocess
root=Path(sys.argv[1])
gate='.agents/skills/rig-hero/scripts/gate.mjs'
for id in sys.argv[2:]:
 for clip in ['wave','point','peace']:
  w=root/id/clip
  def get(f):return cv2.imread(str(w/'frames'/f'{f}.png'),-1)
  def diff(a,b):
   mask=(a[:,:,3]>0)|(b[:,:,3]>0)
   return np.abs(a[mask,:3].astype(float)-b[mask,:3]).mean()
  m=json.load(open(w/'capture.json'))
  holes=[];areas=[];right=[];initial=get(0)
  for i in range(73):
   a=get(i)
   assert np.array_equal(a[870:],initial[870:])
   mask=(a[:,:,3]<128).astype('uint8')
   right.append(int(np.where(mask==0)[1].max()-235))
   cv2.floodFill(mask,None,(0,0),0)
   _,_,stats,_=cv2.connectedComponentsWithStats(mask,connectivity=4)
   areas.extend([(int(q[4]),i,q.tolist()) for q in stats[1:]])
  worst=max(areas,default=(0,0,[]))
  print(id,clip,'max extent',max(right),worst,flush=True)
  m['holes']={'maxAreaPx':worst[0]}
  m['seam']={'meanAbsDiff':diff(initial,get(72))}
  m['reachPx']=right
  for negative in [False,True]:
   folder=w/'negative' if negative else w
   folder.mkdir(exist_ok=True)
   if negative:m['seam']={'meanAbsDiff':diff(initial,get('broken'))}
   json.dump(m,open(folder/'metrics.json','w'),indent=2)
   res=subprocess.run(['node',gate,str(folder/'metrics.json'),'--kind','move'],capture_output=True,text=True)
   if negative: assert res.returncode==1 and 'seamMeanAbsDiff' in res.stdout+res.stderr
   else:print(res.stdout or res.stderr)
