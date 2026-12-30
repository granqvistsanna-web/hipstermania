const {chromium}=require('playwright')
;(async()=>{const b=await chromium.launch();try{const p=await b.newPage({viewport:{width:1080,height:800}});p.on('pageerror',console.error)
await p.goto(require('url').pathToFileURL(process.cwd()+'/Balkongen.html').href)
for(const name of ['5 klipp','12 poser','24 bilder']){await p.getByText(name,{exact:true}).click();await p.waitForFunction(()=>Array.from(document.images).every(i=>i.naturalWidth>0));console.log(name,await p.locator('article').count());if(name==='5 klipp'){console.log(await p.evaluate(async()=>Promise.all([...document.querySelectorAll('video')].map(async v=>{await v.play();return [v.duration,v.videoHeight]}))));await p.screenshot({path:'/tmp/flow-koll.jpg'})}}
await p.locator('main a[href="#film-4"]').first().click();await p.waitForSelector('video');console.log(await p.evaluate(()=>document.querySelector('article.current h2').innerText))
}finally{await b.close()}})()
