import os,sys,re,json,math,subprocess as sp
from pathlib import Path
import numpy as np
F=24;R=44100
def sm(j):return int(j*R/F+.5)
def parse(path):
 rows=[]
 for l in open(path).read().strip().split('\n\n'):
  n,t,*s=l.strip().splitlines();a,b=[round((int(h)*3600+int(m)*60+int(ss)+int(ms)/1000)*F) for h,m,ss,ms in re.findall(r'(\d+):(\d+):(\d+),(\d+)',t)]
  rows.append((int(n),a,b,'\n'.join(s)))
 return rows
rows=parse('001.srt');assert len(rows)==110
def energy(y):
 mono=y.mean(axis=1)
 rms=np.sqrt(np.maximum(1e-14,np.add.reduceat(mono**2,[sm(j) for j in range(5529)])/1837.5))
 return 20*np.log10(rms)
if __name__=='__main__':
 y=np.load('voice.npy');e=energy(y);ef=energy(np.load('props.npy'));np.save('env.npy',np.array([e,ef]))
 for n,u,v,t in rows:
  d=np.where(e[u:v]>-44)[0]
  a,z=(u+d[0],u+d[-1]+1) if len(d) else (0,0)
  print(n,u,v,a,z,t.replace('\n',' ')[:11])
 print('gaps')
 for b in np.split(np.flatnonzero(e<-60),np.where(np.diff(np.flatnonzero(e<-60))!=1)[0]+1):
  if len(b)>=4:print('%d-%d[%d]'%(b[0],b[-1]+1,len(b)),end=' ')
