// Suddig källcigg över kinden. Återställ pappersytan från samma kind innan ansiktet ritas.
function cleanCheek(img){
 save()
 clip('M198 182L226 155L231 159L229 164L204 188Z')
 drawPaper(img,183,146,45,38,191,152,45,38)
 restore()
}
// Samma räta linje från läppen genom filtret till glöden, oavsett huvudets vinkel.
function straightCig(lip,x,y,s){
 const [dx,dy]=spin((lip[0]-x)/s-229,(lip[1]-y)/s-160,-19*degree)
 const len=Math.hypot(dx,dy)
 save(229+dx,160+dy,Math.atan2(-dy,-dx)/degree)
 box(0,-2.36,len,4.72,grad(0,-2.36,0,2.36,'#fff5df','#f2e3d3','#bc9d89'))
 box(0,-2.36,7.4,4.72,grad(0,-2.36,0,2.36,'#f1bc7f','#d18e52','#b46d3b'))
 box(len-2,-2.36,2,4.72,'#77534b')
 restore()
 // Pekfingret ligger framför filtret.
 fill('M190 191Q191 186 197 184L203 179Q207 178 208 182Q208 185 206 186L201 189L209 193L205 195Z','#dc8065')
 line('M192 190Q195 187 201 185L205 183','#e8896b',2.4)
 line('M206 186L201 189L209 193','#a54c3b',.86)
 emberV(229,160,.12+.73*ease(25,35,now3)-.64*ease(41,58,now3),5)
 metrics.straight=[229+dx,160+dy,229,160,len]
}
role[2].E[1]=273;role[2].I[1]=553
role[2].cig=role[3].cig=[smoking]
// Den lediga armen ersätts med en hel ärm, handled och cigarett ur Emma-bloss.
const oldBody=emmaBody
emmaBody=function(k,j,img,...args){
 if(k!==pack)return oldBody(k,j,img,...args)
 save()
 clip('M0 0H360V285H224L209 335L211 395L211 446L205 505L224 555V640H0Z')
 oldBody(k,j,img,...args)
 restore()
}
function heldCig(){
 const t=now3
 const j=Math.round(6+10*(ease(74,113,t)-ease(126,165,t))+9*(ease(199,244,t)-ease(254,313,t)))
 const tip=cigs[smoking][j]
 const lean=-5+6*ease(85,148,t)-4*ease(222,265,t)+4*ease(483,518,t)
 save(203,299,lean)
 c.translate(-203,-299)
 clip('M198 287L223 302L250 250L271 211L306 199L359 183V370L199 398Z')
 drawPaper(cell(smoking,j),0,0)
 emberV(tip.tip-1,tip.ty+.5,.25+.04*Math.sin(t*.17),5)
 restore()
 metrics.held=[j,lean]
}
const oldCam=view3
view3=function(n,t){
 const v=oldCam(n,t)
 if(n===2)return [449,590,-231]
 if(n===3&&v[3]==='E')return [255,447,-155,'E']
 return v
}
dialogue002.push([492,515,'Åh!'])
const prevFace=direct002
direct002=function(p,id,k,j){
 prevFace(p,id,k,j)
 if(now3<488||now3>=521||id!=='E')return
 const t=now3
 const soft=ease(488,496,t)-.27*ease(510,520,t)
 const round=ease(491,495,t)-ease(500,505,t)
 p.smile=4.8*soft-2*round;p.brow=3.1*soft
 p.down=-.25+.34*ease(493,499,t)-.18*ease(501,509,t)
 p.look=.84;p.blink=Math.max(p.blink,ease(503,506,t)-ease(507,511,t))
 p.mouth=[round*5.7,6.1-round*1.35,.04,.32]
 p.jaw=p.mouth[0]*.22
 metrics.munE=[p.mouth[0],p.look,p.down,p.blink]
}
