const{chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/thumbnail-9x16.html');await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:'output/thumbnail-9x16.jpg',type:'jpeg',quality:93});await b.close()})()
