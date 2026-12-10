/* Regression coverage for the unchanged separate assignment reader. */
module.exports=async({browser,origin,assert})=>{
  const context=await browser.newContext({viewport:{width:375,height:812}});
  const page=await context.newPage();
  await page.goto(origin+'/hw6/#hw6-2e');
  await page.waitForFunction(()=>document.querySelector('article[data-active=true]')?.id==='hw6-2e');
  assert.equal(await page.locator('article.lesson').count(),16);
  assert.equal(await page.locator('#deck-slider').getAttribute('max'),'16');
  assert.equal(await page.locator('article[data-active=true] details.solution').getAttribute('open'),null);
  await page.locator('#deck-slider').evaluate(el=>{el.value='16';el.dispatchEvent(new Event('input',{bubbles:true}));});
  await page.waitForFunction(()=>location.hash==='#hw6-4d');
  await page.locator('article[data-active=true] details.solution').evaluate(el=>el.open=true);
  assert(await page.locator('article[data-active=true] .solution-content').isVisible());
  await page.reload();
  await page.waitForFunction(()=>document.querySelector('article[data-active=true]')?.id==='hw6-4d');
  await context.close();
  const plainContext=await browser.newContext({javaScriptEnabled:false,viewport:{width:320,height:568}});
  const plain=await plainContext.newPage();
  await plain.goto(origin+'/hw6/');
  assert.equal(await plain.locator('article.lesson:visible').count(),16);
  assert.equal(await plain.locator('details.solution[open]').count(),0);
  assert(await plain.locator('[role="math"]').count()>30);
  await plainContext.close();
};
