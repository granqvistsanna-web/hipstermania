const sharp=require(process.env.HOME+'/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/sharp'), fs=require('fs'),{spawnSync}=require('child_process')
process.chdir(__dirname)
const work=fs.mkdtempSync('/tmp/Pustervik-')
const cues=fs.readFileSync('../../tiktok/text.txt','utf8').trim().split('\n').map(l=>l.split(' ')).filter(a=>+a[0]>=95.4&&+a[0]<=116.1)
const frames=[
['Emma-glas',1080,0,0],['Grepprov',612,468,242],['Emma-glas',660,0,287],['Emma-glas',588,0,286],
['Grepprov',564,516,227],['Bordsprov',648,0,299],['Ingrid-reaktion',540,540,236],['Bordsprov',1080,0,0],
['Bordsprov',660,0,255],['Bordsprov',585,495,201],['Bordsprov',594,0,310],['Ingrid-reaktion',1080,0,0]]
const ff=(args)=>{let r=spawnSync('ffmpeg',['-v','error','-y',...args],{stdio:'inherit'});if(r.status)throw Error('ffmpeg')}
;(async()=>{
let list=''
for(let [i,[start,k,name,...words]] of cues.entries()){
let [jpg,w,left,top]=frames[i],lines=words.join(' ').split('|')
let label=name=='I'?'I N G R I D':'E M M A'
let sz=Math.min(68,Math.floor(1560/Math.max(...lines.map(t=>t.length))))
let y=1482-76*(lines.length-1)
let glyph=(str,y,size,color)=>`<text x="517" y="${y}" font-family="Helvetica" text-anchor="middle" font-weight="bold" font-size="${size}" stroke="#1f101d" stroke-width="${size*.115}" stroke-linejoin="round" fill="${color}" paint-order="stroke">${str}</text><text x="517" y="${y}" font-family="Helvetica" text-anchor="middle" font-weight="bold" font-size="${size}" fill="${color}">${str}</text>`
let sub=Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920"><defs><linearGradient id="shade" x2="0" y2="1"><stop stop-color="#1b0d1d" stop-opacity="0"/><stop offset=".54" stop-color="#1b0d1d" stop-opacity=".63"/><stop offset="1" stop-color="#1b0d1d" stop-opacity="0"/></linearGradient></defs>${name==='-'?'':`<rect y="1120" width="1080" height="596" fill="url(#shade)"/>`+glyph(label,y-84,32,name==='I'?'#bfe4ff':'#ffce99')+lines.map((s,j)=>glyph(s,y+j*76,sz,'#fff5df')).join('')}</svg>`)
let n=Math.round(24*(+(cues[i+1]?.[0]||117)-95.4))-Math.round(24*(start-95.4))
await sharp(jpg+'.jpg').extract({left,top,width:w,height:Math.round(w*16/9)}).resize(1080,1920).png().toFile(work+'/shot.png')
await sharp(sub).png().toFile(work+'/sub.png')
ff(['-i',work+'/shot.png','-i',work+'/sub.png','-filter_complex',`[0:v]format=yuv420p,scale=1620:2880,zoompan=z='1+0.00042*on':x='iw/2-iw/zoom/2':y='ih*0.4-ih*0.4/zoom':d=${n}:s=1080x1920:fps=24,eq=brightness='0.006*sin(t*4+${start*4})':eval=frame[cam];[cam][1:v]overlay,format=yuv420p`,'-frames:v',String(n),'-c:v','libx264','-preset','ultrafast','-crf','16',work+'/'+i+'.mp4'])
list+="file '"+i+".mp4'\n"
}
fs.writeFileSync(work+'/list.txt',list)
ff(['-f','concat','-safe','0','-i',work+'/list.txt','-ss','95.4','-i','../../tiktok/ljud/Publik.wav','-t','21.6','-af','afade=t=in:d=0.16,afade=t=out:st=21:d=0.6','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart','Bordsprov.mp4'])
fs.rmSync(work,{force:true,recursive:true})
})()
