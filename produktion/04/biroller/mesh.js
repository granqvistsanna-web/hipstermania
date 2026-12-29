// Coordinates in sheet pixels, with y=0 at scanline 590. Pivots sit at
// the base of the skull. The same UVs follow the triangles through the cut.
const shots = [
  [2526,2555,'Kepsen · Sucken'],
  [3315,3397,'Baskern · Andra terminen'],
  [3614,3657,'Kepsen · Plastkortet'],
  [3787,3876,'Killarna · Mer uppåt'],
  [4148,4178,'Killarna · Ur funktion'],
  [4730,4754,'Vakten · Första Mm'],
  [4843,4875,'Vakten · Andra Mm']
]
const actors = {
  // sheet, x bounds, y bounds, neck, mouth and eyelids (centre, half-width, angle)
  sigh:  [0,480,826,30,469,662,286],
  nurse: [1,980,1410,0,470,1193,204,[1238,139,-.24],[[1195,83,20,-.23],[1235,74,11,-.18]]],
  card:  [0,875,1420,30,469,1121,279,[1204,222,-.29],[[1163,174,25,-.25],[1211,160,14,-.27]]],
  point: [2,527,922,61,475,705,305,[756,245,-.24],[[705,182,18,-.07],[761,175,15,-.06]]],
  agree: [3,485,899,56,471,705,308,null,[[740,188,21,.29],[786,200,11,.3]]],
  quiet: [2,943,1332,61,475,1125,314,null,[[1159,216,19,.14],[1218,224,17,.15]]],
  hide:  [3,945,1386,57,471,1159,316,null,[[1167,250,23,-.08],[1223,246,14,-.08]]],
  guard: [4,952,1440,49,470,1194,245,null,[[1171,164,23,0],[1224,164,23,0]]]
}
const ease=(a,b,t)=>{const u=Math.max(0,Math.min(1,(t-a)/(b-a)));return u*u*(3-2*u)}
const pi=Math.PI
function canvas(w,h){
  const c=document.createElement('canvas')
  c.width=w;c.height=h
  return c
}
function prepare(name,images){
  const [id,left,right,top,bottom,cx,cy,mouth,eyes]=actors[name]
  const w=right-left,h=bottom-top
  const base=canvas(w,h),b=base.getContext('2d')
  b.drawImage(images[id],-left,-590-top)
  const pixels=b.getImageData(0,0,w,h),d=pixels.data
  // Only key the pale green paper. Gold, ivory, coral and dark denim stay opaque.
  for(let i=0;i<d.length;i+=4){
    const r=d[i],g=d[i+1],blue=d[i+2]
    d[i+3]=255*(1-ease(121,179,g)*ease(-9,3,g-r)*ease(-10,7,g-blue))
  }
  b.putImageData(pixels,0,0)
  const cel=canvas(w,h),c=cel.getContext('2d',{willReadFrequently:true})
  // Replace only the printed mouth and the pupils. Sample adjacent paper
  // on the same cheek so the replacement absorbs the grain of the drawing.
  const sample={nurse:[1199,127],card:[1173,219],agree:[721,213],point:[702,249],
    quiet:[1146,272],hide:[1149,270],guard:[1162,203]}[name]
  function patch(x,y,angle,rx,ry){
    b.save();b.translate(x-left,y-top);b.rotate(angle)
    b.beginPath();b.roundRect(-rx,-ry,2*rx,2*ry,3);b.clip()
    b.drawImage(images[id],sample[0]-9,590+sample[1]-7,18,14,-rx,-ry,2*rx,2*ry)
    b.restore()
  }
  if(mouth)patch(...mouth,15,10)
  if(eyes)for(const [x,y,r,a] of eyes)patch(x-4.5*Math.sin(a),y+4.5*Math.cos(a),a,r+.5,8)
  const paper=b.getImageData(0,0,w,h)
  const vertices=[],indices=[],edges=[]
  const nx=Math.ceil(w/10),ny=Math.ceil(h/10)
  for(let j=0;j<=ny;j++)for(let i=0;i<=nx;i++){
    const u=i/nx,v=j/ny,x=left+u*w,y=top+v*h
    let neck=1-ease(cy-24,cy+75,y),arm=0
    if(name==='point'){
      arm=ease(787,821,x)*(1-ease(322,470,y))
      neck*=1-ease(780,825,x)
    }else if(name==='card'){
      // The sloping gap between the jaw and the hand is the transition.
      // All four corners of the red card receive the same displacement.
      arm=ease(1484,1550,x+y)*(1-ease(375,465,y))*ease(1095,1210,x)
      neck*=1-ease(1484,1550,x+y)
    }else if(name==='nurse'){
      arm=ease(249,303,y)*(1-ease(360,435,y))*ease(1065,1160,x)*(1-ease(1253,1310,x))
    }else if(name==='quiet'){
      arm=ease(1160,1210,x)*ease(300,342,y)*(1-ease(412,470,y))
    }
    const idx=vertices.length
    vertices.push({x,y,u,v,neck,arm,body:1-ease(cy,bottom,y)})
    if(j&&i){
      indices.push(idx-nx-2,idx-nx-1,idx,idx-nx-2,idx,idx-1)
      edges.push(idx-nx-2,idx,idx-1,idx,idx-nx-1,idx)
    }
  }
  return {vertices,edges:new Uint16Array(edges),indices:new Uint16Array(indices),cx,cy,bottom,paper,cel,c,left,top,mouth,eyes}
}

