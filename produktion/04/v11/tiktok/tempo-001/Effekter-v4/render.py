from art import *
import subprocess as sp,time,concurrent.futures as cf
cuts=[0,297,430,639,707,927,1152,1383,1696,1997,2201,2439,2650,2946,3200,3417,3698,3957,4247,4485,4712,4918,5065]
def segment(a):
 b=cuts[cuts.index(a)+1]
 target=tmp/f'v{a}.mp4'
 start=time.time()
 src=['ffmpeg','-v','error','-threads','2','-ss',str(a/24),'-i',str(source),'-an','-frames:v',str(b-a)]+('-filter_threads 1 -vf scale=in_color_matrix=bt709:out_range=full -pix_fmt bgr24 -f rawvideo -').split()
 dst='ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 24 -i - -an -filter_threads 1 -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:v libx264 -threads 2 -crf 14 -preset veryfast -tune animation -g 48 -video_track_timescale 24000'.split()
 with sp.Popen(src,stdout=sp.PIPE) as p,sp.Popen(dst+[str(tmp/f'w{a}.mp4')],stdin=sp.PIPE) as e:
  for q in range(a,b):
   im=np.frombuffer(p.stdout.read(W*H*3),np.uint8).reshape((H,W,3)).copy()
   im=fx(im,q)
   if q in samples:cv.imwrite(str(tmp/f'prev{q}.jpg'),cv.resize(im,(360,640),interpolation=cv.INTER_AREA),[cv.IMWRITE_JPEG_QUALITY,94])
   e.stdin.write(memoryview(im))
  e.stdin.close();assert p.wait()==e.wait()==0
 (tmp/f'w{a}.mp4').replace(target)
 print(a,b,round(time.time()-start,1),flush=True)
samples=[301,308,418,645,662,685,777,792,868,1118,1147,1667,1856,1869,2098,2151,2381,2465,2871,3110,3303,3424,3612,3689,3696,3805,4153,4455,4927]
def assemble():
 (tmp/'list.txt').write_text(''.join(f"file 'v{a}.mp4'\nduration {(b-a)/24:.9f}\n" for a,b in zip(cuts,cuts[1:])))
 # For the texture comparison keep the released v4 audio packets unchanged.
 audio=['-i',str(prod/'001-TikTok-Tempo-v4.mp4'),'-map','0:v','-map','1:a','-c:a','copy'] if variant else ['-i',str(tmp/'mix.wav'),'-c:a','aac','-b:a','256k']
 sp.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(tmp/'list.txt'),*audio,'-c:v','copy','-movflags','+faststart','-video_track_timescale','24000',str(tmp/'joined.mp4')],check=True)
if __name__=='__main__':
 if 'join' in sys.argv:assemble()
 else:
  todo=[int(x) for x in sys.argv[1:]] or [a for a in cuts[:-1] if not (tmp/f'v{a}.mp4').exists()]
  with cf.ThreadPoolExecutor(4) as pool:list(pool.map(segment,todo))

