/* Emma • Graphic Cutout. Standalone SVG renderer. No clock or DOM dependency.
   x, y = gaze [-1,1], positive right/down. tilt = degrees clockwise.
   lids = closure [0,1], slant = lid angle [-1,1], asym = offset [-1,1].
   open = mouth aperture [0,1]. Each instance needs its own id prefix. */
const Emma = (() => {
  const base = { x:.78, y:0, tilt:0, lids:0, slant:0, asym:0, mouth:'flat', open:0 };
  const presets = {
    Neutral: {...base},
    Skeptisk: {...base,x:-.86,y:.04,asym:-.95,tilt:6,slant:.10},
    'Självgod': {...base,x:-.76,y:.14,slant:.13,tilt:-6,mouth:'smile'},
    Irriterad: {...base,x:.4,slant:.95,tilt:3,mouth:'teeth',open:.52},
    Orolig: {...base,x:.15,y:.8,tilt:-8,slant:-.8,mouth:'sad'},
    'Påkommen': {...base,x:0,y:-.74,tilt:2,mouth:'o',open:.56}
  };
  const names = {flat:'Neutral',smile:'Leende',sad:'Ledsen',talk:'Tal',o:'Rund',teeth:'Tänder'};
  const clamp=(n,a=-1,b=1)=>Math.min(b,Math.max(a,n));
  const num=n=>Number(n.toFixed(3));
  const ink='#201520';
  function normalize(input){
    const p={...base,...input};
    for (const k of Object.keys(base)) {
      if(k==='mouth'){ if(!Object.hasOwn(names,p[k]))p[k]='flat';continue; }
      const n=Number(p[k]);
      p[k]=Number.isFinite(n)?clamp(n,...(k==='tilt'?[-23,23]:['open','lids'].includes(k)?[0,1]:[-1,1])):base[k];
    }
    return p;
  }
  const lip='#bb102a', seam='#650f27', shine='#f96655';
  function mouth(shape,a){
    const rim=`stroke="${lip}" stroke-width="9" stroke-linejoin="round"`;
    if(shape==='o')return `<ellipse rx="${num(4+6*a)}" ry="${num(2+14*a)}" fill="${ink}" ${rim} paint-order="stroke"/>`;
    if(shape==='teeth'){
      const y=num(-2-16*a);
      const d=`M-18 4 Q-16 ${y} 0 ${y} Q16 ${y} 18 4Z`;
      return `<path d="${d}" ${rim}/><path d="${d}" fill="#ffebce" stroke="${ink}" stroke-width="2.4" stroke-linejoin="round"/>
        <path d="M-6 4 V${y+1} M6 4 V${y+1}" stroke="${ink}" stroke-width="2.6"/>`;
    }
    if(shape==='talk'&&a>=.03){
      // Keep the lip thickness constant as the jaw opens.
      const k=.2+.95*a, y=num(-6*k), bottom=num(17*k);
      const d=`M-17 ${y} Q-2 ${num(-8*k)} 17 ${y} Q17 ${bottom} 1 ${bottom} Q-13 ${bottom} -17 ${y}Z`;
      return `<path d="${d}" fill="${ink}" ${rim} paint-order="stroke"/>
        <path transform="scale(1 ${num(k)})" d="M-10 8 Q-1 4 8 12 Q-2 19 -10 8Z" fill="#ec7769"/>`;
    }
    const w=shape==='flat'||shape==='talk'?14:17;
    const y=shape==='smile'?-5:shape==='sad'?5:0, end=shape==='smile'?-9:y;
    const bend=shape==='smile'?7:shape==='sad'?-10:0;
    const mid=(y+2*bend+end)/4, gap=shape==='talk'?0:num(18*a);
    const top=`M-${w} ${y} Q0 ${bend} ${w} ${end}`;
    return `<path fill="${lip}" d="M-${w} ${y} Q-5 ${(y+bend)/2-7} 0 ${mid-3} Q5 ${(end+bend)/2-7} ${w} ${end} Q0 ${bend+gap+11} -${w} ${y}Z"/>
      <path d="${top} Q0 ${bend+gap} -${w} ${y}Z" fill="${ink}" stroke="${seam}" stroke-width="2" stroke-linejoin="round"/>
      <path d="M-4 ${mid+gap/2+3}q2 .8 5 0" fill="none" stroke="${shine}" stroke-width="1.2" stroke-linecap="round"/>`;
  }
  // Lens coordinates keep the pupils clipped even at extreme diagonal gaze.
  function eye(p,s,id){
    const y= num(-8+13*p.y+9*p.asym*s);
    const angle=num(-s*15*p.slant);
    const x=num(p.x*(30-4*Math.abs(p.y)));
    const blink=p.lids;
    const start=num(y+(6-y)*blink);
    const dotY=num(start+6+(1-blink)*Math.max(0,-p.y*17));
    return '<g clip-path="url(#'+id+'-lens)" fill="'+ink+'"><g transform="rotate('+angle+')"><ellipse cx="'+x+'" cy="'+dotY+'" rx="5.05" ry="'+num((1-blink)*8.55)+'"/><rect x="-42" width="84" height="5.4" y="'+num(start-2.7)+'" rx=".7"/></g></g>';
  }
  function update(p,id){
    p=normalize(p);
    return {rotation:'rotate('+num(p.tilt)+' 187 253)',left:eye(p,-1,id),right:eye(p,1,id),lips:mouth(p.mouth,p.open)};
  }
  function paint(svg,p){
    const data=update(p,svg.id);
    svg.querySelector('[data-part="head"]').setAttribute('transform',data.rotation);
    svg.querySelector('[data-part="rear"]').setAttribute("transform",data.rotation);
    for(const key of ['left','right','lips']){
      const el=svg.querySelector('[data-part="'+key+'"]');
      if(el.__shape!==data[key]){el.innerHTML=data[key];el.__shape=data[key]}
    }
  }
  function frame(cx,phase){
    let flecks='';
    for(let i=0;i<27;i++){
      const n=phase+23*i, a=num(i*360/27+Math.sin(n)*2);
      flecks+='<path transform="rotate('+a+')" fill="'+['#542007','#7c370f','#642609','#aa541b','#5b2009'][i%5]+'" d="M-6 -54L'+num(5+3*Math.sin(n))+' -54l3 7 -5 6 -9 -1 2 -7Z"/>';
    }
    return '<g transform="translate('+cx+' 0)"><circle r="47.4" fill="none" stroke="#984516" stroke-width="12.6"/><g clip-path="url(#ringID)">'+flecks+'</g></g>';
  }
  function svg(input={},id='emma',texture=true){
    if(!/^[A-Za-z][A-Za-z0-9_-]*$/.test(id))throw Error('Invalid SVG id');
    const p=normalize(input),u=update(p,id);
    const refs=(frame(0,1)+frame(103,2)).replaceAll('ringID',id+'-ring');
    let ribs='';
    for(let i=0;i<17;i++) {
      const t=Math.PI*(.03+.94*i/16);
      const x=num(169+86*Math.cos(t)), y=num(339+60*Math.sin(t));
      ribs+='<path d="M'+x+' '+y+'l'+num(-21*Math.cos(t))+' '+num(-22*Math.sin(t))+'"/>';
    }
    return `<svg id="${id}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 500" role="img" aria-label="Emma i trekvart">
    <defs>
      <clipPath id="${id}-lens"><circle r="41.7"/></clipPath>
      <clipPath id="${id}-ring"><path clip-rule="evenodd" d="M53.6 0 A53.6 53.6 0 1 0 -53.6 0 A53.6 53.6 0 1 0 53.6 0 M41.3 0 A41.3 41.3 0 1 0 -41.3 0 A41.3 41.3 0 1 0 41.3 0"/></clipPath>
      ${texture?`<filter id="${id}-grain" color-interpolation-filters="sRGB" x="0%" y="0%" width="100%" height="100%">
       <feTurbulence type="fractalNoise" baseFrequency=".67" numOctaves="3" stitchTiles="stitch" seed="14" result="n"/>
       <feColorMatrix in="n" type="saturate" values="0"/>
       <feComponentTransfer><feFuncR type="linear" slope="3.1" intercept="-1.05"/><feFuncG type="linear" slope="3.1" intercept="-1.05"/><feFuncB type="linear" slope="3.1" intercept="-1.05"/><feFuncA type="linear" slope="0" intercept="1"/></feComponentTransfer>
       <feComposite in2="SourceGraphic" operator="in" result="speckle"/>
       <feComposite in="SourceGraphic" in2="speckle" operator="arithmetic" k2=".903" k3=".097"/>
      </filter>`:''}
    </defs>
    <g ${texture?'filter="url(#'+id+'-grain)"':''}>
    <g transform="translate(60 30)">
      <g data-part="body">
        <path fill="#8e1e33" d="M-17 470Q-12 379 31 341Q63 311 111 328L217 322Q273 319 315 350Q356 381 380 470Z"/>
        <path d="M99 326Q119 312 216 320L239 325Q230 378 171 378Q110 376 99 326Z" fill="#521622"/>
        <g fill="none" stroke="#551522" stroke-width="3.35">${ribs}</g>
        <path d="M19 470L36 417L33 470M326 470L315 404L342 470" fill="#66192a"/>
        <path d="M20 382l-7 27m18 -23l-7 28m19 -24l-7 27m19 -23l-7 26m19 -22l-7 26" stroke="#641629" stroke-width="3.4"/>
      </g>
      <g data-part="rear" transform="${u.rotation}"><path data-part="bob" fill="#311522" d="M53 264 Q4 208 51 142 L112 63 C154 4 267 1 315 70 L379 158Q416 220 361 288L347 288L344 260L325 288L99 288L87 268L86 286Z"/></g>
      <path data-part="neck" d="M156 231L214 231L190 375 Q155 380 135 366Z" fill="#ff887d"/>
      <g data-part="head" transform="${u.rotation}">

        <path data-part="face" fill="#ff887d" d="M142 129L171 120L180 92L184 119L216 113L230 134L239 109L259 107L259 71L284 101L312 98L335 145L324 213Q301 300 230 295Q157 294 146 242Z"/>
        <g transform="translate(207 174) rotate(-4.6)">
          <circle r="45" fill="#ff887d"/><circle cx="103" r="45" fill="#ff887d"/><g data-part="left">${u.left}</g><g transform="translate(103 0)" data-part="right">${u.right}</g>
          <g data-part="glasses">
            <path d="M-61 -14H-49V2H-61Z M151 -14H164V2H151Z M44 -14Q51 -19 61 -14V1Q51 -4 44 1Z" fill="#80350e"/>
            ${refs}
          </g>
        </g>
        <g data-part="freckles" fill="#9f3f30" opacity=".55">
          <circle cx="192" cy="236" r="1.9"/><circle cx="202" cy="245" r="1.5"/><circle cx="211" cy="233" r="2.2"/>
          <circle cx="222" cy="240" r="1.8"/><circle cx="234" cy="230" r="1.55"/><circle cx="278" cy="227" r="1.65"/>
          <circle cx="285" cy="234" r="2"/><circle cx="291" cy="224" r="1.4"/><circle cx="298" cy="230" r="1.8"/>
        </g>
        <path data-part="nose" d="M259 201l11 22 -11 5" fill="none" stroke="#9e382b" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
        <g data-part="lips" transform="translate(254 264) rotate(-4)">${u.lips}</g>
      </g>
    </g></g></svg>`;
  }
  return {svg,paint,normalize,presets,names,base,mouth};
})();
if(typeof module!=='undefined') module.exports=Emma;
