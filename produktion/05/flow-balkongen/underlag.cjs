const fs=require('node:fs'),{execFileSync}=require('node:child_process')
process.chdir(__dirname)
const shots=[34,114,250,389,502,703,894,1010,1180,1331,1430,1570,1710,1988,2180,2438,2522,2599,2648,2734,2798,2851,2954,3020,3046,3091,3158]
const ids=Array.from({length:22},(_,i)=>String(i+1).padStart(2,'0')).concat(['22b','22c','22d','23','24'])
const src='../helfilm-hybrid/nytt-slut/Hipstermania-Balkongen.mp4'
execFileSync('ffmpeg',['-v','error','-y','-i',src,'-vf',"select='"+shots.map(n=>'eq(n,'+n+')').join('+')+"',scale=800:450:flags=lanczos",'-fps_mode','passthrough','-q:v','2','scener/tmp%02d.jpg'])
ids.forEach((id,i)=>fs.renameSync('scener/tmp'+String(i+1).padStart(2,'0')+'.jpg','scener/'+id+'.jpg'))
