// Smoke-test the packaged file without a server or special file permissions.
const { chromium }=require('playwright')
const { pathToFileURL }=require('node:url')
const path=require('node:path')
const assert=require('node:assert/strict')
;(async()=>{
 const b=await chromium.launch()
 try{
  const p=await b.newPage({viewport:{width:1180,height:790}})
  const errors=[]
  p.on('pageerror',err=>errors.push(err.message))
  const version=process.argv.includes('--4b')?'fortsattning':process.argv.includes('--4a')?'4a':process.argv.includes('--v4')?'v4':process.argv.includes('--v2')?'v2':''
  const second=!!version
  await p.goto(pathToFileURL(path.resolve(__dirname,'../../produktion/04/'+(second?version+'/':'')+(process.argv.includes('--short')?'kort/':'')+'Riggstudio.html')).href)
  await p.evaluate(()=>window.inspectorReady)
  if(process.argv[2]?.endsWith('.png'))await p.screenshot({path:process.argv[2]})
  const result=await p.evaluate(()=>{
   const pixels=()=>out.getImageData(0,0,stage.width,stage.height).data.reduce((s,x,i)=>s+(i%4===3&&x>0?1:0),0)
   let counts={}
   if(movie.opening)paint(390)
   // A close-up of Emma excludes Ingrid and almost both cans.
   // Check isolated layers where both characters are in the frame.
   if(movie.passes){$('clip').value=0;choose();paint(12)}
   for(const box of Object.values(boxes))if(!box.disabled&&box.checked)box.click()
   counts.empty=pixels()
   for(const key of ['E','I','prop','bg']){
    boxes[key].click();counts[key]=pixels();boxes[key].click()
   }
   $('all').click()
   $('clip').value=0;choose()
   const checkpoints=new Set((window.revision?.beats||movie.clips).map(c=>c.f))
   for(let i=0;i<clips.length;i++){
    const [,a,b]=clips[i];checkpoints.add(a);checkpoints.add(b-1);checkpoints.add(Math.floor((a+b)/2))
   }
   if(movie.opening){
    $('clip').value=clips.length-1;choose()
    for(const frame of [-96,-81,-35,-1,0,1]){
     paint(frame)
     if(f!==frame||!pixels())throw Error('Fel på intro eller klipp '+frame)
    }
   }
   for(const frame of checkpoints)paint(frame)
   if(!movie.opening&&!movie.passes){$('clip').value=movie.shortEdit?16:18;choose();paint(window.revision?.clips?start+6:window.revision?3860:4320)}
   counts.V=movie.opening||movie.passes?false:boxes.V.disabled
   $('clip').value=movie.passes?0:movie.opening?5:2;choose()
   return {counts,samples:checkpoints.size}
  })
  console.log(result)
  assert.equal(result.counts.empty,0)
  assert.equal(result.counts.V,false)
  for(const key of ['E','I','prop','bg'])assert.ok(result.counts[key]>500)
  await p.click('#play')
  await p.waitForFunction(()=>f>start+5,null,{timeout:5000})
  await p.click('#play')
  const download=p.waitForEvent('download',{timeout:5000});await p.click('#save')
  console.log((await download).suggestedFilename(),errors)
  if(process.argv.includes('--full'))console.log(await p.evaluate(()=>{
    $('clip').value=0;choose()
    stage.width=320;stage.height=180
    let separate=0
    const active=new Set()
    const previous=new Map()
    let poses=0,wipeFrames=0,lipFrames=0,phoneFrames=0,previousPads,pocketFrames=0
    let previousStain,previousTouch,drag=0,rubFrames=0,mimeFrames=0
    let grips=0,shared=0,tabs=0,clinks=0,maxSlip=0,station=0,there=0,previousCover=0,august=0,followed=0,steps=0,heart=0,heldPose
    const cuts=new Set(window.revision?.beats?.map(b=>b.f))
    for(let n=movie.opening?-96:0;n<movie.total;n++){
      active.clear()
      out.clearRect(0,0,320,180)
      const k=movie.passes?window.revision.sourceFrame(n):-1
      const contact=(movie.opening&&n>=340)||movie.passes?{}:undefined
      const joints=[]
      if(n<0)pustervik(out,n+96,{active})
      else display(n,false,{active,joints,contact})
      if(contact){
       const {can,redCan,redGrip,hand,support}=contact
       // Use the two actual paint matrices. The close-up replaces
       // both lids, so only check the tabs there.
       if(movie.passes||n<409||n>=451){
        for(const [lid,palm,x,y] of [[can,hand,27,42],[redCan,redGrip,-27,45]]){
         if(movie.opening&&n<382&&lid===can)continue
         const m=lid.inverse().multiply(palm)
         const delta=Math.hypot(m.e-x,m.f-y,m.a+Math.sign(x),m.b)
         if(!(delta<.01))throw Error('Glidande ölgrepp '+n+' '+delta)
         maxSlip=Math.max(maxSlip,delta)
         grips++
        }
        if(movie.opening&&n<=388){
         const m=can.inverse().multiply(support)
         if(!(Math.hypot(m.e-9,m.f-81,m.a-1,m.b)<.01))throw Error('Överlämning '+n)
         if(n>=383)shared++
        }
        if(movie.opening&&n>=451){
         // Horizontal support of the two rotated rim ellipses.
         const radius=m=>Math.hypot(16.9*m.a,4.7*m.c)
         const touching=can.e-redCan.e<=radius(can)+radius(redCan)
         if(touching!==(n===479))throw Error('Skål på fel ruta '+n)
         if(touching)clinks++
        }
       }else{
        for(const [key,hit] of [['ETab',420],['ITab',433]]){
         if(n<hit-4||n>hit+1)continue
         const {seat,tip,lid,tx,ty,hx,hy}=contact[key]
         const pad=lid.inverse().transformPoint(tip)
         if(!(seat===1&&Math.hypot(pad.x-tx,pad.y-ty,hx-15,hy+2)<.01))
          throw Error('Nagel eller tumstöd '+n)
         tabs++
        }
       }
      }
      if(contact&&k>=909&&k<2785){
       // Read back the actual drawing transforms, independent of the
       // world-space trajectory, including the changing ellipse of the lid.
       if(k>=1076&&k<=1370){
        const {thumb,phone,fingers}=contact
        const local=phone.inverse()
        const pads=[thumb,...fingers].map(p=>local.transformPoint(p))
        if(pads.length!==5||pads.some(p=>!(Math.abs(p.x)<17&&Math.abs(p.y)<31)))
         throw Error('Greppet utanför mobilens kant på K'+k)
        // The grip is fixed while reading, then the pads roll towards
        // the top edge as the case slides behind the pocket welt.
        const tolerance=k<1335?.3:2.6
        if(k>1104&&pads.some(({x,y},i)=>Math.hypot(x-previousPads[i].x,y-previousPads[i].y)>tolerance))
         throw Error('Glidande mobilgrepp på K'+k)
        previousPads=pads
        phoneFrames++
       }
       if(k>=1346&&k<1413){
        const {bottomHidden,topHidden}=contact
        if((k<=1351&&bottomHidden)||(k>=1358&&!bottomHidden)||
           (k<=1370&&topHidden)||(k>=1382&&!topHidden))
         throw Error('Mobilen på fel sida om fickans kant på K'+k)
        if(k>1370&&k<=1375){
         const tip=contact.phone.inverse().transformPoint(contact.fingers.at(-1))
         if(Math.abs(tip.x)>17||Math.abs(tip.y)>31)throw Error('Pekfingret släpper för tidigt på K'+k)
        }
        pocketFrames++
       }
       const {mouth,can,rim,hand}=contact
       const grip=can.inverse().multiply(hand)
       if(Math.hypot(grip.e-27,grip.f-42,grip.a+1,grip.b)>.01)
        throw Error('Greppet glider på K'+k)
       const edge=mouth.inverse().multiply(rim).transformPoint({x:12,y:-3.3})
       const gap=Math.hypot(edge.x+3,edge.y-1)
       if(k>=1656&&k<=1675){
        const {x,y}=contact.cuff.inverse().transformPoint(contact.nose)
        if(!(x>=-17.1&&x<=-13&&y>=-12.1&&y<=-4.9))throw Error('Mudd på K'+k+' '+x+' '+y)
        wipeFrames++
       }
       if(k>=1389&&k<=1393){
        const index=mouth.inverse().transformPoint(contact.fingers.at(-1))
        if(Math.hypot(index.x+5,index.y-6)>8)throw Error('Kräkgest på K'+k+' '+index.x+' '+index.y)
        mimeFrames++
       }
       if(k>=1696){
        const {redCan,redGrip,cuff,stain,pad,fold}=contact
        const fingers=redCan.inverse().multiply(redGrip)
        if(Math.hypot(fingers.e+27,fingers.f-45,fingers.a-1,fingers.b)>.01)
         throw Error('Emma tappar greppet på K'+k)
        const spot=cuff.inverse().multiply(stain)
        if(!(spot.e>=-15.1&&spot.e<=-5.9&&spot.f>=-8.1&&spot.f<=2.4)||
           previousStain&&Math.hypot(spot.e-previousStain.e,spot.f-previousStain.f)>1.3)
         throw Error('Fläcken glider på K'+k)
        previousStain=spot
        if(k>=1855&&k<=1874){
         const local=fold.inverse().transformPoint(pad)
         const touch=cuff.inverse().transformPoint(pad)
         if(Math.hypot(local.x-2.2,local.y)>.01)throw Error('Tummen släpper vecket på K'+k)
         if(previousTouch){
          if(touch.x>previousTouch.x+.01)throw Error('Extra gnuggning på K'+k)
          drag+=previousTouch.x-touch.x
         }
         previousTouch=touch
         rubFrames++
        }
        if(k===1904&&(rubFrames!==20||Math.abs(drag-8)>.01||Math.abs(spot.e+15)>.01||Math.abs(spot.f+8)>.01))
         throw Error('Ofullständig rörelse i mudden')
        if(k>=1905&&k<=2087){
         const {gaze:[look,down,listener],mouth:[emma,ingrid],purse}=contact.centralen
         if(fold||Math.hypot(spot.e+15,spot.f+8)>.01||cuff.inverse().transformPoint(pad).y<18)
          throw Error('Nytt grepp eller glidande mudd på K'+k)
         if(listener>-.88||(k>=1935&&(look<1||down>-.5)))
          throw Error('Blicklinje på K'+k)
         if(ingrid!==0||(k>=2068&&k<2078&&purse<=0)||
           ((k>=2061||[1915,1927,1995,2038,2052].includes(k))&&emma!==0))
          throw Error('Läppslutning på K'+k)
         station++
        }
        if(k>=2088&&k<=2256){
         const {cover,hook,gaze:[look,down,listener],lips:[emma,ingrid],right}=contact.there
         const thumb=cuff.inverse().transformPoint(pad)
         if(k>=2167&&Math.hypot(thumb.x-8.7,thumb.y-3)>.02)
          throw Error('Tummen tappar kanten på K'+k)
         if(Math.abs(cover-previousCover)>3.4||(k<=2167&&cover!==0)||
            (k===2178&&cover!==18)||(k>=2182&&cover!==16.3)||
            Math.hypot(spot.e+15-2.08*hook,spot.f+8-2.538*hook)>.01)
          throw Error('Mudd eller fläck på K'+k)
         if(ingrid||((k>=2239||[2219,2220,2225,2226].includes(k))&&emma))
          throw Error('Mun på K'+k)
         if((k<=2148&&look<1)||(k>=2162&&k<=2186&&down<2)||
            (k>=2191&&listener>-.95)||(k>=2190&&k<=2203&&right[1]!==237))
          throw Error('Blick eller avbrutet lyft på K'+k)
         previousCover=cover
         there++
        }
        if(k>=2257&&k<=2481){
         const {lips:[emma,ingrid],eyes:[look,down,listener],hold}=contact.august
         const tip=cuff.inverse().transformPoint(pad)
         if(Math.hypot(tip.x-8.7,tip.y-3,spot.e+12.92,spot.f+5.462)>.02)
          throw Error('Tummen eller fläcken på K'+k)
         if(k>=2386&&k<2427){
          heldPose??=hold
          if(hold.some((x,i)=>Math.abs(x-heldPose[i])>.0001)||listener!==-.97)
           throw Error('Rörelse på Nej på K'+k)
          if((k>=2409&&k<=2420)!==(ingrid>=1.25))
           throw Error('Ansats eller slut på Nej på K'+k)
         }
         if((k>=2303&&k<2386||k>=2427)&&ingrid!==0||
            (k<2307||k>=2377&&k<2427||k>=2479||
             [2357,2358,2362,2363,2435,2437,2468,2470].includes(k))&&emma!==0)
          throw Error('Läppslutning i augusti på K'+k)
         if(k>=2441&&k<=2460&&look<.92||k>=2478&&down<2)
          throw Error('Blick efter Lindex på K'+k)
         august++
        }
        if(k>=2482&&k<=2665){
         const {lips:[emma,ingrid],eyes:[look,down,listener],yaw}=contact.followed
         const tip=cuff.inverse().transformPoint(pad)
         if(Math.hypot(tip.x-8.7,tip.y-3,spot.e+12.92,spot.f+5.462)>.02)
          throw Error('Tummen eller fläcken på K'+k)
         // The eyes lead the chin. Keep the question out of the pause.
         if((k<=2546&&(down<2||look>.3))||
            (k===2549&&(yaw>.52||look<.9))||
            (k>=2559&&k<=2564&&(yaw<.7||look<.9))||
            (k===2634&&listener<-.5)||(k>=2646&&listener>-.9))
          throw Error('Blick eller huvudvridning på K'+k)
         if((k<2552||k>=2564&&k<=2567||k>=2600)&&emma!==0||
            (k>=2547&&k<=2607||k>=2664)&&ingrid!==0||
            [2576,2578,2587,2588].includes(k)&&emma!==0||
            [2495,2496,2527,2528,2534,2536,2651,2652].includes(k)&&ingrid!==0)
          throw Error('Mun eller läppslutning på K'+k)
         followed++
        }
        if(k>=2666&&k<2718){
         const {x:[e,i],bag,eyes:[emma,ingrid],lips}=contact.step
         const tip=cuff.inverse().transformPoint(pad)
         if(Math.hypot(tip.x-8.7,tip.y-3,spot.e+12.92,spot.f+5.462)>.02)
          throw Error('Tummen eller mudden under steget på K'+k)
         if(lips.some(Boolean)||[redCan,can].some(m=>Math.abs(Math.atan2(m.b,m.a))>.065))
          throw Error('Tal eller tippad öl i kön på K'+k)
         if((k===2674&&(emma<2||ingrid>.1||i>443))||
            (k===2683&&(e<248||i>453||bag[0]>e-70))||
            (k===2696&&bag[0]<e-45)||
            (k===2717&&(emma>.3||ingrid>.1||Math.abs(e-271)+Math.abs(i-495)+Math.abs(bag[0]-214)>.1)))
          throw Error('Turordning eller kassens pendel på K'+k)
         steps++
        }
        if(k>=2718){
         const {u,eyes:[emma,ingrid],lips:[question,reply],prepare}=contact.heart
         const tip=cuff.inverse().transformPoint(pad)
         if(Math.hypot(tip.x-8.7,tip.y-3,spot.e+12.92,spot.f+5.462)>.02||
            [redCan,can].some(m=>Math.abs(Math.atan2(m.b,m.a))>.04))
          throw Error('Grepp eller mudd vid låset '+u)
         if(u!==heart||reply||((u<17||u>=68)&&question>=1.25)||
            ([21,39,41,48,60].includes(u)&&question<3))
          throw Error('Läppsynk vid låset '+u)
         if((u===7&&(emma>-3||ingrid<0))||(u===34&&ingrid<-1)||
            (u===37&&ingrid>-2)||(u<=65&&prepare.wrist[1]<374)||
            (u===88&&(prepare.curl!==1||prepare.wrist[1]!==209)))
          throw Error('Blick eller hand vid låset '+u)
         heart++
        }
       }
       if(k>=1565&&k<=1646){
        const {x,y}=can.inverse().transformPoint(contact.nose)
        if(Math.abs(x)<18&&y>-5)throw Error('Burken vid näsan på K'+k)
        if(k>=1584&&k<=1597&&gap<30)throw Error('Klunk före repliken på K'+k)
       }
       if(k>=1004&&k<=1018||k>=1608&&k<=1630){
        if(!(gap<.01))throw Error('Burken tappar läppen på K'+k)
        lipFrames++
       }else if(k>=1032&&(k<1565||k>1646)&&gap<75)throw Error('Burken kvar vid repliken på K'+k)
      }
      if((movie.opening||movie.passes)&&n>=0){
       const visible=new Set()
       const distance=(a,b,z=0)=>Math.hypot(a[0]-b[0],a[1]-b[1],z)
       for(const {role,d,s,elbow,wr,z,ez,gesture} of joints){
        const id=role+d,prev=previous.get(id)
        if(visible.has(id))throw Error('Dubbel arm '+id+' på ruta '+n)
        visible.add(id)
        const upper=distance(s,elbow,ez),lower=distance(elbow,wr,z-ez)
        if(!(Math.abs(upper-96)<.01&&Math.abs(lower-91)<.01))
         throw Error('Armlängd '+id+' på ruta '+n)
        const moving=gesture&&role==='E'&&d===1
        const sip=role==='I'&&d===1&&(k>=991&&k<=1031||k>=1565&&k<=1646)
        const reach=role==='I'&&d===-1&&gesture&&k>=1046&&k<=1413
        const recoil=role==='I'&&d===-1&&k>=1631&&k<=1645
        const offer=moving&&k>=1646&&k<=1689
        const mime=reach&&k>=1377&&k<=1412
        // During the step measure limb speed relative to its moving shoulder.
        const walking=k>=2666&&k<=2717
        const lift=role==='I'&&d===-1&&contact?.heart?.u>=68
        const [maxWrist,maxElbow]=lift?[14,6]:walking?[6,7]:k>=1905?[2.1,2.1]:mime?[13,5.5]:offer?[13,10]:recoil?[4,4]:sip?[12,7.5]:reach?[9,4]:moving?[13,6]:movie.passes?[3,3]:[15,12]
        const travel=(a,b)=>walking?Math.hypot(a[0]-b[0]-s[0]+prev.s[0],a[1]-b[1]-s[1]+prev.s[1]):distance(a,b)
        if(prev&&(movie.passes||!cuts.has(n))&&(travel(wr,prev.wr)>maxWrist||travel(elbow,prev.elbow)>maxElbow||
           walking&&distance(s,prev.s)>7))
         throw Error('Hopp i '+id+' på ruta '+n+' K'+k+' '+distance(wr,prev.wr)+' '+distance(elbow,prev.elbow))
        previous.set(id,{wr,elbow,s});poses++
       }
       if(visible.size!==(movie.opening&&n>=409&&n<451?2:4))throw Error('Fel antal armkedjor på ruta '+n)
      }
      if(active.size)separate++
      const data=out.getImageData(0,0,320,180).data
      let light=0
      for(let j=0;j<data.length;j+=256)light+=data[j]
      if(light<500)throw Error('Tom bildruta '+n)
    }
    if(movie.opening&&(shared!==6||tabs!==12||clinks!==1))throw Error('Ofullständig kontaktkontroll')
    if(movie.passes&&movie.total>=1698&&(mimeFrames!==5||lipFrames!==38||rubFrames!==20||wipeFrames!==20||phoneFrames!==223||pocketFrames!==67))
     throw Error('Fel antal kontakter till och med 4B-09')
    if(movie.passes&&movie.total>=1881&&station!==183)throw Error('Ofullständig kontroll av Centralen')
    if(movie.passes&&movie.total>=2050&&there!==169)throw Error('Ofullständig kontroll av Där stod han')
    if(movie.passes&&movie.total>=2275&&august!==225)throw Error('Ofullständig kontroll av I augusti')
    if(movie.passes&&movie.total>=2459&&followed!==184)throw Error('Ofullständig kontroll av Du följde ju med in')
    if(movie.passes&&movie.total>=2511&&steps!==52)throw Error('Ofullständig kontroll av steget')
    if(movie.passes&&movie.total>=2600&&heart!==89)throw Error('Ofullständig kontroll av Hjärtat')
    return {grips,maxSlip,heart,steps,followed,august,there,shared,tabs,clinks,separate,total:movie.total,preRoll:movie.opening?96:0,poses,wipeFrames,rubFrames,mimeFrames,lipFrames,phoneFrames,pocketFrames,station}
  }))
  assert.deepEqual(errors,[])
 }finally{await b.close()}
})().catch(err=>{console.error(err);process.exitCode=1})
