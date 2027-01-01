// Asken i Emmas hand. Alla mått för trycket är i kartongens plan.
// Överkant = 0 vid vecket, bredd = 122. Se paket/Prince-ref.png.
function lockTidT(n,large,open){
 if(!large)return clamp(open)
 const f=delFrame-(n===2?281:4000)
 return n===2?gT(2,9,f):gT(4,11,f)
}
function askRadT(words,y,w,size,color,weight=800){
 save(61,y)
 c.fillStyle=color;c.textAlign='center';c.textBaseline='alphabetic'
 c.font=weight+' '+size+'px "Helvetica Neue",Arial,sans-serif'
 c.scale(w/c.measureText(words).width,1)
 c.fillText(words,0,0)
 restore()
}
function tryckLockT(){
 // Krona, namnet på locket och dubbelfalsen följer samma perspektiv.
 box(0,-54,122,54,grad(-4,-15,125,-47,'#711526','#9d162a','#b21e2e','#931429'))
 box(0,-54,122,54,grad(0,-53,0,0,'#ffb98a21','#70132800','#460b213a'))
 const gold=grad(50,-34,73,-46,'#bb7b35','#ffdb84','#c79045','#ffda7c')
 fill('M51 -42L56 -38L56.5 -43L60.8 -39L61 -45L65 -39L66.5 -43L67 -38L71 -42L69 -35Q61 -37 53 -35Z',gold)
 line('M53 -33Q61 -35 69 -33',gold,1.35)
 for(const [x,y] of [[51,-42.2],[56.6,-43],[61,-45],[66.5,-43],[71,-42.2]])oval(x,y,1.2,1.2,gold)
 askRadT('PRINCE',-10.6,91,24.5,'#4e1422',900)
 askRadT('PRINCE',-12,91,24.5,'#fff2dc',900)
 box(0,-2.8,122,1.75,grad(0,0,122,0,'#bf7953','#ffe8a6','#dcaa64','#ffdfa0'))
 box(0,-1.05,122,1.55,'#521120')
 line('M.8 -53L1 -3','#fa836888',1.45)
}
function tryckAskT(){
 box(0,0,122,148,grad(0,29,123,20,'#661626','#8d1226','#a3182a','#8e1225'))
 box(0,.8,122,11,grad(0,9,119,1,'#801423','#ba1e35','#8b1426'))
 box(0,11.8,122,.8,'#e1ac68')
 askRadT('R I C H   T A S T E',8.5,41,5.9,'#ffebc5',700)
 const gold=grad(54,24,71,22,'#ac6426','#ffdb79','#e9a845','#ffeda3')
 fill('M64 15C52 18 53 24 61 33C66 39 66 43 63 48C72 40 68 33 63 27C57 20 61 18 64 15Z',gold)
 fill('M55 25C49 35 64 40 60 49C68 40 56 34 55 25Z',gold)
 line('M60 26L64 32','#ffe6a3',.84)
 box(0,52,122,94,'#17141a')
 box(5.5,58,111,82,grad(6,80,113,102,'#dfcdbf','#fff6e6','#f7eadd','#edd9c4'))
 askRadT('Rökning',92,94,25.5,'#1c151b')
 askRadT('dödar.',124,79,26.5,'#1c151b')
 line('M1 1L1 146','#ffc29365',1.2)
 box(118,1,4,144,'#4d122429')
}
// Pekfinger och långfinger rundar kartongens sida. Tummen ligger mot
// framsidan. Greppet gäller bara närbilderna på asken.
function askGreppT(lid){
 const squash=lid*(1-lid)*4
 const hand='M-161 112C-131 92 -121 59 -92 39C-74 25 -64 12 -51 21C-37 31 -41 50 -53 61Q-71 83 -70 109Q-69 145 -50 151Q-54 177 -105 185L-119 181Z'
 save(0,-3*squash)
 save();clip('M-87 -20L-52 3L69 -11L72 137L-50 150L-85 126Z');c.translate(3,5)
 fill(hand,'#360e2255');restore()
 fill(hand,grad(-86,29,-70,177,'#f8a077','#df7f61','#c36050','#a74641'))
 if(tempoKlipp.look==='polished')maskeraHandT(hand)
 line('M-136 79C-109 52 -122 63 -92 39C-74 25 -64 12 -51 21C-37 31 -41 50 -53 61Q-71 83 -70 109','#752737',1.84)
 fill('M-86 37Q-62 11 -52 23Q-64 19 -81 42Z','#ffba8499')
 line('M-68 100Q-66 128 -58 136','#75273790',1.6)
 line('M-77 82Q-86 96 -83 112','#9b413974',1.6)
 restore()
 // Presstrycket skiftar lite när locket slår över.
 const d='M76 -17C62 -17 55 -12 54 0C53 13 68 19 80 15C91 12 95 -2 89 -11Q85 -17 76 -17Z'
 for(const [i,x,y,s,a] of [[3,22,119,.76,-4],[2,15,91,.91,-2],[1,7,60,1,-1],[0,7,26,.98,1]]){
  save(x+(i?0:1.75*squash),y+(i?0:-3*squash),a,s)
  save(-2,4);fill(d,'#30071868');restore()
  fill(d,grad(63,-16,75,15,'#ffa77c','#eb8865','#d96a56','#b44843'))
  if(tempoKlipp.look==='polished')maskeraHandT(d)
  line(d,'#792637',1.65)
  line('M57 -2Q60 -14 73 -14','#ffc49099',1.7)
  line('M82 -14Q86 -6 84 1','#97293858',1.35)
  restore()
 }
}
function askFramT(n,lid,st,large){
 // Håll pappret utanför greppet. Mellan handen och vecket sitter
 // samma benvita foder som i grundtagningen.
 const palm='M-117 108Q-79 84 -73 93L68 85Q84 134 68 140Q24 159 -30 167Q-54 176 -95 192Z'
 fill(palm,grad(-86,29,-70,177,'#f8a077','#df7f61','#c36050','#a74641'))
 if(tempoKlipp.look==='polished')maskeraHandT('M-113 112L-69 132L-50 151L70 138Q24 159 -30 167Q-54 176 -95 192Z')
 fill('M64 15Q91 5 92 31Q102 71 91 91Q93 117 73 135L66 130Z','#a74341')
 fill('M-87 -20L-52 3L-50 151L-85 127Z',grad(-85,0,-52,0,'#651523','#7e1727','#540d1f'))
 line('M-86 -10L-52 13','#ae623c',1)
 line('M-87 -19L-86 126L-50 151L72 137','#4f0e20',2)
 fill('M-52 3L-47 -20L-24 -23L-18 -14L35 -20L41 -31L64 -33L70 -10Z','#f0b887')
 line('M-86 -20L-52 3L69 -11M-50 -1L-46 -20L-24 -22M40 -30L64 -32','#ffebb3',1.8)
 save();c.transform(1,-14/122,2/148,1,-52,3)
 tryckAskT()
 restore()
 if(lid<.78){
  // Kanten glider upp i en båge. I vändningen täcks trycket av
  // vikningen och askens insida tar över i den befintliga riggen.
  const u=gT(.01,.78,lid),z=1-u
  const X=-52-31*u,Y=3-103*u
  const H=54*z+st*9
  const T=X-13*st,Y0=Y-H
  const p=(x,y)=>x+' '+y
  const a=p(-87,Y0-22*z),b=p(T,Y0),d=p(T+122,Y0-14)
  save()
  c.globalAlpha=1-gT(.56,.78,lid)
  fill('M-87 -20L'+a+'L'+b+'L'+p(X,Y)+'Z','#752030')
  fill('M'+a+'L'+p(35,Y0-14-22*z)+'L'+d+'L'+b+'Z',grad(-81,Y0,63,Y0-30,'#a62632','#cb3b3e','#a01f2e'))
  save()
  c.transform(1,-14/122,(X-T)/54,H/54,X,Y)
  tryckLockT()
  restore()
  line('M'+a+'L'+b+'L'+d,'#f77f63',1.55)
  restore()
 }
 askGreppT(lid)
 metrics.ask=[n,large?1:0,lid]
}

