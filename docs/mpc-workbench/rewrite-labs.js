/* Exact arithmetic for the five MPC illustrations; all values are in F_17. */
(() => {
  'use strict';
  const P = 17;
  const mod = value => ((value % P) + P) % P;
  const sum = values => mod(values.reduce((total,value) => total + value,0));

  function number(lab,key,fallback) {
    const control=lab.querySelector('[data-param="'+key+'"]');
    const value=Number(control && control.value);
    return Number.isFinite(value) ? mod(Math.trunc(value)) : fallback;
  }
  function put(lab,key,value) {
    lab.querySelectorAll('[data-value="'+key+'"]').forEach(node => { node.textContent=String(value); });
  }

  function calculateBeaver(left,right) {
    const u=mod(left),v=mod(right);
    const uShares=[3,4,mod(u-7)];
    const vShares=[8,11,mod(v-19)];
    const aShares=[2,4,16],bShares=[3,8,12],cShares=[1,7,5];
    const dParts=uShares.map((value,i)=>mod(value-aShares[i]));
    const eParts=vShares.map((value,i)=>mod(value-bShares[i]));
    const d=sum(dParts),e=sum(eParts);
    const zShares=cShares.map((value,i)=>mod(value+e*aShares[i]+d*bShares[i]+(i===0?d*e:0)));
    return {u,v,uShares,vShares,aShares,bShares,cShares,dParts,eParts,d,e,zShares,
      reconstructed:sum(zShares),product:mod(u*v)};
  }

  function shamirValues(secret) {
    const alpha=mod(secret),slope=mod(4-alpha);
    return {alpha,slope,points:Array.from({length:5},(_,x)=>({x,y:mod(alpha+slope*x)}))};
  }

  function update(lab) {
    const kind=lab.dataset.courseLab;
    if(kind==='shares') {
      const secret=number(lab,'secret',3);
      put(lab,'secret',secret);
      put(lab,'third',mod(secret-4-9));
    } else if(kind==='localgates') {
      const operation=lab.querySelector('[data-param="operation"]').value;
      const multiply=operation==='multiplication';
      const first=mod(multiply?3*8:3+8),second=mod(multiply?4*11:4+11);
      const target=mod(multiply?7*2:7+2),actual=mod(first+second);
      put(lab,'first',first);put(lab,'second',second);put(lab,'actual',actual);put(lab,'target',target);
      put(lab,'verdict',multiply?'The local products omit the cross terms and reconstruct the wrong product.':'Addition reconstructs the required sum.');
    } else if(kind==='beaver') {
      const state=calculateBeaver(number(lab,'left',7),number(lab,'right',2));
      put(lab,'left',state.u);put(lab,'right',state.v);put(lab,'d',state.d);put(lab,'e',state.e);
      for(let i=0;i<3;i++) {
        put(lab,'wire'+i,state.uShares[i]+', '+state.vShares[i]);
        put(lab,'opening'+i,state.dParts[i]+', '+state.eParts[i]);
        put(lab,'z'+i,state.zShares[i]);
      }
      put(lab,'product',state.reconstructed);
    } else if(kind==='reuse') {
      const second=number(lab,'second',11),firstOpening=mod(7-5),secondOpening=mod(second-5);
      put(lab,'second',second);put(lab,'firstOpening',firstOpening);put(lab,'secondOpening',secondOpening);
      put(lab,'difference',mod(secondOpening-firstOpening));
    } else if(kind==='shamir') {
      const state=shamirValues(number(lab,'secret',3));
      put(lab,'secret',state.alpha);put(lab,'slope',state.slope);
      state.points.forEach(point=>{
        const dot=lab.querySelector('[data-point="'+point.x+'"]');
        dot.setAttribute('cy',String(136-point.y*124/16));
      });
    }
  }

  function init(scope=document) {
    const labs=[];
    if(scope.matches && scope.matches('[data-course-lab]')) labs.push(scope);
    labs.push(...scope.querySelectorAll('[data-course-lab]'));
    for(const lab of labs) {
      if(!['shares','localgates','beaver','reuse','shamir'].includes(lab.dataset.courseLab)) continue;
      if(lab.dataset.mpcRewriteReady==='1') continue;
      for(const control of lab.querySelectorAll('[data-param]')) {
        control.addEventListener('input',()=>update(lab));
        control.addEventListener('change',()=>update(lab));
      }
      update(lab);
      lab.dataset.mpcRewriteReady='1';
    }
  }
  window.MPCRewriteLabs={init,calculateBeaver,shamirValues,mod};
})();
