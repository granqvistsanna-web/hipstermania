function finale(){
 switch(N){
 case 16:return wipe()
 case 17:case 18:return wide(F-2472)
 case 19:return close(F-2472)
 case 20:return inside()
 case 21:case 22:return offer()
 case 23:return transfer()
 case 24:return goodbye()
 }
}
function rear(p){
 const {e,x,y,roll}=p
 S(x,y,roll)
 const col=e?'#4f1d2b':'#354c69'
 path('M-80 195L-70 32Q-64 -1 -26 -4H29Q73 -4 77 48L85 221L-80 214Z',col)
 if(e){
  for(let j=-5;j<=5;j++)line('M'+(j*6)+' 0l'+(-j*2)+' 24','#321523',3)
  line('M-29 5Q-55 65 -52 210','#201726',11)
  path('M-26 7L-18 -38H19L29 7Z','#a9524a')
 }else{
  line('M-74 43Q0 22 73 43M-41 37L-30 192M37 37L31 192M-79 166Q-8 154 78 166','#928380',4)
  path('M-26 -45H23L14 17H-17Z','#cc6956')
  path('M-52 3Q-7 -26 46 -1L59 17Q0 7 -57 21Z','#425979')
  line('M-51 2Q-8 -24 45 -2','#b09b8c',3)
 }
 R()
 S(x+p.hx,y-7+p.nod,p.angle)
 if(e){
  line('M67 -88Q101 -101 101 -64T70 -38','#6d301a',7)
  const bob='M-89 2Q-128 -50 -69 -117C-37 -165 36 -168 70 -106Q111 -35 81 -2L65 3L69 -22L59 3L-83 6Z'
  line(bob,'#bb6a52',3);path(bob,grad(-78,-125,89,6,'#49222a','#2e1926'))
 }else{
  O(-2,-79,66,79,'#c98949')
  O(11,-161,38,33,'#e1a154')
  path('M-10 -141Q-86 -162 -87 -46Q-75 -133 -18 -134M3 -141Q95 -149 76 -67Q66 -141 3 -134M-8 -139Q-69 -167 -56 -202Q-57 -169 12 -144','#f4bd6c')
  O(-54,-42,17,21,'#e68068')
  for(let j=0;j<2;j++){c.beginPath();c.ellipse(-54+j*8,-23-j*4,4,8,-.4,0,TAU);c.strokeStyle='#ffce85';c.lineWidth=2.4;c.stroke()}
 }
 R()
}
function wipe(){
 if(T<31)cam(362,284,1.36);else cam()
 const rub=B(2393,2425),lift=B(2382,2395),away=B(2426,2447),tip=B(2430,2450)
 balcony(0,rub,20*B(2464,2471))
 if(T<31){
  const i=actor(false,472,251,{down:2,angle:-11,free:[-1]}),e=actor(true,240,269,{down:2.1,angle:7,free:[1]})
  body(e,true,0);body(i,false,0)
  for(const [p,d,t] of [[i,-1,2352],[e,1,2363]]){
   const push=B(t,t+9),release=B(t+11,t+14),back=B(t+14,t+21),x=364-d*(24.46+59*(1-push)+86*back),y=354.38-54*(1-push)-46*back
   arm(p,d,x-46*d,y+27)
   if(release<1){
    const len=34,alpha=B(t+8,t+11)
    S();c.beginPath();c.rect(0,0,W,379);c.clip()
    cig(x+6*d*release,y+31*release,d*44,d,len,1-alpha,0,false);R()
   }
   pinch(x,y,d,release)
  }
  foreground();return
 }
 const rise=tip+.11*U(2440,2447,2447,2454),listen=B(2461,2471)
 const e=actor(true,195+53*tip,270-25*rise,{angle:3+5*tip-6*listen,hx:10+9*tip+6*listen,roll:7}),i=actor(false,486-10*away-12*(lift-away),250-8*(lift-away),{hx:-7+9*listen,angle:-6+10*away+6*listen,roll:-3-3*(lift-away)})
 const a=rub*TAU*1.21-1.6,sweep=lift-away
 const x=mix(424,355+24*Math.cos(a),sweep),y=mix(369,183+24*Math.sin(a),sweep)
 arm(e,-1,146,449);arm(i,1,578,449)
 arm(i,-1,x+13,y+15,[409,289])
 S(x,y,-32+12*Math.cos(a)*sweep)
 O(-2,-24,17,18,'#df7964');O(-16,-19,8,11,'#eb8a72',23)
 path('M-28 31L-30 -24Q-6 -31 26 -24L27 29Z','#48617f')
 path('M-28 7L4 13L-27 14Z','#304667')
 line('M-29 -22L25 -22M-29 3H25','#ab9687',2.4);O(14,-9,4,4,'#c6a488');R()
 rear(i);rear(e)
 arm(e,1,267+35*tip,308-49*tip,[284,369-39*tip])
 fingerHand(267+35*tip,308-49*tip,1,17-10*tip,'flat',0)
 foreground()
}
function bassist(t){
 const look=ease(20,25,t)-ease(43,48,t),blink=ease(38,40,t)-ease(41,44,t)
 S(287,232+Math.sin(.118*t),8)
 path('M-80 175L-69 27L-37 1L12 -14L63 12L84 111L52 125L43 190Z','#211c22')
 path('M-31 1L-14 -43L21 -32L11 7Q-8 26 -31 1','#b35943')
 S(6,-56,13+look*4)
 path('M-42 -23L6 -46L42 -28L44 14L21 48Q3 56 -29 14Z','#df7956')
 for(const [x,y,r] of [[-42,-8,17],[-48,-30,18],[-38,-50,20],[-22,-58,17],[2,-57,20],[23,-55,16],[39,-42,17],[34,-25,14],[9,-29,15],[-15,-21,22],[-33,-18,18]])O(x,y,r,r,'#321d1c')
 O(-28,3,9,13,'#c86a50')
 for(let x of [6,32]){
  line('M'+(x-8)+' 0l15 1','#361a1b',2.2);line('M'+(x-9)+' -8l16 -1','#593125',3)
  O(x+4-look*3,3,2.1,3*(1-blink),'#29191e')
 }
 path('M29 2L45 20L30 17Z','#ef8963')
 line('M18 30l9 1','#723128',1.8);R()
 const h=-7*(ease(18,33,t)-ease(46,66,t))
 line('M-50 85L-37 132L31 '+(50+h),'#d67455',23)
 S(43,44+h,12);round(-17,-34,33,66,5,'#786562');round(-16,-33,31,64,5,'#15141c');O(-10,-27,2,2,'#645a53')
 O(-7,8,15,12,'#dc7a57',-26);O(-16,-3-4*look,6,9,'#e38863',12)
 glow(-18,-31,47,'#adddff69','#d2ecff00');R();R()
}
function inside(){
 wetDetail()
 const x=408,y=225
 S();c.beginPath();c.arc(x,y,195,0,TAU);c.clip()
 rect(0,0,W,H,grad(0,0,0,430,'#54342a','#c68651','#925c3c'))
 for(let j=0;j<10;j++){rect(172+j*53,0,2,H,'#49292047');rect(140,j*53,540,2,'#49292047')}
 rect(185,234,171,104,'#553c32');rect(159,358,510,79,'#614132')
 line('M399 0V97','#46271c',6);path('M346 115Q354 50 404 74Q443 76 457 115Z','#ffba62')
 O(402,115,55,6,'#ffe79d');glow(403,113,154,'#ffd57d9c','#ffab3900')
 S(506+4*B(2751,2777),188-4*B(2752,2772),-2+4*B(2752,2772),.88);c.translate(-672,-127);johan(43,755,true,T);R()
 bassist(T);glow(412,180,302,'#ffb96b09','#ee883014','#2216249d');R()
 const r=random(100)
 for(let j=0;j<970;j++){
  const a=TAU*r(),radius=189+67*r()**2,u=x+Math.sin(a)*radius,v=y+Math.cos(a)*radius
  O(u,v,.6+2*r(),1+4*r(),'#18172658');O(u+.3,v+1,1,1.7,'#ffc38674')
 }

}
function palm(x,y,k=0){
 S(x,y)
 path('M72 -6L40 -16Q17 -21 3 -2L-32 -6L-25 16L4 25L47 18L75 24Z','#cb644a')
 S(1,2,k*22)
 path('M16 -1Q-9 -2 -32 -12Q-45 -15 -44 -5Q-42 6 -16 19Q2 28 24 16Z','#e27c5a')
 line('M-35 -3Q-23 5 -11 7','#b45542',1.8);R()
 path('M-9 5Q15 -11 49 -6L66 8L62 21Q30 15 11 22Q-7 26 -21 15Z','#da7455')
 S(65,7,13);rect(-5,-28,N===21?74:245,57,'#673c2e');rect(-6,-30,34,60,'#583126')
 line('M-4 -29V30','#aa7850',2);O(13,16,3,3,'#b78356');R();R()
}
function johansThumb(x,y,k){
 S(x,y)
 const t=-21+13*k
 const d='M48 4Q38 -9 13 '+(t+7)+'Q-5 '+(t+9)+' -4 '+t+'Q-1 '+(t-8)+' 16 '+(t-7)+'Q46 '+(t-6)+' 55 -2Z'
 line(d,'#a5493880',1.6);path(d,'#e88661');R()
}
function offer(){
 const open=B(2805,2824),reach=B(2793,2832),pull=B(2869,2891),panic=U(2915,2936,2952,2971)
 const extend=reach-.88*pull+.48*B(2962,3000)
 if(N===21)cam();else cam(385,219,1.58)
 balcony(open,1,20*U(2801,2807,2807,2813))
 const e=actor(true,245+36*extend,270-11*extend,{roll:4+9*extend,hx:8+17*extend,yaw:.91,angle:-8-8*U(2786,2794,2806,2827)+13*B(2942,2953),down:-.7+1.3*B(2974,2980),look:.98-.38*B(2940,2943),smile:1+3*pull-5*B(2940,2952),offsetLid:-.9,free:[-1,1]})
 const turn=B(2900,2915),i=actor(false,479-24*panic,248+11*panic,{yaw:.82-1.68*turn,angle:-3-10*panic,roll:-2-5*panic,hx:-15*panic,
 look:.93-1.88*B(2895,2898),down:-.42+1.15*turn,brow:-5*panic,offsetLid:turn,smile:-.6-2*panic,squint:.08-.21*panic,free:[-1],ring:.13*Math.sin(.31*T)*panic,tuft:3*panic})
 body(i,false,open);body(e,true,open)
 const w=U(2906,2931,2952,2975),avoid=U(2948,2958,2970,2998)
 arm(i,-1,421-49*w+61*B(2948,2964),504-240*w)
 fingerHand(421-49*w+61*B(2948,2964),504-240*w,-1,-21*w)
 packet(e,e.x-29,345+9*extend,0,0,8)
 if(open>.94&&N===21){
  const reach=B(2821,2849),x=695-113*reach,y=456-166*reach
  S();c.beginPath();c.rect(515,0,243,H);c.clip()
  line('M709 238Q733 285 '+(x+106)+' '+(y+17),'#442421',51)
  line('M709 238Q733 285 '+(x+106)+' '+(y+17),'#633727',47)
  palm(x,y);johansThumb(x,y,0);R()
 }
 hold(e,1,359+164*extend-23*w-44*avoid,335-71*extend-19*Math.sin(extend*Math.PI)+26*w+23*avoid,-22+13*extend,1,57,0,0,[348+86*extend,370-96*extend])
 foreground()
}
function transfer(){
 const contact=B(3000,3014),take=B(3012,3018),free=B(3017,3025),leave=B(3026,3046)
 cam(485,300,3.54)
 balcony(1-.94*leave,1)
 const i=actor(false,470-22*leave,185)
 body(i,false,1-leave)
 S();c.globalAlpha=.5*(1-leave);glow(600,288,91,"#ffb06891","#ff8d4200");R()
 const x=505+134*leave,y=310+13*leave
 palm(x,y,take)
 const ax=450+17*contact-79*free,ay=257+38*contact-18*free-4*Math.sin(free*Math.PI)
 S(ax-46,ay+27,76)
 rect(-25,-2,50,175,'#551c2a');R();cuff(ax-46,ay+27,76,true,52)
 const slope=15-11*free,angle=slope*rad
 cig(x+7-55*Math.cos(angle)-17*(1-contact),y-3-55*Math.sin(angle)-38*(1-contact),slope,1,57,0)
 johansThumb(x,y,take)
 pinch(ax,ay,1,free)
 cuff(ax-46,ay+27,76,true,52)
}
function goodbye(){
 const shut=B(3047,3056),crack=B(3062,3078),soft=B(3085,3100),call=U(3048,3055,3059,3075)
 cam(504,165,1.73);balcony(.064-.06*shut+.084*crack,1,7*U(3060,3065,3066,3070))
 const p=actor(false,469+9*call,252-3*call,{angle:-7+5*soft,roll:3+4*call,hx:7+3*call,yaw:.87,look:.95-.65*U(3079,3083,3090,3094),down:-.24+1.05*U(3079,3083,3090,3094),smile:-1+3.9*soft,offsetLid:-.85+.9*soft,brow:-3*call-2*soft,lipTilt:-3,ring:.06*call})
 body(p,false,0)
 S();c.globalAlpha=.87*crack
 c.transform(1,0,-.17,1,31,0)
 rect(501,64,28,219,grad(501,0,529,0,'#ffcd7200','#ffd57991','#ffdb8855','#ffe68800'));R()
}
