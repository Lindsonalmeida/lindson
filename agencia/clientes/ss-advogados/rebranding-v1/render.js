const {chromium}=require('playwright');const d=__dirname;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
const q=await b.newPage({viewport:{width:1200,height:1400}});await q.goto('file://'+d+'/pecas.html',{waitUntil:'networkidle'});await q.evaluate(()=>document.fonts.ready);await q.waitForTimeout(800);
for(const el of await q.$$('section.f')){await el.screenshot({path:d+'/pecas/'+await el.getAttribute('id')+'.png',omitBackground:true})}await p.goto('file://'+d+'/manual.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
for(const el of await p.$$('section.pg')){await el.screenshot({path:d+'/pecas/manual-'+await el.getAttribute('id')+'.png'})}
await p.pdf({path:d+'/SS-Advogados-Manual-de-Marca-v1.pdf',width:'1920px',height:'1080px',printBackground:true});
await b.close()})();