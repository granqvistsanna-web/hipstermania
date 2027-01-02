/* Ett oskickat svar. Diskret fiktiv avsändare. Inga uppgifter från riktiga konton. */
const {c,page,go,stop,box,round,circle,fill,line,clip,grad,halo,shadow,txt,save,paper,navy,shade,nest,wood,frame,camera,app,avatar,glass}=require('./telefon-v01.cjs')
const ink='#362c37',blue='#345e80'
function comment(){
 avatar()
 txt(-198,-411,'johan',53,blue,700)
 txt(339,-414,'1 m',38,'#806d6c',400,'Helvetica Neue','right')
 for(let [i,t] of ['Vad kan jag som','kille göra? Tar gärna','emot konkreta tips.'].entries()){
  txt(-197,-324+68*i,t,53,ink,500)
 }
 box(-359,-125,752,2,'#b4978f83')
}
function keyboard(){
 go(0,122)
 box(-394,0,788,620,grad(0,0,8,521,'#bdb3b0','#a59596'))
 const rows=['1234567890','-/:;()kr&@”','#+=.,?!’']
 for(let [k,row] of rows.entries()){
   let wide=78.6,letters=Array.from(row)
   if(k===1)letters=['-','/',':',';','(',')','kr','&','@','”']
   if(k===2){
    for(let x of [-318,318]){
     round(x-64,298,128,107,11,'#746a74')
     round(x-64,294,128,107,11,'#a4949b')
    }
    txt(-318,363,'#+=',45,ink,500,'Helvetica Neue','center')
    line('M276 347L302 322H355V372H302Z M316 336L338 358M338 336L316 358',ink,5)
   }
   let xs=k==2?-303:-353
   for(let [j,ch] of letters.entries()){
    if(k===2&&j<3)continue
    let x=k==2?-177+(j-3)*88:xs+wide*j
    let y=28+133*k
    if(k===2)wide=85
    round(x-wide*.426,y+4,wide*.852,107,11,'#746a74')
    round(x-wide*.426,y,wide*.852,107,11,'#f1e4d8')
    txt(x,y+72,ch,ch==='kr'?36:55,'#463542',400,'Helvetica Neue','center')
   }
 }
 stop()
}
function answer(draft,cursor){
 box(-393,-62,786,186,'#c7bab3')
 box(-393,-62,786,3,'#9b8585')
 round(-371,-30,549,124,25,'#9d8787')
 round(-368,-26,543,117,22,'#fff5e3')
 const active=draft.length>0
 round(199,-26,168,117,20,active?grad(199,-28,200,94,'#537da2','#33597c'):'#a79d9f')
 txt(283,51,'Skicka',42,active?paper:'#f4e3d6',600,'Helvetica Neue','center')
 if(active)txt(-321,56,draft,67,ink,500)
 if(cursor)round(active?draft.length===1?-274:-246:-321,-8,7,82,3,'#346bad')
}
function render(i,draft,cursor){
 go(507,1330,5.3,1.005)
 frame()
 go();clip('M-393 -698H393V698H-393Z')
 app();comment();keyboard();answer(draft,cursor);glass()
 stop()
 stop()
 box(0,0,1080,1920,grad(0,345,0,1860,'#1c11251a','#28132400','#28142613'))
 save('prov/Ide-konto-v02'+'/lista'+i+'.png')
}
for(let [i,draft,cursor] of [[0,'',false],[1,'',true],[2,'1',true],[3,'1)',true],[4,'1)',false]]){
 wood();render(i,draft,cursor)
}
