from effekter_v01 import *
def tracks():
 return {int(p.name[:2]):fbytes(p) for p in sorted(Path('Effekter').glob('*.wav'))}
def audition(d):
 out=arr(22.8)
 put(out,fade(d[1][nsec(3.55):nsec(9.85)].copy(),125,1980),0,-5)
 put(out,d[2],4.7,-1,.18)
 put(out,d[3],5.14,-1,.18)
 put(out,fade(d[4][nsec(7):nsec(24)].copy(),930,1670),5.31,-.5)
 put(out,fade(d[5][nsec(1):nsec(5.3)].copy(),920,950),8.7,-5.75)
 put(out,d[6],12.17,-2.5,.27)
 put(out,d[8],14.66,-3.9,.18)
 return gain(fade(out,83,300),-24.8,-2.9)
if __name__=='__main__':
 d=tracks()
 write('Kostymbyxorna-ljudprov-v02.mp3',audition(d),'mp3')

