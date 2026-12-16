const {chromium}=require('playwright');const d=__dirname;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:2000,height:2000}});
for(const f of ['pecas-v2-1','embalagem-v2-1']){await p.goto('file://'+d+'/'+f+'.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(600);
for(const el of await p.$$('section.f'))await el.screenshot({path:d+'/pecas/'+await el.getAttribute('id')+'-v2-1.png'})}
for(const w of [1440,390]){const q=await b.newPage({viewport:{width:w,height:900}});await q.goto('file://'+d+'/site-home-v2-1.html',{waitUntil:'networkidle'});await q.evaluate(()=>document.fonts.ready);await q.waitForTimeout(600);
await q.screenshot({path:d+'/pecas/site-home-'+w+'-v2-1.png',fullPage:true});console.log(w,await q.evaluate(()=>document.documentElement.scrollWidth))}await b.close()})();
