const fs=require('fs');process.chdir(__dirname)
const shots=fs.readFileSync('tagningar.txt','utf8').trim().split('\n').map(l=>l.split('|'))
const base='Locked camera, vertical 9:16. A single continuous seated body gesture at natural speed. Match the supplied start pose exactly, same flat Swedish cut-paper silhouette, scale, hair shape, paper grain and clothes. Featureless blank skin where facial features will be added later. Hair follows the head. Uniform flat chroma green everywhere behind the figure, also between arms. Keep both elbows and all fingertips in frame. Empty hands. No objects, furniture, shadows, background, facial features, glasses, words, camera motion or cuts. '
let prompts='# Lista · 17 tagningar för Flow\n\nLadda upp respektive frilagd startpose på grönt. Referensrutorna här visar spelet i den färdiga miljön och ska inte matas in som startbilder. Ta sista användbara posen från föregående klipp i samma kedja. Kontrollera först [kontaktpunkterna](Plan.md).\n'
for(const [id,who,n,title,poses,action] of shots){
 const desc=who==='Båda'?'Two adults seated side by side, short brunette left and taller blonde right. ':who==='Emma'?'Only the shorter adult brunette with burgundy sweater and bob, facing slightly right. ':'Only the taller adult blonde with high bun and blue denim jacket, facing slightly left. '
 prompts+='\\n## '+id+' · '+title+'\\n\\n'+who+' · '+poses+' · [Spelreferens '+n+'](../bildmanus/rutor/'+n+'.jpg)\\n\\n'+base+desc+action+'\\n'
}
fs.writeFileSync('Prompter.md',prompts.replaceAll('\\n','\n'))
let edits=[]
for(const line of fs.readFileSync('../tiktok/text.txt','utf8').trim().split('\n')){
 let [t,s,w,...words]=line.split(' ');let f=Math.round(t*24)
 if(edits.at(-1)?.s!==+s)edits.push({s:+s,f,lines:[]})
 if(w!=='-')edits.at(-1).lines.push((w==='E'?'Emma':'Ingrid')+' – '+words.join(' ').replaceAll('|',' '))
}
const use=['','', 'E01 I01','','I01','E03','E03 I01','I02','E04 I03','E05','I03','E06','E07','I04 E08','E09','','D01','','D02','D02','','','D03','','D04']
const stamp=f=>[Math.floor(f/1440),Math.floor(f/24)%60,f%24].map(x=>String(x).padStart(2,'0')).join(':')
const csv=[['Klipp','In 24 b/s','Ut exkl.','Ruta','Bakgrund','Flow','Regi eller lager','Dialog']]
edits.slice(0,-1).forEach(({s,f,lines},i)=>{
 let bg=s===1?'A':[3,15,17,20,21,23].includes(s)?'C':'B',take=use[s],note='Originalrigg och stilla lyssnarpose mellan gester.'
 if(s===1)note='Gata, fönsterljus och två rökare i egna lager.'
 if(s===2 && f>240){take='';note='Håll E0 och I0. Reaktion i ögonen.'}
 if(s===3)note=f<300?'Djungeltrumman, Cardboard.':'Efter svepet, Rio Rio.'
 if(s===4&&f<400){take='';note='I0. Blick upp mot Emma.'}
 if(s===4&&f===706){take='I01 E02';note='Klunken startar utanför bild. Ingrids hand stannar.'}
 if(s===5){take=f<760?'':'E02 E03';note=f<760?'E0. Handen börjar gripa inför klunken.':'Klunk börjar i föregående motbild. Fingrar framför glaset. Vrid upp huvudet.'}
 if(s===6){take='E03 I01';note='E03 fortsätter. Ingrids tumme stannar.'}
 if(s===7)note='I02. Lägg mobilen still på bordet i kod.'
 if(s===8&&f>1200){take='';note='Håll E1 I1. Spela minnet med blick och mun.'}
 if(s===9&&f<1400){take='';note='E1. Spara det höjda fingret till ordet hon.'}
 if(s===9&&f>1600){take='';note='Tillbaka till E1. Samma axlar.'}
 if(s===10&&f!==1258&&f!==1980){take='';note='I1. Ögon, bryn och mun i riggen.'}
 if(s===11)note='Lägg E06 mot slutet. Rita spåret efter fingertoppen.'
 if(s===12&&f>2400){take='';note='E1. Liten huvudskakning i riggen.'}
 if(s===13)note='I04 börjar direkt. E08 pekar på Exakt. Låt pekfingret stanna framför Ingrids arm.'
 if(s===14)note='Fyra fingrar, inte fem. Första vibrationen från höger.'
 if(s===15)note='Fias svar. Dölj utgående fråga.'
 if(s===17)note='Vänster. Antons två första bubblor.'
 if(s===18)note='Följ samma D02 genom mobilklippen. Kallt ljus från vänster.'
 if(s===20)note='Höger. Visa Ingrids gröna fråga över Fias svar.'
 if(s===21)note='Vänster. Först här visas sista sms:et.'
 if(s===22&&f>3300){take='';note='Håll D3. Ingrid får ögonkontakt.'}
 if(s===23)note='Närbild. Vänd först höger, sen vänster mobil i kod. Två anslag.'
 if(s===24)note='Behåll axelkontakten. Svart efter första rycket.'
 csv.push([i+1,stamp(f),stamp(edits[i+1].f),s,bg,take||'—',note,lines.join(' / ')])
})
for(const [id] of shots)if(!csv.some(row=>row[5].split(' ').includes(id)))throw Error(id)
fs.writeFileSync('Klipplista.csv','\ufeff'+csv.map(r=>r.map(x=>'"'+String(x).replaceAll('"','""')+'"').join(';')).join('\n')+'\n')
console.log(csv.length-1,'klipp',shots.length,'tagningar')
