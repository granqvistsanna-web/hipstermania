/* 004. Samma öppna örhängen på de två huvudstorlekarna i B5.
   Inga delar av B5:s gamla öglor behöver gå igenom färgnyckeln. */
const {canvas,io,QA,path}=require('./papper-v01.cjs')
const {hoops}=require('./guldringar-v02.cjs')
const root='prov/Guld-v20/'
for(const wide of [false,true]){
 const d=canvas(64,64,8),m=canvas(64,64,8),u=wide?321:280,v=wide?202:234
 d.go(-u,-v)
 m.go(-u,-v)
 const {fill,clip,grad}=d
 if(!wide){
  m.fill('M295 270L300 266L316 255L325 254L338 264L339 298L298 298Z','#fff')
  const lobe='M287 288 C294 284 297 276.2 301 276.6 Q320 279.3 329.1 266.6 Q334 261.1 335 248 L288 241Z'
  fill(lobe,grad(312,251,318,276,'#f69d70','#f5996b','#ea8c66'))
  fill('M298 278C302 263 322 252 327 255 Q332 256 329 266C324 275 312 278 301 276.6Z',grad(310,261,321,277,'#e0836159','#cb6757a0'))
  hoops(d,309.3,268.0,1.36,-1)
 }else{
  m.fill('M340 234L344 226L357 220L373 228L373 256L343 256Z','#fff')
  const lobe='M329 228 L361 214L367.5 221 C367 231 362 233 358 235.3 Q353 239.2 345.3 239.1 Q341.5 239.2 338 244.8L331 245Z'
  fill(lobe,grad(349,226,354,240,'#f59e76','#ef976f','#da765c'))
  d.go();clip(lobe)
  fill('M339 243 C346 227 361 222 362 228 C363 233 357 242 340 245Z',grad(348,225,358,239,'#e58b6899','#ca695880'))
  d.stop()
  hoops(d,348,233.5,.985)
 }
 d.stop();m.stop()
 const tag=wide?'gest':'portratt'
 d.save(root+tag+'.png','w')
 m.save(root+tag+'-yta.png','w')
}

