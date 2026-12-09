(() => {
  function init(root) {
    for (const lab of root.querySelectorAll('[data-adp]')) {
      if (lab.dataset.initialized) continue;
      lab.dataset.initialized = 'true';
      const val = k => Number(lab.querySelector('[data-param="'+k+'"]').value);
      const put = (k,v) => {const e=lab.querySelector('[data-out="'+k+'"]');if(e)e.textContent=v;};
      const update = () => {
        switch(lab.dataset.adp) {
          case 'event': {const d=val('delta');put('allowed',d.toFixed(3));put('verdict',d>=0.01?'The inequality holds for this event.':'The inequality fails for this event.');break;}
          case 'gaussian': {const y=val('y');put('y',y.toFixed(2));put('ratio',Math.exp(.5-y).toPrecision(4));const x=12+(y+6)*23;const l=lab.querySelector('[data-mark="y"]');l.setAttribute('x1',x);l.setAttribute('x2',x);break;}
          case 'norm': {const k=val('k');put('k',k);put('one',k);put('two',Math.sqrt(k).toFixed(2));break;}
          case 'composition': {const k=val('k'),e=val('epsilon');put('k',k);put('epsilon',e.toFixed(3));put('basic',(k*e).toFixed(2));put('advanced',(e*Math.sqrt(2*k*Math.log(1e5))+k*e*Math.tanh(e/2)).toFixed(2));break;}
          case 'stable': {const c=val('count'),tau=1+2*Math.log(2000),x=tau-c;const p=c===0?0:x>=0?.5*Math.exp(-x/2):1-.5*Math.exp(x/2);put('count',c);put('prob',(100*p).toFixed(3)+'%');break;}
          case 'exp': {const e=val('epsilon'),w=[40,35,20].map(s=>Math.exp(e*(s-40)/2)),total=w.reduce((a,b)=>a+b,0);['a','b','c'].forEach((key,i)=>{const p=100*w[i]/total;put(key,p.toFixed(1)+'%');lab.querySelector('[data-bar="'+key+'"]').style.width=p+'%';});break;}
        }
      };
      lab.addEventListener('input',update);update();
    }
  }
  window.DPLabs={init};
})();