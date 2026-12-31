// Återbesöket i köket. Telefonen stannar i hans högra hand.
// Axeln, armbågen, mudden och nypgreppet i den vänstra har egna banor.
// Allt ligger i F09:s lokala koordinater, före ljus, korn och glas.
function jackaDela(img){
 const f=delFrame-3846
 const pull=1.026*ease(8,19,f)-.026*ease(19,22,f)
 const leave=ease(21,34,f)
 const reach=ease(0,6,f)
 const y=281+5*reach-64*pull
 const x=155+(307-y)*.092
 const [ex,ey]=keyed(f,[[0,224,251],[8,220,253],[14,235,250],
  [20,236,237],[25,233,238],[33,227,249]])
 const [dx,dy,a]=keyed(f,[[0,4,-2,-27],[6,0,0,-34],[10,0,0,-22],
  [17,0,0,20],[20,0,0,26],[23,1,1,17],[29,13,16,-8],[33,18,42,-39]])
 const ink='#170f12',metal='#c8ad94'
 const px=x+dx,py=y+dy
 const [ux,uy]=spin(24,3,a*degree)
 const wx=px+ux,wy=py+uy
 const upper='M175 168Q190 158 199 181L'+(ex+10)+' '+(ey-9)+
   'Q'+(ex+20)+' '+(ey+13)+' '+(ex-9)+' '+(ey+12)+'L182 232Z'
 // Jackans baksida och överärmens axelsöm hamnar bakom bröstet.
 fill(upper,grad(189,175,ex,ey+12,'#45402d','#393524','#30291e'))
 line('M199 185Q211 214 '+(ex+10)+' '+(ey-9),'#5f503a',.6)
 line('M194 195L'+(ex-8)+' '+(ey+1),ink,.85)
 save()
 clip('M0 0H299V196L207 198L197 206L194 228L194 286L192 300L181 324L199 345V360H0Z')
 drawPaper(img,0,0,299,360,0,0,299,360)
 restore()
 // Slut höger framstycke nedanför löparen. En tunn ljus kant blir kvar.
 const bend=(y+205)*.5
 const seam='M179 196Q181 '+bend+' '+x+' '+y+'L154 311'
 const front=seam+'L198 302Q201 276 197 251L192 202L186 191Z'
 fill(front,grad(157,219,196,289,'#443e2c','#393528','#302f21'))
 line(seam,ink,1.3)
 line('M153 306L'+x+' '+y,ink,3.8)
 line('M153 306L'+x+' '+y,metal,1.9)
 line('M'+(x+3)+' '+(y+3)+'L157 308','#5a513c',1)
 line('M194 215L198 300','#151312',.85)
 line('M192 264Q186 268 183 266','#211b14',.6)
 // Handen håller i kläppen under hela draget. Släppet följer efter stoppet.
 save(x,y,-14+5*pull-19*beat(20,23,24,28,f))
 fill('M-3 -1L0 -4L3 -1L2 4H-2Z',metal)
 line('M-1 0L-1 7Q0 10 2 7V0',ink,2.4)
 line('M-1 0L-1 7Q0 10 2 7V0',metal,1.25)
 restore()
 // Underärmens längd i bild förkortas när armbågen går ut mot glaset.
 const angle=Math.atan2(ey-wy,ex-wx)/degree
 const l=Math.hypot(ex-wx,ey-wy)
 save(wx,wy,angle)
 const arm='M-2 -10L'+(l-3)+' -14Q'+(l+15)+' -13 '+(l+13)+' 2Q'+(l+12)+' 14 '+(l-1)+' 14L-2 11Z'
 save(0,2.4);fill(arm,'#130d1370');restore()
 fill(arm,grad(0,-14,0,14,'#413e2c','#393626','#343022'))
 line('M0 -10L'+(l-3)+' -14',ink,.8)
 line('M0 11L'+(l-1)+' 14Q'+(l+10)+' 13 '+(l+12)+' 6',ink,1)
 line('M'+(l-7)+' -11q9 -1 13 3','#5b5033',.9)
 line('M'+(l-5)+' -13q6 0 10 3',ink,.8)
 line('M11 -11Q8 1 11 12',ink,.8)
 oval(5,5,3.2,3.15,ink);oval(5,5,2.55,2.45,'#ad9876')
 oval(4.5,4.7,1.36,1.58,'#d3bf99');line('M4 4L6 6','#685e49',.58)
 restore()
 save(px,py,a)
 const u=ease(23,32,f)
 const hand='M24 -5L18 -7Q13 -15 7 -12Q'+(3-u*3)+' -9 '+(-1-u*5)+' -6Q'+
  (-5-u*9)+' -3 '+(-3-u*8)+' 0Q'+(-5-u*9)+' 3 '+(-2-u*8)+' 5Q'+
  (-3-u*8)+' 9 '+(2-u*7)+' 10Q'+(3-u*6)+' 13 9 12L17 11L25 10Z'
 save(.2,2.8);fill(hand,'#140c104f');restore()
 fill(hand,grad(4,-11,11,15,'#cb7455','#b4654c','#9e5441'))
 line('M'+(-3-u*8)+' 0Q'+(-4*u)+' -3 6 -4M'+(-2-u*8)+' 5Q'+(2-6*u)+' 2 8 2M'+(2-7*u)+' 10Q'+(6-3*u)+' 8 10 8','#703525',.83)
 line('M18 -6Q12 -12 7 -8L1 -3Q2 1 7 -1L11 -3','#763624',.84)
 line('M'+(-5*u)+' -6Q'+(4-3*u)+' -9 7 -11','#d7825b',.94)
 line('M24 -5L25 10',ink,.84)
 restore()
 // Den främre ärmen och telefonhanden skymmer blixtlåsets övre kant.
 save()
 clip('M100 229L122 226L164 200L172 193L180 168L199 155L230 134L242 200L194 204L177 221L171 224L173 226L119 269L98 269Z')
 drawPaper(img,0,0,299,360,0,0,299,360)
 restore()
 glintFX(x-2,y+5,10,.88*beat(3,5,6,9,f))
 glintFX(x-4,y+12,9,.84*beat(17,19,19,23,f))
 metrics.jacka=[x,y,px,py,ex,ey,leave]
}
