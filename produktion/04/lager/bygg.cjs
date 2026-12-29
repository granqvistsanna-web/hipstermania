const fs=require('node:fs'),path=require('node:path')
const {execFileSync}=require('node:child_process')
const root=path.resolve(__dirname,'../../..')
const out=path.join(root,'renders/lager')
const mix=path.join(__dirname,'../v5/mix.wav')
const read=file=>fs.readFileSync(path.resolve(__dirname,file),'utf8')
const rig=['../../../scenes/4b/arm.js','../../../scenes/4b/rig.js','../biroller/mesh.js','leder.js','kort.js','huvud.js'].map(read).join('\n')
const images=['characters/biroller/sheets/01-Kepsen.png','characters/emma/cels/04b.png','characters/ingrid/cels/04b.png','backgrounds/04-ko.png']
  .map(f=>'data:image/png;base64,'+fs.readFileSync(path.join(root,f)).toString('base64'))
const lines=require('../v5/tider.json').lines.filter(v=>[677,800,3614].includes(v.f))
fs.mkdirSync(out,{recursive:true})
const sound=out+'/ljud.wav'
execFileSync('ffmpeg',['-v','error','-y','-i',mix,'-filter_complex',
  '[0:a]atrim=start='+677/24+':end='+825/24+',asetpts=PTS-STARTPTS[a];[0:a]atrim=start='+3614/24+':end='+3657/24+',asetpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=0:a=1[s]',
  '-map','[s]','-ar','24000','-ac','1',sound])
const audio='data:audio/wav;base64,'+fs.readFileSync(sound).toString('base64')
const html=read('panel.html').replace('/* RIG */',()=>rig).replace('/* DATA */null',()=>JSON.stringify({images,audio,lines}))
fs.writeFileSync(path.join(__dirname,'Lagerstudio.html'),html)
