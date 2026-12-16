const {chromium}=require('playwright');const d=__dirname;
(async()=>{const b=await chromium.launch();let p=await b.newPage({viewport:{width:1200,height:1400}});
for(const f of ['pecas','paleta']){await p.goto('file://'+d+'/'+f+'.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(600);
for(const el of await p.$$('section.f'))await el.screenshot({path:d+'/pecas/'+await el.getAttribute('id')+'.png'})}
for(const w of [1440,390]){const q=await b.newPage({viewport:{width:w,height:900}});await q.goto('file://'+d+'/site-home.html',{waitUntil:'networkidle'});await q.evaluate(()=>document.fonts.ready);await q.waitForTimeout(600);
await q.screenshot({path:d+'/pecas/site-home-'+w+'.png',fullPage:true});console.log(w,await q.evaluate(()=>document.documentElement.scrollWidth))}await b.close()})();
