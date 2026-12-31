// A är källklockan. Alla kurvor kan läsas i valfri ordning.
function track(f,...keys){
 for(let j=2;j<keys.length;j+=2)
  if(f<=keys[j])return mix(keys[j-1],keys[j+1],ease(keys[j-2],keys[j],f))
 return keys.at(-1)
}
function speech(f,r){
 // Öppning, halvbredd, tänder, tunga. S-ljudet ligger på 27–29.
 const keys=r==='J'?[
 [13,0,6],[15,5,6,.22],[16,6.3,6,.12,.33],[18,1.8,7,.6],[19,3.8,10,.7],[20,2,7,.6],
 [22,6,9,.18,.4],[23,1.7,7,.35],[24,3.6,10,.62],[26,2,8,.35],[27,1.6,9,.93],[29,1.7,9,.9],
 [30,3.9,10,.68,.24],[32,2.4,8,.38],[34,1.5,7,.17],[36,0,6]
 ]:r==='E'?[[47,0,7],[48,2.1,8,.8],[50,7.8,11,.6,.84],[51,6.9,11,.48,.8],[54,0,7]]:
 [[47,0,7],[48,2.1,8,.8],[50,7.3,10,.57,.7],[52,6.2,10,.48,.65],[54,2.5,8,.2],[56,0,7],
 [126,0,6],[127,2.7,7,.43],[128,5.6,5,.1,.25],[129,5.2,4.7,.1,.22],[131,2.3,4],[132,0,5]]
 return [1,2,3,4].map(i=>track(f,...keys.flatMap(k=>[k[0],k[i]||0])))
}
function pose(f,e){
 const b=(a,z)=>ease(a,z,f),pulse=(a,h,v,j)=>b(a,h)-b(v,j)
 const heel=b(2,9)-.11*pulse(9,13,13,19)
 const no=pulse(46,50,51,58),notice=b(117,120),lift=b(120,139)
 const eye=e?b(83,86):b(79,82),turn=e?b(85,92):b(81,90)
 const smile=e?b(85,92)-b(129,140):b(83,91)-b(120,127)
 const lower=e?b(129,132):notice,lean=e?b(132,145):b(120,133)
 const blink=t=>b(t-2,t)-b(t+.5,t+3)
 const settle=pulse(86,90,90,96),inhale=pulse(39,46,46,54)
 const mouth=speech(f,e?'E':'I'),jaw=mouth[0]*.22
 const breath=Math.sin((f-12*b(95,109))*.094+(e?0:1.55))
 const x=e?231-18*heel+13*turn+32*lean:454-9*b(5,15)+28*turn-6*lean
 const y=e?246+26*heel+3*pulse(7,10,10,14)-2*inhale+2*turn:249+3*b(6,17)-1.4*inhale+2*turn-4*lift
 return {x,y:y+.85*breath,roll:e?7-5*heel+1.2*turn+7*lean:-3+3*b(5,16)-3*turn+1.5*lean,
  hx:e?13-8*heel+4*turn+9*lean:5*b(4,12)-11*turn-2*lean,
  nod:(e?2.4*pulse(7,11,11,15):-.9*b(4,12))+2.55*no+.4*breath+(e?-3:3)*turn+(e?7:4)*lean+jaw*.64,
  angle:e?-9+4*heel-2*b(8,15)+3*no-1.6*turn+24*lean:4-8*b(4,13)-2*pulse(22,31,34,41)+2*no-4*turn-10*lean-2*settle,
  yaw:e?.53+.32*b(8,15)-.12*turn+.09*lean:.37+.52*b(4,12)-1.72*turn+.15*lean-.038*settle,
  look:e?.52+.46*b(5,8)-.22*eye+.06*lower:.07+.85*b(1,4)-1.88*eye+.67*lower,
  down:e?.22-.64*b(5,8)-.17*eye+2.99*lower:.24-.44*b(1,4)+.94*eye+1.4*lower,
  blink:e?blink(6)+blink(68)+blink(130):blink(42)+blink(84)+blink(121),
  brow:e?-2-3*pulse(14,22,25,36)+3*inhale+3*smile-4*lower:-4*pulse(2,9,13,22)+2.4*no+2*smile-6*notice,
  offsetLid:e?-.7*pulse(29,38,44,50)+.53*smile:.58*pulse(19,24,34,40)-.56*smile,
  squint:.03+.16*no+.15*smile-.15*lower,
  smile:-.7+8.8*smile-.6*settle,purse:1.1*(1-smile)+1.2*lower,
  lip:e?'#70232a':'#882f42',lipTilt:(e?2.8:-3.2)*smile,inflect:-.15+smile,
  mouth,jaw,drag:4*pulse(3,8,8,15)-3*pulse(81,87,87,94)+lean,
  tuft:4*pulse(7,12,12,20)-5*settle+3*pulse(121,130,130,141),
  ring:.23*Math.sin((f-82)*.6)*pulse(81,86,88,103)+.16*pulse(4,11,11,17)-.1*pulse(123,128,128,138),
  lift,lean,smileWeight:smile}
}
function johan(f,edge,guest=false,still=0){
 const b=(a,z)=>ease(a,z,f),beat=(a,h,v,j)=>b(a,h)-b(v,j)
 const enter=b(4,17),exit=b(59,73),ask=beat(17,30,33,45),take=beat(51,55,56,62)
 const grip=b(6,13)-b(65,72),reach=enter-exit
 const mouth=guest?[0,7,0,0]:speech(f,'J'),dy=-6*ask+3*take,tx=758-55*reach
 S();if(!guest){c.beginPath();c.rect(612,0,205,H);c.clip()}
 S(tx,210,-6*reach)
 path('M-16 -23L-63 7Q-81 19 -76 86L-66 269H99L89 23L24 -28Z',grad(-75,0,80,40,'#76402a','#593125','#392323'))
 line('M-7 12L-9 254M-64 80L-27 79V122H-59','#341d1a96',1.8)
 path('M-22 -26L-47 -7L-29 31L-8 12L18 30L36 -12L23 -36Z','#38201c')
 path('M-21 -31L-46 -10L-29 25L-8 7L17 24L34 -15L22 -37Z','#633726')
 R()
 const x=tx-31*reach-5*ask+5*take,y=127+12*(1-reach)+dy
 path('M'+(tx-22)+' 193L'+(x-1)+' '+(y+19)+'L'+(x+32)+' '+(y-10)+'L'+(tx+15)+' 181L'+(tx-9)+' 220Z','#c56547')
 S(x,y,-4-6*reach+6*ask-3*take+3*exit)
 O(47,-48,16,16,'#3b1e19')
 path('M-45 -30Q-39 -65 24 -54C66 -52 63 17 30 39L-10 34Z','#371e18')
 path('M-45 -30Q-29 -40 13 -39L10 -22L24 -4L22 31L-38 31L-45 18L-46 -5Z','#e3805d')
 O(34,7,11.8,15,'#cd6749')
 const jaw=.43*mouth[0]
 path('M-40 25L14 23L18 -2L25 -1L22 38Q14 '+(66+jaw)+' -21 '+(62+jaw)+'Q-34 60 -37 25','#3b221c')
 const blink=guest?ease(29,31,still)-ease(32,35,still):beat(56,58,58,61),look=-.86+.44*beat(24,28,40,47)
 for(let s of [-1,1]){
  S(s<0?-36:-13,s<0?-1:-3,3*s)
  line('M-8 '+(blink*4)+'H9','#2b1517',1.8)
  O(look*6,3+blink,2.55,3.68*(1-blink),'#201119')
  S(0,-14-4*ask-3*take,s*7)
  path('M-11 0Q-7 -5 11 -3L13 1L-11 2Z','#49221b');R();R()
 }
 path('M-32 -3L-55 34L-29 29Z','#e78359');line('M-35 2L-55 34','#fbb069',1.3)
 lips({mouth,smile:-.6-2*take,inflect:0,lip:'#170e13'},-17,40+jaw,.99,1)
 R()
 if(guest){R();return}
 // Handens kontaktpunkt följer dörrbladet. Fingrarna släpper före karmen.
 const wx=edge-26+30*(1-grip),wy=306+13*(1-grip)
 const elx=tx-39-5*reach,ely=353-5*grip
 const arm='M'+(tx-54)+' 251Q'+(tx-52)+' 288 '+elx+' '+ely+'L'+(wx-4)+' '+wy
 line(arm,'#3c201cb8',47);line(arm,'#673929',42)
 S(wx,wy, 49)
 round(-11,-30,23,37,9,'#ca6546')
 rect(-21,-1,42,19,'#573025');rect(-20,0,40,1.45,'#8e5135')
 R();R()
}
function fingers(f,edge){
 const k=ease(6,13,f)-ease(65,72,f)
 if(k<=0)return
 S();c.beginPath();c.rect(613,0,203,H);c.clip()
 S(edge,274+13*(1-k),0,k,1)
 path('M-32 24Q-24 -10 -8 -15L-3 15L-19 35Z','#d06a4b')
 path('M-22 8Q-15 -18 6 -18C23 -18 20 9 10 14L-14 20Z','#dd7956')
 path('M-2 -13Q-4 -24 13 -19Q22 -11 14 -6Z','#e78461')
 line('M-2 -10L13 -6','#a44937',1.6)
 R();R()
}
