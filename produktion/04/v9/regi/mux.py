from plan import *
import os
os.chdir(W)
dst=D/'Toalettkon-regi.mp4'
def run(*opt):
 sp.run(['ffmpeg','-v','error','-y',*map(str,opt)],check=True)
run('-f','concat','-safe','0','-i','film.txt','-i','mix.wav','-i',dst.with_suffix('.srt'),'-map','0:v','-map','1:a','-map','2:s','-c:v','copy','-c:a','aac','-b:a','192k','-c:s','mov_text','-metadata:s:s:0','language=swe','-metadata:s:a:0','language=swe','-metadata','title=Hipstermania • Toalettkön • Regi','-disposition:s:0','0','-movflags','+faststart',dst)
