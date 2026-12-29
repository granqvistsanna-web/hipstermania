const fs=require('node:fs')
const read=name=>fs.readFileSync(__dirname+'/'+name,'utf8')
module.exports=function(xml,root){
 let s=require('../../arbetskopia/ljus/ljus.cjs').studio(require('../lager.cjs')(xml,root),root)
 function block(a,b,v){
  const i=s.indexOf(a),j=s.indexOf(b,i+1)
  if(i<0||j<0)throw Error(a)
  s=s.slice(0,i)+v+'\n'+s.slice(j)
 }
 function replace(a,v){
  if(!s.includes(a))throw Error(a)
  s=s.replace(a,()=>v)
 }
 block(' function emmaHead(p){',' function noseTip(b){',read('huvuden.js')+`
 function emmaHead(p){
  const [x,y,a]=heads.emma(c,p)
  lips(p,x,y,.68,a)
 }`)
 replace('  ingridPNG.head(c,p,dir,-8*b,-14,options.contact)',`  R();R()
  heads.ingrid(c,p,options.contact)
  S(0,0,0,dir,1);S(-b*13,0)`)
 replace('lips(p,0,0,.64,-2*dir)','lips(p,0,0,.64,2*y)')
 replace('  if(e)emmaHead(p);else ingridHead(p)',`  const motion=window.facial
  const head=motion?.[p.role]?{...p,yaw:motion[p.role][0],look:motion[p.role][1]}:p
  if(e)emmaHead(head);else ingridHead(head)`)
 if(fs.existsSync(__dirname+'/kasse.cjs'))require('./kasse.cjs')({block,replace,read})
 if(fs.existsSync(__dirname+'/vakt.js'))block('  at(c,xHead,yHead,pitch,.66*facing,.66)','  if(gesture>.001){',read('vakt.js'))
 return s
}
