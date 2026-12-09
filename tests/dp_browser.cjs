/* Real-browser checks. Starts its own local server unless PETS_TEST_URL is set. */
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const http = require('node:http');
const {chromium} = require('playwright');

const output = process.env.PETS_SCREENSHOT_DIR || '/tmp/pets-dp-browser';
fs.mkdirSync(output, {recursive:true});

(async () => {
  let server;
  let origin = process.env.PETS_TEST_URL;
  if (!origin) {
    const docs = path.resolve(__dirname,'../docs');
    server = http.createServer((request,response) => {
      try {
        let filename = path.resolve(docs,'.'+decodeURIComponent(new URL(request.url,'http://localhost').pathname));
        if (!filename.startsWith(docs+path.sep) && filename!==docs) throw new Error('Invalid path');
        if (fs.statSync(filename).isDirectory()) filename=path.join(filename,'index.html');
        const type={'.html':'text/html; charset=utf-8','.css':'text/css; charset=utf-8','.js':'application/javascript; charset=utf-8','.json':'application/json; charset=utf-8','.svg':'image/svg+xml'}[path.extname(filename)] || 'application/octet-stream';
        response.writeHead(200,{'Content-Type':type});response.end(fs.readFileSync(filename));
      } catch (_) { response.writeHead(404);response.end('Not found'); }
    });
    await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve));
    server.unref();
    origin='http://127.0.0.1:'+server.address().port;
  }
  const url=origin.replace(/\/$/,'')+'/differential-privacy/';
  const browser = await chromium.launch({
    headless:true,
    ...(process.env.CHROMIUM_PATH ? {executablePath:process.env.CHROMIUM_PATH} : {}),
    args:['--no-sandbox','--disable-dev-shm-usage']
  });
  const context = await browser.newContext({viewport:{width:375,height:650}});
  const page = await context.newPage();
  const errors = [];
  page.on('pageerror', error => errors.push(error.message));
  await page.goto(url);
  await page.waitForFunction(() => !!window.CompactReader);
  const cdp=await context.newCDPSession(page);
  await cdp.send('DOM.enable');
  await cdp.send('CSS.enable');
  async function platformFonts() {
    const {root}=await cdp.send('DOM.getDocument');
    const {nodeId}=await cdp.send('DOM.querySelector',{nodeId:root.nodeId,selector:'.lesson-card:not([hidden]) .lesson-body p'});
    const {fonts}=await cdp.send('CSS.getPlatformFontsForNode',{nodeId});
    return fonts.map(({familyName,postScriptName,isCustomFont})=>({familyName,postScriptName,isCustomFont}));
  }
  const fontMetadata={native:await platformFonts()};
  const cards = await page.locator('.lesson-card').evaluateAll(elements => elements.map(el => ({id:el.id,title:el.dataset.title,section:el.dataset.section})));
  assert(cards.length > 0 && cards.length <= 30, 'Card budget');
  assert.equal(await page.locator('.lesson-card:visible').count(),1);
  assert.equal(await page.locator('[data-mjx-error], [data-mml-node="merror"]').count(),0,'MathJax errors');
  const baseFont = await page.locator('.lesson-body').first().evaluate(el => Number.parseFloat(getComputedStyle(el).fontSize));
  const boxFont = await page.locator('.source-note').first().evaluate(el => Number.parseFloat(getComputedStyle(el).fontSize));
  assert(Math.abs(baseFont-19.653333)<0.02,'Standard PETS size');
  assert(Math.abs(boxFont-16.986667)<0.02,'Box PETS size');
  const results = [];
  const scenarios=[{width:375,height:650},{width:375,height:812},{width:320,height:568},{width:320,height:650},{width:1280,height:900},
    // DejaVu Sans reproduces Ubuntu CI's measured wrapping; local Chromium uses Noto Sans.
    // Check the wider font on the smallest phone without changing product CSS.
    {width:320,height:568,fontFamily:'DejaVu Sans',states:['answers-open']}];
  for (const scenario of scenarios) {
    const viewport={width:scenario.width,height:scenario.height};
    await page.setViewportSize(viewport);
    let fontOverride;
    if(scenario.fontFamily) {
      fontOverride=await page.addStyleTag({content:'html {font-family:"DejaVu Sans",sans-serif !important;}'});
      await page.evaluate(()=>document.fonts.ready);
      fontMetadata[scenario.fontFamily]=await platformFonts();
      assert(fontMetadata[scenario.fontFamily].some(font=>font.familyName==='DejaVu Sans'),'Font-variation check requires DejaVu Sans; do not silently test a fallback.');
    }
    for (const card of cards) {
      await page.evaluate(id => window.CompactReader.go(id,{replace:true}),card.id);
      await page.locator('#'+card.id).waitFor({state:'visible'});
      for (const state of scenario.states || ['default','answers-open']) {
        if (state==='answers-open') await page.locator('#'+card.id+' details.answer').evaluateAll(elements => elements.forEach(el=>{el.open=true}));
        const measurements = await page.locator('#'+card.id).evaluate(el => {
          const footer = document.querySelector('.bottom-bar').getBoundingClientRect();
          const main = document.querySelector('.reader');
          const style = getComputedStyle(main);
          const body = el.querySelector('.lesson-body');
          return {
            cardHeight:el.getBoundingClientRect().height,
            pageHeight:document.documentElement.scrollHeight,
            teachingHeight:body.getBoundingClientRect().height,
            outerPadding:Number.parseFloat(style.paddingTop)+Number.parseFloat(style.paddingBottom),
            width:document.documentElement.scrollWidth,
            viewportWidth:innerWidth,
            footerHeight:footer.height,
            footerBottom:footer.bottom,
            viewportHeight:innerHeight,
            bodyText:body.innerText,
            overflowingMath:[...el.querySelectorAll('.math')].filter(n=>n.scrollWidth>n.clientWidth+1).length,
            formulaOverflows:[...el.querySelectorAll('.math')].filter(n=>n.scrollWidth>n.clientWidth+1).map(n=>({tex:n.getAttribute('aria-label'),width:n.scrollWidth,available:n.clientWidth})),
            fixedAtTop:[...document.querySelectorAll('body *')].filter(n=>n.getClientRects().length && getComputedStyle(n).position==='fixed' && n.getBoundingClientRect().top<innerHeight/2).map(n=>n.id||n.className)
          };
        });
        assert(measurements.bodyText.trim().length>40,'Visible teaching: '+card.id);
        assert(!/\\\(|\\\[/.test(measurements.bodyText),'Unrendered math: '+card.id);
        assert(measurements.width<=viewport.width+1,'Page clips horizontally: '+card.id+' at '+viewport.width);
        assert(Math.abs(measurements.footerHeight-52)<1,'Compact footer height');
        assert(Math.abs(measurements.footerBottom-viewport.height)<1,'Bottom footer position');
        assert.deepEqual(measurements.fixedAtTop,[],'Unexpected fixed header');
        const unexpectedSizes = await page.locator('#'+card.id).evaluate(el=>{
          const walker=document.createTreeWalker(el,NodeFilter.SHOW_TEXT);
          const failures=[];
          while(walker.nextNode()) {
            const text=walker.currentNode, parent=text.parentElement;
            if(!text.textContent.trim() || !parent || !parent.getClientRects().length || parent.closest('[role="math"],svg,.static-nav')) continue;
            const size=Number.parseFloat(getComputedStyle(parent).fontSize);
            if(Math.abs(size-19.653333)>0.03 && Math.abs(size-16.986667)>0.03) failures.push({size,text:text.textContent.trim().slice(0,55)});
          }
          return failures;
        });
        assert.deepEqual(unexpectedSizes,[],'Unexpected teaching text size on '+card.id);
        results.push({viewport:viewport.width+'×'+viewport.height,font:scenario.fontFamily || 'native',id:card.id,state,cardHeight:Math.round(measurements.cardHeight),pageHeight:measurements.pageHeight,screenHeights:Number((measurements.pageHeight/viewport.height).toFixed(3)),overflowingMath:measurements.overflowingMath,formulaOverflows:measurements.formulaOverflows});
      }
    }
    if(fontOverride) {
      const tallest=results.filter(result=>result.font===scenario.fontFamily).sort((a,b)=>b.pageHeight-a.pageHeight)[0];
      await page.evaluate(id=>window.CompactReader.go(id,{replace:true}),tallest.id);
      await page.locator('#'+tallest.id+' details.answer').evaluateAll(elements=>elements.forEach(el=>{el.open=true}));
      await page.screenshot({path:path.join(output,'dejavu-tallest-320.png'),fullPage:true});
      await fontOverride.evaluate(el=>el.remove());
    }
  }

  // Menu focus trapping, Escape, sections and the lower-left entry point.
  await page.setViewportSize({width:375,height:650});
  await page.evaluate(id=>window.CompactReader.go(id,{replace:true}),cards[0].id);
  await page.locator('#menu-toggle').click();
  assert(await page.locator('#chapter-menu').isVisible());
  assert.equal(await page.locator('#reader').evaluate(el=>el.inert),true);
  const menuBounds=await page.locator('#chapter-menu').boundingBox();
  assert(menuBounds.x>=0 && menuBounds.x+menuBounds.width<=375 && menuBounds.y>=0,'Menu fits phone');
  await page.locator('#menu-close').focus();
  await page.keyboard.press('Shift+Tab');
  assert.equal(await page.evaluate(()=>document.activeElement.textContent),'Sources and definition coverage');
  await page.keyboard.press('Tab');
  assert.equal(await page.evaluate(()=>document.activeElement.id),'menu-close');
  await page.keyboard.press('Escape');
  assert(await page.locator('#chapter-menu').isHidden());
  assert.equal(await page.evaluate(()=>document.activeElement.id),'menu-toggle');
  assert.equal(await page.locator('#reader').evaluate(el=>el.inert),false);
  const sections=[...new Set(cards.map(card=>card.section))];
  for (const section of sections) {
    await page.locator('#menu-toggle').click();
    await page.locator('#section-select').selectOption(section);
    const expected=cards.find(card=>card.section===section);
    assert.equal(await page.locator('.lesson-card:visible').getAttribute('id'),expected.id);
  }

  // Next/previous reset scrolling, update bookmarks, and keep native history.
  await page.evaluate(id=>window.CompactReader.go(id),cards[0].id);
  await page.evaluate(()=>window.scrollTo(0,200));
  await page.locator('#next').click();
  assert.equal(await page.locator('.lesson-card:visible').getAttribute('id'),cards[1].id);
  assert.equal(await page.evaluate(()=>window.scrollY),0);
  assert.equal(new URL(page.url()).hash,'#'+cards[1].id);
  await page.locator('#next').click();
  await page.goBack();
  assert.equal(await page.locator('.lesson-card:visible').getAttribute('id'),cards[1].id);
  await page.goForward();
  assert.equal(await page.locator('.lesson-card:visible').getAttribute('id'),cards[2].id);
  await page.locator('.lesson-card:visible h1').focus();
  await page.keyboard.press('ArrowLeft');
  assert.equal(await page.locator('.lesson-card:visible').getAttribute('id'),cards[1].id);
  await page.keyboard.press('ArrowRight');
  assert.equal(await page.locator('.lesson-card:visible').getAttribute('id'),cards[2].id);
  await page.locator('#deck-slider').evaluate(el=>{el.value=String(el.max);el.dispatchEvent(new Event('input',{bubbles:true}));});
  assert.equal(await page.locator('.lesson-card:visible').getAttribute('id'),cards.at(-1).id);
  assert(await page.locator('#next').isDisabled());
  await page.reload();
  await page.waitForFunction(()=>!!window.CompactReader);
  assert.equal(await page.locator('.lesson-card:visible').getAttribute('id'),cards.at(-1).id);
  await page.goto(url+'#'+cards[3].id);
  assert.equal(await page.locator('.lesson-card:visible').getAttribute('id'),cards[3].id);

  // A lab's native arrow keys must not navigate the deck.
  const labCard = await page.locator('.lesson-card:has(.lab input[type="range"])').first().getAttribute('id');
  if (labCard) {
    await page.evaluate(id=>window.CompactReader.go(id),labCard);
    await page.locator('#'+labCard+' .lab input[type="range"]').first().focus();
    await page.keyboard.press('ArrowRight');
    assert.equal(await page.locator('.lesson-card:visible').getAttribute('id'),labCard);
  }
  async function activeLab(type) {
    const lab=page.locator('[data-dp-lab="'+type+'"]');
    const id=await lab.evaluate(el=>el.closest('.lesson-card').id);
    await page.evaluate(id=>window.CompactReader.go(id),id);
    return lab;
  }
  async function setParam(lab,key,value) {
    await lab.locator('[data-param="'+key+'"]').evaluate((el,value)=>{el.value=String(value);el.dispatchEvent(new Event('input',{bubbles:true}));},value);
  }
  async function value(lab,key) { return lab.locator('[data-value="'+key+'"]').first().innerText(); }
  let lab=await activeLab('event');
  await setParam(lab,'threshold',38);assert.equal(await value(lab,'p0'),'93.2%');assert.equal(await value(lab,'p1'),'97.5%');assert.equal(await value(lab,'ratio'),'1.05×');
  await setParam(lab,'threshold',42);assert.equal(await value(lab,'p0'),'6.8%');assert.equal(await value(lab,'p1'),'18.4%');
  lab=await activeLab('epsilon');
  await setParam(lab,'epsilon',0);assert.equal(await value(lab,'factor'),'1.00×');assert((await value(lab,'verdict')).includes('exceeds'));
  await setParam(lab,'epsilon',1);assert.equal(await value(lab,'factor'),'2.72×');assert((await value(lab,'verdict')).includes('fits'));
  await setParam(lab,'epsilon',0.69);
  lab=await activeLab('histogram');
  await setParam(lab,'destination',0);assert.equal(await value(lab,'change'),'0');assert.equal(await lab.locator('[data-count="0"]').innerText(),'4');
  await setParam(lab,'destination',1);assert.equal(await value(lab,'change'),'2');assert.equal(await lab.locator('[data-count="0"]').innerText(),'3');
  lab=await activeLab('laplace');
  const initialCurve=await lab.locator('[data-curve="laplace"]').getAttribute('d');
  await setParam(lab,'mu',2);await setParam(lab,'scale',2);assert.equal(await value(lab,'mean'),'2');assert.equal(await value(lab,'variance'),'8.0');
  assert.notEqual(await lab.locator('[data-curve="laplace"]').getAttribute('d'),initialCurve);
  await setParam(lab,'mu',-1);await setParam(lab,'scale',0.5);assert.equal(await value(lab,'mean'),'−1');assert.equal(await value(lab,'variance'),'0.5');
  await setParam(lab,'mu',0);await setParam(lab,'scale',1);
  lab=await activeLab('likelihood');
  await setParam(lab,'y',38);assert.equal(await value(lab,'ratio'),'2.718');
  await setParam(lab,'y',44);assert.equal(await value(lab,'ratio'),'0.368');
  await setParam(lab,'y',42);
  lab=await activeLab('rr');
  await setParam(lab,'truth',50);assert.equal(await value(lab,'epsilon'),'0.000');assert.equal(await value(lab,'ratio'),'1.00×');
  await setParam(lab,'truth',100);assert.equal(await value(lab,'epsilon'),'no finite ε');assert.equal(await value(lab,'zero'),'0%');
  await setParam(lab,'truth',75);assert.equal(await value(lab,'epsilon'),'1.099');assert.equal(await value(lab,'ratio'),'3.00×');
  for (const id of [cards[0].id,'read-the-definition',labCard,'fresh-answers-compose',cards.at(-1).id].filter(id=>cards.some(card=>card.id===id))) {
    await page.evaluate(id=>window.CompactReader.go(id),id);
    await page.screenshot({path:path.join(output,id+'-375.png'),fullPage:true});
  }

  // The unenhanced file remains an ordinary complete document.
  const noJs=await browser.newContext({javaScriptEnabled:false,viewport:{width:375,height:650}});
  const plain=await noJs.newPage();
  await plain.goto(url);
  assert.equal(await plain.locator('.lesson-card:visible').count(),cards.length);
  assert(await plain.locator('.bottom-bar').isHidden());
  assert.equal(await plain.locator('.static-nav:visible').count(),cards.length);
  assert(await plain.locator('[role="math"]').count()>30);
  assert(await plain.locator('.figure svg,.lab svg').count()>0);
  await plain.locator('.static-nav').first().getByRole('link',{name:'Next slide →'}).click();
  assert.equal(new URL(plain.url()).hash,'#'+cards[1].id);
  assert(await plain.evaluate(()=>window.scrollY)>0);
  await noJs.close();

  const tall=results.filter(result=>!result.viewport.startsWith('1280') && result.screenHeights>3);
  const formulaOverflows=results.filter(result=>result.overflowingMath>0);
  const report={browser:browser.version(),cards:cards.length,sections:sections.length,viewports:['375×650','375×812','320×568','320×650','1280×900'],fontMetadata,sizes:{body:baseFont,box:boxFont},results,tall,formulaOverflows,errors};
  fs.writeFileSync(path.join(output,'layout-report.json'),JSON.stringify(report,null,2));
  console.log(JSON.stringify({cards:cards.length,browser:report.browser,fontMetadata,measurements:results.length,tall: tall.map(({viewport,font,id,state,pageHeight})=>({viewport,font,id,state,pageHeight})),formulaOverflows:formulaOverflows.map(({viewport,font,id,state,formulaOverflows})=>({viewport,font,id,state,formulaOverflows})),output},null,2));
  await browser.close();
  if(server) await new Promise(resolve=>server.close(resolve));
  assert.deepEqual(errors,[],'Browser runtime errors');
  assert.deepEqual(tall,[],'A card exceeds three phone viewport heights (full page, including bottom clearance).');
  assert.deepEqual(formulaOverflows,[],'A displayed formula requires horizontal reading. Split it without reducing the teaching font size.');
})().catch(error=>{console.error(error);process.exit(1);});
