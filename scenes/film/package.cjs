// Portable review copy. All media is embedded for offline file:// playback.
const {chromium}=require('playwright')
const fs=require('node:fs'),path=require('node:path')
const {execFileSync}=require('node:child_process')
const {pathToFileURL}=require('node:url')
const local=file=>path.resolve(__dirname,file)
const read=file=>fs.readFileSync(local(file),'utf8')
const simple=process.argv.includes('--enkla')
const height=simple||process.argv.includes('--hojd')
const lighting=height||process.argv.includes('--ljus')
const polish=lighting||process.argv.includes('--polish')
const version=polish?'fortsattning/polish':process.argv.includes('--4b')?'fortsattning':process.argv.includes('--4a')?'4a':process.argv.includes('--v4')?'v4':process.argv.includes('--v2')?'v2':''
const second=!!version
const root=local('../../produktion/04'+(second?'/'+version:'')+(process.argv.includes('--short')?'/kort':''))
;(async()=>{
 const b=simple?null:await chromium.launch({args:['--allow-file-access-from-files']})
 try{
  let images
  if(simple){
   // Reuse the exact cels that the v6 door sequence was built from.
   const base=fs.readFileSync(root+'/Hojdstudio.html','utf8')
   const marker=';const images='
   const start=base.lastIndexOf(marker)+marker.length
   images=JSON.parse(base.slice(start,base.indexOf('</script>',start)))
  }else{
   const p=await b.newPage()
   p.on('pageerror',console.error)
   await p.goto(pathToFileURL(local('index.html')).href)
   images=await p.evaluate(async()=>{
    await window.ready
    // Capture unpainted source cels, before the set and masks are prepared.
    corridor.prep=()=>{}
    await loadFilm()
    const result={}
    for(const key of ['bg','wide','door','emmaImg','ingridImg']){
      const img=actors[key],a=surface(img.width,img.height)
      a.getContext('2d').drawImage(img,0,0)
      result[key]=a.toDataURL('image/webp',.97)
    }
    frames.forEach((v,n)=>{result[n]=v.toDataURL('image/webp',.97)})
    return result
   })
  }
  if(!simple&&(polish||version==='4a')){
    images.smokersImg='data:image/png;base64,'+fs.readFileSync(local('../../characters/biroller/cels/Pustervik.png')).toString('base64')
  }
  // Keep the frame-zero sample when scrubbing the seam in the short test.
  const pcm=polish||version==='fortsattning'
  const audio=pcm?fs.readFileSync(root+(polish?'/../../v5/mix.wav':'/mix.wav')):execFileSync('ffmpeg',['-v','error','-i',root+(version==='4a'?'/mix-pustervik.wav':second?'/mix.wav':'/storyboard/mix.wav'),'-b:a','112k','-f','mp3','pipe:1'],{maxBuffer:10e6})
  let js=['../4b/arm.js','../4b/rig.js','../4b/take.js','cuts.js','layers.js','acting.js','set.js','ensemble.js','film.js'].map(read).join('\n;\n')
  if(height)js=read(simple?'enkla-hander.js':'hands.js')+'\n;'+js+'\n;movie.emmaDrop=14;'
  if(version==='4a')js+='\n;'+read('pustervik.js')
  if(version==='fortsattning')js+='\n;'+read('4a.js')
  if(polish){
    if(lighting)js+='\n;'+read('lighting.js')+'\n;'+read('hudsalva.js')
    const data=file=>fs.readFileSync(root+'/'+file,'utf8')
    js+='\n;'+read('pustervik.js')+'\n;'+read('4a.js')+'\n;window.openingRig=window.revision;'
    js+='Object.assign(movie,'+data('../tider.json')+');\n'+read('fortsattning.js')
    js+='\n;const polishEdit='+data('../../v5/tider.json')+';const soundPeaks='+data('fonem.json')+';\n'+read('polish.js')
  }else if(second)js+='\n;Object.assign(movie,'+fs.readFileSync(root+'/tider.json','utf8')+');\n'+read(version+'.js')
  let template=read('inspector.html').replace('<script type="application/x-rig-ui">','<script>')
  if(lighting)template=template.replace('<!--LIGHT-PANEL-->',()=>read('light-controls.html'))
    .replace('/*LIGHT-CONTROLS*/',()=>read('light-controls.js'))
  const dest=simple?path.resolve(process.argv[process.argv.indexOf('--enkla')+1],'enkla.html'):root+(height?'/Hojdstudio.html':lighting?'/Ljusstudio.html':'/Riggstudio.html')
  fs.writeFileSync(dest,template.replace('<!--RIG-->',()=>'<script>window.studio=true;\n'+js+'\n;const images='+JSON.stringify(images)+'</script>').replace('AUDIO_SOURCE',()=> 'data:audio/'+(pcm?'wav':'mpeg')+';base64,'+audio.toString('base64')))
  console.log(dest,fs.statSync(dest).size)
 }finally{await b?.close()}
})().catch(err=>{console.error(err);process.exitCode=1})