function face(r,p,line,f){
  const {c,cel,paper,top,left,eyes,mouth}=r
  c.putImageData(paper,0,0)
  c.save();c.translate(-left,-top)
  c.fillStyle=c.strokeStyle='#301f28'
  if(eyes)for(const [x,y,rad,a] of eyes){
    c.save();c.translate(x,y);c.rotate(a)
    c.lineWidth=rad>19?4:3.5
    c.beginPath();c.moveTo(-rad,0);c.lineTo(rad,0);c.stroke()
    c.beginPath();c.ellipse(p.look*(rad-6),3,3.3,5*(1-p.blink),0,0,2*pi);c.fill()
    c.restore()
  }
  if(mouth){
    const j=f-line.f, ch=line.chars.findLast(([k])=>k<=j)?.[1]||''
    const vol=line.env[j]||0
    const open=(!ch||/[mbp .,!?]/.test(ch)||vol<.065)?0:Math.min(1,vol*1.35)*(/[aeiouyåäö]/.test(ch)?1:.53)
    const rounded=/[ouåöy]/.test(ch),width=10+(rounded?-3:3)*open
    c.save();c.translate(...mouth.slice(0,2));c.rotate(mouth[2])
    c.beginPath();c.roundRect(-width,-2-open*5,2*width,4+open*14,2+open*5);c.fill()
    if(open>.38&&!rounded){
      c.clip();c.fillStyle='#ffebc9';c.fillRect(-width,-3-open*5,width*2,4)
      c.fillStyle='#ae504b';c.beginPath();c.ellipse(0,3+open*9,width*.8,4,0,0,2*pi);c.fill()
    }
    c.restore()
  }
  c.restore()
}

function program(gl){
  const prog=gl.createProgram()
  function shader(type,src){
    const sh=gl.createShader(type)
    gl.shaderSource(sh,'#version 300 es\n'+src);gl.compileShader(sh)
    if(!gl.getShaderParameter(sh,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(sh))
    gl.attachShader(prog,sh)
  }
  shader(gl.VERTEX_SHADER,`
    layout(location=0) in vec4 vertex;
    out vec2 uv;
    void main(){ uv=vertex.zw; gl_Position=vec4(vertex.x/400.-1.,1.-vertex.y/225.,0.,1.); }`)
  shader(gl.FRAGMENT_SHADER,`
    precision highp float;
    uniform sampler2D sheet;
    uniform bool wire;
    in vec2 uv;
    out vec4 color;
    void main(){
      vec4 tex=texture(sheet,uv);
      if(tex.a<.02) discard;
      vec3 shade=mix(vec3(1.,.945,.89),vec3(.77,.78,.85),smoothstep(.42,1.,uv.x));
      color=wire?vec4(.45,1.,.88,.8):vec4(tex.rgb*shade,tex.a);
    }`)
  gl.linkProgram(prog)
  if(!gl.getProgramParameter(prog,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(prog))
  gl.useProgram(prog)
  gl.bindTexture(gl.TEXTURE_2D,gl.createTexture())
  for(const key of [gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T])gl.texParameteri(gl.TEXTURE_2D,key,gl.CLAMP_TO_EDGE)
  gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR)
  gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,true)
  gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA)
  gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer())
  gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,gl.createBuffer())
  gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,4,gl.FLOAT,false,0,0)
  return gl.getUniformLocation(prog,'wire')
}

