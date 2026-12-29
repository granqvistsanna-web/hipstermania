const fs=require('node:fs'),path=require('node:path')
const {execFileSync}=require('node:child_process')
module.exports=function mix(video,join,scene){
 const movie=path.resolve(__dirname,'../ingrid/Toalettkon-Ingrid-PNG-16x9.mp4')
 const captions=path.resolve(__dirname,'../../granskning/Toalettkon-v6.srt')
 const extra=path.resolve(__dirname,'../../../4g/mix.wav')
 const srt=__dirname+'/Toalettkon-Sejdeln.srt'
 const target=__dirname+'/Toalettkon-Sejdeln.mp4'
 const stamp=f=>new Date(Math.round(1000*f/24)).toISOString().slice(11,23).replace('.',',')
 const lines=fs.readFileSync(captions,'utf8').trim().split(/\r?\n\r?\n/)
 if(lines.length!==80)throw Error('Fel antal texter')
 for(const [a,b,t] of scene.subs){
  const words=t.replace('hellre hem än','hellre hem\nän')
  lines.push([lines.length+1,stamp(join+a)+' --> '+stamp(join+b),words].join('\n'))
 }
 fs.writeFileSync(srt,lines.join('\n\n')+'\n')
 const n=Math.round(join*44100/24),m=Math.round((join+scene.total)*44100/24)-n
 const sound='[1:a]aresample=44100,apad,atrim=end_sample='+n+',asetpts=PTS-STARTPTS[a];'+
  '[2:a]aresample=44100,apad,atrim=end_sample='+m+',asetpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=0:a=1[audio]'
 execFileSync('ffmpeg',['-v','error','-y','-i',video,'-i',movie,'-i',extra,'-i',srt,
  '-filter_complex',sound,'-map','0:v','-map','[audio]','-map','3:s','-c:v','copy',
  '-c:a','aac','-b:a','192k','-c:s','mov_text','-metadata:s:s:0','language=swe','-metadata:s:a:0','language=swe',
  '-disposition:s:0','0','-metadata','title=Hipstermania · Toalettkön och Sejdeln','-movie_timescale','88200',
  '-movflags','+faststart',target],{stdio:'inherit'})
 console.log(target)
}
if(require.main===module)module.exports(process.argv[2],5285,require('../../../4g/tider.json'))
