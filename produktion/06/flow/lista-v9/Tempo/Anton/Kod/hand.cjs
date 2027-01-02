// Antons högra hand, ritad efter Gest.mp4. De lokala raderna börjar vid y=564.
// Starta och sluta under bordskanten. Samma 26 exponeringar som i Flow.
// De synliga punkterna på handleden, långfingret och tummen styr vridningen.
const sharp=require(process.env.HOME+'/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/sharp')
const fs=require('node:fs')
fs.mkdirSync('hand',{recursive:true})
const drawings=new Map()
function render(k,shape,folds,bolt){
 let paths='<path fill="#e2917d" d="'+shape+'"/>'
 if(folds)paths+='<path d="'+folds+'" fill="none" stroke="#984637" stroke-width="2.05" stroke-linecap="round" stroke-linejoin="round"/>'
 if(bolt){
  const [x,y,a,z]=bolt
  paths+='<path transform="translate('+x+' '+y+') rotate('+a+') scale('+z+')" d="M13 -18 L-2 -1 L8 -2 L-12 17 L-5 4 L-14 5Z" fill="none" stroke-linejoin="round" stroke-linecap="round" stroke="#501e28" stroke-width="2.5"/>'
 }
 drawings.set(k,paths)
}
// När handen kommer upp ligger fingrarna ännu ihop. Handryggen mot oss.
render(38,'M214 349 Q258 312 316 294 Q348 278 388 291 L418 303 Q430 311 424 322 L377 349Z',
 'M354 302 Q385 299 418 316')
render(39,'M160 354 L265 286 Q283 261 301 254 Q327 238 358 240 L398 247 Q414 251 409 262 Q429 267 422 282 Q421 285 417 286 Q421 300 406 302 Q409 315 394 317 L355 324 Q327 338 298 340 L276 354Z',
 'M409 262 Q381 255 355 258 M417 286 Q390 274 354 277 M406 302 Q381 295 352 297')
render(40,'M147 354 L233 267 Q262 229 283 211 Q304 191 331 188 L365 187 Q379 187 379 198 Q398 198 396 210 Q396 215 389 217 Q394 230 379 234 L367 236 Q376 247 361 252 L336 263 Q317 277 287 291 L240 354Z',
 'M379 198 Q341 197 319 204 M389 217 Q352 217 316 225 M367 236 Q339 237 315 246',[223,334,14,.82])
render(41,'M142 355 L218 247 Q226 198 259 165 Q274 148 303 133 L325 121 Q337 115 341 128 Q355 131 347 144 L338 153 Q346 161 335 171 L323 181 Q329 191 320 198 L299 222 Q290 245 269 267 L243 355Z',
 'M341 128 Q302 147 281 170 M338 153 Q305 173 287 192 M323 181 Q305 191 292 211',[223,315,14,.88])
render(42,'M147 355 L201 233 Q202 209 199 183 Q197 149 224 116 L251 81 Q260 72 268 81 Q280 75 283 87 Q286 91 281 98 Q292 101 287 114 L281 125 Q292 127 284 142 L269 174 Q269 212 256 238 L226 355Z',
 'M268 81 Q236 119 219 147 M281 98 Q252 126 237 158 M281 125 Q262 143 253 170',[211,294,12,.94])
render(43,'M144 355 L185 219 Q184 209 174 189 Q157 161 165 130 L181 87 Q188 68 199 63 Q208 54 215 64 Q226 60 227 74 Q239 74 233 94 L230 105 Q244 99 242 120 Q240 149 245 173 Q249 188 240 221 L221 355Z',
 'M215 64 Q193 98 184 133 M227 74 Q205 109 199 143 M230 105 Q215 131 210 157',[204,278,7,1])
