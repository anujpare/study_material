'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const {chromium}=require('playwright');
const base=process.env.CS279_TEST_URL||'http://127.0.0.1:8765';
const out=process.env.CS279_SCREENSHOTS||'/tmp/cs279-checks';
const sourceMap=JSON.parse(fs.readFileSync('docs/cs279/source-map.json','utf8'));
(async()=>{
  fs.mkdirSync(out,{recursive:true});
  const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||undefined,args:['--no-sandbox']});
  const report={cards:[],labs:[],sizes:[],errors:[],requests:[]};
  try{
    const ctx=await browser.newContext({viewport:{width:375,height:812},deviceScaleFactor:1,isMobile:true,hasTouch:true});
    const page=await ctx.newPage();
    page.on('pageerror',e=>report.errors.push(e.message));
    page.on('requestfailed',r=>report.requests.push(r.url()));
    await page.goto(base+'/cs279/',{waitUntil:'networkidle'});
    const active=()=>page.locator('.question-card[data-active=true]');
    async function go(id){
      await page.evaluate(id=>{location.hash=id},id);
      await page.waitForFunction(id=>document.querySelector('.question-card[data-active=true]')?.id===id,id);
    }
    const barHeight=await page.locator('.bottom-bar').evaluate(el=>el.getBoundingClientRect().height);
    assert(barHeight<=54,`Footer should be compact: ${barHeight}px`);
    const fixedTop=await page.locator('body').evaluate(el=>[...el.querySelectorAll('*')].filter(e=>{const s=getComputedStyle(e),r=e.getBoundingClientRect();return e.getClientRects().length&&s.position==='fixed'&&r.top===0&&!e.matches('.menu-backdrop');}).map(e=>e.className));
    assert.deepEqual(fixedTop,[],'No fixed top header');
    assert.equal(await page.locator('#position').textContent(),'1 / 107');
    let tallestAnswer=0;
    for(let i=0;i<sourceMap.length;i++){
      const q=sourceMap[i];await go(q.id);
      assert.equal(await page.locator('.question-card:visible').count(),1,q.id);
      assert.equal(await active().locator('details.answer').getAttribute('open'),null,q.id+' answer starts closed');
      await active().locator('details.answer > summary').click();
      await page.waitForFunction(id=>document.querySelector('#'+id+' details.answer').open,q.id);
      const measurement=await active().evaluate(el=>{
        const vw=innerWidth;
        const overflow=[...el.querySelectorAll('p,h1,h2,h3,li,table,.figure,.lab,button,summary,select')].filter(e=>{
          if(!e.getClientRects().length||e.closest('.math,.table-wrap'))return false;
          const r=e.getBoundingClientRect();return r.right>vw+2||r.left< -2;
        }).map(e=>({tag:e.tagName,cls:e.className,text:e.textContent.slice(0,70)}));
        const labels=[...el.querySelectorAll('svg text')].filter(e=>!e.closest('mjx-container')).map(e=>{
          const r=e.getBoundingClientRect(),svg=e.closest('svg').getBoundingClientRect();
          return {text:e.textContent,left:r.left,right:r.right,top:r.top,bottom:r.bottom,svgLeft:svg.left,svgRight:svg.right,svgTop:svg.top,svgBottom:svg.bottom};
        }).filter(r=>r.left<r.svgLeft-4||r.right>r.svgRight+4||r.top<r.svgTop-4||r.bottom>r.svgBottom+4);
        return {height:Math.ceil(el.getBoundingClientRect().height),answerHeight:Math.ceil(el.querySelector('.answer-content').getBoundingClientRect().height),overflow,labels,pageWidth:document.documentElement.scrollWidth};
      });
      assert.deepEqual(measurement.overflow,[],q.id+' text/controls overflow');
      assert(measurement.pageWidth<=377,q.id+' horizontal page overflow');
      assert.equal(await active().locator('[data-mjx-error],[data-mml-node=merror]').count(),0,q.id+' broken mathematics');
      report.cards.push({id:q.id,...measurement});
      if(measurement.answerHeight>tallestAnswer){
        tallestAnswer=measurement.answerHeight;
        await page.screenshot({path:path.join(out,'tallest-answer.png'),fullPage:true});
      }
      assert(measurement.answerHeight<=2280,q.id+' answer exceeds three 760px reading screens: '+measurement.answerHeight+'px');
      if(i===0||q.interactive||q.lecture===14){
        await page.screenshot({path:path.join(out,q.id+'.png'),fullPage:true});
      }
      // Exercise every control in every authored lab at one meaningful changed state.
      for(const lab of await active().locator('.lab').all()){
        const controls=await lab.locator('input[type=range],input[type=number],select,button').all();
        for(let j=0;j<controls.length;j++){
          const control=controls[j];
          if(!await control.isVisible())continue;
          const before=await lab.innerHTML();
          const description=await control.evaluate(el=>({tag:el.tagName,type:el.type,key:el.dataset.key||el.dataset.param||el.name||el.id||el.textContent?.trim().slice(0,40)}));
          await control.evaluate(el=>{
            if(el.tagName==='SELECT'){
              if(el.options.length>1)el.selectedIndex=(el.selectedIndex+1)%el.options.length;
              el.dispatchEvent(new Event('change',{bubbles:true}));
            }else if(el.tagName==='BUTTON')el.click();
            else{
              const v=Number(el.value),min=Number(el.min||0),max=Number(el.max||v+10),step=el.step==='any'?1:Number(el.step||1);
              el.value=String(v<max?Math.min(max,v+Math.max(step,(max-min)/4)):min);
              el.dispatchEvent(new Event('input',{bubbles:true}));
              el.dispatchEvent(new Event('change',{bubbles:true}));
            }
          });
          await page.waitForTimeout(20);
          const after=await lab.innerHTML();
          report.labs.push({id:q.id,control:description,changed:before!==after});
        }
      }
      await active().locator('details.answer').evaluate(el=>el.open=false);
    }
    assert.deepEqual(report.errors,[],'JavaScript errors during all answers and experiments');
    assert.deepEqual(report.requests,[],'Failed assets');

    // Lecture jumps retain the curriculum route; slider and browser history agree.
    await go('l02-q01');await page.locator('#menu-toggle').click();
    assert(await page.locator('#chapter-menu').isVisible());
    await page.locator('#lecture-select').selectOption('9');
    await page.waitForFunction(()=>location.hash==='#l09-q01');
    assert.equal(await page.locator('#deck-slider').getAttribute('max'),'107');
    await page.locator('#next').click();await page.waitForFunction(()=>location.hash==='#l09-q02');
    await page.goBack();await page.waitForFunction(()=>location.hash==='#l09-q01');
    // The lecture picker must restart the current lecture, including repeated use.
    await go('l09-q07');await page.locator('#menu-toggle').click();
    assert.equal(await page.locator('#lecture-select').inputValue(),'');
    await page.locator('#lecture-select').selectOption('9');
    await page.waitForFunction(()=>location.hash==='#l09-q01');
    assert(await page.locator('#title-l09-q01').evaluate(el=>el===document.activeElement));
    await page.locator('#next').click();await page.waitForFunction(()=>location.hash==='#l09-q02');
    await page.locator('#menu-toggle').click();
    assert.equal(await page.locator('#lecture-select').inputValue(),'');
    await page.locator('#lecture-select').selectOption('9');
    await page.waitForFunction(()=>location.hash==='#l09-q01');
    await page.locator('#deck-slider').evaluate(el=>{el.value='107';el.dispatchEvent(new Event('input',{bubbles:true}));});
    await page.waitForFunction(()=>location.hash==='#l14-q10');
    assert(await page.locator('#next').isDisabled());assert.equal(await page.locator('#position').textContent(),'107 / 107');
    await page.locator('#menu-toggle').click();await page.keyboard.press('Escape');assert(await page.locator('#chapter-menu').isHidden());

    // Review mode persists on reload and removes completed cards from later navigation.
    for(const id of ['l03-q01','l03-q02','l03-q03']){
      await go(id);await active().locator('details.answer > summary').click();
      await active().locator('[data-mark=revisit]').click();
    }
    await go('l03-q01');
    await page.locator('#menu-toggle').click();await page.locator('#study-mode').selectOption('review');
    assert.equal(await page.locator('#position').textContent(),'1 / 3');
    assert(await page.locator('#title-l03-q01').evaluate(el=>el===document.activeElement),'Changing route focuses its question');
    await page.reload({waitUntil:'networkidle'});
    assert.equal(await active().getAttribute('id'),'l03-q01');
    assert.equal(await page.locator('#study-mode').inputValue(),'review','Reload retains the saved review route');
    assert.equal(await page.locator('#position').textContent(),'1 / 3');
    assert.equal(await active().locator('details.answer').getAttribute('open'),null);

    await active().locator('details.answer > summary').click();
    await active().locator('[data-mark=understood]').click();
    assert.equal(await active().getAttribute('id'),'l03-q01','A completed answer stays visible');
    assert(await active().locator('details.answer').evaluate(el=>el.open),'A completed answer stays open');
    assert.equal(await page.locator('#position').textContent(),'2 left');
    assert.equal(await page.locator('#deck-slider').getAttribute('max'),'2');
    assert((await active().locator('.study-status').textContent()).includes('2 questions remain'));
    await page.locator('#next').click();await page.waitForFunction(()=>location.hash==='#l03-q02');
    assert.equal(await page.locator('#position').textContent(),'1 / 2');
    assert(await page.locator('#previous').isDisabled(),'Completed A is not a previous stop');
    await page.locator('#next').click();await page.waitForFunction(()=>location.hash==='#l03-q03');
    await page.locator('#previous').click();await page.waitForFunction(()=>location.hash==='#l03-q02');
    assert(await page.locator('#previous').isDisabled(),'Completed A cannot be returned to through review navigation');

    await active().locator('details.answer > summary').click();
    await active().locator('[data-mark=understood]').click();
    assert.equal(await page.locator('#position').textContent(),'1 left');
    await page.locator('#next').click();await page.waitForFunction(()=>location.hash==='#l03-q03');
    assert.equal(await page.locator('#position').textContent(),'1 / 1');
    await active().locator('details.answer > summary').click();
    await active().locator('[data-mark=understood]').click();
    assert.equal(await page.locator('#position').textContent(),'0 left','Finishing review does not leave a stale 1 / 1');
    assert(await active().locator('details.answer').evaluate(el=>el.open));
    assert(await page.locator('#next').isDisabled());
    assert(await page.locator('#previous').isDisabled());
    assert(await page.locator('#deck-slider').isDisabled());
    assert((await active().locator('.study-status').textContent()).includes('No questions remain'));

    await page.locator('#menu-toggle').click();await page.locator('#study-mode').selectOption('all');
    assert(await active().locator('h1').evaluate(el=>el===document.activeElement),'Leaving review focuses the destination');
    await page.locator('#menu-toggle').click();await page.locator('#study-mode').selectOption('review');
    assert(await page.locator('#empty-state').isVisible());
    assert(await page.locator('#empty-state h1').evaluate(el=>el===document.activeElement),'An empty review route receives focus');
    await page.locator('#return-all').click();
    assert(await active().locator('h1').evaluate(el=>el===document.activeElement),'Returning from the empty state focuses the question');

    // Representative long answers fit narrow and wide layouts without page overflow.
    for(const width of [320,390,1280]){
      await page.setViewportSize({width,height:812});
      for(const id of ['l03-q05','l06-q03','l09-q04','l12-q02','l14-q04']){
        await go(id);await active().locator('details.answer > summary').click();
        assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+2),`${id} overflows at ${width}px`);
        report.sizes.push({id,width,height:await active().evaluate(el=>Math.ceil(el.getBoundingClientRect().height))});
      }
      await page.screenshot({path:path.join(out,`reader-${width}.png`),fullPage:true});
    }
    await page.goto(base+'/',{waitUntil:'networkidle'});
    assert(await page.locator('#cs279-title').isVisible());
    assert((await page.locator('#cs279-title').boundingBox()).y<(await page.locator('#pets-title').boundingBox()).y);
    await page.locator('a[href="./cs279/"]').click();
    assert(await page.locator('.question-card:visible').count()===1);

    // No-JavaScript reading preserves all questions, answers, math and static graphics.
    const offline=await browser.newContext({javaScriptEnabled:false,viewport:{width:375,height:812}});
    const plain=await offline.newPage();await plain.goto(base+'/cs279/');
    assert.equal(await plain.locator('.question-card').count(),107);
    await plain.locator('#l03-q05 > details.answer > summary').click();
    assert(await plain.locator('#l03-q05 .answer-content').isVisible());
    assert(await plain.locator('#l03-q05 mjx-container').count()>0);
    assert(await plain.locator('.bottom-bar').isHidden());
    assert(await plain.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+2));
    await offline.close();
    fs.writeFileSync(path.join(out,'report.json'),JSON.stringify(report,null,2));
    const tallest=[...report.cards].sort((a,b)=>b.height-a.height).slice(0,10);
    const noChange=report.labs.filter(x=>!x.changed);
    const labelWarnings=report.cards.filter(x=>x.labels.length);
    assert.deepEqual(noChange,[],'Every experiment control changes its illustration or readout');
    assert.deepEqual(labelWarnings,[],'SVG labels remain inside their illustrations');
    console.log(JSON.stringify({status:'PASS',cards:report.cards.length,controls:report.labs.length,unchangedControls:noChange,footerHeight:barHeight,tallest: tallest.map(x=>({id:x.id,height:x.height,answerHeight:x.answerHeight})),labelWarnings:labelWarnings.map(x=>({id:x.id,labels:x.labels})),screenshots:out},null,2));
  }finally{fs.writeFileSync(path.join(out,'report.json'),JSON.stringify(report,null,2));await browser.close();}
})().catch(err=>{console.error(err);process.exit(1);});
