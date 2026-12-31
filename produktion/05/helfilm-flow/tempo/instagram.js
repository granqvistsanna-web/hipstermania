// En skärmdump av flödet, inte en profilsida. Originalen får ligga orörda.
// Telefonen är 140 × 223 i riggens lokala koordinater. Menyraden och
// ordmärket kommer från användarens andra och tredje referensbild.
let meny2014,ord2014,ram2014
const fotoTopp=42
function flode2014(){
 if(!meny2014){
  const q=readHD('IgMeny',0,500*719*4)
  meny2014=surface(500,719)
  meny2014.getContext('2d').putImageData(new ImageData(q,500,719),0,0)
 }
 if(!ord2014){
  const logo=readHD('IgOrd',0,447*447*4)
  // Läs formerna som trycksvärta. I den blå listen trycks de i vitt.
  // Årtalet ligger utanför den del av texturen som projiceras på glaset.
  for(let j=0;j<logo.length;j+=4){
   logo[j+3]=255*clamp((243-logo[j+1])/234)
   logo[j]=255;logo[j+1]=253;logo[j+2]=247
  }
  ord2014=surface(447,447)
  ord2014.getContext('2d').putImageData(new ImageData(logo,447,447),0,0)
 }
 if(ram2014)return ram2014
 const u=6
 const bak=c
 ram2014=surface(140*u,223*u)
 c=ram2014.getContext('2d')
 c.scale(u,u)
 c.imageSmoothingEnabled=true;c.imageSmoothingQuality='high'
 box(0,0,140,223,'#f9f8f3')
 // Den äldre blå rubriklisten med vit skrivstil och inkorg till höger.
 box(0,0,140,22.4,grad(0,0,0,22.4,'#5989ae','#3c729d','#285780'))
 box(0,0,140,.62,'#9cc4d5')
 box(0,21.76,140,.64,'#17436a')
 save()
 c.shadowColor='#103654df';c.shadowOffsetY=3.15;c.shadowBlur=2.2
 c.drawImage(ord2014,41,169,366,109,38.2,1.66,63.6,18.95)
 restore()
 save(129,10.94)
 line('M-5.3 1L-3.24 -4.1H3.24L5.3 1V4.4H-5.3Z','#f0f8f5',1.22)
 fill('M-5.62 .37H-2L-1.11 1.65H1.16L2 .37H5.66V4.55H-5.62Z','#f7fcfc')
 restore()
 // Samma person i avataren som i fotot. Ingen appikon i bild.
 save(10.72,32.19)
 c.beginPath();c.arc(0,0,6.52,0,2*Math.PI);c.clip()
 c.drawImage(elvanFotoT,656,126,585,585,-6.56,-6.56,13.12,13.12)
 restore()
 const skriv=(txt,x,y,size,weight,shade,align='left')=>{
  c.font=weight+' '+size+'px "Helvetica Neue", Helvetica, Arial, sans-serif'
  c.fillStyle=shade;c.textAlign=align;c.textBaseline='alphabetic'
  c.fillText(txt,x,y)
 }
 skriv('basisten',20.4,34.65,7.55,'bold','#2a587f')
 save(119.3,32.15)
 c.beginPath();c.arc(0,0,3.04,0,Math.PI*2);c.strokeStyle='#9b9d9c';c.lineWidth=.85;c.stroke()
 line('M-.06 -1.92V.1L1.56 1.04','#8b8d8a',.81)
 restore()
 skriv('1 m',135.5,34.6,6.7,'bold','#888a8c','right')
 box(0,fotoTopp-.36,140,.36,'#c5c6bf')
 // Reglagen sitter i sin egen rad så hela det kvadratiska fotot syns.
 const control=(x,w)=>{
  rutaDela(x,185.6,w,13.9,1.91,'#bfc4c7')
  rutaDela(x+.37,185.95,w-.74,13.09,1.6,grad(0,186,0,199,'#fff','#f8f9f7','#e7e9e9'))
 }
 control(4.4,34.9);control(42.4,60.9);control(116.7,18.8)
 const slate='#495863'
 fill('M12.15 196.1C10.7 194.62 8.04 192.97 8.04 191.04C8.04 188.53 11.14 188.36 12.15 190.15C13.27 188.3 16.23 188.6 16.23 191.04C16.23 193.04 13.95 194.42 12.15 196.1Z',slate)
 skriv('Gilla',18.67,195.12,6.92,'bold',slate)
 oval(50.18,192.04,4.14,3.1,slate)
 fill('M48.34 194.02Q48.41 195.55 46.92 196.24Q49.55 196.23 50.97 194.47Z',slate)
 skriv('Kommentera',56.22,195.12,6.71,'bold',slate)
 for(let n=0;n<3;n++)oval(122.43+n*3.55,192.6,.96,.96,slate)
 c.drawImage(meny2014,0,649,500,70,0,203.4,140,19.6)
 c=bak
 return ram2014
}
function visa2014(zoom,x,y,size){
 const ram=zoom<1?flode2014():null
 save()
 clip('M0 0H140V223H0Z')
 c.imageSmoothingEnabled=true;c.imageSmoothingQuality='high'
 if(ram){
  // Först hela skärmdumpen. Vid inzoomning följer knapparna med fotot
  // ut ur utsnittet utan att klippas av en fristående bildyta.
  const s=size/140
  c.drawImage(ram,x,y-fotoTopp*s,size,223*s)
 }
 c.drawImage(elvanFotoT,x,y,size,size)
 restore()
 metrics.ig2014=[+!!ram,zoom]
}
