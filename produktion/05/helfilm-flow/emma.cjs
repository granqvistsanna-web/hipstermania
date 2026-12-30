// Poserna mäts från mitten av bågarna i 360-klippet. Följ samma rotation som glasögonen.
function emmaFlow(p,x,y,a,scale){
 S(x,y,a,scale,scale*1.035)
 const [u,v,w]=heads.emma(c,p)
 const xy=coord(u,v)
 const [h,width,teeth,tongue]=p.mouth
 const smoke=p.contact||0
 const smile=clamp(p.smile/8,-.4,1)*(1-smoke)
 const open=ease(0,3.8,h)
 const half=mix(7+.3*(width-6),width*1.035,open)+3.42*smile-2.25*smoke
 S(u,v,w-.9*smile,.99,1)
 // Kupidobåge, mörk läpplinje och den korta ljusa reflexen i 001.
 const left=-3.25*smile,right=-3.94*smile-.17
 const start='M'+(-half)+' '+left,end=half+' '+right
 const roof=-.395*h,floor=.82*h
 const peak=roof-4.34+1.04*open+1.34*smile+.92*smoke
 const middle=roof-2.08+.39*open+.93*smile+.5*smoke
 const low=floor+3.46-.72*open-.76*smoke
 const body=start+'Q'+(-half*.5)+' '+peak+' 0 '+middle+'Q'+(half*.45)+' '+peak+' '+end+
 'C'+(half*(.44+.36*open))+' '+(low*1.35)+' '+(-half*(.51+.28*open))+' '+(low*1.27)+' '+(-half)+' '+left+'Z'
 path(body,'#be1234')
 const bend=mix(.25+1.64*smile,roof*1.35,open)
 const seam=start+'C'+(-half*.68)+' '+bend+' '+(half*.61)+' '+(bend-.1)+' '+end
 const lower=1.3*floor+1.27*smile+.18
 const gap=seam+'C'+(half*.82)+' '+lower+' '+(-half*.85)+' '+lower+' '+(-half)+' '+left+'Z'
 if(h>.12){
  line(gap,'#bf1333',open*(2.27+.65*open));path(gap,'#2d1223')
  S();c.clip(P(gap))
  O(0,floor+1,half*.76,1.15+tongue*h*.48,'#a63245')
  if(teeth>.16)round(-half*.85,roof-3,half*1.7,3+Math.min(h*.59,2.7*teeth),1.25,'#ffe0bf')
  R()
 }
 if(open<1)line(seam,'#5b0d27',1.45*(1-open))
 line('M'+(-half*.4)+' '+(floor+1.77-.28*open-.34*smoke)+'q'+half*.233+' .6 '+half*.49+' .14','#f89074',.81)
 R();R()
 return xy
}
// Anpassa bara den lokala Flow-kopian av Emmas glasögonrigg.
function emmaLenses(src){
 const first=src.indexOf('c.translate(0,-22+(p.down')
 const end=src.indexOf('c.restore()',first)
 if(first<0||end<0)throw Error('Glasögonriggen har ändrats')
 return src.slice(0,first)+`
    const down=p.down||0,soft=limit((p.smile||0)/8)
    const pupilX=56*limit(p.look)
    const lid=-10+down*13+side*p.offsetLid*5+21*blink-4*soft
    const roll=(side*p.brow-2+p.offsetLid*3)*.014
    c.translate(0,lid);c.rotate(roll)
    const eye='M-86 0Q0 '+(6*blink)+' 86 0'
    if(blink<.995){
     c.save();c.clip(pth(eye+'V97H-86Z'))
     oval(c,pupilX,12+down*1.1-29*blink,9.3,14.4,ink)
     c.restore()
    }
    pen(c,eye,ink,8.85)
    `+src.slice(end)
}
module.exports={emmaFlow,emmaLenses}
