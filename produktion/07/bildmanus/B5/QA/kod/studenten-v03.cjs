/* Studenten. Originalfigur i tryckt papper. En stadig pose i halvlotus.
   Händerna, plaggets vik, fräknarna och hårets lockar är separata former.
   Blicken har egna lager så att kläder och kropp inte byter position. */
const {canvas,seed,limit,io,QA,path}=require('./papper-v01.cjs')
const folder='prov/Meditation-v03/'
const rand=seed(57113)
const {c,go,stop,box,round,circle,fill,line,clip,grad,halo,shadow,txt,save}=canvas(1080,1920,2)
const hair='#432028',dark='#2d1820',warm='#733a2e',skin='#ed986e',ink='#301a24'
const W=1080,H=1920,cos=Math.cos,sin=Math.sin
function check(d,col,ang,unit=1,opacity=1){
 fill(d,col)
 go();clip(d);go(549,1048,ang,unit)
 for(let i=-16;i<=15;i++){
  const u=i*68
  c.globalAlpha=opacity
  box(u-11,-1355,22,2510,'#2a192944');box(-1355,u-10,2580,20,'#30152855')
  box(u-23,-1355,2.1,2510,'#411d2bd4');box(-1355,u-21,2580,1.8,'#281423bd')
  box(u+14,-1355,3.8,2510,'#f3c69352');box(-1355,u+11,2580,3.6,'#ecb47758')
  box(u+20,-1320,1.3,2470,'#321a2459')
 }
 stop();stop()
}
function bead(x,y,r,light){
 circle(x+1.5,y+2,r+.5,r,'#32141b4f')
 circle(x,y,r,r,grad(x-r,y-r,x+r,y+r,light?'#cc894a':'#995337',light?'#a45b34':'#5f2e25','#421e1c'))
 circle(x-r*.32,y-r*.38,r*.27,r*.22,'#ffd39259')
}
function underHair(){
 // Den nedre hästsvansen är lös på båda sidor om halsen.
 fill('M405 547C315 594 354 683 333 716C302 765 320 797 310 832C293 889 328 936 291 960Q326 965 347 930C353 1005 402 1027 436 1005C487 1046 742 1010 741 947Q787 967 808 924C769 941 764 895 776 855C797 780 748 791 755 689C759 527 547 463 405 547Z',grad(309,621,782,933,'#874027','#522125','#351a22','#301921','#241523'))
 fill('M328 728C285 798 339 784 287 857C303 847 319 838 333 809Z','#6c3027')
 fill('M718 681C781 715 765 813 808 850C780 840 759 807 752 778Z','#4a2325')
}
function jacket(){
 // Tröja och nyckelben.
 const tee='M386 911L473 898L601 891L713 935L737 1368L351 1380Z'
 fill(tee,grad(392,1036,642,1285,'#efd2a5','#edd2b0','#cbac96','#a78374'))
 fill('M474 754L615 775Q610 841 625 888L648 914C639 980 606 1013 540 1015C479 1013 428 968 433 917L474 885Z',grad(445,827,653,987,'#ca6952','#ef976a','#faad7b','#dc795e'))
 fill('M473 827L618 813C601 884 568 922 474 942Z','#a3453d8f')
 fill('M450 962Q532 1046 630 963Q618 1027 540 1028Q465 1026 450 962Z','#a5614177')
 line('M429 932C461 1057 614 1063 659 935','#fff0ca8e',9)
 line('M454 949Q496 971 515 971M578 966Q611 951 626 936','#b8624c6e',5)
 fill('M486 1158L455 1256L535 1255L471 1272L518 1314L448 1303L426 1075Z','#733d352e')
 fill('M592 1198L640 1263L564 1271L634 1288L613 1328L681 1293L664 1110Z','#75463531')
 const right='M618 877L724 897C763 908 794 966 788 1017L749 1152L781 1323L667 1352L596 1334C604 1256 633 1175 622 1061Z'
 const left='M454 879L353 895Q279 904 291 1045L332 1130L295 1311L399 1350L477 1327L454 1182L459 1022Z'
 check(right,grad(613,988,786,999,'#802c2c','#a24431','#884131','#522631'),-6)
 check(left,grad(323,989,464,1112,'#d56438','#b84830','#8c342c'),6)
 fill('M315 1010Q328 1133 299 1289L358 1261L339 1214L364 1188Z','#43203251')
 fill('M746 992Q723 1105 774 1286L713 1260L737 1232L715 1168Z','#391a2f70')
 // Sjalkrage över linne, dubbla sömmar och platta pärlemorknappar.
 check('M450 855L389 899L402 952L365 946L445 1143L460 1100L467 973Z','#b44a30',-27,.95,.8)
 check('M610 856L675 898L666 956L705 954L642 1112L617 1135L610 1041Z','#853024',27,.97,.78)
 line('M455 1098L480 1324M619 1091L602 1327','#5c2428',8)
 line('M440 1114L460 1312M637 1102L615 1322','#f6a15f66',3)
 for(let y=1092;y<=1300;y+=68){
  let x=447+(y-1092)*.1
  circle(x+2,y+2,7,7,'#421e268e');circle(x,y,6,6,'#d89a68')
  circle(x-1,y,1,1,'#48232b');circle(x+2,y,1,1,'#48232b')
 }
 check('M654 1092L728 1081L729 1166L695 1183L654 1174Z','#963328',33,.83,.66)
 fill('M652 1094L730 1083L730 1104L692 1123L651 1116Z','#58233373')
 circle(690,1108,5.4,5.3,'#da9e64')
 line('M413 887C451 985 462 1106 530 1168Q605 1121 644 891','#4a2824',4)
 // Träkulorna har ojämn färg, egen skugga och ligger an mot tyget.
 for(let i=0;i<36;i++){
   let t=i/35
   const x=414+231*t+3.1*sin(t*4.8)
   const y=896+273*Math.pow(sin(Math.PI*t),.799)
   bead(x,y,7.8+1.05*sin(i*8),i%4===0)
 }
 bead(528,1184,13,true)
 fill('M524 1198Q515 1206 509 1240Q528 1247 545 1242L533 1196Z','#813631')
 for(let j=0;j<6;j++)line('M'+(524+j*.9)+' 1198L'+(512+j*6)+' 1240','#ee945153',2)
 round(517,1195,22,7,3,'#c3844b')
}
function legs(){
 // Bakre byxbenet vilar mot kudden. Följ smalbenen åt var sitt håll.
 const rear='M466 1298C604 1306 738 1183 891 1231C1000 1260 1004 1387 920 1433Q857 1472 557 1523L367 1431Z'
 const thigh='M155 1243C224 1195 388 1266 499 1294C563 1311 646 1303 735 1276L700 1397L393 1442L199 1403Z'
 fill(thigh,grad(154,1250,335,1432,'#51454b','#3c333e','#211b26'))
 fill(rear,grad(893,1219,909,1432,'#4e4045','#322c39','#211e2c'))
 fill('M923 1251C866 1214 795 1246 714 1288C775 1266 865 1250 909 1275Z','#f4bd6730')
 line('M719 1292Q803 1239 886 1244','#bc89703c',2)
 fill('M829 1280Q825 1294 844 1315Q826 1309 805 1296L797 1317L755 1305Q790 1281 829 1280Z','#201b2b9c')
 fill('M690 1321L769 1310L735 1356L792 1339L747 1384L569 1413Z','#261d2b')
 fill('M699 1339L725 1316L720 1340L782 1330L740 1356L740 1340Z','#71504478')
 // En liten gren av samma strumpa skymtar bakom den främre skon.
 go(482,1392,6,-.94,.97);sock(1);stop()
 fill('M873 1324C770 1363 654 1373 532 1332L462 1326L438 1454Q616 1502 851 1461L937 1424Q983 1388 962 1326Z',grad(782,1381,851,1470,'#38303c','#261e2d','#1b1924'))
 go(482,1393,7)
 round(-37,-67,58,125,7,'#24202c')
 round(-35,-60,45,116,7,'#544650')
 line('M-29 -58V48','#c39e7c55',3);stop()
 const front='M177 1231C117 1239 84 1279 91 1339Q95 1395 178 1436C263 1480 370 1484 433 1492Q526 1504 713 1535L731 1430C610 1406 502 1389 375 1348Q289 1317 273 1264Q249 1219 177 1231Z'
 fill(front,grad(120,1262,186,1495,'#625151','#453844','#3a2f3c','#292430'))
 fill('M150 1261Q214 1235 267 1270L307 1302L279 1290L269 1320L251 1289L213 1297Q166 1271 123 1282Z','#21182883')
 fill('M99 1301C124 1261 149 1262 200 1265Q128 1278 116 1318Z','#edb37128')
 fill('M136 1324Q156 1325 186 1341L151 1340Q265 1418 407 1426L372 1432Q559 1454 616 1515C413 1483 194 1473 116 1383Z','#211b2a47')
 line('M138 1384C206 1443 404 1466 666 1516','#99746170',3)
 line('M112 1358C139 1396 181 1416 253 1432','#ebb98a36',2)
 line('M313 1336L340 1371L272 1350M580 1412L615 1432L570 1426','#241d2a70',5)
 go(682,1489,8,.95,1);sock(0);stop()
 go(668,1471,10)
 round(-14,-67,63,131,8,'#1f1b28')
 round(-12,-63,54,125,8,grad(0,-69,0,65,'#766063','#514757','#373340'))
 line('M27 -59L27 57','#d0b9986d',3)
 line('M29 -57L32 52','#1a132846',2);stop()
}
function sock(back){
 const d='M-17 -48L52 -51C95 -47 111 -87 155 -101Q195 -116 211 -83Q226 -42 191 -19L95 45Q79 55 38 49L-12 44Z'
 fill(d,grad(109,-88,141,33,back?'#76332c':'#bc5436','#9b402c','#67242c'))
 go();clip(d)
 fill('M140 -116Q191 -78 175 -18L248 -48L215 -138Z','#3c2b32')
 fill('M33 59L77 -3L127 39Z','#33252f')
 for(let j=0;j<4;j++){
  const u=j*12
  line('M'+u+' -68q35 41 16 117',j%2?'#692b2a':'#e4aa59',j%2?4:8)
 }
 for(let j=0;j<11;j++)line('M'+(26+j*14)+' -109q34 39 36 83','#eeac6e36',2)
 stop()
}
function hands(side){
 // Pekfinger mot tumme. De tre fria fingrarna blir kortare ut mot lillfingret.
 go(side?887:192,side?1231:1236,side?4:-6,side?-.94:.98,.95)
 const tone=side?'#dd835f':'#e78a64'
 const tip=side?'#e98d67':'#ffb37c'
 // Tre åtskilda fingertoppar i trekvart, från lillfinger till långfinger.
 fill('M-56 -2C-88 -4 -112 -29 -135 -42C-145 -48 -152 -51 -156 -45C-165 -33 -143 -24 -133 -16L-109 -1Q-88 15 -52 17Z','#bd5b47')
 fill('M-48 -3C-90 -10 -105 -56 -130 -78C-138 -86 -145 -80 -144 -72C-142 -62 -131 -51 -122 -38L-106 -14Q-93 5 -49 18Z',tone)
 fill('M-52 -3Q-83 -13 -93 -41L-108 -96C-111 -108 -125 -107 -125 -94Q-121 -49 -102 -15Q-94 3 -56 12Z',tip)
 // Handkanten viker över knät. Tummen möter pekfingret runt ett öppet hål.
 fill('M1 -10C-15 -9 -24 -17 -36 -22Q-45 -16 -68 -24L-90 -15C-92 -2 -82 7 -55 17Q-24 26 15 24Q31 25 43 15L13 -12Z',grad(-59,-43,6,26,tip,tone,'#c46150'))
 fill('M-84 -12C-81 -34 -85 -55 -78 -71Q-70 -90 -54 -88Q-43 -86 -50 -75Q-66 -73 -63 -42C-61 -31 -58 -23 -40 -18Z',grad(-84,-55,-43,-45,tip,tone))
 fill('M4 20C-10 14 -16 -3 -12 -27Q-7 -50 -28 -70L-41 -85C-51 -95 -61 -85 -55 -75L-44 -61Q-32 -47 -36 -32C-42 -19 -45 -13 -50 0L-45 19Z',grad(-37,-70,-20,15,tip,tone,'#ca6e54'))
 line('M-50 -81Q-54 -78 -49 -73M-47 -5Q-53 -3 -63 -6M-29 -2Q-22 8 -23 14','#9c433f93',2.4)
 line('M-50 -83L-45 -79M-119 -98L-117 -90M-141 -75L-137 -70M-154 -41L-150 -38','#ffe0ac77',2.5)
 stop()
}
function arms(){
 for(const i of [0,1]){
  go(i?1080:0,0,0,i?-1:1,1)
  const d='M372 902C304 886 275 952 254 1011Q227 1094 210 1133L293 1171Q330 1102 354 1046C389 968 371 931 372 902Z'
  check(d,grad(203,963,364,1059,i?'#913a2a':'#d36235',i?'#943829':'#b54a30','#6b2227'),16,1.02)
  fill('M294 1056L316 1086L342 997L326 1080L306 1124L269 1110L255 1082L303 1093Z','#4a1f2c68')
  fill('M224 1106L291 1116C281 1172 262 1213 214 1251L181 1227Q196 1160 224 1106Z',grad(197,1194,271,1223,i?'#e68b60':'#faab74','#e78a61','#bd5b49'))
  fill('M221 1121L283 1136L275 1161L216 1134Z','#a94c3e8c')
  check('M219 1067Q264 1078 312 1111L290 1153Q239 1126 202 1117Z',i?'#884034':'#b45b3c',-62,.71,.63)
  line('M205 1109Q260 1122 292 1145','#d587585f',3)
  line('M224 1079Q274 1093 306 1119','#4f1d2b8a',3)
  if(i){
   line('M222 1184L241 1152L246 1193Z','#653337bc',3.4)
   line('M225 1179L234 1176L240 1184L244 1177','#773f37',2)
  }
  stop()
 }
 hands(0);hands(1)
 for(let i=0;i<8;i++){
   let t=i/7
   bead(192+39*t,1200+37*t,6.6,i===4)
 }
 line('M848 1231Q866 1210 888 1205M853 1237Q871 1216 890 1214','#8d3525',4.4)
 line('M855 1237Q873 1219 883 1216','#fec862',2)
}
function hairpiece(){
 // Uppdragen halvknut. Resten av håret går ända förbi axelsömmen.
 fill('M476 505C407 455 485 384 534 409C570 379 653 416 647 474Q659 510 618 536L508 556Z',grad(474,394,617,519,'#a85632','#672c24','#321820'))
 fill('M492 500C457 474 465 425 507 426Q463 453 505 482L546 504Z','#cc663238')
 fill('M475 471C442 437 477 396 529 409C515 389 454 393 451 437Q447 467 475 471Z','#803a28')
 fill('M509 451C549 404 610 410 622 451C607 430 552 425 509 451Z','#c46c3549')
 fill('M610 467C628 503 590 510 544 508Q564 472 604 449Q563 458 536 489C524 463 544 446 546 441C480 461 490 499 547 524Q661 515 610 467Z','#41202598')
 line('M595 435Q649 432 665 399Q667 437 625 453',warm,8)
 line('M467 505Q546 470 621 513','#291722',20)
 fill('M490 505C435 477 335 535 339 635C332 689 371 750 336 827C308 887 372 943 320 982C350 982 368 973 375 941C393 979 451 984 449 1031Q490 1002 466 950C447 922 445 898 449 856L470 650Z',grad(314,551,441,770,'#8e412a','#602724','#3c1b22'))
 fill('M508 502C576 454 699 493 736 598Q767 674 732 730Q723 767 757 825C812 930 716 965 762 1021Q711 1028 695 965Q682 998 699 1042C637 1036 613 989 629 953C654 910 612 875 611 808L634 565Z',grad(528,505,748,911,'#682e24','#452027','#371a21','#271623'))
 fill('M347 711C299 810 371 866 338 935C397 877 333 789 347 711Z','#b3532d53')
 fill('M410 828C376 945 469 927 451 996C429 938 341 948 410 828Z','#88432969')
 fill('M720 756C741 846 781 866 728 954Q754 896 722 839Z','#71332663')
}
function face(){
 // Haka och kindben är klippta som en sammanhållen asymmetrisk pappersbit.
 const cut='M389 589Q427 545 510 545Q616 545 657 631L669 767Q655 817 612 842Q544 887 511 892Q463 901 433 887C400 869 391 814 378 776Q364 729 370 683Q375 625 389 589Z'
 fill(cut,grad(367,641,684,817,'#ffb980','#f4a174','#f39a70','#d87358'))
 go();clip(cut)
 fill('M351 574Q467 554 509 541C456 594 412 584 387 691L378 743L349 742Z','#cf66505e')
 fill('M474 536Q573 554 628 735L651 774L721 681L597 495Z','#c2544552')
 circle(576,757,68,46,halo(573,750,72,'#e4655463','#ef785333','#f3916f00'))
 circle(405,759,43,39,halo(403,758,49,'#eb694e66','#f4774834','#f8935900'))
 // Grepp om fräknarna, med samma dova rödbruna tryck som Emma.
 const freckles=[[406,742,3],[418,751,3.8],[435,741,3],[441,752,2],[396,749,2.1],[511,746,2.4],[524,738,3.8],[543,744,3.6],[555,736,2.6],[537,755,2.1],[565,749,2.3],[526,754,2.8],[575,744,2.1]]
 for(let [x,y,r] of freckles)circle(x,y,r,r*.94,'#9b3930c9')
 fill('M382 739Q410 789 439 787L512 782L563 777Q593 767 617 744L635 682L666 717L670 836L472 952L370 841Z',grad(400,756,633,795,'#ae513b44','#98473243','#5c272773'))
 stop()
 fill('M544 509Q643 497 694 604Q719 644 683 743L650 794Q664 732 628 710C583 672 624 614 567 590L506 554Z','#4a2021')
 // Öra i trekvart.
 fill('M626 699C645 659 707 664 703 725Q700 793 631 779Q617 763 626 699Z',grad(642,674,695,772,'#ec8e66','#e28261','#ce6555'))
 fill('M644 712C650 689 680 689 686 707C679 694 657 703 657 718C657 734 671 735 661 749L647 748Q660 731 644 712Z','#ae514654')
 circle(660,762,13,13,'#742e30');circle(660,761,11.8,11.8,'#25131f');circle(659,761,5.4,5.4,'#653032');circle(657,757,2,2,'#d58c64')
 // Kort, noga trimmat skägg och upprullad mustasch.
 fill('M383 773C398 784 400 811 418 819Q432 798 444 799Q470 815 480 809Q521 805 530 819C591 812 622 751 622 707L634 703L645 741Q626 832 587 869Q505 927 450 899Q391 886 383 773Z',grad(396,784,577,866,'#8c422f','#723127','#582323','#3c1a21'))
 fill('M419 807Q458 782 531 803Q536 825 498 843Q480 854 445 842Q413 831 419 807Z','#dc7957')
 fill('M455 839Q477 843 500 835L483 853Q460 858 455 839Z','#572024')
 fill('M470 781C450 765 426 788 411 793Q389 801 387 778C377 802 397 815 424 811Q461 807 470 792Q501 810 547 806C574 803 580 781 572 770Q565 798 535 787C513 777 484 765 470 781Z','#4b1f20')
 fill('M480 782Q497 774 534 792Q509 788 496 786Z','#b7562e72')
 for(let j=0;j<45;j++){
  const t=rand(),u=410+185*t,v=827+51*sin(t*3.86)+25*(rand()-.5)
  if(u>425&&u<518&&v<852)continue
  line('M'+u+' '+v+'l'+(3-6*t)+' '+(3+rand()*5),'#d381413f',1.8)
 }
 // Profilera med samma knäck i näsan och tunna mörka penna som i serien.
 fill('M471 698L445 750L472 757L478 739Z','#d265504c')
 line('M469 702L446 751L473 755','#ab4336',8)
 // Mjuk mittbena, ett par strån hänger utanför huvudet.
 fill('M486 529Q460 583 394 604C352 627 377 691 339 711C361 671 308 614 371 545Q419 489 486 514Z','#682d25')
 fill('M480 520C530 473 635 481 682 553C732 635 670 684 690 721C678 718 653 684 658 645Q642 672 611 666C645 633 618 593 576 586C543 580 509 584 480 547Q458 585 449 599Q436 622 408 609Q438 610 432 584Z',grad(469,506,652,683,'#723026','#4f2325','#381821'))
 fill('M481 539Q527 535 572 554Q545 532 498 527C553 495 657 539 680 595C658 505 537 467 481 520Q454 469 387 519C426 510 456 519 481 539Z','#853926')
 fill('M450 525Q389 526 363 618Q388 556 450 525Z','#ec8a3c4f')
 fill('M634 594Q687 643 615 710C691 666 664 616 634 594Z','#492023')
}
const step=(k,s,t)=>{const a=limit((k-s)/(t-s));return a*a*(3-2*a)}
function state(k){
 // Fasta håll för att reaktionen ska hinnas med i hela nio gånger sexton.
 const open=step(k,12,16)-step(k,31,34)
 const down=step(k,16,19)-step(k,31,34)
 const brow=step(k,10,18)-step(k,32,39)
 const smile=step(k,19,24)-step(k,35,42)
 return {open,down,brow,smile}
}
function look(k){
 const {open:y,down,brow:l,smile:lip}=state(k)
 fill('M394 671Q421 658 449 665L450 675L391 683Z','#542323')
 const top=664-15*l,high=655-23*l
 fill('M508 '+top+'Q546 '+high+' 591 '+(671-6*l)+'L586 '+(683-6*l)+'Q554 '+(672-23*l)+' 509 '+(676-15*l)+'Z','#4c2121')
 line('M392 707Q417 717 445 706','#401c24',6)
 const lid='M504 '+(707-7*y)+'Q537 '+(723-38*y)+' 579 '+(706-9*y)
 if(y>.01){
  const inner=lid+'Q541 '+(721+16*y)+' 504 '+(707-7*y)+'Z'
  go();clip(inner);fill(inner,'#fff0d6')
  circle(540-15*down,705+7*down,8.5,13,ink)
  stop()
 }
 line(lid,'#361923',6.6)
 const u=437+2*lip,f=816+4*lip,h=827-9*lip,v=501-3*lip,z=814+6*lip
 fill('M'+u+' '+f+'Q459 '+h+' '+v+' '+z+'Q481 '+(835-8*lip)+' 458 '+(833-6*lip)+'Z','#bb564a')
 line('M'+u+' '+f+'Q468 '+h+' '+v+' '+z,'#5a2224',6)
}
function texture(target){
 // Trycket ligger stilla i samma originalark som figuren.
 const w=target.page.width,h=target.page.height
 const ink=target.c.getImageData(0,0,w,h),a=ink.data
 const r=seed(8127)
 const fields=[3,9,23,70].map(z=>{
  let w0=Math.ceil(w/z)+2,h0=Math.ceil(h/z)+2
  return {z,w0,g:Float32Array.from({length:w0*h0},()=>r()+r()+r()-1.5)}
 })
 for(let y=0;y<h;y++)for(let x=0;x<w;x++){
  const i=4*(y*w+x)
  if(!a[i+3])continue
  let val=(r()+r()-1)*4.7
  for(let n=0;n<fields.length;n++){
   const {z,w0,g}=fields[n],u=x/z,v=y/z,dx=u-(u|0),dy=v-(v|0),j=(v|0)*w0+(u|0)
   val+=((g[j]*(1-dx)+g[j+1]*dx)*(1-dy)+(g[j+w0]*(1-dx)+g[j+w0+1]*dx)*dy)*[5,3.8,2.4,1.36][n]
  }
  for(let b=0;b<3;b++)a[i+b]+=val
 }
 target.c.putImageData(ink,0,0)
}
underHair();jacket();legs();arms();hairpiece();face()
save(folder+'Studenten.png','w')
const track=[]
const human=canvas(2160,2400,1)
human.c.drawImage(c.canvas,0,-744)
human.c.getImageData(0,0,2160,2400)
c.clearRect(0,0,W,H)
for(let k=0;k<44;k++){
 c.clearRect(360,618,264,238)
 look(k)
 const tile=canvas(528,476,1)
 tile.c.drawImage(c.canvas,-720,-1236)
 tile.save(folder+'Ansikten/M-'+String(k).padStart(2,'0')+'.png','w')
 if(k===0)human.c.drawImage(c.canvas,0,-744)
 track.push({k,...state(k)})
}
texture(human)
human.save(folder+'Sociologistudenten-frilagd.png','w')
io.writeFileSync(path.join(QA,folder,'Blick.json'),JSON.stringify({name:'Sociologistudenten',size:[1080,1920],rate:24,range:[0,44],face:[360,618,264,238],body:'locked',track},null,2))

