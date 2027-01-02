"""Mät rörelsen i källorna utan att rendera om dem."""
import cv2 as cv
import numpy as np
from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parents[1])
cv.setNumThreads(2)
for k in 'ABCD':
    path=Path(f'tagningar/{k}.mp4')
    if not path.exists():continue
    cap=cv.VideoCapture(str(path))
    samples=[]
    for n in range(96):
        ok,fr=cap.read()
        assert ok
        b,g,r=cv.split(fr.astype('int16'))
        alpha=(g<np.maximum(b,r)+60)
        def right(y):return int(np.nonzero(alpha[y])[0][-1])
        def top(x):return int(np.nonzero(alpha[:,x])[0][0])
        def mean(x,y,w,h,mask=alpha):
            j,i=np.nonzero(mask[y:y+h,x:x+w])
            return round(i.mean()+x),round(j.mean()+y)
        if k=='A':
            coords=[*mean(560,300,155,250,(g<91)&alpha),top(377),right(1037),right(867)]
        elif k=='B':
            coords=[top(244),top(463),*mean(45,291,163,165,(r>155)&alpha),right(816)]
        else:
            coords=[right(922),right(1040),top(392),*(mean(449,308,194,225,(r>165)&(g<195)&alpha) if k=='D' else ())]
        samples.append(coords)
    data=np.array(samples)
    print(k,'start',data[0],'diff',[(i,(data[i]-data[0]).tolist()) for i in range(4,96,4)])
    np.savetxt(f'kontroll/{k}-matning.tsv',data,delimiter='\t',fmt='%d')
