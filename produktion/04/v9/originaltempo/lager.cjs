const base=require('../arbetskopia/lager.cjs')
module.exports=(html,root)=>{
 const rig=base(html,root)
 const start='if(window.dub&&(e||i)){'
 if(!rig.includes(start))throw Error('Saknar munstyrning')
 return rig.replace(start,start+`
   if(window.dub.rest){
    const {phase:t,rest}=window.dub
    const weight=Math.sin(t*Math.PI)**2
    const listen=rest==='wait'||rest==='phone'||rest==='count'
    const receiving=listen?i:e
    const direction=i?-1:1
    const amp=receiving?1:.4
    p.nod=(p.nod||0)+1.4*amp*weight
    p.angle+=direction*amp*(rest==='count'?-2:1.55)*weight
    p.brow=(p.brow||0)+1.3*amp*weight
    if(receiving){
     p.down+=(rest==='phone'?1.2:.26)*weight
     p.look+=direction*.18*weight
     if(rest==='wait'||rest==='phone')p.blink=Math.max(p.blink||0,Math.exp(-((t-.45)**2)/(rest==='wait'?.003:.012)))
    }
   }
 `)
}
