"""Mux med tidsbasen från Chromium. Textskikt från samma cue-lista som SRT."""
import subprocess as sp,json,os,io,sys
from PIL import Image,ImageFont,ImageDraw
from pathlib import Path
d=Path(os.environ['D'])
edit=json.load(open('klipp.json'))
name='Hipstermania-Balkongen'
ff=['ffmpeg','-loglevel','error','-y']
n=edit['cuts'][-1]
def probe(f):
 return json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',f]))['streams']
def assemble():
 files=[]
 for i,(a,b) in enumerate(zip(edit['cuts'],edit['cuts'][1:]),1):
  f=d/f'film{i}.mp4'
  assert int(probe(f)[0]['nb_frames'])==b-a,(f,a,b)
  files.append(f"file '{f}'")
 (d/'list.txt').write_text('\n'.join(files)+'\n')
 sp.run(ff+['-f','concat','-safe','0','-i',d/'list.txt','-i',name+'.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','224k','-ar','48000','-movflags','+faststart',str(d/'huvud.mp4')],check=True)
 (d/'huvud.mp4').replace(name+'.mp4')
def sub():
 p=sp.Popen(ff+['-i',name+'.mp4','-f','image2pipe','-framerate','24','-c:v','png','-i','-','-filter_complex','[0:v][1:v]overlay=0:846:format=yuv420[v]','-map','[v]','-map','0:a','-c:v','libx264','-preset','veryfast','-crf','15','-threads','5','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','copy','-movflags','+faststart',str(d/'medtext.mp4')],stdin=sp.PIPE)
 font=ImageFont.truetype(os.getenv('FONT','/System/Library/Fonts/Supplemental/Arial Bold.ttf'),52)
 previous=None
 for f in range(n):
  s=next((x for a,b,x in edit['subs'] if a<=f<b),'')
  if f>=n-7:s=''
  if s!=previous:
   layer=Image.new('RGBA',(1920,182));g=ImageDraw.Draw(layer)
   for j,l in enumerate(reversed(s.splitlines())):
    x=960;y=140-j*63
    assert g.textlength(l,font=font)<1760
    g.text((x+1,y+3),l,fill='#0a0a13b8',font=font,anchor='ms',stroke_width=5,stroke_fill='#0a0a13b8')
    g.text((x,y),l,fill='#fffdf7',font=font,anchor='ms',stroke_width=3,stroke_fill='#130e17')
   buf=io.BytesIO();layer.save(buf,'PNG',compress_level=2);data=buf.getvalue();previous=s
  p.stdin.write(data)
 p.stdin.close()
 assert p.wait()==0
 (d/'medtext.mp4').replace(name+'-textad.mp4')
if __name__=='__main__':
 if 'sub' not in sys.argv:assemble()
 if 'main' not in sys.argv:sub()
