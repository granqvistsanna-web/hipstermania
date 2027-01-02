from pathlib import Path
src=Path(__file__).parent/'fingrar_v09.py'
s=src.read_text()
a=s.index('def smoothpath')
s=s[:a]+'''# Rundning i de tre första råkanterna. Låt insidan av handflatan vara kvar.
curl={
500:[(35,61),(57,59),(90,72),(94,113),(81,110),(78.5,102),(76,100),(73,102),(69,104),(64,103),(62,100),(62,91),(63,85),(62,83),(60,86),(57,92),(54,95),(48,95),(43,91),(42.5,86),(44,80),(49,72),(43,70)],
501:[(35,56),(59,55),(93,69),(90,114),(81,110),(79,102),(77,100),(74,102),(69,104),(65,102),(63.4,97),(64,88),(63.5,85),(61,87),(57,93),(52,96),(47,95),(44,91),(44,85),(46,79),(50,70),(41,66)],
502:[(32,54),(61,54),(95,68),(90,110),(81,107),(79,98),(77,97),(73,100),(69,101),(65,99),(63.5,94),(63.5,88),(62,85),(59,88),(56,93),(52,95),(48,94),(46,91),(46,84),(48,77),(52,69),(43,66)]}
# Mätning av ringfingrets stängning intill det vikta lillfingret. Mjuka bara
# den flyttande råkanten och undertryck den mörka gröna halvtonen i knogen.
ridge={
514:[(59,50),(77,52),(74,62),(61,72),(50,86),(42,92),(37,91),(36,87),(42,72),(51,58)],
515:[(58,50),(74,55),(70,66),(54,78),(42,89),(36,92),(33,89),(35,80),(43,66),(51,59)],
516:[(57,53),(75,56),(68,70),(54,80),(39,89),(31,90),(29,85),(33,76),(42,66)],
517:[(55,55),(70,61),(65,72),(47,79),(36,86),(28,88),(24,85),(25,80),(37,68)],
518:[(51,55),(67,62),(63,73),(45,79),(30,85),(21,87),(17,84),(18,79),(32,67)],
519:[(49,56),(65,61),(59,74),(39,80),(25,85),(16,85),(13,82),(15,77),(29,67)],
520:[(48,56),(62,61),(57,74),(38,79),(23,84),(15,84),(11,82),(12,77),(26,68)]}
''' +s[a:]
s=s.replace('if k<=499:local*=ease((y-27)/13)*ease((x-17)/10)','if k<=499:local*=ease((y-53)/13)*ease((x-17)/10)')
s=s.replace('sigma=2.03*z if k in (500,501,502,503) else 1.49*z','sigma=(1.87 if k in (500,501,502,503) else 1.27)*z')
s=s.replace('refined=ease((sig-.35)/.31)','refined=ease((sig-.398)/.247)')
s=s.replace('rim=np.maximum(weight,ease((gr-rd*.676)/21)*factor*ease((rd-103)/36))','rim=np.maximum(weight,ease((gr-rd*.676)/21)*factor*ease((rd-132)/38)*ease((rd-b0-61)/26)*ease((90-y)/13))')
s=s.replace(' # Vid rörelsen förbi', ''' # Avrunda råa hörn på den fria handkanten, utan att flytta fingerleden.
 if k in curl:
  mm=mask(h,w,curl[k],dx,dy,z,.87)
  focus=ease((y-79)/7)*ease((94-x)/14)*ease((108-y)/5)
  focus*=ease((x-28)/8)
  a0=crop[:,:,3].astype('f')
  crop[:,:,3]=byte(a0+(255*mm-a0)*focus)
  tone(rgb,np.maximum(ease((.85-u)/.86),ease((y-86)/11)),focus*.85,np.float32([115,152,236]))
 # Låt den rundade kanten möta jeansen. Redan tryckt skugga syns inåt handen.
 if k in ridge:
  mm=mask(h,w,ridge[k],dx,dy,z,.9)
  x0=min(t[0] for t in ridge[k])
  focus=ease((x0+27-x)/16)*ease((y-62)/12)
  shadow=blur(mm,3.8)
  wt=focus*(.89 if k<=516 else .74)
  tone(rgb,mm,wt,np.float32([119,150,236])-(1-shadow[:,:,None])*np.float32([12,22,18]))
  # Fäst spetsen mot råkonturen men gå aldrig över till bakgrunden.
  a0=crop[:,:,3].astype('f')
  crop[:,:,3]=byte(a0+(np.maximum(a0,mm*255)-a0)*wt)
  if k>=517:
   under=ease((y-85)/5)*ease((105-y)/6)*ease((x0+30-x)/11)*ease((x-x0)/9)
   paint=np.float32([120,147,230])
   tone(rgb,under,.51*pigment,paint)
 # Vid rörelsen förbi''')
s=s.replace(' # Skräp i mörk blå framkant mot kragen. Matcha originalpapperets temperatur.', ''' # Mörkt kromabrus uppstår i smala veck, särskilt vid de yttersta spetsarna.
 br,gg,rr=cv.split(rgb.astype('f'))
 edge=ease((rr-69)/65)*ease((rr-br-16)/20)*ease((gg-.65*rr)/19)
 if k<=499:edge*=ease((y-55)/15)
 if 500<=k<=506:edge*=ease((y-26)/7)
 skin=edge*ease((116-y)/12)*local*ease((117-x)/13)
 skin*=ease((215-gg)/37)
 paint=cv.merge([np.maximum(br,rr*.404),np.minimum(gg,rr*.653),rr])
 tone(rgb,skin,.84,paint)
 # Skilj utsidans knoge från skjortblått. Ändra bara det enstaka
 # färgbruset som uppkom vid råtagningens kant.
 if 504<=k<=518:
  q=np.float32(rgb)
  inside=ease((q[:,:,2]-q[:,:,0]-42)/28)*ease((q[:,:,2]-129)/62)
  soft=blur(inside,1.3*z)
  threshold=ease((soft-.39)/.22)
  focus=ease((y-68)/13)*ease((132-y)/22)*ease((120-x)/20)
  if k<=507:focus*=ease((x-38)/10)
  focus*=ease((211-gg)/39)
  fill=blur(q*inside[:,:,None],3.)/np.maximum(.025,blur(inside,3.))[:,:,None]
  tone(rgb,np.maximum(0,threshold-inside),focus*.88,fill)
  # Ersätt ojämna rester på den blå sidan med dess egen färg.
  jeans=ease((q[:,:,0]-q[:,:,2]+4)/21)*ease((116.-q[:,:,2])/41)
  blue=blur(jeans,4.)
  col=blur(q*jeans[:,:,None],4.)/np.maximum(.01,blue)[:,:,None]
  tone(rgb,ease((blue-.021)/.25),focus*.90*np.maximum(0,inside-threshold),col)
''')
src.write_text(s)