// Handflatan. Varje rad anger handledens båda kanter, långfinger, tumme
// och underarmens sidor vid bordet. Fingrarna öppnas under supinationen.
const turn=[
 [44,178,216,229,210,129,56,201,87,155,222],
 [45,167,220,220,213,78,78,159,92,151,217],
 [46,161,222,215,211,52,96,135,94,147,214],
 [47,158,223,210,210,35,111,118,99,144,213],
 [48,155,224,208,210,26,118,110,104,143,212],
 [49,154,224,207,210,20,121,106,106,142,212],
 [50,154,225,206,211,17,123,103,107,142,212],
 [51,154,225,206,211,15,125,101,108,142,212],
 [52,154,225,206,211,14,126,100,109,142,212],
 [53,154,225,206,211,14,126,100,109,142,212],
 [54,154,225,206,211,15,126,101,109,142,212],
 [55,154,225,206,211,18,125,103,109,142,212],
 [56,155,225,208,211,24,123,110,108,143,213],
 [57,158,227,214,214,37,118,122,105,145,215],
 [58,171,228,224,216,62,107,145,105,150,219],
 [59,186,238,238,224,96,96,177,106,159,225],
 [60,199,249,258,233,143,91,224,119,168,236]
]
for(const [k,l,t,r,b,tx,ty,hx,hy,u,v] of turn){
 const d=Math.min(1,Math.max(0,(142-tx)/100))
 // Vrid fyllning och enskilda fingrar mellan handled och fingertopp.
 // Tummen följer sin egen bana och viks in vid rörelsens slut.
 const ox=(l+r)/2,oy=(t+b)/2
 const dx=ox-tx,dy=oy-ty
 const a=(166*dx+92*dy)/36020, c=(166*dy-92*dx)/36020
 const pt=(x,y)=>{
  const X=x-180,Y=(y-218)*(.83+.17*d)
  return [ox+a*X-c*Y,oy+c*X+a*Y]
 }
 function line(...arr){return arr.map(el=>Array.isArray(el)?el.map(v=>v.toFixed(2)).join(' '):String(el)).join(' ')}
 const p=pt
 const thumb=(x,y)=>[hx+x,hy+y]
 const body=line('M',u-9,355,'Q',u+4,290,l,t,
  'C',p(132,221),p(109,215),p(95,207),
  'Q',p(86,202),p(77,193),
  'L',p(46,170),'Q',p(14,145),p(14,133),
  'Q',p(13,119),p(28,125),'L',p(38,131),
  'Q',p(42,122),p(54,130),'L',p(67,142),
  'Q',p(73,134),p(83,141),'L',p(93,150),
  'Q',p(99,144),p(108,150),
  'Q',p(120,156),p(132,156),
  'Q',p(123,143),thumb(2*d-1,15),
  'C',thumb(-6,2),thumb(5,-6),thumb(13,2),
  'Q',thumb(17,5),p(144,134),
  'C',p(168,147),p(201,147),r,b,
  'Q',v,294,v+2,355,'Z')
 const creases=line('M',p(38,131),'Q',p(36,143),p(57,169),
  'M',p(67,142),'Q',p(61,154),p(84,181),
  'M',p(93,150),'Q',p(89,159),p(110,178),
  'M',p(124,159),'C',p(135,184),p(175,168),p(188,194),
  'M',l,t,'Q',l+8,t+2,l+14,t+1)
 const ratio=Math.max(0,(271-t)/(303-t))
 const cx=ox+(u*.5+v*.5-ox)*ratio
 render(k,body,creases,[cx,271+Math.max(0,t-228)*1.02,(ox-(u+v)/2)*.49-3,.99])
}
render(61,'M139 355 L220 263 Q216 246 204 225 Q191 205 198 167 L207 117 Q209 99 222 103 Q235 100 235 116 Q246 118 243 133 Q250 146 245 170 Q249 184 263 196 L263 157 Q266 140 278 148 Q285 153 285 173 L288 204 Q292 233 277 254 Q251 291 235 355Z',
 'M222 103 L214 145 M235 116 L224 154 M243 133 L234 170 Q231 184 236 205 M254 196 Q251 216 268 230',[223,304,16,.91])
render(62,'M169 355 L234 281 Q240 261 239 241 L242 201 Q244 188 263 165 L284 138 Q296 124 302 136 Q314 138 306 153 Q313 157 307 175 L297 199 Q294 217 299 225 L319 195 Q328 183 335 191 Q341 198 332 214 Q318 243 316 271 Q309 297 277 355Z',
 'M302 136 Q276 161 260 189 M306 153 Q277 186 267 205 M307 175 Q287 205 286 221 M298 223 Q291 240 297 259',[251,340,19,.8])
render(63,'M223 355 Q254 306 274 266 Q284 239 315 224 L346 207 Q360 198 363 212 Q375 212 369 227 Q378 234 364 246 L337 268 Q346 274 355 267 Q370 256 375 268 Q379 277 361 289 L329 343 L325 355Z',
 'M363 212 Q332 226 311 245 M369 227 Q338 244 322 260 M337 268 Q319 268 312 282')
;(async()=>{
 if(drawings.size!==26)throw Error('Ofullständig gest')
 for(const [k,paths] of drawings){
  const svg='<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1280" viewBox="0 0 480 320">'+paths+'</svg>'
  await sharp(Buffer.from(svg)).resize(480,320).png().toFile('hand/'+k+'.png')
 }
})().catch(err=>{console.error(err);process.exit(1)})
