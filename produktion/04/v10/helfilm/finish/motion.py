"""Find abrupt movement inside shots. Flag unusually large changes for visual review."""
from pathlib import Path
import numpy as np
import json,sys,subprocess as sp
here=Path(__file__).resolve().parent
work=here.parents[4]/'renders/finish10'
N=5377
cuts=[0,96,137,163,182,245,305,329,390,453,477,530,547,572,615,713,736,863,991,1120,1162,1179,1286,1398,
      1466,1524,1615,1662,1761,1792,1864,1946,2013,2084,2188,2302,2405,2456,2480,2526,2535,2611,2626,
      2673,2810,2851,2898,2938,2944,2971,2998,3064,3119,3218,3296,3327,3372,3478,3496,3557,3600,3646,
      3700,3723,3746,3773,3812,3872,3890,3947,3971,4024,4106,4202,4232,4247,4322,4422,4438,4523,4562,
      4618,4652,4689,4712,4733,4763,4800,4849,4873,4962,4994,5081,5120,5156,5255,5365,N]

def analyze(source):
    w,h=144,256
    centers=np.zeros(N,int)
    for a,b,_,pos in json.loads(sp.check_output(['node',here/'kontroll.cjs'])):
        centers[a:b]=round(pos*h/1920)
    diffs=np.zeros(N)
    with sp.Popen(['ffmpeg','-nostdin','-v','error','-xerror','-threads','3','-i',source,
                   '-an','-vf',f'scale={w}:{h}:flags=fast_bilinear','-pix_fmt','gray','-f','rawvideo','-'],stdout=sp.PIPE) as p:
        for i in range(N):
            px=np.frombuffer(p.stdout.read(w*h),np.uint8).reshape(h,w).astype('int16')
            if i:
                d=np.abs(px-last)
                for y in centers[i-1:i+1]:
                    if y:d[y-18:y+18]=0
                diffs[i]=np.maximum(d-8,0).mean()
            last=px
        assert p.wait()==0
    report(source,diffs)

def report(source,diffs):
    events=[]
    for a,b in zip(cuts,cuts[1:]):
        for i in range(a+1,b):
            window=diffs[max(a+1,i-5):min(i+6,b)]
            events.append((diffs[i]**1.5/(np.median(window)+.35),i))
    print('Local motion outliers (frame, change)')
    print(' '.join(f'{i}={diffs[i]:.2f}' for _,i in sorted(events,reverse=True)[:30]))
    low=np.diff(np.r_[0,(diffs<.018).astype(int),0])
    print('Holds of 10+ frames',[(int(i),int(j-i)) for i,j in zip(np.flatnonzero(low>0),np.flatnonzero(low<0)) if j-i>=10])
    np.savetxt(work/(source.stem+'-motion.txt'),diffs,fmt='%.4f')

if __name__=='__main__':
    analyze(Path(sys.argv[1]) if len(sys.argv)>1 else here/'Toalettkon-Finish-9x16.mp4')
