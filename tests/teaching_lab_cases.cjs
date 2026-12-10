/* Numerical oracles for particular mathematical cases, independent of lab code. */
module.exports=async({course,page,assert,initialLabValues})=>{
  await page.setViewportSize({width:320,height:568});
  const override=await page.addStyleTag({content:'html {font-family:"DejaVu Sans",sans-serif !important;}'});
  const layouts=[];
  const number=text=>Number(text.trim().replace(/−/g,'-').replace(/%$/,''));
  async function lab(name) {
    const root=page.locator('[data-course-lab="'+name+'"]');
    const id=await root.evaluate(el=>el.closest('.lesson-card').id);
    await page.evaluate(id=>window.CompactReader.go(id,{replace:true}),id);
    await page.locator('#'+id+' details.answer').evaluateAll(elements=>elements.forEach(el=>{el.open=true}));
    return root;
  }
  async function set(root,key,value) {
    await root.locator('[data-param="'+key+'"]').evaluate((el,value)=>{
      if(el.type==='checkbox') el.checked=Boolean(value); else el.value=String(value);
      el.dispatchEvent(new Event('input',{bubbles:true}));
      el.dispatchEvent(new Event('change',{bubbles:true}));
    },value);
  }
  async function eq(root,key,expected,tolerance=.00051) {
    const actual=number(await root.locator('[data-value="'+key+'"]').first().innerText());
    assert(Number.isFinite(actual)&&Math.abs(actual-expected)<=tolerance,course+'/'+key+': expected '+expected+', got '+actual);
  }
  async function geometry(root,state) {
    const value=await root.evaluate(root=>{
      const card=root.closest('.lesson-card');
      return {id:card.id,pageHeight:document.documentElement.scrollHeight,pageWidth:document.documentElement.scrollWidth,
        formulaOverflows:[...card.querySelectorAll('.math')].filter(el=>el.scrollWidth>el.clientWidth+1).map(el=>el.getAttribute('aria-label'))};
    });
    layouts.push({...value,state,font:'DejaVu Sans',viewport:'320×568',screenHeights:Number((value.pageHeight/568).toFixed(3))});
  }
  if(course==='approx') {
    assert.deepEqual(Object.keys(initialLabValues).sort(),['composition','events','gaussian-loss','histogram','loss','weights']);
    let root=await lab('events');
    for(const selected of [[],[0],[0,1],[2,3],[0,2],[0,1,2,3]]) {
      for(const [i,key] of ['a','b','c','d'].entries()) await set(root,key,selected.includes(i));
      const p=selected.reduce((sum,i)=>sum+[.3,.3,.2,.2][i],0),q=selected.reduce((sum,i)=>sum+[.2,.2,.3,.3][i],0);
      await eq(root,'p',p,.0051);await eq(root,'q',q,.0051);await eq(root,'gap',p-q,.0051);
      assert.equal(/violat/i.test(await root.locator('[data-value="verdict"]').innerText()),Math.abs(p-q)>.1000001,'Both ordered comparisons must pass');
      await geometry(root,'event '+JSON.stringify(selected));
    }
    root=await lab('loss');
    for(const answer of [0,1]) {
      await root.locator('[data-answer="'+answer+'"]').click();
      await eq(root,'mass',answer?.75:.25,.0051);await eq(root,'ratio',answer?3:1/3);
      await eq(root,'loss',answer?Math.log(3):-Math.log(3));
      await geometry(root,'sampled answer '+answer);
    }
    root=await lab('gaussian-loss');
    for(const [s,g] of [[.1,-4],[2,4],[.5,0],[1,-1]]) {
      await set(root,'s',s);await set(root,'g',g);
      await eq(root,'mean',s*s/2);await eq(root,'loss',s*s/2-s*g);
      await geometry(root,'relative shift/draw '+s+'/'+g);
    }
    root=await lab('composition');
    for(const [k,e] of [[1,.005],[100,.02],[500,.1]]) {
      await set(root,'k',k);await set(root,'epsilon',e);
      const drift=k*e*(Math.exp(e)-1)/(Math.exp(e)+1);
      await eq(root,'basic',k*e);
      await eq(root,'advanced',e*Math.sqrt(2*k*Math.log(1e5))+drift);
      await eq(root,'delta',k*1e-7+1e-5,0.000000051);
      await geometry(root,'composition '+k+'/'+e);
    }
    root=await lab('weights');
    for(const e of [0,.2,1]) {
      await set(root,'epsilon',e);
      const weights=[40,35,20].map(score=>Math.exp(e*score/2)),total=weights.reduce((a,b)=>a+b,0);
      for(const [i,key] of ['a','b','c'].entries()) {
        await eq(root,key,100*weights[i]/total,.051);
        const width=await root.locator('[data-bar="'+key+'"]').evaluate(el=>parseFloat(el.style.width));
        assert(Math.abs(width-100*weights[i]/total)<.06,'Bar matches normalized candidate probability');
      }
      await geometry(root,'selection '+e);
    }
    root=await lab('histogram');
    for(const [c,z] of [[1,0],[20,-5],[20,-10],[30,20],[1,20]]) {
      await set(root,'count',c);await set(root,'noise',z);
      const raw=c+z,release=raw>=1+2*Math.log(200)?raw:0;
      await eq(root,'raw',raw,.0051);await eq(root,'release',release,.0051);await eq(root,'error',Math.abs(release-c),.0051);
      await geometry(root,'count/noise '+c+'/'+z);
    }
  } else if(course==='dp') {
    assert.deepEqual(Object.keys(initialLabValues).sort(),['accuracy','events','histogram','laplace','likelihood','rr']);
    let root=await lab('events');
    for(const [event,p,q] of [['high',.4,.2],['low',.6,.8],['all',1,1],['empty',0,0]]) {
      await set(root,'event',event);
      await eq(root,'p',p,.0051);await eq(root,'q',q,.0051);
      if(q>0) await eq(root,'ratio',p/q,.0051);
      else assert(/undefined|0\/0|not defined|—/i.test(await root.locator('[data-value="ratio"]').innerText()),'An empty event has no probability ratio');
      await geometry(root,'event '+event);
    }
    root=await lab('histogram');
    for(const dest of [0,1,2]) {
      await set(root,'destination',dest);
      const before=[4,3,3],after=[...before];after[0]--;after[dest]++;
      for(let i=0;i<3;i++) {
        await eq(root,'count'+i,after[i]);await eq(root,'change'+i,after[i]-before[i]);
      }
      await eq(root,'total',dest===0?0:2);
      await geometry(root,'replacement '+dest);
    }
    root=await lab('laplace');
    for(const [mu,b] of [[-2,.5],[2,3],[0,1]]) {
      await set(root,'mu',mu);await set(root,'b',b);
      await eq(root,'mean',mu,.051);await eq(root,'variance',2*b*b,.0051);
      const curve=await root.locator('[data-curve="laplace"]').getAttribute('d');
      const points=[...curve.matchAll(/[ML]\s*([\d.-]+)[, ]\s*([\d.-]+)/g)];
      assert.equal(points.length,321);
      assert(Math.abs(Number(points[160+20*mu][2])-(140-120/(2*b)))<.02,'Laplace peak follows 1/(2b)');
      await geometry(root,'Laplace center/scale '+mu+'/'+b);
    }
    root=await lab('likelihood');
    for(const y of [0,4,4.5,5,9]) {
      await set(root,'y',y);
      const p=.5*Math.exp(-Math.abs(y-4)),q=.5*Math.exp(-Math.abs(y-5));
      await eq(root,'p',p,.000051);await eq(root,'q',q,.000051);await eq(root,'ratio',p/q);
      assert(p/q<=Math.E+1e-10);
      await geometry(root,'density comparison '+y);
    }
    root=await lab('accuracy');
    for(const [n,e] of [[100,.25],[1000,1],[10000,2]]) {
      await set(root,'n',n);await set(root,'epsilon',e);
      const radius=Math.log(20)/e;
      await eq(root,'count-radius',radius);await eq(root,'fraction-radius',radius/n,.00000051);
      await geometry(root,'accuracy '+n+'/'+e);
    }
    root=await lab('rr');
    for(const q of [.5,.55,.75,.95,1]) {
      await set(root,'q',q);
      await eq(root,'one',q,.0051);await eq(root,'zero',1-q,.0051);await eq(root,'signal',2*q-1,.0051);
      if(q<1) await eq(root,'epsilon',Math.log(q/(1-q)));
      else assert(/∞|infinite|no finite/i.test(await root.locator('[data-value="epsilon"]').innerText()),'Truthful reporting has no finite DP parameter');
      await geometry(root,'randomized response '+q);
    }
  } else if(course==='mpc') {
    assert.deepEqual(Object.keys(initialLabValues).sort(),['beaver','localgates','reuse','shamir','shares']);
    const mod=x=>((x%17)+17)%17;
    let root=await lab('shares');
    for(const secret of [0,3,16]) {
      await set(root,'secret',secret);
      await eq(root,'third',mod(secret-4-9));
      await geometry(root,'additive candidate '+secret);
    }
    root=await lab('localgates');
    for(const operation of ['addition','multiplication']) {
      await set(root,'operation',operation);
      const addition=operation==='addition';
      await eq(root,'first',addition?11:7);await eq(root,'second',addition?15:10);
      await eq(root,'actual',addition?9:0);await eq(root,'target',addition?9:14);
      await geometry(root,'local '+operation);
    }
    root=await lab('beaver');
    for(const [u,v] of [[7,2],[0,0],[16,16],[10,4]]) {
      await set(root,'left',u);await set(root,'right',v);
      const d=mod(u-5),e=mod(v-6);
      await eq(root,'d',d);await eq(root,'e',e);await eq(root,'product',mod(u*v));
      for(let i=0;i<3;i++) {
        const z=mod([1,7,5][i]+e*[2,4,16][i]+d*[3,8,12][i]+(i===0?d*e:0));
        await eq(root,'z'+i,z);
      }
      await geometry(root,'Beaver '+u+'/'+v);
    }
    root=await lab('reuse');
    for(const second of [0,7,11,16]) {
      await set(root,'second',second);
      await eq(root,'firstOpening',2);await eq(root,'secondOpening',mod(second-5));await eq(root,'difference',mod(second-7));
      await geometry(root,'reused mask '+second);
    }
    root=await lab('shamir');
    for(const secret of [0,3,4,16]) {
      await set(root,'secret',secret);
      const slope=mod(4-secret);
      await eq(root,'slope',slope);
      for(let x=0;x<5;x++) {
        const cy=Number(await root.locator('[data-point="'+x+'"]').getAttribute('cy'));
        assert(Math.abs(cy-(136-mod(secret+slope*x)*124/16))<.02,'Field evaluations stay discrete and preserve observed q(1)=4');
      }
      await geometry(root,'Shamir candidate '+secret);
    }
  } else if(course==='anon' || course==='learn') {
    await require('./final_courses_lab_cases.cjs')({course,page,assert,initialLabValues,lab,set,eq,geometry});
  } else {
    throw new Error('Unknown course '+course);
  }
  await override.evaluate(el=>el.remove());
  return layouts;
};
