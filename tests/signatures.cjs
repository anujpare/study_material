/* Run after npm run build:signatures. The reader needs no external requests. */
const assert = require('node:assert/strict');
const fs = require('node:fs');
const http = require('node:http');
const path = require('node:path');
const { chromium } = require('playwright');
const docs = path.resolve(__dirname,'../docs');
const types = {'.css':'text/css','.html':'text/html','.js':'application/javascript'};
const server = http.createServer((req,res)=>{
  try {
    let file = path.resolve(docs,'.'+new URL(req.url,'http://localhost').pathname);
    if (!file.startsWith(docs+path.sep) && file!==docs) throw Error();
    if (fs.statSync(file).isDirectory()) file=path.join(file,'index.html');
    const data=fs.readFileSync(file);
    res.writeHead(200,{'Content-Type':types[path.extname(file)]+'; charset=utf-8'});
    res.end(data);
  } catch { res.writeHead(404);res.end(); }
});
const counts=[34,38,40,37,37,40,40,40,40,40,40,40,40];
const tools = [3,2,2,2,2,3,3,3,3,4,5,4,4];
const errors=[];
async function check(browser) {
  const origin='http://127.0.0.1:'+server.address().port;
  const base=origin+'/digital-signatures/';
  const page=await browser.newPage({viewport:{width:375,height:650},hasTouch:true,isMobile:true});
  page.setDefaultTimeout(4500);
  page.on('pageerror',err=>errors.push(err.message));
  page.on('request',req=>{ if (!req.url().startsWith(origin)) errors.push(req.url()); });
  await page.goto(origin);
  assert.equal(await page.locator('#signatures-title').count(),1);
  assert.equal(await page.locator('.signatures li a').count(),counts.length);
  const home=await page.locator('.signatures li a').evaluateAll(links=>links.map(a=>a.href));
  await page.locator('#signatures-title a').tap();
  await page.waitForURL(base);
  assert.deepEqual(home,counts.map((_,i)=>base+'lecture-'+(i+1)+'/'));
  assert.deepEqual(await page.locator('a.deck').evaluateAll(links=>links.map(a=>a.href)),home);
  assert.deepEqual(await page.locator('.deck-line span').allTextContents(),counts.map(n=>n+' cards'));
  const staticPage = await browser.newPage({javaScriptEnabled:false,viewport:{width:320,height:568}});
  for (const [j,total] of counts.entries()) {
    const n=j+1, url=base+'lecture-'+n+'/';
    await page.goto(url);
    const list=page.locator('article');
    assert.equal(await list.count(),total);
    if (n <= 3) {
      // SVG glyphs alone disappear from plain text when copying a solution.
      assert(await page.locator('[role=math]').evaluateAll(nodes =>
        nodes.length > 0 && nodes.every(el =>
          el.querySelector(':scope > .sr-only')?.textContent === el.getAttribute('aria-label'))));
    }
    assert.equal(await list.last().locator('.advance').evaluate(a=>a.href),home[n]||base);
    assert.equal(await page.locator('article.say .hint').count(),3);
    const hinted=page.locator('article.say:has(.hint)').first();
    const jump=await hinted.getAttribute('id');
    await page.evaluate(id=>window.CompactReader.go(id),jump);
    await hinted.locator('.hint summary').tap();
    assert.equal(await hinted.locator('.hint[open]').count(),1);
    assert.equal(await hinted.locator('details.answer[open]').count(),0);
    assert.equal(await hinted.locator('[data-grade][aria-pressed=true]').count(),0);
    await page.evaluate(()=>window.CompactReader.go('q1'));
    assert.equal(await page.locator('article:visible').count(),1);
    assert.equal(await page.locator('details[open]').count(),0);
    assert.equal((await page.locator('.bottom-bar').boundingBox()).height,52);
    assert.equal(await page.locator('.lab').count(),tools[j]);
    assert.equal(await page.locator('[data-mjx-error], [data-mml-node="merror"]').count(),0);
    assert.equal(await page.evaluate(()=>[...document.querySelectorAll('svg use')].every(u=>document.getElementById(u.getAttribute('href').slice(1)))),true);
    for(const kind of ['learn','pick','say']) assert(await page.locator('article.'+kind).count()>0);
    const first=page.locator('#q1');
    const right=await first.locator('.result').getAttribute('data-correct');
    await first.locator('.choice:not([data-key="'+right+'"])').first().tap();
    assert.equal(await first.locator('.correction:visible').count(),1);
    assert.equal(await first.locator('.miss').count(),1);
    assert.equal(await first.locator('.right-answer').count(),1);
    await page.locator('#next').tap();
    assert(page.url().endsWith('#q2'));
    await page.reload();
    assert.equal(await page.locator('article:visible').getAttribute('id'),'q2');
    await page.locator('#previous').tap();
    assert.equal(await first.locator('details[open],.miss,.right-answer').count(),0);
    await page.locator('#menu-toggle').tap();
    await page.locator('.review-link').tap();
    await page.waitForURL(/practice=review/); await page.waitForFunction(()=>!!window.CompactReader);
    assert.equal(await list.count(),1);
    await first.locator('.choice[data-key="'+right+'"]').tap();
    assert.equal(await first.locator('.result.yes').count(),1);
    await page.locator('#menu-toggle').tap();
    await page.locator('.oral-link').tap();
    await page.waitForURL(/practice=oral/); await page.waitForFunction(()=>!!window.CompactReader);
    assert.equal(await page.locator('article:not(.say)').count(),0);
    assert(await list.count()>5);
    await page.locator('article:visible details.answer summary').tap();
    await page.locator('article:visible [data-grade=again]').tap();
    assert.equal(await page.locator('article:visible [data-grade=again][aria-pressed=true]').count(),1);
    await page.locator('article:visible .advance').tap();
    assert.equal(await page.locator('#position').textContent(),'2 / '+await list.count());
    await page.goBack();
    assert.equal(await page.locator('#position').textContent(),'1 / '+await list.count());
    await page.goto(url+'#q1');
    await page.locator('#menu-toggle').tap();
    await page.selectOption('#card-select','q4');
    assert(page.url().endsWith('#q4'));
    await page.locator('#deck-slider').focus();
    await page.keyboard.press('End');
    assert(page.url().endsWith('#q'+total));
    await page.keyboard.press('Home');
    await page.waitForURL(/#q1$/);
    for (const [width,height] of [[320,568],[375,650],[375,812],[1280,900]]) {
      await page.setViewportSize({width,height});
      const stats=await page.evaluate(()=>{
        const issues=[];
        const introductory=Number(document.querySelector('[data-lecture]').dataset.lecture)<=3;
        const all=(c,s)=>Array.from(c.querySelectorAll(s));
        let maxFront=0,maxPage=0;
        for (const c of all(document,'article')) {
          const check=(ok,message)=>{if(!ok) issues.push(c.id+' '+message);};
          window.CompactReader.go(c.id,{replace:true});
          const answer=c.querySelector('details.answer');
          const start=answer.getBoundingClientRect().top+52;
          maxFront=Math.max(maxFront,Math.ceil(start));
          if(innerWidth>=375) check(start<=innerHeight,'choices below fold '+start);
          check(!answer.open,'solution starts open');
          check(!c.innerText.includes('$'),'unrendered math');
          const choices=all(c,'.choice');
          const initialHeights=choices.map(b=>b.offsetHeight);
          const toggleHeight=answer.querySelector('summary').offsetHeight;
          if(introductory) {
            check(!c.querySelector('h1 strong'),'emphasis inside question');
            check(!all(c,'.answer-content > p, .lab > strong').some(p=>p.textContent.trim().endsWith('?')),
              'question left at the end of an explanation');
          }
          function layout() {
            const h=document.documentElement.scrollHeight;
            maxPage=Math.max(maxPage,h);
            check(h<=3*innerHeight,'too tall '+h);
            check(document.documentElement.scrollWidth<=innerWidth,'page overflow');
            for (const e of all(c,'.table-wrap,.math,.lab,.lab button,.choice,.exchange,.payload,.players>div,.mi svg,.math svg,td,th')) {
              const r=e.getBoundingClientRect();
              if(!r.width) continue;
              check(r.left>=-1 && r.right<=innerWidth+1 && (!e.clientWidth || e.scrollWidth<=e.clientWidth+2),
                'overflow '+(e.closest('[role=math]')?.getAttribute('aria-label')||e.textContent).slice(0,40));
            }
          }
          const hint=c.querySelector('details.hint');
          if (hint) {
            hint.querySelector('summary').click();
            check(hint.open && !answer.open,'hint spoils solution');
            layout();
            answer.querySelector('summary').click();
            check(answer.open && !hint.open,'hint stays open');
            answer.open=false;
            hint.open=true;
            window.CompactReader.go(c.id,{replace:true});
            check(!hint.open,'hint not reset');
          }
          if (choices.length) {
            check(choices.length===3,'choice count');
            for (const b of choices) {
              window.CompactReader.go(c.id,{replace:true});
              const correct=b.dataset.key===c.querySelector('.result').dataset.correct;
              b.click();
              if(introductory) check(choices.every((e,i)=>e.offsetHeight===initialHeights[i]),'choice height changed after selection');
              check(answer.open && b.classList.contains(correct?'right-answer':'miss'),'grade');
              check(c.querySelector('.result').textContent.endsWith(c.querySelector('.right-answer .letter').textContent),'answer letter');
              check(all(c,'.correction:not([hidden])').length===(correct?0:1),'feedback');
              if (!correct) check(c.querySelector('.correction:not([hidden]) b').textContent==='Why not '+b.querySelector('.letter').textContent+'? ','feedback letter');
              layout();
              answer.open=false;
            }
          }
          window.CompactReader.go(c.id,{replace:true});
          answer.open=true;
          layout();
          if(introductory) {
            check(answer.querySelector('summary').offsetHeight===toggleHeight,'answer control changed height');
            const bodyStyle=getComputedStyle(c.querySelector('.answer-content > p'));
            check(bodyStyle.fontSize===getComputedStyle(c.querySelector('h1')).fontSize,'answer changed text size');
            check(bodyStyle.fontWeight==='400','bold answer paragraph');
            // A word broken mid-letter can still pass a bounding-box check.
            for(const cell of all(c,'.table-wrap td,.table-wrap th,.players>div')) {
              check(getComputedStyle(cell).overflowWrap==='normal','mid-word wrapping enabled');
            }
          }
          for (const flow of all(c,'.sequence')) {
            const count=all(flow,'.exchange').length;
            flow.querySelector('.rehearse').click();
            check(all(flow,'.masked').length===count,'mask');
            for(let step=0;step<count;step++) {
              flow.querySelector('.later').click();
              check(all(flow,'.masked').length===count-step-1,'reveal step');
              check(all(flow,'.highlight').length===1,'highlight');
            }
            flow.querySelector('.earlier').click();
            check(all(flow,'.masked').length===1,'previous step');
            flow.querySelector('.rehearse').click();
            check(!flow.querySelector('.masked'),'all labels visible');
          }
          for (const lab of all(c,'.lab')) {
            const outputs=new Set();
            for (const button of all(lab,'button')) {
              button.click();
              check(button.getAttribute('aria-pressed')==='true','experiment button');
              check(all(lab,'.state:not([hidden])').length===1,'state count');
              outputs.add(lab.querySelector('.state:not([hidden])').innerHTML);
              layout();
            }
            check(outputs.size===all(lab,'button').length,'duplicate result');
          }
        }
        return {issues:[...new Set(issues)],maxFront,maxPage};
      });
      console.log('L'+n,width+'×'+height,stats);
      for(const item of stats.issues) errors.push('L'+n+' '+width+' '+item);
    }
    await page.setViewportSize({width:375,height:650});
    await staticPage.goto(url);
    assert.equal(await staticPage.locator('article:visible').count(),total);
    assert.equal(await staticPage.locator('details[open]').count(),0);
    await staticPage.locator('summary').first().click();
    assert(await staticPage.locator('.answer-content').first().isVisible());
    assert(await staticPage.locator('[role="math"] svg').count()>0);
    assert.equal(await staticPage.locator('.bottom-bar:visible').count(),0);
  }
  assert.deepEqual(errors,[]);
  console.log('Passed all Digital Signatures decks.');
}
(async()=>{
  await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve));
  server.unref();
  const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||undefined, args:['--no-sandbox']});
  try { await check(browser); } finally { await browser.close();server.close(); }
})().catch(err=>{console.error(err);process.exitCode=1;});
