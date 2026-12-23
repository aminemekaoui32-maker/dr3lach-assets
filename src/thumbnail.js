const{chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1280,height:720},deviceScaleFactor:1.5});
await p.goto('file://'+__dirname+'/thumbnail.html');await p.evaluate(()=>document.fonts.ready);
console.log(await p.evaluate(()=>[...document.fonts].map(f=>f.family+f.weight+f.status).join()+' '+[...document.querySelectorAll('.t')].map(e=>Math.round(e.getBoundingClientRect().left))));
await p.screenshot({path:'output/thumbnail.png'});await p.screenshot({path:'output/thumbnail.jpg',type:'jpeg',quality:92});await b.close()})()