// Vikningen följer de tecknade poser som redan finns i Emma-paket.
// Vänstra hörnet x,y, högra X,Y, lodlinjens lutning och stängt locks höjd.
// Måtten gäller i råmaterialets 720 x 1280, före kroppens yttertransform.
const askVeckT=[
 [304,573,363,559,-.01,23],
 [308,558,368,544,0,23],
 [314,535,372,521,.01,22],
 [322,516,380,503,0,22],
 [331,491,388,481,-.02,23],
 [338,472,393,464,-.05,22],
 [342,466,400,457,-.06,0],
 [350,473,409,463,-.07,0],
 [358,482,418,473,-.105,0],
 [368,491,426,484,-.13,0],
 [378,499,435,498,-.18,0]
]
// Pekfingrets ovankant, relativt vecket. Låt fingrets sista led runda
// hörnet när hon lyfter asken. Alla konturer ritas i filmens upplösning.
const greppKurvaT=[
 'M-23 26C-3 13 34 10 61 20',
 'M-23 27C-4 14 33 9 61 19',
 'M-23 30C-5 16 32 8 55 18L60 22',
 'M-23 31C-5 18 27 11 44 14Q52 14 57 24L61 25',
 'M-24 30C-5 19 18 13 35 15C45 16 50 27 45 37L56 40',
 'M-24 34C-7 23 19 16 32 18C45 19 48 28 41 36L55 41',
 'M-24 35C-4 27 23 17 34 20C45 22 49 32 42 39L55 44',
 'M-25 34C-2 26 19 18 33 23C44 26 49 35 41 42L55 46',
 'M-26 34C-8 26 17 19 31 24C43 27 48 37 40 45L53 49',
 'M-26 32C-8 24 12 22 27 25C40 27 46 37 36 46L50 51',
 'M-28 31C-10 23 13 24 25 27C38 30 40 42 33 49L47 55'
]
function emmaPaketT(j,n){
 const pose=Math.min(10,Math.max(0,Math.floor((j-33)/2)))
 const [x,y,X,Y,s,h]=askVeckT[pose]
 const dx=X-x,dy=Y-y
 const a=pose<6?20:19,b=-14
 const cut=greppKurvaT[pose]
 save(x/2,y/2,0,.5)
 save();clip(cut+'L68 62V-90H-40V58Z')
 // Kartongens vänsterkant och sidstycke.
 fill('M-'+a+' -14L0 0L'+(53*s)+' 53L'+(-a+53*s)+' 39Z',
       grad(-20,0,-1,0,'#651422','#8a192a','#671322'))
 line('M-'+a+' -14l'+(55*s)+' 55','#490c1e',1.45)
 line('M-'+a+' -8L0 6','#ac6d47',.69)
 if(h){
  const lift=pose===5?7:pose===4?2:0
  const A=-a-1,B=b-h-lift*2,U=lift?4:-1,V=-h-lift
  fill('M'+(-a)+' -14L'+A+' '+B+'L'+U+' '+V+'L0 0Z','#7e1828')
  fill('M'+A+' '+B+'l'+dx+' '+dy+'L'+(U+dx*(lift?1.054:1))+' '+(V+dy)+'L'+U+' '+V+'Z',
       grad(-16,B,dx,-h,'#a62431','#c6393b','#971928'))
  line('M'+A+' '+B+'L'+U+' '+V+'l'+dx+' '+dy,'#ea7f6a',1)
  save()
  c.transform(dx/122,dy/122,-U/54,h/54,0,-lift)
  if(lift){c.scale(1.054,1);box(-1,-1,123,24,'#521120')}
  tryckLockT()
  restore()
 }else{
  // Två filter i början, ett efter att Johan har gått. Fodret skymmer nederdelen.
  const k=pose-6,L=-a-1,T=[-40,-44,-46,-49,-51][k],V=dx+3
  const topEdge=[-66,-71,-68,-68,-69][k]
  const roof='M'+L+' '+T+'L'+(L+8)+' '+(topEdge+1.5)+'L'+(V-10)+' '+topEdge+'L'+V+' '+(T+dy)+'Z'
  fill('M-'+a+' -14L'+L+' '+T+'L'+(L+8)+' '+(topEdge+1.5)+'L'+(V-10)+' '+topEdge+'L'+V+' '+(T+dy)+'L'+(dx-5)+' '+(dy-4)+'L'+dx+' '+dy+'L0 2Z',
       grad(L,T,V,dy,'#8e1c29','#581126','#461426'))
  line('M-'+a+' -14L'+L+' '+T,'#57111f',1.6)
  fill(roof,grad(-13,T,V,T,'#a62632','#bc363c','#9d2431'))
  line(roof,'#581121',1.35)
  line('M'+L+' '+T+'L'+V+' '+(T+dy),'#e97858',1.33)
  fill('M-'+a+' -14L3 -19L'+(dx-9)+' '+(dy-15)+'L'+dx+' '+dy+'L0 0Z','#471d24')
  for(let f=0;f<n;f++){
   const u=(n===1?32:22)+k*.8+f*15
   save(u,dy*.53,1.3+2*k+f*1.1)
   const top=-28+Math.max(0,2-k)*2-f*1.3
   box(-5.4,top,10.8,5-top,grad(-6,0,6,0,'#be815d','#ffe7b5','#ffe6c1','#b67658'))
   box(-5.4,top,10.8,13.3,grad(-6,0,6,0,'#aa5c3c','#e69450','#fdbd68','#ae5939'))
   oval(0,top,5.4,1.6,'#ffe9b2');oval(0,top,4,1,'#e7b072')
   restore()
  }
  save();c.transform(dx/122,dy/122,s*.46,.46,0,0)
  fill('M0 0L6 -18H28L36 -10H89L95 -18H116L122 1L0 2Z','#efbb85')
  line('M0 0L6 -18H28L36 -10H89L95 -18H116L122 1','#ffdfab',1.4)
  restore()
 }
 save()
 c.transform(dx/122,dy/122,s*.46,.46,0,0)
 tryckAskT()
 line('M122 0V145','#4d1224',3.3)
 restore()
 restore()
 line(cut,'#541523ba',1.14)
 restore()
 metrics.askHand=[j,pose,x,y,X,Y]
 if(n===1)metrics.ask=[n,0,h?0:1]
}
// Högerarmen, fingrarna och hela tröjan följer samma råbild. Hon
// erbjuder den sista med en liten lutning, sen möts deras blickar.
function sistaEmmaT(age){
 const u=age-26,j=Math.min(95,47+u)
 const fram=gT(6,23,u)-.31*gT(36,51,u)
 flowActor('E',pack,j,281,232,1.08,0,.81,0,3.8*fram)
}
