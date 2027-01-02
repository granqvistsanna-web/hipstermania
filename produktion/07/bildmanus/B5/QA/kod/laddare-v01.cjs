/* Emmas minnesbild. Europastift, vår tids sladdvingar och den lilla L-kontakten. */
const {canvas,seed}=require('./papper-v01.cjs')
const out='prov/Ide-seminarium-v01'
function adapter(){
 const {c,go,stop,box,round,circle,fill,line,clip,grad,halo,shadow,txt,save}=canvas(700,510,2)
 const rnd=seed(72608)
 go(350,255)
 const rim=grad(-120,-104,40,118,'#fffbea','#f5e9d8','#dfcfbb','#b49484')
 const metal=grad(0,-8,0,9,'#746a6a','#bab9a6','#faf1d7','#9f9282','#685868')
 // De två stiften sitter i samma förlängning av plaststycket.
 for(const y of [-81,-19]){
  go(-180,y)
  round(-79,-7.7,94,17,7.6,'#755a52')
  round(-79,-8.8,94,16,7.7,metal)
  round(-45,-8.8,50,16,4,grad(0,-8,0,8,'#92837b','#e9d3bb','#a68c7f'))
  line('M-71 -5H-49','#fff8e4ba',2)
  stop()
 }
 // Flata låsflikar och kabelns undre varv.
 for(const side of [-1,1]){
  go(0,0,0,1,side)
  round(15,102,77,46,9,'#b1a194')
  round(15,100,77,42,9,rim)
  line('M20 133L88 133','#ffedcf',2)
  stop()
 }
 for(let i=0;i<3;i++){
  const x=22+24*i
  line('M'+x+' -130 C'+(x+2)+' -156 '+(x+19)+' -156 '+(x+18)+' -130 L'+(x+18)+' 137 C'+(x+16)+' 161 '+(x-2)+' 158 '+x+' 128 Z','#cdbfae',16)
 }
 round(-128,-103,254,239,31,grad(-127,-13,123,128,'#b9a190','#e2c6a9','#b7947e'))
 round(-131,-123,259,249,31,'#af9082')
 round(-131,-125,259,244,30,grad(-94,-124,85,127,'#fff6e2','#f1e7d4','#e0caba'))
 round(-118,-119,232,229,22,grad(-80,-114,90,90,'#fff7e7','#f4e3ce','#efdfca'))
 // Löstagbar stickpropp och skarv.
 fill('M-54 -117V-26 Q-54 4 -78 4L-141 4Q-168 4 -180 -7L-184 -97Q-177 -116 -156 -117Z','#977c6d')
 fill('M-57 -124V-31Q-57 -3 -79 -3H-145Q-166 -4 -180 -16L-184 -112Q-172 -124 -151 -124Z',rim)
 round(-194,-111,23,106,9,'#af9687');round(-196,-119,25,107,9,grad(-173,-118,-174,-8,'#fff9e3','#e6dac6','#c9af95'))
 line('M-63 -117V-27Q-63 -9 -82 -9L-154 -9','#fff8e6e5',3)
 line('M-117 108H96Q117 107 119 89L120 -66','#ffefd59a',2.8)
 line('M-116 -18H-87Q-74 -18 -74 -33V-91','#bba39a65',2.5)
 // En enda bit märktejp. Färg från kaffekoppen på andra sidan bordet.
 go(-67,57,-12)
 fill('M-49 -24L41 -27L46 -22L42 -19L47 -14L46 16L42 25L-49 23L-46 17L-51 9L-47 -8L-52 -16Z','#bc5d51c1')
 line('M-15 -15L-16 13Q-9 12 13 12','#55303a',5.5)
 line('M-37 -21L25 -23','#ffcf9c9b',2.2)
 stop()
 for(let j=0;j<21;j++){
  const x=-107+rnd()*207,y=-94+rnd()*182
  line('M'+x+' '+y+'l'+(6+9*rnd())+' -3','#87746637',.96)
 }
 // Tre rundor under och över fällvingarna. Varm, mjuk kontaktskugga.
 for(const [x,r] of [[22,1],[43,-2],[65,3]]){
  go(x,0,r)
  const d='M1 -142 C-4 -80 -3 87 1 147'
  shadow(3,6,6,'#523c3e80');line(d,'#a18c7c',18);shadow()
  line(d,grad(-10,0,10,0,'#cfbeab','#fff7e4','#ede3ce','#b29987'),16)
  line('M-4 -132C-7 -61 -6 92 -3 136','#fff7ebad',2.3)
  stop()
 }
 // Gummidragavlastningen följer den fria kabeländen.
 line('M72 127C85 137 108 136 120 121Q130 109 137 100','#9a7d6d',18)
 line('M72 126C85 135 108 135 119 120Q130 108 137 99','#f1e1c9',14)
 round(114,77,45,34,8,'#a18b7e')
 round(116,73,43,32,8,grad(0,74,0,108,'#fff6de','#e5d7c6','#b79887'))
 for(let i=0;i<4;i++){const x=121+i*8;line('M'+x+' 78V102','#92777285',1.9)}
 stop()
 save(out+'/laddare.png')
}
function plug(){
 const {c,go,stop,box,round,circle,fill,line,grad,save}=canvas(164,138,2)
 go(42,72)
 round(-12,-11,48,25,6,grad(0,-11,0,14,'#fff5dc','#f8e7d1','#bda798'))
 round(15,-9,34,18,5,grad(0,-11,0,14,'#decab2','#fff4d8','#b59181'))
 round(33,-16,62,34,10,'#7c7275')
 round(33,-16,61,31,9,grad(0,-15,0,16,'#cac5b7','#fff2da','#c0b9a9','#948686'))
 round(38,-24,52,15,3,'#69636a')
 for(let j=0;j<5;j++)circle(44+j*10,-19,2.1,2.1,'#edc261')
 round(79,-5,7,7,3,'#97816c')
 line('M66 2H71','#ffefc1',2)
 stop();save(out+'/kontakt.png')
}
adapter();plug()
