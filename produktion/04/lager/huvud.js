// Coordinates in the two 1122 x 1402 original 4B cels.
function makeLead(img,emma,cloth){
  const layers={}
  Cels.make(img,emma,layers)
  const {neck,drawHead,body,hand,can,wrist}=layers
  const shoulder=emma?[274,756]:[329,884],elbow=emma?[168,1124]:[208,1232]
  const upper=canvas(1122,1402),fore=canvas(1122,1402)
  function stamp(sheet,path,source=img){
    const c=sheet.getContext('2d')
    c.save();c.clip(new Path2D(path));c.drawImage(source,0,0);c.restore()
  }
  function clothPatch(sheet,path,x,y,w,h){
    const c=sheet.getContext('2d'),tile=canvas(w,h)
    tile.getContext('2d').drawImage(img,x,y,w,h,0,0,w,h)
    c.fillStyle=c.createPattern(tile,'repeat');c.fill(new Path2D(path))
  }
  function trim(path){
    const c=body.getContext('2d')
    c.save();c.clip(new Path2D(path));c.clearRect(0,0,1122,1402);c.restore()
  }
  if(emma){
    trim('M0 611H315Q260 803 210 951L154 1180L90 1244H0Z')
    clothPatch(body,'M310 663L348 713L290 1160L221 1221L142 1199Z',605,793,80,113)
    clothPatch(body,'M296 1016L349 1000L320 1291L169 1278L125 1212L286 1225Z',174,1290,51,55)
    clothPatch(body,'M278 982L404 978L381 1280L253 1267Z',612,808,102,128)
    clothPatch(body,'M328 965L372 965L351 1314L303 1297Z',180,1297,59,48)
    clothPatch(body,'M139 1193L355 1212L350 1361L102 1361Z',151,1294,116,54)
    clothPatch(upper,'M175 773Q226 638 316 640Q397 675 337 835L261 1150Q230 1263 105 1212Q49 1196 73 1078Z',183,901,66,79)
    stamp(upper,'M31 1170L50 807L192 604L323 602Q387 675 358 785L293 1023L191 1020L88 1132Z')
    clothPatch(fore,'M73 1095Q124 1025 216 1046L345 1013L398 1169L265 1270Q98 1243 70 1171Z',151,1088,42,49)
    stamp(fore,'M70 1115Q147 1056 300 1029L361 1018L414 1175L277 1269Q102 1235 71 1177Z')
  }else{
    trim('M0 711H416L315 1010L308 1261L268 1398H0Z')
    clothPatch(body,'M396 810L430 1039L386 1374L263 1374L285 964Z',767,962,38,116)
    const b=body.getContext('2d')
    b.save()
    b.clip(new Path2D('M305 993L504 973L534 1010L534 1368L291 1369L307 1239L349 1156Z'))
    b.translate(1110,0);b.scale(-1,1);b.drawImage(img,0,0);b.restore()
    stamp(body,'M426 725Q274 808 262 905L306 992L467 973L408 927Z')
    clothPatch(upper,'M245 928Q306 783 377 811L328 1151L295 1264L181 1302L139 1202Z',790,904,45,92)
    stamp(upper,'M132 1210L143 886L330 763L399 763L307 971L321 1065L269 1116L179 1130Z')
    clothPatch(fore,'M135 1202L196 1142L309 1156L305 1356L215 1355L153 1285Z',792,996,49,82)
    stamp(fore,'M128 1201L179 1134L273 1114L332 1143L304 1368L227 1363L139 1272Z')
  }
  return function draw(ctx,f,line,strength,opt,duo){
    const t=f-677,s=(a,b)=>ease(a,b,t),beat=(a,b,c,d)=>s(a,b)-s(c,d)
    const blink=(...pts)=>Math.max(...pts.map(a=>beat(a,a+2,a+3,a+5)))
    const ask=beat(5,20,26,47),stress=beat(49,70,78,101),wait=s(105,121)
    const answer=beat(118,130,135,147),sip=beat(36,58,66,92)
    const j=f-line.f,ch=line.chars.findLast(([k])=>k<=j)?.[1]||''
    const talk=line.who===(emma?'E':'I')&&line.env[j]>.085&&!/[ .,!?mbp]/.test(ch)
    const expression={
      mouth:!talk?'-':/[ouåö]/.test(ch)?'o':/[ieyä]/.test(ch)?'e':'a',
      gaze:emma?.88-.85*beat(39,44,55,59):-.9+1.53*beat(26,30,87,93),
      down:emma?-.30-.38*stress:.32+.49*sip,
      blink:emma?blink(34,90,137):blink(12,86,115)
    }
    const lean=strength*(emma?1+2*ask+3*stress-2*wait:-2*answer+1*sip)
    const tilt=(opt.tilt||0)+strength*(emma?-2-6*ask+5*stress-4*wait:2+4*sip-8*answer)
    const upperAngle=strength*(emma?3-10*ask-17*stress+4*wait:3-10*sip-8*answer)
    const foreAngle=strength*(emma?-22*ask-35*stress+4*wait:-35*sip-32*answer)
    const grip=strength*(emma?-5*ask+4*stress:-4*sip+4*answer)+(opt.roll||0)
    // Both cels end at the waist. Frame Emma lower so their eyes and shoulders differ in height.
    const [x,waist,size]=duo
      ? (emma?[70,492,.292]:[349,466,.336])
      : [emma?229:203,468,.336]
    const root=new DOMMatrix().translate(x,waist-size*1370).scale(size).multiply(about([550,1300],lean))
    const head=root.multiply(about(neck,tilt))
    const joint=connect(root,shoulder,elbow,wrist,upperAngle,foreAngle,grip,opt.target,[[-28,17],[-58,26]])
    const {arm,sleeve,palm,up,fore:fa}=joint
    const renderHead=c=>drawHead(c,expression)
    function hold(c){c.drawImage(can,0,0);c.drawImage(hand,0,0)}
    const joints=[point(root,shoulder),point(arm,elbow),point(sleeve,wrist),point(palm,emma?[485,971]:[445,1117])]
    ctx.save();ctx.scale(ctx.canvas.width/800,ctx.canvas.height/450)
    if(opt.parts){
      ctx.fillStyle='#2e222b';ctx.fillRect(0,0,800,450)
      for(const [part,x,y,scale,lx,ly,label] of [
        [body,-20,-134,.29,130,296,'Kropp'],[renderHead,245,0,.28,400,216,'Huvud'],
        [upper,582,-145,.29,648,252,'Överarm'],[fore,238,-58,.33,321,418,'Underarm'],
        [hold,emma?351:363,emma?-15:-63,.36,520,418,'Hand och burk']
      ]){
        place(ctx,new DOMMatrix().translate(x,y).scale(scale),part)
        ctx.fillStyle='#ffdfb4';ctx.font='bold 15px system-ui';ctx.textAlign='center';ctx.fillText(label,lx,ly)
      }
    }else{
      place(ctx,root,body)
      cloth(ctx,upper,arm,[0,568,458,780],[[shoulder,184,-up],[elbow,154,(fa-up)/2]],opt)
      place(ctx,head,renderHead)
      place(ctx,palm,hold)
      cloth(ctx,fore,sleeve,[25,967,419,435],[[elbow,emma?155:104,(up-fa)/2],[wrist,emma?112:81,grip-fa]],opt)
      if(opt.bones)guides(ctx,joints,point(root,neck))
    }
    ctx.restore()
    return {joints,root,arm,sleeve,palm,head}
  }
}

