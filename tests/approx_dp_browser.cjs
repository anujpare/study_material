const assert=require('node:assert/strict');
const fs=require('node:fs');const path=require('node:path');const http=require('node:http');
const {chromium}=require('playwright');
(async()=>{
const docs=path.resolve(__dirname,'../docs');
const server=http.createServer((req,res)=>{try {let f=path.resolve(docs,'.'+decodeURIComponent(new URL(req.url,'http://localhost').pathname));if(!f.startsWith(docs+path.sep))throw Error();if(fs.statSync(f).isDirectory())f=path.join(f,'index.html');res.setHeader('Content-Type',({'.html':'text/html; charset=utf-8','.css':'text/css','.js':'application/javascript','.json':'application/json'})[path.extname(f)]||'application/octet-stream');res.end(fs.readFileSync(f));}catch(e){res.statusCode=404;res.end();}});
await new Promise(r=>server.listen(0,'127.0.0.1',r));server.unref();
const browser=await chromium.launch({headless:true,args:['--no-sandbox']});
const page=await browser.newPage({viewport:{width:375,height:650}});
const errors=[];page.on('pageerror',e=>errors.push(String(e)));
await page.goto('http://127.0.0.1:'+server.address().port+'/approximate-dp/');
await page.waitForFunction(()=>!!window.CompactReader);
const ids=await page.locator('.lesson-card').evaluateAll(a=>a.map(e=>e.id));assert.equal(ids.length,30);
assert.equal(await page.locator('[data-mjx-error],[data-mml-node="merror"]').count(),0);
const fails=[];let max=0;
for(const v of [{width:375,height:650},{width:375,height:812},{width:320,height:650},{width:320,height:568}]){
await page.setViewportSize(v);
for(const id of ids){await page.evaluate(id=>window.CompactReader.go(id,{replace:true}),id);
const a=await page.locator('#'+id).evaluate(el=>({height:document.documentElement.scrollHeight,width:document.documentElement.scrollWidth,math:[...el.querySelectorAll('.math')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>({tex:e.getAttribute('aria-label'),width:e.scrollWidth,available:e.clientWidth})),footer:document.querySelector('.bottom-bar').getBoundingClientRect().height}));
max=Math.max(max,a.height/v.height);if(a.height>3*v.height||a.width>v.width+1||a.math.length||Math.abs(a.footer-52)>1)fails.push({id,v,...a});
}}
for(const [type,param,value,out,expected] of [['event','delta',0.02,'verdict','holds'],['norm','k',16,'two','4.00'],['gaussian','y',0,'ratio','1.649'],['composition','k',200,'basic','10.00'],['stable','count',0,'prob','0.000%'],['exp','epsilon',0,'a','33.3%']]){
const lab=page.locator('[data-adp="'+type+'"]');const id=await lab.evaluate(e=>e.closest('.lesson-card').id);await page.evaluate(id=>window.CompactReader.go(id),id);await lab.locator('[data-param="'+param+'"]').evaluate((el,val)=>{el.value=val;el.dispatchEvent(new Event('input',{bubbles:true}));},value);assert((await lab.locator('[data-out="'+out+'"]').innerText()).includes(expected),type);}
console.log(JSON.stringify({cards:ids.length,maxScreenHeights:max,fails,errors},null,2));await browser.close();await new Promise(r=>server.close(r));assert.deepEqual(errors,[]);assert.deepEqual(fails,[]);
})().catch(e=>{console.error(e);process.exit(1)});
