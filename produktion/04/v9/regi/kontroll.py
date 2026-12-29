from plan import *
for name,total in [('Toalettkon-regi',6147),('Regi-utdrag',1144)]:
 p=D/(name+'.mp4')
 if not p.exists():continue
 meta=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',p]))['streams']
 v,a=meta[:2]
 print(name,v['nb_frames'],v['duration'],a['duration'],v['width'],v['height'],a['channels'])
 assert v['avg_frame_rate']=='24/1' and abs(float(v['duration'])-float(a['duration']))<.03
 pts=sorted(float(i) for i in sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','packet=pts_time','-of','csv=p=0',p],text=True).splitlines())
 assert max(abs(j/24-t) for j,t in enumerate(pts))<.00005
 assert len(pts)==total
 if name=='Toalettkon-regi':

  srt=sp.check_output(['ffmpeg','-v','error','-i',p,'-map','0:s:0','-f','srt','-'],text=True)
  def text(s):return [' '.join(x.splitlines()[2:]) for x in s.strip().split('\n\n')]
  assert text(srt)==text(p.with_suffix('.srt').read_text())
  print(len(text(srt)),'texter')
