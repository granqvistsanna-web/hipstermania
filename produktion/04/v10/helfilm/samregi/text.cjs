// Gränser i den korta filmens klocka, inklusive första och exklusive sista rutan.
module.exports=cues=>{
 for(const [id,a,b] of [[6,615,712],[7,713,736],[17,1223,1286],[47,3020,3064],
                        [68,4202,4232],[77,4693,4712]]){
  const cue=cues[id-1]
  if(Math.abs(cue[0]-a)>3||Math.abs(cue[1]-b)>3)throw Error('Fel textklocka '+id)
  cue[0]=a;cue[1]=b
 }
 return cues
}