function makeScene(images,lines,stage){
  const layer=canvas(stage.width,stage.height),ctx=stage.getContext('2d',{willReadFrequently:true})
  const gl=layer.getContext('webgl2',{alpha:true,preserveDrawingBuffer:true})
  if(!gl)throw Error('WebGL 2 behövs för att visa nätet.')
  const uniform=program(gl)
  const rigs=Object.fromEntries(Object.keys(actors).filter(key=>images[actors[key][0]]).map(key=>[key,prepare(key,images)]))
  return function draw(f,wire=false,strength=1,blocking=null){
    const shot=shots.findIndex(([a,b])=>f>=a&&f<b)
    if(shot<0)throw Error('Okänd bildruta '+f)
    const t=f-shots[shot][0],s=(a,b)=>ease(a,b,t),beat=(a,b,c,d)=>s(a,b)-s(c,d)
    const line=lines.find(v=>v.f<=f&&f<v.end)||{chars:[],env:[],f}
    ctx.clearRect(0,0,stage.width,stage.height)
    // En scen kan ha sin egen korridor och lägga figurerna på ett eget lager.
    if(images[5]){
      ctx.save();ctx.scale(stage.width/800,stage.height/450)
      const zoom=[1.45,1.3,1.4,1.25,1.25,1.64,1.64][shot]
      ctx.drawImage(images[5],-135,-55,800*zoom,450*zoom)
      ctx.fillStyle='rgba(25,27,42,.49)';ctx.fillRect(0,0,800,450)
      const light=ctx.createRadialGradient(40,105,5,40,105,540)
      light.addColorStop(0,'rgba(200,43,43,'+(.34+.045*Math.sin(f/12))+')')
      light.addColorStop(1,'rgba(133,23,53,0)')
      ctx.fillStyle=light;ctx.fillRect(0,0,800,450)
      ctx.restore()
    }
    gl.clear(gl.COLOR_BUFFER_BIT)
    let triangles=0
    function actor(name,x0,scale,pose){
      const r=rigs[name],p={turn:0,nod:0,lean:0,reach:0,lift:0,look:.45,blink:0,...pose}
      if(blocking){
        const placement=blocking(name,p)
        if(!placement)return
        ;[x0,scale]=placement
      }
      for(const key of ['turn','nod','lean','reach','lift'])p[key]*=strength
      face(r,p,line,f)
      const points=new Float32Array(4*r.vertices.length)
      const sin=Math.sin(p.turn),cos=Math.cos(p.turn)
      let n=0
      for(const {x,y,u,v,neck,arm,body} of r.vertices){
        const dx=x-r.cx,dy=y-r.cy
        const X=dx+body*p.lean+neck*(dx*(cos-1)-dy*sin)+arm*p.reach
        const Y=y-r.bottom+neck*(dx*sin+dy*(cos-1)+p.nod)-arm*p.lift
        points[n++]=x0+scale*X;points[n++]=457+scale*Y
        points[n++]=u;points[n++]=v
      }
      const idx=r.indices
      for(let j=0;j<idx.length;j+=3){
        const a=4*idx[j],b=4*idx[j+1],c=4*idx[j+2]
        const area=(points[b]-points[a])*(points[c+1]-points[a+1])-(points[c]-points[a])*(points[b+1]-points[a+1])
        if(!(area>0))throw Error('Vikt triangel '+name+' '+f+' '+j)
      }
      triangles+=idx.length/3
      gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,r.cel)
      gl.bufferData(gl.ARRAY_BUFFER,points,gl.STREAM_DRAW)
      gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,idx,gl.STREAM_DRAW)
      gl.uniform1i(uniform,0)
      gl.drawElements(gl.TRIANGLES,idx.length,gl.UNSIGNED_SHORT,0)
      if(wire){
        gl.uniform1i(uniform,1)
        gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,r.edges,gl.STREAM_DRAW)
        gl.drawElements(gl.LINES,r.edges.length,gl.UNSIGNED_SHORT,0)
      }
    }
    if(shot===0){
      actor('sigh',356,1.02,{turn:.09-.17*s(1,10)+.14*s(13,28),nod:-11*beat(0,10,11,25)+6*s(16,28),lean:8*s(14,28)})
    }else if(shot===1){
      const pride=s(5,19),relax=s(60,79)
      actor('nurse',457,.92,{turn:.08-.105*pride+.045*relax,nod:8-13*pride+6*relax+3*beat(27,31,34,41),
        lean:10-15*pride,reach:6*(1-pride),lift:-23+27*s(3,17)-6*s(21,28),look:.75-.46*s(6,10),blink:beat(48,50,51,54)})
    }else if(shot===2){
      const offer=s(2,26)
      actor('card',295,.98,{turn:.055-.09*s(2,14)+.04*s(17,30),nod:4*beat(8,13,16,21),lean:21*offer,
        reach:-26+38*offer,lift:-44+49*offer-6*s(30,40),look:.76-.53*s(23,26),blink:beat(3,5,6,9)})
    }else if(shot===3){
      const nod=beat(24,31,32,41),up=beat(4,20,28,43)+1.2*beat(45,65,75,89)
      actor('agree',186,1.03,{turn:-.074+.128*nod,nod:12*nod,look:-.56+1.23*s(12,16),blink:beat(52,54,55,58)})
      actor('point',538,1.01,{turn:.034-.09*up,nod:3-6*up,lean:8+8*up,
        lift:-41+43*up,reach:-6+10*up,look:.7-.45*beat(36,39,44,47),blink:beat(40,42,43,46)})
    }else if(shot===4){
      actor('hide',182,1.03,{turn:.045*s(7,18),nod:13*s(7,22),lean:-11*s(9,24),look:.22-1.11*s(2,6),blink:beat(16,18,19,21)})
      actor('quiet',530,1.01,{turn:-.1+.14*s(4,17),nod:8*s(6,21),look:-.6+1.24*s(4,7),
        lift:22-33*s(4,18),reach:5-12*s(6,19),blink:beat(2,4,5,7)})
    }else{
      const nod=shot===5?beat(1,8,9,20):0
      actor('guard',400,1.11,{nod:9*nod,turn:.024*nod,look:shot===5?-.21:.24-.48*s(8,13),blink:shot===5?beat(9,11,12,15):0})
    }
    ctx.drawImage(layer,0,0)
    return triangles
  }
}
