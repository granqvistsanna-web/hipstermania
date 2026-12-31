from hel import *
import time
u,v=map(int,sys.argv[1:3])
name='full/v%d.mp4'%u
c=cv.VideoCapture(str(project.parents[3]/'001.mp4'));c.set(1,u)
start=time.monotonic()
out=sp.Popen(('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 720x1280 -r 24 -i - -vf scale=1080:1920:flags=lanczos -an -filter_threads 2 -c:v libx264 -threads 4 -crf 16 -preset veryfast -pix_fmt yuv420p -video_track_timescale 12288 -movflags +faststart '+name).split(),stdin=sp.PIPE)
for j in range(u,v):
 ok,video=c.read();assert ok,j
 img=compose(j,cv.resize(video,(W,H),interpolation=cv.INTER_AREA))
 out.stdin.write(img.tobytes())
 if j%100==0:print(j,round((j-u+1)/(time.monotonic()-start),1),flush=True)
out.stdin.close();assert out.wait()==0
print('klar',name,flush=True)
