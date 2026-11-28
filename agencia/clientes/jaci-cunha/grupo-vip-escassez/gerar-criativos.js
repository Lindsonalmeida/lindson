// node gerar.js → vip-escassez-1..3.jpg (2160×2700). Conta Pedro, 28/11/2026.
const {chromium}=require('playwright'),path=require('path');
(async()=>{const b=await chromium.launch();for(let i=1;i<=5;i++){const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:2});
await p.goto('file://'+path.join(__dirname,'criativos.html')+'?a='+i);await p.waitForFunction(()=>window.pronto,null,{timeout:30000});await p.waitForTimeout(500);
await p.screenshot({path:path.join(__dirname,'story-geral-'+i+'.jpg'),type:'jpeg',quality:92});await p.close();}await b.close();})();
