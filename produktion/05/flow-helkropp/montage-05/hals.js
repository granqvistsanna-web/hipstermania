// Den frilagda halsen och det tecknade huvudet möts ovanför kragen.
// Samma kurva från hakspetsen används även för F05 och F10.
function smoothCollar(img,body,k,j,rot){
 if(Math.abs(rot)>1.25)return drawPaper(body,0,0)
 const short=k==='F10', end=short?169.4:169.9
 const left=short?126.6:127.3
 const jaw='M177 202Q172.5 214 '+end+' 227.2'
 const nape='M'+left+' 226.5Q132.7 220.5 134.2 214.4'
 const packUp=k===pack&&j>=36&&j<=57
 const full=short||k==='F05'
 const cut=full?'M173.6 213Q171.5 219 '+end+' 227.2':jaw
 save()
 const bodyMask=new Path2D()
 bodyMask.rect(0,0,360,640)
 bodyMask.addPath(new Path2D(nape+'H119V226.5Z'))
 if(!packUp)bodyMask.addPath(new Path2D(cut+'H178.6V'+(full?213:202)+'Z'))
 c.clip(bodyMask,'evenodd')
 drawPaper(body,0,0)
 restore()
 const p=img.getContext('2d').getImageData(294,447,1,1).data
 const tone='rgb('+p[0]+','+p[1]+','+p[2]+')'
 fill(nape+'L142 214.4L137 227.6L'+(left+1.6)+' 227.6Z',tone)
 if(!packUp){
  fill(cut+'L166 231L160 220L167 '+(full?213:202)+'Z',tone)
 }
}
