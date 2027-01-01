from klipp import *
import subprocess as sp
import cv2 as cv
def run(*a):return sp.check_output(list(map(str,a)))
def check(name):
 fn=base/name
 d=json.loads(run('ffprobe','-v','error','-select_streams','v','-show_entries','packet=pts,dts,duration:stream=nb_frames,r_frame_rate,width,height,duration','-of','json',fn))
 packets=d['packets']
 assert len(packets)==pos[-1] and sorted(int(k['pts']) for k in packets)==list(range(0,512*pos[-1],512))
 assert all(int(k['dts'])==(i-2)*512 and int(k['duration'])==512 for i,k in enumerate(packets))
 print(fn.name,d['streams'][0],flush=True)
 run('ffmpeg','-v','error','-xerror','-i',fn,'-f','null','-')
 return run('ffmpeg','-v','error','-i',fn,'-map','0:a','-c:a','copy','-f','hash','-')
assert check('003-Lista.mp4')==check('003-Lista-utan-text.mp4')
text=(base/'003-Lista.srt').read_text()
assert len(text.strip().split('\n\n'))==60 and not any(s in text for s in ('Jag ska.','Tack!','\nÅh.\n'))
assert all(s in text for s in ('Åh, Cardboard','Åh, en fråga!','feministisk analys','patriarkatet'))
assert all(s in text for s in ('ditt nummer','som kan fixa lista?', 'Ja, vadå då?'))
assert 'mitt nummer' not in text and text.endswith(stamp(pos[text_end])+'\nÄntligen.\n')
for name in ['003-Lista.mp4','003-Lista-utan-text.mp4']:
 cap=cv.VideoCapture(str(base/name))
 cap.set(cv.CAP_PROP_POS_FRAMES,int(pos[text_end]))
 for i in range(black-text_end):
  assert cap.read()[1].mean()>10
 for i in range(end-black):
  ok,img=cap.read()
  assert ok and img.max()<5
 assert not cap.read()[0]
 cap.release()
print('Ljud och text OK',flush=True)
