const {chromium}=require('playwright');const d=__dirname;(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:1400}});
await p.goto('file://'+d+'/pecas.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(600);
for(const el of await p.$$('section.f'))await el.screenshot({path:d+'/'+await el.getAttribute('id')+'.png'});await b.close()})();
