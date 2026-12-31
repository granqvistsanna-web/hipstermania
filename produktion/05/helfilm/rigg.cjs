// Läs filmens delar utan att starta 04:s spelare eller dess ljudklocka.
const fs=require('node:fs'),path=require('node:path')
const root=path.resolve(__dirname,'../../..')
const read=file=>fs.readFileSync(path.join(root,file),'utf8')
function part(s,a,b){
 const i=s.indexOf(a),j=s.indexOf(b,i+1)
 if(i<0||j<0)throw Error(a+' / '+b)
 return s.slice(i,j)
}
function edit(src,from,to){
 if(!src.includes(from))throw Error('Filmriggen saknar '+from)
 return src.replace(from,()=>to)
}
const studio=read('characters/studio/rigg.js')
const film=read('scenes/film/ensemble.js')
let src=[
 part(studio,'const rad=','async function materials'),
 part(studio,'function guidedElbow','function sample'),
 read('produktion/04/v9/originaltempo/ansikten/huvuden.js'),
 part(film,'function lips(','function lid('),
 part(read('produktion/04/v6/atelje/balans/figurer.js'),'function torso(','return {unit,prepare')
].join('\n')
src=require('../../../characters/studio/ingrid.cjs').style(require('../../../characters/studio/emma.cjs').style(src))
src=require('../../04/v11/mesh/kostym.cjs')(src,edit)
const set=(a,b)=>{src=edit(src,a,b)}
// Duo: ansiktsasymmetri, skilda ögonlock och mungipor.
set('blink*29);c.rotate(side*(p.brow||0)*.014)','blink*29+side*p.offsetLid*6);c.rotate((side*p.brow-2+p.offsetLid*3)*.014)')
set('blink*14)','blink*14+s*p.offsetLid*3)')
set('-2*s-4*(p.squint||0)','-2*s-4*(p.squint||0)+s*p.offsetLid*9')
set('-(p.laugh||0)*h*.7','-p.inflect*Math.min(h*.42,2.4)')
set('c.translate(knot,227)','c.translate(knot,227);c.rotate(p.tuft*.014)')
set('c.ellipse(xx,yy,11,22,-.1,-1.7,3.8)','const t=p.ring*s-.1;c.ellipse(xx-19*Math.sin(t),yy+19*(Math.cos(t)-1),11,22,t,-1.7,3.8)')
// Högervänd profil. Låt slingan löpa över tinningen på den synliga sidan.
set('fringe+26-65*u-24*b','fringe+23-100*u-23*b+p.tuft*1.7')
set('const width=6-(p.purse||0)','const width=7+Math.max(0,p.smile)*.65-(p.purse||0)')
set("+' 0','ink',3.3)","+' 0',p.lip||mat.ink,3.05)")
set('r*scale,r*.92','r*scale*1.35,r*1.25')
set('r*scale,r*.92','r*scale*1.27,r*1.19')
set('#96342b88','#852f27bc')
set('#9f3f3080','#93312bab')
// Nytt papper för balkongljuset. Behåll bågarna och ansiktsgeometrin.
set('return paints\n  }','return Object.assign(paints,{dark:"#361d27",red:"#e78370",apricot:"#ef8e74",gold:"#d5954c"})\n  }')
set('c.globalAlpha=.6','c.globalAlpha=.13')
set('c.fillStyle=dark;c.fill(bob);','c.strokeStyle=grad(300,0,373,573,"#ef9165","#ad5d4c","#381f28");c.lineWidth=13;c.stroke(bob);c.fillStyle=dark;c.fill(bob);')
set('c.drawImage(actors.originalI,0,0)','oval(c,673,143,125,110,gold)')
set('c.fillStyle=gold;c.fill(hair)','c.strokeStyle="#ffcb79";c.lineWidth=7;c.stroke(hair);c.fillStyle=gold;c.fill(hair)')
set('c.drawImage(E,590,775,144,450,-76,0,152,239)','')
set('c.drawImage(E,390,592,329,197,-42,-1,84,51)','')
set('c.drawImage(I,617,706,137,261,23,-6,39,89)','')
set('17*k,9.6','(17+4*(p.down||0))*k,9.6')
set('8,9.5,12,ink','8+2.9*p.down,9.5,12,ink')
set('M500 260Q311 388 353 560Q345 418 500 260','M500 260Q311 388 383 560Q345 418 500 260')
set('c.drawImage(I,657,1040,44,41,30,23,18,18)','')
set('else if(h<1.25)line',"else if(h<1.25&&p.lip&&p.lip!=='#170e13'){const m=p.smile||0;line('M-'+width+' 0Q0 '+(m+1.6)+' '+width+' 0',p.lip==='#70232a'?'#b83c40':'#d66073',5.2);line('M-'+width+' 0Q0 '+m+' '+width+' 0',p.lip,2.1)}else if(h<1.25)line")
const images=['emma','ingrid'].map(id=>'data:image/png;base64,'+fs.readFileSync(path.join(root,'characters',id,'cels/04b.png')).toString('base64'))
module.exports='const sources='+JSON.stringify(images)+';\n'+src
