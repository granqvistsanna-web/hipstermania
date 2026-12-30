import numpy as np, cv2, json
from pathlib import Path
out={}
for path in Path('../flow-balkongen/klipp').glob('*.mp4'):
 cap=cv2.VideoCapture(str(path))
 points=[]
 e=path.stem.startswith('Emma')
 center=(187,137) if e else (150,139)
 # Track the outline of the face against the hair. Exclude both moving hands.
 while True:
  ok,img=cap.read()
  if not ok:break
  pix=img.astype(np.float32)
  b,g,r=cv2.split(pix)
  mask=np.minimum(np.clip((r-163)/64,0,1),np.clip((r-g-49)/36,0,1)) if e else np.clip((b-93)/32,0,1)*np.clip((r-200)/32,0,1)
  mask=cv2.GaussianBlur(mask,(9,9),2)
  if not points:
   target=mask.copy()
   M=np.eye(2,3,dtype=np.float32)
  if path.stem in ('Emma-lutning','Ingrid-mobil'):
   _,M=cv2.findTransformECC(target[60:175,90:305],mask[60:175,90:305],M,cv2.MOTION_EUCLIDEAN,(3,60,.00001),None,5)
  xy=M@np.array([center[0]-90,center[1]-60,1])+[90,60]
  points.append([*xy,np.arctan2(float(M[1,0]),float(M[0,0]))*180/np.pi])
 cap.release()
 pts=np.round(np.array(points),2)
 print(path.stem,pts[::6].tolist() if np.std(pts[:,0])>.1 else len(pts))
 out[path.stem]=pts.tolist()
Path('huvudspar.json').write_text(json.dumps(out))
