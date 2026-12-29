// Only cloth is skinned. Both sides of a seam share a pivot and approach
// the same intermediate orientation there. Outside the seam weights are 0.
const rad=Math.PI/180
const about=([x,y],deg)=>new DOMMatrix().translate(x,y).rotate(deg).translate(-x,-y)
const point=(m,[x,y])=>m.transformPoint({x,y})
const direction=(a,b)=>Math.atan2(b[1]-a[1],b[0]-a[0])
const lengthOf=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1])
function connect(root,shoulder,elbow,wrist,up,fore,grip,target,limits){
  if(target){
    const q=root.inverse().transformPoint(target)
    const dx=q.x-shoulder[0],dy=q.y-shoulder[1]
    const a=lengthOf(shoulder,elbow),b=lengthOf(elbow,wrist)
    const d=Math.min(a+b-2,Math.max(Math.abs(a-b)+5,Math.hypot(dx,dy)))
    const bend=Math.acos((d*d-a*a-b*b)/(2*a*b))
    const A=Math.atan2(dy,dx)+Math.atan2(b*Math.sin(bend),a+b*Math.cos(bend))
    const clamp=(angle,[lo,hi])=>Math.max(lo,Math.min(hi,angle))
    up=clamp((A-direction(shoulder,elbow))/rad,limits[0])
    fore=clamp((A-bend-direction(elbow,wrist))/rad,limits[1])
  }
  const arm=root.multiply(about(shoulder,up))
  const sleeve=arm.multiply(about(elbow,fore-up))
  const palm=sleeve.multiply(about(wrist,grip-fore))
  return {arm,sleeve,palm,up,fore,grip}
}
function guides(ctx,joints,neck){
  ctx.save();ctx.strokeStyle='#a1fbe2';ctx.lineWidth=2;ctx.beginPath()
  for(const {x,y} of joints)ctx.lineTo(x,y)
  ctx.stroke()
  for(const {x,y} of [...joints,neck]){
    ctx.fillStyle='#2b2027';ctx.beginPath();ctx.arc(x,y,6,0,2*Math.PI);ctx.fill();ctx.stroke()
  }
  ctx.restore()
}
function place(ctx,m,part){
  ctx.save();ctx.transform(m.a,m.b,m.c,m.d,m.e,m.f)
  if(typeof part==='function')part(ctx)
  else ctx.drawImage(part,0,0)
  ctx.restore()
}
function clothRenderer(stage){
  const plane=canvas(stage.width,stage.height)
  const gl=plane.getContext('webgl2',{alpha:true,preserveDrawingBuffer:true})
  if(!gl)throw Error('Studion kräver WebGL 2')
  const shader=gl.createProgram()
  for(const [type,body] of [[gl.VERTEX_SHADER,`
    layout(location=0) in vec4 pos;
    out vec2 uv;
    void main(){uv=pos.zw;gl_Position=vec4(pos.x/400.-1.,1.-pos.y/225.,0.,1.);}`],
    [gl.FRAGMENT_SHADER,`
    precision highp float;
    uniform sampler2D tex; uniform bool net;
    in vec2 uv;out vec4 frag;
    void main(){
      vec4 c=texture(tex,uv);if(c.a<.02)discard;
      frag=net?vec4(.27,.58,.52,.62):c;
    }`]]){
    const s=gl.createShader(type);gl.shaderSource(s,'#version 300 es\n'+body);gl.compileShader(s)
    if(!gl.getShaderParameter(s,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(s))
    gl.attachShader(shader,s)
  }
  gl.linkProgram(shader)
  if(!gl.getProgramParameter(shader,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(shader))
  gl.useProgram(shader)
  const net=gl.getUniformLocation(shader,'net'),cache=new WeakMap()
  gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,true)
  gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA)
  gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,gl.createBuffer())
  gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,4,gl.FLOAT,false,0,0)
  function build(cel,[x,y,w,h]){
    const tex=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,tex)
    gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,cel)
    gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR)
    const nx=Math.ceil(w/17),ny=Math.ceil(h/17),points=[],tri=[],edges=[]
    for(let j=0;j<=ny;j++)for(let i=0;i<=nx;i++){
      const n=points.length
      points.push([x+i*w/nx,y+j*h/ny])
      if(i&&j){
        tri.push(n-nx-2,n-nx-1,n,n-nx-2,n,n-1)
        edges.push(n-nx-2,n,n-1,n,n-nx-1,n)
      }
    }
    const grid={tex,points,tri:new Uint16Array(tri),edges:new Uint16Array(edges),v:new Float32Array(points.length*4)}
    cache.set(cel,grid)
    return grid
  }
  return function cloth(ctx,cel,m,rect,pins,opt){
    if(opt.mode==='rigid')return place(ctx,m,cel)
    const {tex,points,tri,edges,v}=cache.get(cel)||build(cel,rect)
    let k=0
    for(const [u,w] of points){
      let x=u,y=w
      for(const [[a,b],radius,delta] of pins){
        const dx=u-a,dy=w-b,d=Math.hypot(dx,dy)
        if(d>=radius)continue
        const t=rad*Math.max(-36,Math.min(36,delta))*(1-ease(0,radius,d))
        x+=dx*(Math.cos(t)-1)-dy*Math.sin(t)
        y+=dy*(Math.cos(t)-1)+dx*Math.sin(t)
      }
      v[k++]=m.a*x+m.c*y+m.e;v[k++]=m.b*x+m.d*y+m.f
      v[k++]=u/cel.width;v[k++]=w/cel.height
    }
    for(let i=0;i<tri.length;i+=3){
      const a=4*tri[i],b=4*tri[i+1],c=4*tri[i+2]
      if(!((v[b]-v[a])*(v[c+1]-v[a+1])>(v[c]-v[a])*(v[b+1]-v[a+1])))throw Error('Vikt triangel vid led')
    }
    gl.clear(gl.COLOR_BUFFER_BIT);gl.bindTexture(gl.TEXTURE_2D,tex)
    gl.bufferData(gl.ARRAY_BUFFER,v,gl.STREAM_DRAW)
    gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,tri,gl.STREAM_DRAW)
    gl.uniform1i(net,0);gl.drawElements(gl.TRIANGLES,tri.length,gl.UNSIGNED_SHORT,0)
    if(opt.bones){
      gl.uniform1i(net,1);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,edges,gl.STREAM_DRAW)
      gl.drawElements(gl.LINES,edges.length,gl.UNSIGNED_SHORT,0)
    }
    ctx.drawImage(plane,0,0,800,450)
  }
}