const takes=[[677,825,'Emma och Ingrid'],[677,825,'Emma'],[677,825,'Ingrid'],[3614,3657,'Kepsen']]
function makeDemo(images,lines,stage){
  const ctx=stage.getContext('2d',{willReadFrequently:true})
  const cloth=clothRenderer(stage)
  const card=makeCardRig(prepare('card',images),cloth)
  const emma=makeLead(images[1],true,cloth),ingrid=makeLead(images[2],false,cloth)
  let original
  return function draw(f,wire=false,strength=1,opt={}){
    const shot=opt.shot??(f>=3614?3:0)
    if(shot===3&&opt.mode==='mesh'){
      original??=makeScene([images[0],null,null,null,null,images[3]],lines,stage)
      return original(f,wire,strength)
    }
    const line=lines.find(v=>v.f<=f&&f<v.end)||{chars:[],env:[],f}
    const zoom=shot===3?1.4:1.14
    ctx.clearRect(0,0,stage.width,stage.height)
    ctx.save();ctx.scale(stage.width/800,stage.height/450)
    ctx.drawImage(images[3],shot===3?-135:-45,-55,800*zoom,450*zoom)
    ctx.fillStyle='rgba(25,27,42,.49)';ctx.fillRect(0,0,800,450)
    const light=ctx.createRadialGradient(40,105,5,40,105,540)
    light.addColorStop(0,'rgba(200,43,43,'+(.34+.045*Math.sin(f/12))+')')
    light.addColorStop(1,'rgba(133,23,53,0)')
    ctx.fillStyle=light;ctx.fillRect(0,0,800,450)
    ctx.restore()
    const control={...opt,bones:wire,parts:opt.mode==='parts'}
    if(shot===3)return card(ctx,f,line,strength,control)
    if(shot===0&&!control.parts){
      const other={mode:opt.mode,bones:wire}
      const a=emma(ctx,f,line,strength,opt.who===1?other:control,true)
      const b=ingrid(ctx,f,line,strength,opt.who===1?control:other,true)
      return {...(opt.who===1?b:a),both:[a,b]}
    }
    return (shot===2||shot===0&&opt.who===1?ingrid:emma)(ctx,f,line,strength,control,false)
  }
}
