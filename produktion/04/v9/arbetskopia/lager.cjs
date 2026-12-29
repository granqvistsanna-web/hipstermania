const fs=require('node:fs')
module.exports=function(html,root){
 const read=name=>fs.readFileSync(__dirname+'/'+name,'utf8')
 function edit(a,b){
  if(!html.includes(a))throw Error('Saknar '+a.slice(0,55))
  html=html.replace(a,()=>b)
 }
 function block(a,b,s){
  const i=html.indexOf(a),j=html.indexOf(b,i+1)
  if(i<0||j<0)throw Error('Saknar '+a)
  html=html.slice(0,i)+s+'\n'+html.slice(j)
 }
 const hand=fs.readFileSync(root+'/characters/ingrid/sheets/04-Hander.png','base64')
 edit(';const images={',';const images={knockSheet:"data:image/png;base64,'+hand+'",')
 edit(' return {prepare,reader,waiting,extra,beret,guard,back}',read('ko.js')+'\n return {prepare,reader,waiting,extra,beret,guard,back,crowd}')
 block(' function knock(r,p,hard){',' function door(t,a,b,r){',read('knacka.js'))
 edit('  const {s,elbow,z,free,ez}=armPose(p,d,wr,back)','  const {s,elbow,z,free,ez}=armPose(p,d,wr,back)\n  if(p.knockElbow)elbow.splice(0,2,...p.knockElbow)')
 edit('f<2519?[1.48,607,129]', 'f<2519?[1.43,632,161]')
 edit('b.shoulders={1:[9*beat(2605,2610,2619,2634),-5*beat(2443,2449,2457,2469)]}',`
   const light=beat(2448,2451,2452,2454)+beat(2454,2456,2457,2463)
   const slam=beat(2607,2610,2611,2616)+beat(2616,2619,2620,2628)
   const load=beat(2598,2605,2606,2610)+beat(2611,2615,2616,2619)
   b.x+=6*slam-8*load;b.roll+=3.5*slam-3*load+1.4*light
   b.angle+=2.7*(beat(2610,2612,2612,2616)+beat(2619,2621,2622,2628))
   b.blink=Math.max(b.blink,beat(2618,2620,2621,2624)*.85)
   b.shoulders={1:[5*light+11*slam-4*load,-7*light-11*slam-5*load]}
   if(window.dub?.id===29){b.yaw=-.79;b.look=-.87;b.angle-=4;b.down=.35}`)
 // Draw one continuous palm across the bag seam. Only the thumb goes behind it.
 block('  function bag(curl){','  return {digit,free,heel,grip,fist',`
  function bag(curl){
   S(0,-1,0,1,.74+.26*curl)
   const d='M-11 -7Q-8 -13 3 -13Q14 -13 20 -9Q24 -7 24 -2L23 7Q22 13 16 11Q12 17 6 13Q-1 16 -3 9Q-9 10 -9 3Z'
   S(1,2.1);path(d,'#240f244d');R()
   skin(d)
   crease('M-3 9Q-3 4 -2 1M6 13L7 1M16 11L17 1')
   R()
  }`)
 // Let the fingers turn around the can, with the heel overlapping the sweater.
 edit('   heel(rotation)\n   const spread=',`   heel(rotation)
   if(p.role==='E'&&style===2){
    const press=sat(p.pressure??p.squeeze??.18)
    if(back){
     skin('M-7 -6Q2 -12 11 -18Q17 -22 22 -17L19 -11L8 4 -6 7Z')
     return
    }
    S(0,0,-1,1-.045*press,1+.04*press)
    const hand='M-7 -7Q1 -13 14 -14Q25 -15 31 -13C36 -12 37 -9 34 -6Q41 -3 36 2Q39 8 32 10Q31 14 25 14Q6 15 -7 8Z'
    S(.4,1.35);path(hand,'#46203255');R()
    skin(hand)
    crease('M34 -6Q28 -7 18 -6M36 2Q26 1 17 2M32 10L18 9')
    R();return
   }
   const spread=`)
 block("    path('M-7 -8Q-4 -14 12 -14", "    R()\n   }\n  }else{\n   hold(a,-1,mine",`
    path('M-6 -9Q0 -15 13 -15L22 -13Q29 -10 26 -6Q31 -2 27 2Q30 8 22 10Q13 14 6 11L-6 7Z','skin')
    line('M26 -6L13 -6M27 2L12 2','#983c37c4',1.14)`)
 edit('  p.jaw=p.mouth[0]*(e?.24:.18)',`  if(window.dub&&(e||i)){
   p.mouth=p.role===window.dub.who?window.dub.mouth:[0,6,0,0]
   if(i&&window.dub.id===5){p.down=1.6;p.look=-.4;p.angle=8}
   if(i&&window.dub.id===42){p.yaw=-.95;p.look=-1;p.down=-.25;p.angle=-4}
   if(i&&window.dub.id===38){p.yaw=.85;p.look=.89;p.down=-.14}
  }
  p.jaw=p.mouth[0]*(e?.24:.18)`)
 edit('if(f>=3489)b.yaw=-.73',`if(f>=3489)b.yaw=-.73
  if(window.dub?.id===38){b.yaw=.89;b.look=.84;b.angle=-1}
  if(window.dub?.id===42){b.yaw=-.93;b.look=-1;b.angle=-5}`)
 edit('[3764,547,192,-14],[3774,524,202,-16],[3786,551.76495,198,-22]','[3764,547,222,-14],[3774,524,237,-16],[3786,551.76495,227,-22]')
 edit('wash(c,621.5,81,35,28', 'wash(c,624,287,35,28')
 edit('wash(c,626,90,17,14','wash(c,624,294,6,4')
 edit('pool(c,627,81,18,11','pool(c,624,295,8,4')
 edit('a.look=.95;a.down=-.75;', 'a.look=.95;a.down=1.5;')
 edit('b.look=-.76+1.63*ease(2363,2368,f)','b.look=-.76+1.63*ease(2363,2368,f);b.down=1.6*ease(2365,2374,f)')
 edit('const cam=f<2434?', 'const cam=window.dub?.id===301?[1.83,607,164]:f<2434?')
 return require('../socialliberal/gest.cjs')(html)
}
