/* Real-browser checks. Starts its own local server unless PETS_TEST_URL is set. */
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const http = require('node:http');
const {chromium} = require('playwright');

const course=process.env.PETS_COURSE || process.argv[2] || 'dp';
const slugs={mpc:'mpc-workbench',dp:'differential-privacy',approx:'approximate-dp',anon:'data-anonymization',learn:'private-learning'};
assert(slugs[course], 'Unknown course '+course);
const slug=slugs[course];
const output = path.join(process.env.PETS_SCREENSHOT_DIR || '/tmp/pets-teaching-courses',slug);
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
  const url=origin.replace(/\/$/,'')+'/'+slug+'/';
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
  assert(cards.length > 0 && cards.length <= 40, '40-card absolute maximum');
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
    {width:320,height:568,fontFamily:'Noto Sans',states:['answers-open']},
    {width:320,height:568,fontFamily:'DejaVu Sans',states:['answers-open']}];
  for (const scenario of scenarios) {
    const viewport={width:scenario.width,height:scenario.height};
    await page.setViewportSize(viewport);
    let fontOverride;
    if(scenario.fontFamily) {
      fontOverride=await page.addStyleTag({content:'html {font-family:'+JSON.stringify(scenario.fontFamily)+',sans-serif !important;}'});
      await page.evaluate(()=>document.fonts.ready);
      fontMetadata[scenario.fontFamily]=await platformFonts();
      assert(fontMetadata[scenario.fontFamily].some(font=>font.familyName===scenario.fontFamily),'Font-variation check requires '+scenario.fontFamily+'; do not silently test a fallback.');
    }
    for (const card of cards) {
      await page.evaluate(id => window.CompactReader.go(id,{replace:true}),card.id);
      await page.locator('#'+card.id).waitFor({state:'visible'});
      for (const state of scenario.states || ['default','answers-open']) {
        await page.locator('#'+card.id+' details.answer').evaluateAll((elements,open) => elements.forEach(el=>{el.open=open}),state==='answers-open');
        const measurements = await page.locator('#'+card.id).evaluate(el => {
          const footer = document.querySelector('.bottom-bar').getBoundingClientRect();
          const main = document.querySelector('.reader');
          const style = getComputedStyle(main);
          const body = el.querySelector('.lesson-body');
          const exWidths = new Map();
          const mathScaleErrors = [];
          const orphanedPunctuation = [];
          for (const math of el.querySelectorAll('.mi')) {
            if (!math.getClientRects().length) continue;
            const text = math.nextSibling;
            if (!text || text.nodeType!==Node.TEXT_NODE || !/^\u2060?[.,;:!?)\]]/.test(text.textContent)) continue;
            const start = text.textContent.startsWith('\u2060') ? 1 : 0;
            const range = document.createRange();range.setStart(text,start);range.setEnd(text,start+1);
            const punctuation = range.getBoundingClientRect(), formula = math.getBoundingClientRect();
            const overlap = Math.min(punctuation.bottom,formula.bottom)-Math.max(punctuation.top,formula.top);
            if (overlap<Math.min(punctuation.height,formula.height)*0.4) orphanedPunctuation.push(math.getAttribute('aria-label'));
          }
          for (const svg of el.querySelectorAll('[role="math"] mjx-container > svg')) {
            if (!svg.getClientRects().length) continue;
            const authoredWidth = /^([\d.]+)ex$/.exec(svg.getAttribute('width') || '');
            if (!authoredWidth) continue;
            const font = getComputedStyle(svg);
            const key = [font.fontFamily,font.fontSize,font.fontWeight,font.fontStyle].join('|');
            if (!exWidths.has(key)) {
              const probe = document.createElement('span');
              probe.style.cssText='position:absolute;visibility:hidden;display:block;width:1ex;height:0';
              for (const property of ['fontFamily','fontSize','fontWeight','fontStyle']) probe.style[property]=font[property];
              document.body.append(probe);
              exWidths.set(key,probe.getBoundingClientRect().width);
              probe.remove();
            }
            const expected = Number(authoredWidth[1])*exWidths.get(key);
            const actual = svg.getBoundingClientRect().width;
            if (Math.abs(actual-expected)>1.5) mathScaleErrors.push({tex:svg.closest('[role="math"]').getAttribute('aria-label'),actual,expected});
          }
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
            mathScaleErrors,
            orphanedPunctuation,
            fixedAtTop:[...document.querySelectorAll('body *')].filter(n=>n.getClientRects().length && getComputedStyle(n).position==='fixed' && n.getBoundingClientRect().top<innerHeight/2).map(n=>n.id||n.className)
          };
        });
        assert(measurements.bodyText.trim().length>40,'Visible teaching: '+card.id);
        assert(!/\\\(|\\\[/.test(measurements.bodyText),'Unrendered math: '+card.id);
        assert(Math.abs(measurements.footerHeight-52)<1,'Compact footer height');
        assert(Math.abs(measurements.footerBottom-viewport.height)<1,'Bottom footer position');
        assert.deepEqual(measurements.fixedAtTop,[],'Unexpected fixed header');
        assert.deepEqual(measurements.orphanedPunctuation,[],'Punctuation is stranded after inline math: '+card.id);
        const unexpectedSizes = await page.locator('#'+card.id).evaluate(el=>{
          const walker=document.createTreeWalker(el,NodeFilter.SHOW_TEXT);
          const failures=[];
          for (const math of el.querySelectorAll('[role="math"]')) {
            if(!math.getClientRects().length) continue;
            const size=Number.parseFloat(getComputedStyle(math).fontSize);
            if(Math.abs(size-19.653333)>0.03 && Math.abs(size-16.986667)>0.03) failures.push({size,math:math.getAttribute('aria-label')});
          }
          while(walker.nextNode()) {
            const text=walker.currentNode, parent=text.parentElement;
            if(!text.textContent.trim() || !parent || !parent.getClientRects().length || parent.closest('[role="math"],svg,.static-nav')) continue;
            const size=Number.parseFloat(getComputedStyle(parent).fontSize);
            if(Math.abs(size-19.653333)>0.03 && Math.abs(size-16.986667)>0.03) failures.push({size,text:text.textContent.trim().slice(0,55)});
          }
          return failures;
        });
        assert.deepEqual(unexpectedSizes,[],'Unexpected teaching text size on '+card.id);
        results.push({viewport:viewport.width+'×'+viewport.height,font:scenario.fontFamily || 'native',id:card.id,state,cardHeight:Math.round(measurements.cardHeight),pageHeight:measurements.pageHeight,pageWidth:measurements.width,viewportWidth:viewport.width,screenHeights:Number((measurements.pageHeight/viewport.height).toFixed(3)),overflowingMath:measurements.overflowingMath,formulaOverflows:measurements.formulaOverflows,mathScaleErrors:measurements.mathScaleErrors});
      }
    }
    if(fontOverride) {
      const tallest=results.filter(result=>result.font===scenario.fontFamily).sort((a,b)=>b.pageHeight-a.pageHeight)[0];
      await page.evaluate(id=>window.CompactReader.go(id,{replace:true}),tallest.id);
      await page.locator('#'+tallest.id+' details.answer').evaluateAll(elements=>elements.forEach(el=>{el.open=true}));
      await page.screenshot({path:path.join(output,scenario.fontFamily.toLowerCase().replace(/ /g,'-')+'-tallest-320.png'),fullPage:true});
      await fontOverride.evaluate(el=>el.remove());
    }
  }
  const initialLabValues=await page.locator('[data-course-lab]').evaluateAll(labs=>Object.fromEntries(labs.map(lab=>[
    lab.dataset.courseLab,Object.fromEntries([...lab.querySelectorAll('[data-value]')].map(el=>[el.dataset.value,el.textContent.trim()]))
  ])));
  const tall=results.filter(result=>!result.viewport.startsWith('1280') && result.screenHeights>3);
  const formulaOverflows=results.filter(result=>result.overflowingMath>0);
  const mathScaleErrors=results.filter(result=>result.mathScaleErrors.length>0);
  const pageOverflows=results.filter(result=>result.pageWidth>result.viewportWidth+1);
  const layoutReport={browser:browser.version(),cards:cards.length,sections:new Set(cards.map(card=>card.section)).size,viewports:['375×650','375×812','320×568','320×650','1280×900'],fontMetadata,sizes:{body:baseFont,box:boxFont},results,tall,formulaOverflows,mathScaleErrors,pageOverflows,errors};
  // Preserve all geometry findings even if a later interaction assertion fails.
  fs.writeFileSync(path.join(output,'layout-report.json'),JSON.stringify({...layoutReport,status:'Layout measured; interaction and no-JavaScript checks pending.'},null,2));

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
  const rangeCards = page.locator('.lesson-card:has([data-course-lab] input[type="range"])');
  const labCard = await rangeCards.count() ? await rangeCards.first().getAttribute('id') : null;
  if (labCard) {
    await page.evaluate(id=>window.CompactReader.go(id),labCard);
    await page.locator('#'+labCard+' [data-course-lab] input[type="range"]').first().focus();
    await page.keyboard.press('ArrowRight');
    assert.equal(await page.locator('.lesson-card:visible').getAttribute('id'),labCard);
  }
  // Every old teaching bookmark resolves to the corresponding new card.
  const aliases=JSON.parse(fs.readFileSync(path.resolve(__dirname,'../docs',slug,'bookmark-aliases.json'),'utf8'));
  for(const [old,target] of Object.entries(aliases)) {
    await page.evaluate(id=>window.CompactReader.go(id,{replace:true}),old);
    assert.equal(await page.locator('.lesson-card:visible').getAttribute('id'),target,'Old bookmark '+old);
  }
  if(Object.keys(aliases).length) {
    const [old,target]=Object.entries(aliases)[0];
    await page.goto(url+'#'+old);
    await page.waitForFunction(()=>!!window.CompactReader);
    assert.equal(await page.locator('.lesson-card:visible').getAttribute('id'),target,'Initial old hash');
  }
  if(course==='approx') {
    const old='privacy-loss';
    await page.goto(origin+'/approximate-dp-math/#'+old);
    await page.waitForURL('**/approximate-dp/**');
    await page.waitForFunction(()=>!!window.CompactReader);
    assert.equal(await page.locator('.lesson-card:visible').getAttribute('id'),aliases[old] || old,'Consolidated route preserves bookmarks');
  }
  const number=text=>Number(text.trim().replace(/−/g,'-').replace(/%$/,''));
  const labLayouts=await require('./teaching_lab_cases.cjs')({course,page,assert,initialLabValues});
  await page.setViewportSize({width:375,height:650});

  const labIds=await page.locator('.lesson-card:has([data-course-lab])').evaluateAll(elements=>elements.map(el=>el.id));
  for (const id of [...new Set([cards[0].id,...labIds,cards.at(-1).id])]) {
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
  assert(await plain.locator('figure,.figure,.lab').count()>0);
  // Static numeric defaults must tell the same story before enhancement.
  for (const [type,values] of Object.entries(initialLabValues)) {
    const fallback=plain.locator('[data-course-lab="'+type+'"]');
    for (const [key,liveText] of Object.entries(values)) {
      const live=number(liveText);
      if(!Number.isFinite(live)) continue;
      const staticText=await fallback.locator('[data-value="'+key+'"]').first().innerText();
      const places=text=>(text.replace(/%$/,'').split('.')[1]||'').length;
      const tolerance=0.5*Math.pow(10,-Math.min(places(liveText),places(staticText)))+1e-9;
      assert(Math.abs(number(staticText)-live)<=tolerance,'Static fallback differs from its live default: '+type+' / '+key);
    }
  }
  await plain.locator('.static-nav').first().getByRole('link',{name:'Next slide →'}).click();
  assert.equal(new URL(plain.url()).hash,'#'+cards[1].id);
  assert(await plain.evaluate(()=>window.scrollY)>0);
  await noJs.close();
  if(course==='mpc') await require('./hw6_browser_checks.cjs')({browser,origin,assert});

  const labLayoutFailures=labLayouts.filter(layout=>layout.screenHeights>3 || layout.pageWidth>321 || layout.formulaOverflows.length);
  const report={...layoutReport,labLayouts,labLayoutFailures,status:'All browser checks completed.'};
  fs.writeFileSync(path.join(output,'layout-report.json'),JSON.stringify(report,null,2));
  const maxima=Object.values([...results,...labLayouts].reduce((all,result)=>{const key=result.font+' '+result.viewport;if(!all[key] || all[key].screenHeights<result.screenHeights) all[key]={font:result.font,viewport:result.viewport,id:result.id,pageHeight:result.pageHeight,screenHeights:result.screenHeights};return all;},{}));
  console.log(JSON.stringify({cards:cards.length,browser:report.browser,fontMetadata,measurements:results.length,maxima,tall: tall.map(({viewport,font,id,state,pageHeight})=>({viewport,font,id,state,pageHeight})),formulaOverflows:formulaOverflows.map(({viewport,font,id,state,formulaOverflows})=>({viewport,font,id,state,formulaOverflows})),output},null,2));
  await browser.close();
  if(server) await new Promise(resolve=>server.close(resolve));
  assert.deepEqual(errors,[],'Browser runtime errors');
  assert.deepEqual(pageOverflows,[],'A card clips horizontally.');
  assert.deepEqual(tall,[],'A card exceeds three phone viewport heights (full page, including bottom clearance).');
  assert.deepEqual(formulaOverflows,[],'A displayed formula requires horizontal reading. Split it without reducing the teaching font size.');
  assert.deepEqual(mathScaleErrors,[],'A chart or layout rule has stretched or shrunk a rendered equation.');
  assert.deepEqual(labLayoutFailures,[],'An interactive state exceeds the phone reading constraints.');
})().catch(error=>{console.error(error);process.exit(1);});
