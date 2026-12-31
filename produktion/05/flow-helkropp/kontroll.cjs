const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert')
process.chdir(__dirname)
const file=f=>fs.readFileSync(f,'utf8')
const check=f=>assert(fs.statSync(f).size>0,f)
const view={querySelector(){return {}}}
const ctx=vm.createContext({document:{querySelector:s=>s==='#view'?view:{}}})
const data=vm.runInContext(file('plan.js')+'data',ctx)
vm.runInContext(file('Balkongen.html').split('<script>')[1].split('</script>')[0],ctx)
for(let m=0;m<4;m++)for(let j=0;j<[11,1,1,3][m];j++){
 ctx.show(m,j)
 assert(!view.innerHTML.includes('undefined'))
 for(const [,f]of view.innerHTML.matchAll(/(?:src|href)="([^"]+)"/g))check(f)
}
for(const t of data.takes){
 assert.equal(file('prompter/'+t.id+'.txt').trim(),t.prompt)
 const w=t.ratio==='16:9'
 for(const k of [t.a,t.b]){
  const buf=fs.readFileSync('poser/'+k+'.png')
  assert(Math.abs(buf.readUInt32BE(16)/buf.readUInt32BE(20)-(w?16/9:9/16))<.01,k)
 }
}
for(const [k,n] of Object.entries(data.names)){
 if(n.endsWith('.png'))assert(fs.readFileSync((['E3','I2'].includes(k)?'Reserver/':'Till-Flow/')+n).equals(fs.readFileSync('poser/'+k+'.png')),k)
}
for(const [id,a,b,names] of data.rows){
 for(const n of names.split(' + '))assert(data.clips.includes(n)||data.takes.some(t=>t.id===n&&t.scene.includes(id)),id+' '+n)
}
console.log(data.takes.length,'prompter',data.rows.length,'utsnitt',data.clips.length,'filmer OK')
