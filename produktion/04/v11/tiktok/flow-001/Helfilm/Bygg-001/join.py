import os,subprocess as sp, json,pathlib,sys
def probe(p):
 return json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',p]))['streams']
def audio(p):
 return sp.check_output(['ffmpeg','-v','error','-i',p,'-map','0:a:0','-c:a','copy','-f','hash','-']).decode().strip()
def join(src='001.mp4',result='001-Flow.mp4'):
 starts=[0,1017,2359,4117,5324,5529]
 ls=[]
 for u,v in zip(starts,starts[1:]):
  p='full/v%d.mp4'%u
  st=probe(p)[0]
  assert int(st['nb_frames'])==v-u and st['time_base']=='1/12288',(p,st)
  ls.append('file v%d.mp4\nduration %.9f\n'%(u,(v-u)/24))
 open('full/concat.txt','w').writelines(ls)
 sp.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','full/concat.txt','-i',str(src),'-map','0:v:0','-map','1:a:0','-c','copy','-movie_timescale','352800','-movflags','+faststart',result],check=True)
 v,a=probe(result)
 print([(x['codec_name'],x['duration'],x['nb_frames'],x['start_time']) for x in [v,a]])
 assert v['nb_frames']=='5529' and v['r_frame_rate']=='24/1' and float(v['duration'])==230.375
 assert float(a['start_time'])==0 and float(v['start_time'])==0
 h=audio(result);assert h==audio(str(src))
 print('AAC',h)
 pts=sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','packet=pts','-of','csv=p=0',result]).splitlines()
 assert sorted(map(int,pts))==[512*n for n in range(5529)]
 print('Samtliga presentationstider stämmer.')
if __name__=='__main__':join()
