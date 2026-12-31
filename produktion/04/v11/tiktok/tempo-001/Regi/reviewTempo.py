from typotempo import *
from show import strip
import subprocess as sp
cv.setNumThreads(1)
os.chdir('tempo')
contacts=[(192,241),(381,520),(1325,1400),(1430,1510),(1530,1653),(1741,1815),(2243,2259),(2373,2417),(2427,2450),(2515,2560),(2615,2645),(2858,2890),(3192,3260),(3327,3367),(3615,3784),(3811,3874),(3919,3977),(5180,5324),(4775,4845),(5324,5483)]
key=[193,215,230,398,424,439,447,454,463,483,504,518,1332,1356,1391,1471,1551,1584,1626,1627,1637,1639,1644,1651,1760,1802,1806,2250,2438,2440,2443,2525,2620,2621,2629,2631,2870,2880,3200,3228,3243,3258,3327,3340,3640,3677,3682,3729,3741,3783,3940,3956,3957,3976,4782,4804,4825,4830,4840,4844,5324,5345,5362,5417,5426,5482]
out=sp.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 360x640 -r 12 -i - -an -filter_threads 1 -vf fps=24,format=yuv420p -c:v libx264 -threads 2 -crf 16 -preset veryfast -movflags +faststart Kontakter-50.mp4'.split(),stdin=sp.PIPE)
inp=sp.Popen('ffmpeg -v error -threads 3 -i 001-TikTok-Tempo.mp4 -an -filter_threads 2 -vf scale=360:640:flags=area -pix_fmt bgr24 -f rawvideo -'.split(),stdout=sp.PIPE)
sheets=[];points=[];seams=[];diff=[];last=None
for q,j in enumerate(timeline):
 im=np.frombuffer(inp.stdout.read(360*640*3),'uint8').reshape((640,360,3))
 if j in key:points.append((j,im))
 if any(u<=j<v for u,v in contacts):out.stdin.write(memoryview(im))
 if any(j in (a-1,b) for a,b in gaps):seams.append((j,im))
 if q%30==12:sheets.append((j,im))
 if last is not None:diff.append((j,cv.absdiff(last,im).mean()))
 last=im
 if im.mean()<5:assert j>=5517,j
assert not inp.stdout.read(1);out.stdin.close()
assert out.wait()==inp.wait()==0
for i in range(0,len(sheets),60):strip(sheets[i:i+60],'Film%d'%i,10,111)
for i in range(0,len(points),30):strip(points[i:i+30],'Punkt%d'%i,6,159)
for i in range(0,len(seams),36):strip(seams[i:i+36],'Fog%d'%i,6,135)
print('antal',len(points),len(seams),len(sheets),'största klipp',sorted(diff,key=lambda b:-b[1])[:9])
np.savetxt('avstand.txt',diff,fmt='%i %.3f')
