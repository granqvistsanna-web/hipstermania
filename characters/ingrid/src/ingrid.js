/* Ingrid • Graphic Cutout. Standalone SVG renderer. No clock or DOM dependency.
   x, y = gaze [-1,1], positive right/down. tilt = degrees clockwise.
   lids = closure [0,1], slant = lid angle [-1,1], asym = offset [-1,1].
   open = mouth aperture [0,1]. Each instance needs its own id prefix. */
const Ingrid = (() => {

  const base={x:-.75,y:0,tilt:0,lids:0,slant:0,asym:0,mouth:'flat',open:0,sway:0};
  const presets={
    Neutral:{...base},
    Skeptisk:{...base,x:-.92,tilt:5,asym:-1,slant:.18},
    Road:{...base,x:-.62,y:.22,tilt:-6,lids:.19,mouth:'smile'},
    Irriterad:{...base,x:-.44,slant:.88,tilt:-3,mouth:'teeth',open:.36},
    Uttråkad:{...base,x:.58,y:.36,lids:.35,tilt:8,mouth:'sad'},
    Förvånad:{...base,x:-.20,y:-.88,asym:.18,tilt:2,mouth:'o',open:.5}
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
  const lip='#db587b', seam='#792f48', shine='#ffabb0';
  function mouth(shape,a){
    const rim=`stroke="${lip}" stroke-width="8" stroke-linejoin="round"`;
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
  // The cut paper eye whites retract behind a straight upper lid.
  function eye(p,s,id){
    const w=s<0?27:30,k=1-p.lids;
    const h=(18-6*p.y)*k,top=10*(1-k)+k*(p.y*7+6*p.asym*s);
    const angle=num(4-s*14*p.slant*k),x=num((w-7)*p.x);
    const dy=num((6+4*p.y)*k);
    const clipId=id+(s<0?'-left':'-right');
    const sclera='M-'+w+' 0 H'+w+' C'+(w-1)+' '+num(h*1.48)+' '+(-w+1)+' '+num(h*1.15)+' -'+w+' 0Z';
    return '<g transform="translate(0 '+num(top)+') rotate('+angle+')"><clipPath id="'+clipId+'"><path d="'+sclera+'"/></clipPath><path d="'+sclera+'" fill="#ffdbbd"/><ellipse clip-path="url(#'+clipId+')" cx="'+x+'" cy="'+dy+'" rx="5.6" ry="'+num(7.7*k)+'" fill="'+ink+'"/><path d="M-'+w+' 0 H'+w+'" stroke="'+ink+'" stroke-width="5.5"/></g>';
  }
  // Shared pivot below the ear. The neckline stays stitched to the jacket.
  function update(input,id){
    const p=normalize(input), rad=Math.PI*p.tilt/180;
    const point=(x,y)=>[num(1280+(x-1280)*Math.cos(rad)-(y-370)*Math.sin(rad)),num(370+(y-370)*Math.cos(rad)+(x-1280)*Math.sin(rad))].join(' ');
    const neck='M'+point(1253,389)+' Q'+num(1240+Math.min(0,p.tilt)*.32)+' 447 1211 522 L1220 529 Q'+num(1282-Math.min(0,p.tilt)*.68)+' 441 '+point(1325,377)+' L'+point(1273,345)+'Z';
    return {rotation:'rotate('+num(p.tilt)+' 1280 370)',neck,
      left:eye(p,-1,id),right:eye(p,1,id),lips:mouth(p.mouth,p.open),
      fringe:'rotate('+num(-p.tilt*.19+p.sway*2.7)+' 1290 148)',
      hoops:'rotate('+num(-p.tilt*.82+p.sway*6)+' 1380 350)'};
  }
  function paint(svg,p){
    const u=update(p,svg.id);
    const part=k=>svg.querySelector('[data-part="'+k+'"]');
    part('neck').setAttribute('d',u.neck);
    for(const k of ['head','fringe','hoops'])part(k).setAttribute('transform',k==='head'?u.rotation:u[k]);
    for(const k of ['left','right','lips']){
      const el=part(k);
      if(el.__shape!==u[k]){el.innerHTML=u[k];el.__shape=u[k]}
    }
  }
  function svg(input={},id='ingrid',texture=true){
    if(!/^[A-Za-z][A-Za-z0-9_-]*$/.test(id))throw Error('Invalid SVG id');
    const u=update(input,id);
    return `<svg id="${id}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 500" role="img" aria-label="Ingrid i trekvart">
    <defs>
      ${texture?`<filter id="${id}-grain" color-interpolation-filters="sRGB" x="0%" y="0%" width="100%" height="100%">
       <feTurbulence type="fractalNoise" baseFrequency=".67" numOctaves="3" stitchTiles="stitch" seed="14" result="n"/>
       <feColorMatrix in="n" type="saturate" values="0"/>
       <feComponentTransfer><feFuncR type="linear" slope="3.1" intercept="-1.05"/><feFuncG type="linear" slope="3.1" intercept="-1.05"/><feFuncB type="linear" slope="3.1" intercept="-1.05"/><feFuncA type="linear" slope="0" intercept="1"/></feComponentTransfer>
       <feComposite in2="SourceGraphic" operator="in" result="speckle"/>
       <feComposite in="SourceGraphic" in2="speckle" operator="arithmetic" k2=".903" k3=".097"/>
      </filter>`:''}
    </defs>
    <g ${texture?'filter="url(#'+id+'-grain)"':''}>
    <g transform="translate(-815 14) scale(.85)">
      <g data-part="body">
        <path fill="#526f91" d="M1009 572 Q1027 451 1097 397 L1197 321 L1323 374 Q1468 374 1500 572Z"/>
        <path fill="#1e1b25" d="M1169 413 L1292 396 L1286 572 H1158Z"/>
        <path fill="#395370" d="M1267 572 L1295 397 L1372 380 L1394 538 L1332 525 L1352 572Z"/>
        <path fill="#597697" d="M1278 572 L1302 396 L1365 369 L1382 506 L1320 496 L1345 572Z"/>
        <path fill="#496581" d="M1015 572 Q1022 451 1111 391 L1168 355 L1106 530 L1084 572Z"/>
        <path fill="#58799d" d="M1092 572 L1158 377 L1216 336 L1194 572Z"/>
        <path fill="#426082" d="M1100 572 L1197 328 L1212 357 L1169 572 L1138 572 L1147 541Z"/>
        <g fill="none" stroke="#99a4ac" stroke-width="5.8" stroke-linejoin="round">
          <path d="M1058 572 L1114 414 L1134 422 M1113 391 Q1010 483 1009 572"/>
          <path d="M1197 325 L1105 532 L1170 503 L1193 338 M1149 513 L1172 572"/>
          <path d="M1285 572 L1318 381 M1365 369 L1385 505 L1324 496 L1346 572"/>
          <path d="M1398 572 L1397 459 Q1410 406 1436 420 M1096 572 L1145 554 L1151 572"/>
        </g>
        <circle cx="1133" cy="568" r="6" fill="#d5c6b0"/>
      </g>
      <path data-part="neck" d="${u.neck}" fill="#ff887d"/>
      <g data-part="head" transform="${u.rotation}">
        <g data-part="hair" fill="#c99554">
          <path d="M1193 365 Q1163 307 1181 231 Q1194 157 1280 136 Q1346 116 1389 176 Q1430 218 1387 309 L1369 354 L1324 332 L1225 285 L1202 271 Q1184 333 1193 443 Q1172 380 1174 319Z"/>
          <circle cx="1349" cy="93" r="66.7"/>
          <path d="M1296 144 Q1242 125 1236 50 Q1231 90 1253 115 Q1215 87 1182 112 Q1245 93 1296 162Z"/>
          <path d="M1351 149 Q1440 152 1432 249 Q1424 155 1341 152 M1371 142 Q1449 147 1452 221 Q1431 153 1367 153Z"/>
          <path d="M1202 213 Q1141 248 1144 339 Q1158 245 1215 211Z"/>
        </g>
        <path data-part="face" fill="#ff887d" d="M1203 249 L1293 161 L1369 292 C1418 262 1438 346 1375 360 L1355 360 L1320 400 Q1289 434 1256 425 C1232 419 1218 405 1217 386 L1216 365 L1180 370 Q1174 371 1178 365 L1205 327Z"/>
        <path d="M1203 249 L1256 260 L1205 327Z" fill="#f3a27c"/>
        <path d="M1205 327 L1256 260" stroke="#ffd0ad" stroke-width="1.7"/>
        <g data-part="freckles" fill="#9f3f30" opacity=".55">
          <circle cx="1215" cy="315" r="1.9"/><circle cx="1223" cy="328" r="2.2"/><circle cx="1231" cy="310" r="2.4"/>
          <circle cx="1240" cy="322" r="1.8"/><circle cx="1251" cy="312" r="2.1"/><circle cx="1263" cy="319" r="1.65"/>
          <circle cx="1279" cy="314" r="2"/><circle cx="1290" cy="325" r="2.3"/><circle cx="1299" cy="309" r="1.9"/>
          <circle cx="1307" cy="331" r="2.5"/><circle cx="1318" cy="317" r="2.1"/><circle cx="1319" cy="336" r="1.65"/>
        </g>
        <g transform="translate(1229 259)" data-part="left">${u.left}</g>
        <g transform="translate(1305 265)" data-part="right">${u.right}</g>
        <g transform="translate(1252 391) rotate(4)" data-part="lips">${u.lips}</g>
        <g transform="${u.hoops}" data-part="hoops" fill="none" stroke="#ffe8cd" stroke-width="4.3" stroke-linecap="round">
          <path d="M1370 352 C1385 358 1376 394 1367 371 Q1365 364 1366 361"/>
          <path d="M1388 347 C1400 348 1397 381 1386 370 Q1382 365 1383 359"/>
        </g>
        <path data-part="fringe" transform="${u.fringe}" fill="#ca9757" d="M1290 147 Q1328 239 1328 342 Q1328 442 1334 508 Q1338 343 1327 259 Q1314 174 1290 147Z"/>
      </g>
    </g></g></svg>`;
  }
  return {svg,paint,normalize,presets,names,base,mouth};
})();
if(typeof module!=='undefined')module.exports=Ingrid;
