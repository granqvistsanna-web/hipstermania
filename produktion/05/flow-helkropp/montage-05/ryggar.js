// Förgrunder i F06 T2:s 1280 × 720-koordinater. Konturerna läggs vid slutlig
// upplösning, med färg och levande pappersyta från klippet innanför.
function emmaBakifran(){
 const t=clock002-1176,j=t<96?t:191-t
 const lean=U(1101,1140,1203,1240)
 const nod=U(1123,1134,1138,1155)+.6*U(1211,1224,1233,1245)
 const rear=cell('F06',j)
 save(0+17*lean,350+6*nod,-2+1.6*lean+1.1*nod,1.58)
 c.translate(-431,-322)
 const back='M190 530C204 425 236 334 294 328L305 315L469 319L476 334Q508 351 507 419L498 537Z'
 const bob='M260 255C266 202 322 130 371 109C416 88 467 92 498 119C526 142 545 206 552 257Q563 318 529 321L528 298Q524 317 514 321Q417 325 325 312Q303 309 301 288L300 307Q260 300 260 255Z'
 save();clip(back);box(128,275,500,270,'#641e2b');c.drawImage(rear,0,0);restore()
 save();clip(bob)
 box(205,80,400,250,'#38131f')
 c.drawImage(rear,0,0)
 box(205,80,400,250,'#3b122443')
 restore()
 line('M368 110C416 88 467 92 498 119C526 142 545 206 552 257','#b8665088',1.8)
 restore()
 metrics.emmaRear=j
}
function ingridBakifran(){
 const t=clock002-396,lean=ease(4,44,t),drop=ease(52,68,t)
 const rear=cell('F06',0)
 save(95+6*lean,284+5*drop,2.4+1.6*lean,1.01)
 // Vänd Ingrids vänstra sida mot kameran. Håll nacken innanför kragen.
 c.scale(-1,1);c.translate(-880,-285)
 save(873,286,-4-1.6*lean-1.8*drop);c.translate(-873,-286)
 const head='M841 116C793 70 841 15 893 22C961 14 988 89 933 125Q995 200 930 284L930 334H821L820 310Q801 294 798 264Q771 240 775 202Q783 150 841 116Z'
 fill('M835 255L923 254L928 329L816 333L820 302Z','#c2695a')
 save();clip(head);c.drawImage(rear,0,0);restore()
 const ochre=grad(754,78,970,280,'#e7ae60','#d6934d','#c67b3f')
 fill('M864 117Q742 101 739 231Q754 135 864 117ZM872 123Q986 102 1010 207Q980 126 872 123Z',ochre)
 fill('M861 121Q780 94 797 45Q797 89 861 121Z',ochre)
 fill('M838 125Q755 149 752 310Q772 167 838 125Z',ochre)
 line('M852 114Q882 138 933 125','#8e4937',3.3)
 fill('M778 212Q787 196 802 214Q826 233 814 268Q802 281 787 256Q777 242 778 212Z','#dd7c64')
 line('M785 222Q791 211 803 229Q811 241 806 249','#b15e52',2.2)
 for(const x of [795,808]){
  save(x,263,-9)
  line('M-3 -1C-11 27 12 30 9 5Q8 -1 4 -1','#f5d399',4)
  line('M-4 4Q-4 17 2 19','#ffebbb',1.8);restore()
 }
 restore()
 // Ny axel utan den uppsträckta torkarmen. Hela sömmen följer jackan.
 const coat='M619 510C635 424 686 357 791 328Q812 282 898 275Q950 271 979 311Q1149 346 1164 500Z'
 save();clip(coat)
 box(590,214,650,360,grad(620,487,1070,220,'#1b2b44','#334762','#273b56'))
 c.globalAlpha=.42
 for(let x=620;x<1160;x+=87)for(let y=263;y<500;y+=92)c.drawImage(rear,875,440,87,92,x,y,87,92)
 c.globalAlpha=1
 fill('M780 333Q886 284 994 317L1008 337Q877 310 731 371Z','#131e3040')
 line('M775 339Q885 284 987 316','#9d8b8b',7)
 line('M774 336Q891 282 987 313','#e0aa895e',2)
 line('M711 477Q891 393 1080 414','#877f87',11)
 line('M803 440L821 532','#877f87',10)
 fill('M689 506Q709 418 734 406L708 506Z','#14263c66')
 restore()
 line('M620 506Q650 379 791 328Q812 282 898 275','#edbc8c66',1.6)
 restore()
 metrics.ingridRear=true
}
