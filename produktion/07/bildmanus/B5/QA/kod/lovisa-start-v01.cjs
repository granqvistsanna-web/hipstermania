/* 004 bild 14. Separera Ingrids väska och dess rem. De dolda ytorna
   använder klädmaterial från exakt samma lager, i upplösning 2x B5. */
const {canvas,loadImage,path,QA,io}=require('./papper-v01.cjs')
const folder='prov/Lovisa-v01/'
async function make() {
 const im=await loadImage(path.resolve(QA,folder+'Ingrid-original.png'))
 if(im.width!==1254||im.height!==2508)throw Error('Fel format')
 const body=canvas(627,1254,2), bag=canvas(627,1254,2)
 const {c,clip,go,stop,fill,line,save}=body
 const shoulder='M341 375 Q349 300 368 303 Q389 302 403 347 C372 293 349 342 369 430 L394 541 L377 557 C358 466 341 402 341 375Z'
 const tote='M376 601 L395 607 Q413 595 415 577 Q432 563 452 566 L505 726 L498 816 L363 831Z'
 const erase='M375 630Q380 625 380 617 Q395 609 401 625 Q407 624 410 611 Q432 596 453 568 L510 744 L487 808 L361 808Z'
 const mask='M379 551 L390 565 Q405 585 409 611 L423 602 L450 573 L462 540 L463 499 L423 489 L379 531Z'
 c.drawImage(im,0,0,627,1254)
 function tile(a,src,target){
   go();clip(a);c.clearRect(0,0,627,1254)
   c.drawImage(im,...src.map(k=>2*k),...target);stop()
 }
 go();clip(shoulder);c.clearRect(0,0,627,1254)
 c.drawImage(im,804,760,50,148,340,312,65,112)
 c.drawImage(im,812,800,44,126,340,424,65,146)
 stop()
 go();clip(shoulder)
 clip('M336 307 L366 307 Q391 302 399 349 L412 467 L408 578 L350 571 L338 400Z')
 fill('M342 373 Q353 276 399 342 L405 563 L360 553Z','#364d6550')
 line('M373 325Q347 360 392 501','#29394b51',2)
 stop()
 go();clip('M344 328Q351 301 367 303 C384 302 394 314 399 343 Q390 328 371 320 L352 334Z')
 c.clearRect(0,0,627,1254)
 clip('M344 331Q350 307 369 310 Q389 310 399 346 L370 361 L344 349Z')
 c.drawImage(im,790,746,60,86,342,302,59,45)
 stop()
 go();clip(erase);c.clearRect(0,0,627,1254)
 tile('M368 686 L408 688 L396 801 L356 806Z',[315,745,65,68],[351,680,68,135])
 tile('M358 596 L399 597 L397 716 L357 719Z',[355,586,17,125],[352,594,52,128])
 stop()
 go();clip('M395 773L416 773L422 816L372 824L375 780Z');c.clearRect(0,0,627,1254);clip('M369 779 L398 773 L395 820 L370 818Z');c.drawImage(im,643,1492,86,122,363,768,45,63);stop()
 go();clip('M379 554 Q396 559 404 588 L404 600 L397 614 L393 611 L377 635 L353 637 L354 546Z')
 c.drawImage(im,0,0,627,1254);stop()
 const {c:q}=bag
 for (const shape of [shoulder,tote]){
  q.save();bag.clip(shape)
  q.drawImage(im,0,0,627,1254);q.restore()
 }
 const img=q.getImageData(0,0,1254,2508),p=img.data
 for(let k=0;k<p.length;k+=4){
  const u=(k/4%1254)/2,y=Math.floor(k/4/1254)/2
  if(p[k+3]===0)continue
  if((p[k]-p[k+2]<30||p[k+1]<108||p[k]<p[k+1]+14||p[k]-p[k+1]>67||y>550&&y<650&&u<381))p[k+3]=0
 }
 q.putImageData(img,0,0)
 bag.save(folder+'Rem-och-pase.png','w')
 save(folder+'Ingrid-utan-pase.png','w')
 const stage=canvas()
 stage.box(0,0,1080,1920,'#00ff00')
 stage.c.imageSmoothingQuality='high'
 stage.c.drawImage(body.page,60,0,960,1920)
 stage.save(folder+'E.png','w')
}
make().catch(e=>{console.error(e);process.exitCode=1})

