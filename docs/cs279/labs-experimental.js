/* Original numerical teaching experiments for CS279. No network or dependencies. */
(() => {
  'use strict';
  const initialized = new WeakSet();
  const green = '#256b59', purple = '#7760ab', amber = '#b37a35';
  const esc = s => String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const txt = (x,y,text,extra='') => `<text x="${x}" y="${y}" ${extra}>${esc(text)}</text>`;
  const path = (pts,color=green,width=2.8) => `<polyline points="${pts.map(p=>p.map(v=>v.toFixed(2)).join(',')).join(' ')}" fill="none" stroke="${color}" stroke-width="${width}"/>`;
  const line = (x1,y1,x2,y2,extra='') => `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="#849c8f" ${extra}/>`;
  function draw(el,title,body,height=190) {
    el.querySelector('.lab-visual').innerHTML = `<svg viewBox="0 0 360 ${height}" role="img" aria-label="${esc(title)}" style="width:100%;height:auto;max-height:230px"><title>${esc(title)}</title><g font-family="system-ui,sans-serif" font-size="16" fill="#263a32">${body}</g></svg>`;
  }
  const value = (el,name) => Number(el.querySelector(`[name="${name}"]`).value);
  const output = (el,s) => { el.querySelector('.lab-output').textContent=s; };
  function axes(label,xlabel,xmax) {
    return line(44,25,44,135)+line(44,135,338,135)+txt(8,18,label)+txt(34,35,'1','text-anchor="end"')+txt(34,140,'0','text-anchor="end"')+txt(44,155,'0','text-anchor="middle"')+txt(334,155,String(xmax),'text-anchor="middle"')+txt(190,180,xlabel,'text-anchor="middle"');
  }
  const handlers = {
    anneal(el) {
      const tau=value(el,'tau');
      const pts=Array.from({length:121},(_,i)=>{const d=5*i/120;return [44+58*d,135-110*Math.exp(-d/tau)];});
      draw(el,'Metropolis acceptance probability for uphill moves',axes('Probability','Score increase ΔE',5)+path(pts)+txt(190,32,`τ = ${tau.toFixed(2)}`));
      output(el,`At τ = ${tau.toFixed(2)}, an uphill change of 2 units is accepted ${(100*Math.exp(-2/tau)).toFixed(1)}% of the time. Higher temperature makes that move more likely.`);
    },
    affinity(el) {
      const c=value(el,'concentration');
      let body=axes('Bound fraction','Free ligand (nM)',30);
      for(const [kd,col] of [[1,green],[10,purple]]) {
        body+=path(Array.from({length:181},(_,i)=>{const x=i/6;return [44+9.65*x,135-110*x/(kd+x)];}),col);
        body+=`<circle cx="${44+9.65*c}" cy="${135-110*c/(kd+c)}" r="5" fill="${col}"/>`;
      }
      body+=line(44+9.65*c,25,44+9.65*c,135,'stroke-dasharray="3 4"')+txt(208,39,'A: Kd = 1',`fill="${green}"`)+txt(208,60,'B: Kd = 10',`fill="${purple}"`);
      draw(el,'Two equilibrium binding curves at the same free concentration',body);
      output(el,`At ${c.toFixed(1)} nM free ligand: A occupies ${(100*c/(1+c)).toFixed(1)}%; B occupies ${(100*c/(10+c)).toFixed(1)}%. Their affinities have not changed.`);
    },
    rates(el) {
      const factor=value(el,'factor'), residence=10/factor;
      const body=txt(15,27,`Both rate constants: ×${factor}`)+txt(15,60,'Kd remains 1 nM')+txt(15,93,`Mean residence: ${residence.toFixed(2)} s`)+`<rect x="15" y="113" width="${300/factor}" height="20" fill="${green}"/>`+line(15,140,315,140)+txt(15,162,'0 s')+txt(315,162,'10 s','text-anchor="end"');
      draw(el,'Affinity remains fixed while the residence time changes',body,180);
      output(el,`Rate multiplier ${factor}: k_on = ${(0.1*factor).toFixed(1)} nM⁻¹ s⁻¹ and k_off = ${(0.1*factor).toFixed(1)} s⁻¹. Their ratio stays 1 nM; mean bound time is ${residence.toFixed(2)} s.`);
    },
    sampling(el) {
      const duration=value(el,'duration'), end=65+1.35*duration;
      const body=line(65,24,65,132)+line(65,132,338,132)+txt(1,45,'Bound')+txt(15,112,'Free')+`<path d="M65 109H92V40H${end}" fill="none" stroke="${green}" stroke-width="4"/>`+line(end,25,end,132,'stroke-dasharray="3 4"')+txt(65,154,'0','text-anchor="middle"')+txt(200,154,'100','text-anchor="middle"')+txt(335,154,'200','text-anchor="middle"')+txt(190,179,'Elapsed time (ns)','text-anchor="middle"');
      draw(el,'One binding event remains one event as the observation window grows',body);
      output(el,`Stopping at ${duration} ns gives an observed bound fraction of ${(100*(duration-20)/duration).toFixed(1)}%. There is still only one binding event and no unbinding event; equilibrium occupancy is undetermined.`);
    },
    pose(el) {
      const r=value(el,'rotation')*Math.PI/180,chi=value(el,'bend')*Math.PI/180;
      // Rotation about the central x-axis bond preserves both adjacent bond
      // lengths and bond angles. Only the four-atom dihedral changes.
      const model=[[-51,30,0],[-17,0,0],[17,0,0],[51,30*Math.cos(chi),30*Math.sin(chi)]];
      const pts=model.map(([x,y,z])=>{
        const gx=x*Math.cos(r)-y*Math.sin(r),gy=x*Math.sin(r)+y*Math.cos(r);
        return [180+.75*gx+.38*z,90+.8*gy-.25*z];
      });
      let body='<rect x="12" y="10" width="336" height="150" rx="8" fill="#edf2f4" stroke="#b6c8d0"/>'+path(pts,green,5)+path([pts[1],pts[2]],'#527fa4',7);
      for(const [i,p] of pts.entries())body+=`<circle cx="${p[0]}" cy="${p[1]}" r="8" fill="${i===3?amber:green}"/>`;
      body+=txt(180,184,'Blue bond: internal rotation axis','text-anchor="middle"');
      draw(el,'A four-atom torsion changes conformation while bond angles and lengths stay fixed',body,200);
      const first=model[0],last=model[3],distance=Math.hypot(...last.map((v,i)=>v-first[i]));
      output(el,`3D end-to-end distance: ${distance.toFixed(1)} schematic units. Bond lengths and bond angles stay fixed. Torsion changes this distance; whole-ligand rotation does not. This screen shows a projection of the 3D coordinates.`);
    },
    phase(el) {
      const degrees=value(el,'phase'),phase=degrees*Math.PI/180;
      const curve=p=>Array.from({length:151},(_,i)=>{const x=2*Math.PI*i/150;return [35+2*i,135-32*(2+Math.cos(x)+.5*Math.cos(2*x+p))];});
      const body=line(32,20,32,135)+line(32,135,338,135)+txt(8,17,'Density')+path(curve(0),'#bac5be',1.8)+path(curve(phase),green,3)+txt(180,161,'Position along one axis','text-anchor="middle"')+txt(180,187,'Gray: initial density; green: changed phase','text-anchor="middle"');
      draw(el,'Relative Fourier phase changes density without changing diffraction intensities',body,205);
      output(el,`Phase = ${degrees}°. The two wave amplitudes stay 1 and 0.5, so their corresponding diffraction intensities remain fixed. Relative phase changes where the contributions reinforce.`);
    },
    validation(el) {
      const t=value(el,'stage'),work=x=>.35/(1+.13*x)+.06,held=x=>.4-.025*x+.001*x*x;
      let body=line(40,20,40,135)+line(40,135,338,135)+txt(7,18,'Error')+path(Array.from({length:101},(_,i)=>[42+2.9*i,135-250*work(i/5)]),green)+path(Array.from({length:101},(_,i)=>[42+2.9*i,135-250*held(i/5)]),amber)+line(42+14.5*t,20,42+14.5*t,135,'stroke-dasharray="3 4"');
      for(const [fn,col] of [[work,green],[held,amber]])body+=`<circle cx="${42+14.5*t}" cy="${135-250*fn(t)}" r="5" fill="${col}"/>`;
      body+=txt(40,155,'0')+txt(334,155,'20','text-anchor="end"')+txt(190,180,'Refinement stage','text-anchor="middle"')+txt(205,32,'Fitted data',`fill="${green}"`)+txt(205,53,'Held-out data',`fill="${amber}"`);
      draw(el,'Independent validation detects when more refinement begins fitting noise',body);
      output(el,`Stage ${t}: fitting error ${work(t).toFixed(3)}, held-out error ${held(t).toFixed(3)}. ${t<=12?'Both are improving in this toy example.':'The held-out error has started rising even though fitting error continues to fall.'}`);
    },
    projection(el) {
      const degrees=value(el,'angle'),theta=degrees*Math.PI/180;
      const spots=[[-.3,-.45,1,green],[-.3,.45,1,green],[.42,0,.8,purple]];
      const positions=spots.map(([x,y,a,col])=>[x*Math.cos(theta)+y*Math.sin(theta),-x*Math.sin(theta)+y*Math.cos(theta),a,col]);
      let body='<rect x="12" y="20" width="145" height="125" rx="5" fill="#eef3ef"/>';
      for(const [x,y,a,col] of positions)body+=`<circle cx="${84+60*x}" cy="${82+60*y}" r="${9*Math.sqrt(a)}" fill="${col}"/>`;
      body+=txt(22,17,'Beam ↓')+line(200,135,344,135)+path(Array.from({length:161},(_,i)=>{const s=-1+2*i/160;const v=positions.reduce((total,[x,,a])=>total+a*Math.exp(-.5*((s-x)/.09)**2),0);return [200+.9*i,135-40*v];}),green);
      body+=txt(200,156,'−1')+txt(272,156,'0','text-anchor="middle"')+txt(344,156,'1','text-anchor="end"')+txt(83,183,'Object','text-anchor="middle"')+txt(272,183,'Detector position','text-anchor="middle"');
      draw(el,'Line-sum projections separate or overlap features depending on viewing direction',body,200);
      const gap=Math.abs(positions[0][0]-positions[1][0]);
      output(el,`At ${degrees}°, the green features are ${gap.toFixed(2)} coordinate units apart on the detector. ${gap<.05?'Their projected contributions overlap and add.':'Their projected positions separate, revealing information hidden in the initial view.'}`);
    },
    ctf(el) {
      const h=value(el,'transfer'), amplified=.02/h;
      const body=txt(16,26,'True component: 1.00')+txt(16,58,`Measured: ${h.toFixed(2)} + 0.02 noise`)+`<rect x="16" y="82" width="180" height="22" fill="${green}"/><rect x="196" y="82" width="${180*amplified}" height="22" fill="${amber}"/>`+txt(16,136,`After division: ${(1+amplified).toFixed(2)}`)+txt(16,164,'Green: signal; amber: amplified noise');
      draw(el,'Small transfer values amplify measurement noise during naive correction',body,180);
      output(el,`At H = ${h.toFixed(2)}, division amplifies the noise to ${amplified.toFixed(2)}. The corrected value is ${(1+amplified).toFixed(2)} rather than 1.00. At H = 0, direct division cannot recover the missing signal.`);
    },
    backprojection(el) {
      const n=value(el,'views');
      draw(el,'Known-angle reconstruction with and without ramp filtering',reconstruction(n),185);
      output(el,`${n} known viewing angles. Plain backprojection retains a diffuse halo; filtering compensates for that systematic blur. More angles also reduce directional streaks. These are exact noiseless projections.`);
    }
  };
  const reconCache=new Map();
  function reconstruction(n) {
    if(reconCache.has(n))return reconCache.get(n);
    const size=29,bins=65,lo=-1.6,step=3.2/(bins-1),spots=[[-.36,-.25,.18,1],[.34,.32,.27,.85]],sino=[],filtered=[];
    for(let a=0;a<n;a++) {
      const theta=Math.PI*a/n,c=Math.cos(theta),s=Math.sin(theta),row=[];
      for(let k=0;k<bins;k++) {const v=lo+step*k;row.push(spots.reduce((sum,[x,y,sig,amp])=>sum+amp*sig*Math.sqrt(2*Math.PI)*Math.exp(-.5*((v-x*c-y*s)/sig)**2),0));}
      sino.push(row);
      filtered.push(row.map((_,k)=>row.reduce((sum,v,j)=>{const delta=k-j;return sum+v*(delta===0?.25:delta%2?-1/(Math.PI**2*delta**2):0);},0)));
    }
    const truth=[],plain=[],corrected=[];
    for(let j=0;j<size;j++)for(let i=0;i<size;i++) {
      const x=-1+2*i/(size-1),y=-1+2*j/(size-1);let p=0,q=0;
      truth.push(spots.reduce((sum,[cx,cy,sig,amp])=>sum+amp*Math.exp(-.5*((x-cx)**2+(y-cy)**2)/sig**2),0));
      for(let a=0;a<n;a++) {const theta=Math.PI*a/n,u=(x*Math.cos(theta)+y*Math.sin(theta)-lo)/step,k=Math.floor(u),f=u-k;if(k>=0&&k<bins-1){p+=(1-f)*sino[a][k]+f*sino[a][k+1];q+=(1-f)*filtered[a][k]+f*filtered[a][k+1];}}
      plain.push(p/n);corrected.push(q/n);
    }
    let body='';
    [truth,plain,corrected].forEach((data,z)=>{
      const max=Math.max(...data),paths=Array(16).fill('');
      data.forEach((v,k)=>{const shade=Math.max(0,Math.min(15,Math.round(v/max*15))),x=8+z*119+(k%size)*3.65,y=38+Math.floor(k/size)*3.65;paths[shade]+=`M${x.toFixed(1)},${y.toFixed(1)}h3.8v3.8h-3.8Z`;});
      body+=txt(60+119*z,24,['True','Plain','Filtered'][z],'text-anchor="middle"');
      paths.forEach((d,shade)=>{const c=Math.round(246-190*shade/15);body+=`<path d="${d}" fill="rgb(${Math.round(c*.83)},${c},${Math.round(c*.91)})"/>`;});
    });
    body+=txt(180,169,`${n} evenly spaced viewing angles`,'text-anchor="middle"');
    reconCache.set(n,body);return body;
  }
  function init(root) {
    for(const el of root.querySelectorAll('[data-exp-lab]')) {
      if(initialized.has(el))continue;
      const update=handlers[el.dataset.expLab];if(!update)continue;
      initialized.add(el);
      el.addEventListener('input',()=>update(el));el.addEventListener('change',()=>update(el));
      update(el);
    }
  }
  window.CS279Experimental={init};
})();
