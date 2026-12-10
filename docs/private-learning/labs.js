/* Exact evaluations, not empirical privacy tests. */
(() => {
  'use strict';
  const mean = 1 / 3;
  const empirical = t => (2*t*t + (t-1)**2) / 6;
  const population = t => (t*t + (t-1)**2) / 4;
  const fixed = (x, p=4) => (Math.abs(x)<0.5*10**-p ? 0 : x).toFixed(p);
  const read = (lab, key) => Number(lab.querySelector(`[data-param="${key}"]`).value);
  const write = (lab, key, value) => {
    const node=lab.querySelector(`[data-value="${key}"]`);
    if(node) node.textContent=String(value);
  };
  const clip = (x,C) => C*x/Math.max(C,Math.abs(x));
  const widgets = {
    risk(lab) {
      const update=()=>{
        const t=read(lab,'theta'), e=empirical(t), p=population(t);
        write(lab,'theta',fixed(t,2)); write(lab,'empirical',fixed(e));
        write(lab,'population',fixed(p)); write(lab,'gap',fixed(Math.abs(p-e)));
        lab.querySelector('[data-mark="theta"]').setAttribute('d',`M${18+264*t} 10V126`);
      }; lab.addEventListener('input',update); update();
    },
    descent(lab) {
      const update=()=>{
        const t=read(lab,'theta'), eta=read(lab,'eta');
        const gradient=t-mean, next=t-eta*gradient;
        const before=empirical(t), after=empirical(next);
        write(lab,'theta',fixed(t,2)); write(lab,'eta',fixed(eta,2));
        for(const [k,v] of Object.entries({gradient,next,before,after})) write(lab,k,fixed(v));
        const d=after-before;
        write(lab,'verdict',Math.abs(d)<1e-10 ? 'This step leaves the training loss unchanged.' : d<0 ? 'This step decreases the training loss.' : 'This step increases the training loss.');
      }; lab.addEventListener('input',update); update();
    },
    clipping(lab) {
      const update=()=>{
        const C=read(lab,'C'),c1x=Math.min(6,C),c2y=Math.min(2,C);
        const meanx=c1x/2,meany=c2y/2;
        write(lab,'C',fixed(C,1));
        for(const [k,v] of Object.entries({c1x,c1y:0,c2x:0,c2y,meanx,meany})) write(lab,k,fixed(v,2));
        lab.querySelector('[data-vector="clipped1"]').setAttribute('d',`M30 110L${30+40*c1x} 110`);
        lab.querySelector('[data-vector="clipped2"]').setAttribute('d',`M30 110L30 ${110-40*c2y}`);
        lab.querySelector('[data-vector="mean"]').setAttribute('d',`M30 110L${30+40*meanx} ${110-40*meany}`);
      }; lab.addEventListener('input',update); update();
    },
    update(lab) {
      const update=()=>{
        const theta=read(lab,'theta'),noise=read(lab,'noise');
        const raw1=theta,raw2=theta-1,clip1=clip(raw1,.5),clip2=clip(raw2,.5);
        const average=(clip1+clip2)/2,noisy=average+noise,next=theta-.4*noisy;
        for(const [k,v] of Object.entries({theta,noise,raw1,raw2,clip1,clip2,mean:average,noisy,next})) write(lab,k,fixed(v, k === 'theta' || k === 'noise' ? 2 : 4));
      }; lab.addEventListener('input',update); update();
    },
    budget(lab) {
      const update=()=>{
        const m=read(lab,'m'),T=read(lab,'T');
        const n=10000,C=1,eb=.5,db=1e-6,extra=1e-5,rho=m/n;
        const sigma=2*C/(m*eb)*Math.sqrt(2*Math.log(1.25/db));
        const es=Math.log1p(rho*Math.expm1(eb)),ds=rho*db;
        const basic=T*es,advanced=es*Math.sqrt(2*T*Math.log(1/extra))+T*es*Math.expm1(es)/(Math.exp(es)+1);
        write(lab,'m',m); write(lab,'T',T); write(lab,'rho',fixed(rho,4));
        write(lab,'sigma',fixed(sigma,5)); write(lab,'step_epsilon',fixed(es,6));
        write(lab,'basic',fixed(basic,3)); write(lab,'advanced',fixed(advanced,3));
        write(lab,'total_delta',(T*ds+extra).toFixed(7));
      }; lab.addEventListener('input',update); update();
    },
  };
  window.PrivateLearningLabs={init(root=document){
    for(const lab of root.querySelectorAll('[data-course-lab]')){
      const initialize=widgets[lab.dataset.courseLab];
      if(!initialize || lab.dataset.privateLearningReady) continue;
      lab.dataset.privateLearningReady='true'; initialize(lab);
    }
  }};
})();
