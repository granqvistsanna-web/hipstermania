const {root,film}=require('./source.cjs')
const {reply,originalHold,extraHold,caught,caughtHold,handle,handleHold,end}=require('./beats.json')
const fs=require('node:fs')
const zlib=require('node:zlib')
const json=file=>JSON.parse(fs.readFileSync(file))
const old=key=>JSON.parse(zlib.gunzipSync(fs.readFileSync(film+'/underlag/'+key+'.json.gz')))
const mix=(a,b,t)=>a+(b-a)*t
function lerpObjects(left,right,t) {
  if (!left || !right) return t<.5 ? left : right
  return Object.fromEntries(Object.entries(left).map(([k,v])=>[k,
    Number.isFinite(v)&&Number.isFinite(right[k]) ? mix(v,right[k],t) : v]))
}
function lerpPoses(a,b,t){
  if (!a || !b || !t) return a
  return {E:lerpObjects(a.E,b.E,t),I:lerpObjects(a.I,b.I,t)}
}
module.exports=function time(rig){
  const base=json(root+'/renders/helfilm10/tajt/tid.json')
  const dir=root+'/renders/mesh11/'
  const t=json(dir+'tid.json'), edits=json(dir+'klipp.json')
  if(t.length!==5523 || base.length!==5377 || t[5318][3]!==149)throw Error('Use V11c and Duo')
  const poses=old('kurvor')
  const tween=require(film+'/../../v9/polering/klocka.cjs')(old('regi'))
  for(let n=4422;n<4438;n++)base[n]=base[n+101]
  rig.tail(base)
  const ticks=Array(t.length)
  for(const [a,b,id,u,v] of edits){
    for(let i=a;i<b;i++){
      const [n]=t[i]
      // Restore fractional pose time from the two ends of each retake.
      const k=mix(u,v-1,(i-a)/Math.max(1,b-a-1))
      ticks[i]=Math.abs(k-n)<.501?k:n
    }
  }
  // Old hand/door choreography was cut out when the speaking track was replaced.
  // Piecewise linear sampling keeps the contacts on exact frames.
  function key(i,keys){
    const j=keys.findLastIndex(([x])=>x<=i)
    if(j<0 || j+1===keys.length)return null
    const [a,p]=keys[j],[b,q]=keys[j+1]
    return mix(p,q,(i-a)/(b-a))
  }
  // Use V11c performances including the six extra beats before the reversal.
  // 'i' is the shared picture clock. 'tick' is the actual frame on the new master.
  const frames=t.map(([nearest,who,mouth,bar],tick)=>{
    const i=tick<reply?tick:tick<reply+originalHold?
      reply-1+(tick-reply+1)/(originalHold+1):tick-originalHold
    let n=ticks[tick]
    const ix=Math.floor(n),k=n-ix
    const a=base[ix],b=base[ix+1]||a
    let [g,f,dub,pub]=base[nearest]
    let at=tween[g]??f, pose=poses[g]
    if(Math.abs(a[0]-b[0])<=4 && Math.abs(a[1]-b[1])<=5 && a[0]>=0){
      g=mix(a[0],b[0],k)
      f=mix(a[1],b[1],k)
      at=mix(tween[a[0]]??a[1],tween[b[0]]??b[1],k)
      pose=lerpPoses(poses[a[0]],poses[b[0]],k)
      if(a[2]&&b[2]&&a[2].id===b[2].id)dub=lerpObjects(a[2],b[2],k)
    }
    if(pub!=null && bar==null && Math.abs(a[3]-b[3])<=3)pub=mix(a[3],b[3],k)
    // Match the blows to the wood, down to a single frame on the knuckles.
    const action=key(i,[[2439,2443],[2447,2451],[2452,2456],[2512,2519]])??
      key(i,[[2512,2520],[2527,2539]])??
      key(i,[[2527,2491],[2570,2518]])??
      key(i,[[2570,2539],[2588,2555]])??
      key(i,[[2588,2555],[2627,2603],[2633,2610],[2641,2619],[2657,2635]])??
      key(i,[[2870,2598],[2882,2610],[2892,2619],[2903,2630]])
    if(action!=null)f=at=action
    if(i>=2371&&i<2385)f=at=2434+.56*(i-2371)
    if(i>=3280 && i<3327){
      f=key(i,[[3280,3092],[3294,3110],[3327,3167]])
      g=4081;pose=null;at=f
      dub={id:38,who:'I',local:key(i,[[3280,49],[3292,65],[3302,86],[3316,114],[3327,130]]),mouth}
    }
    if(i>=3327 && i<3395){
      f=at=key(i,[[3327,3397],[3355,3423],[3374,3458],[3395,3489]])
    }
    // Mellan besluten att greppa och släppa finns bara en gemensam
    // kortbana. Spela även de tidigare överhoppade handledslägena.
    if(i>=3623&&i<3670)f=at=key(i,[[3623,3657],[3637,3671],[3640,3675],
      [3644,3680],[3659,3699],[3670,3710]])
    if(i>=3670&&i<3725) f=at=3710+(i-3670)*53/54
    if(i>=3725&&i<3749) f=at=3765+(i-3725)*21/23
    // Först en liten korrigering, så en till. Låt även den andra
    // vinkeln synas före klippet till Emma.
    if(i>=3924&&i<3965) f=at=3787+key(i,[[3924,235],[3930,236],[3939,244],
      [3951,250],[3960,258],[3964,260],[3965,263]])
    return {i,tick,n,g,f,at,dub,pose,pub:bar??pub,who,mouth}
  })
  // En enda obruten blick i kortfilmen. De första tio rutorna spelas
  // tyst och skarvas i steget mellan 4416 och 4417 på skådespelarklockan.
  for(let i=4305;i<4320;i++){
    const j=i+originalHold
    const {tick}=frames[j]
    frames[j]={...frames[j+174],i,tick,who:null,mouth:null}
  }
  // Tystnaden efter frågan. Låt det låsta handtaget bli enda svar.
  const at=handle+originalHold, pause=handleHold
  const rest=Array.from({length:pause},(_,j)=>({...frames[at-1],i:handle-1+(j+1)/(pause+1)}))
  frames.splice(at,0,...rest)
  // Stanna i samma korridor under ”Mm, verkligen”. Bakom Emma
  // finns killen redan i bildrummet när kameran börjar åka.
  for(let i=3210;i<3242;i++){
    const j=i+originalHold,{who,mouth}=frames[j]
    frames[j]={...frames[3209+originalHold],i,who,mouth}
  }
  // Fördela om pausen före bortförklaringen. Behåll vägen mellan
  // skådespelarnas positioner, utan att upprepa en frusen bild.
  const length=originalHold+extraHold
  const hold=Array.from({length},(_,index)=>{
    const u=(index+1)/(length+1),n=(originalHold+1)*u
    const l=reply-1+Math.floor(n),k=n-Math.floor(n),a=frames[l],b=frames[l+1]
    return {...lerpObjects(a,b,k),i:reply-1+u,pose:lerpPoses(a.pose,b.pose,k),
      dub:lerpObjects(a.dub,b.dub,k),mouth:[0,6,0,0],who:'E'}
  })
  frames.splice(reply,originalHold,...hold)
  // Låt axlarna sjunka in i svaret. Källan byter annars från
  // rörelse till vilopos med två mycket stora steg vid första vokalen.
  const arrival=reply+length
  const start=arrival-13,stop=arrival+7
  const travel=frames[start].f-frames[stop].f
  for(let n=start+1;n<stop;n++){
    const u=(n-start)/(stop-start)
    frames[n].f=frames[n].at=frames[stop].f+travel*(1-u)**2*(1+.8*u)
  }
  // Efter repliken får vi dels ögonkontakt, dels hans undanblick.
  // Inget tal sträcks ut och blinkningen får behålla sitt tempo.
  const mark=caught+length
  const extra=Array.from({length:caughtHold},(_,j)=>({
    ...frames[mark-1],i:caught-1+(j+1)/(caughtHold+1)
  }))
  frames.splice(mark,0,...extra)
  if(frames.length!==end+length+pause+caughtHold)throw Error('Klockorna stämmer inte')
  const holdEyes=Math.round(caughtHold*5/12),holdFloor=caughtHold-holdEyes
  const ease=(a,b,t)=>{
    const u=Math.max(0,Math.min(1,(t-a)/(b-a)))
    return u*u*(3-2*u)
  }
  frames.forEach((row,index)=>{
    const t=index-length
    row.tick=index
    row.beat=row.i
    if(row.i>=3234&&row.i<3260){
      row.beat=t-holdEyes*ease(3234,3240+holdEyes,t)
                -holdFloor*ease(3247+holdEyes,3259+caughtHold,t)
    }
    // Fortsätt tygets rörelse från föregående pose på båda sidor.
    row.clothTime=row.i<3234?index:row.i<3260?row.beat+length:index-caughtHold
  })
  return frames
}
