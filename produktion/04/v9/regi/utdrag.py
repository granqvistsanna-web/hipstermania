from plan import *
import os
os.chdir(W)
film=D/'Toalettkon-regi.mp4'
parts=[(23.75,26.5),(78.75,81.75),(88.208333,92.416667),(137.541667,145.958333),(178.583333,184.25),(189.25,192.25),(203.25,215.375),(234.25,242.75)]
def ff(*args):sp.run(['ffmpeg','-v','error','-y',*map(str,args)],check=True)
lst=[]
for j,(a,b) in enumerate(parts):
 p=f'prov{j}.mp4'
 ff('-ss',a,'-i',film,'-t',b-a,'-an','-vf','scale=1280:720','-c:v','libx264','-preset','veryfast','-threads',4,'-crf',15,p)
 lst.append(f"file '{p}'\nduration {b-a}\n")
Path('prov.txt').write_text(''.join(lst))
with wave.open('mix.wav') as w: x=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,2)/32768
save(W/'prov.wav',np.concatenate([fade(x[round(a*sr):round(b*sr)],620) for a,b in parts]))
ff('-f','concat','-safe',0,'-i','prov.txt','-i','prov.wav','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',D/'Regi-utdrag.mp4')
print('Utdrag',sum(b-a for a,b in parts))
