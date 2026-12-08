/* Original, deterministic experiments for CS279 lectures 6–9. */
(() => {
  'use strict';
  const GREEN='#22644e', BLUE='#3067a3', ORANGE='#b25d22', GRAY='#62716b';
  const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const fmt=(n,d=2)=>Number(n.toFixed(d)).toString();
  function svg(title,body,height=200){
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 '+height+'" role="img" aria-label="'+esc(title)+'" style="width:100%;height:auto;max-height:250px"><title>'+esc(title)+'</title><g font-family="system-ui,sans-serif" font-size="16" fill="#253b32">'+body+'</g></svg>';
  }
  const text=(x,y,s,anchor)=>'<text x="'+x+'" y="'+y+'"'+(anchor?' text-anchor="'+anchor+'"':'')+'>'+esc(s)+'</text>';
  const rect=(x,y,w,h,fill,rx=0)=>'<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="'+rx+'" fill="'+fill+'"/>';
  const circle=(x,y,r,fill,opacity=1)=>'<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="'+fill+'" opacity="'+opacity+'"/>';
  const path=(d,color,width=2,dash='')=>'<path d="'+d+'" fill="none" stroke="'+color+'" stroke-width="'+width+'"'+(dash?' stroke-dasharray="'+dash+'"':'')+'/>';
  const points=(n,fn)=>Array.from({length:n+1},(_,i)=>fn(i,n));
  function plot(title,series,xlab,ylab,xmin,xmax,ymin,ymax,height=205){
    const left=43,right=346,top=28,bottom=height-39;
    const px=x=>left+(x-xmin)/(xmax-xmin)*(right-left);
    const py=y=>bottom-(y-ymin)/(ymax-ymin)*(bottom-top);
    let b=path('M'+left+' '+top+'V'+bottom+'H'+right,'#98aaa0',1)+text(left,17,ylab)+text(195,height-4,xlab,'middle');
    for(const x of [xmin,(xmin+xmax)/2,xmax])b+=text(px(x),bottom+20,fmt(x),'middle');
    for(const y of [ymin,(ymin+ymax)/2,ymax])b+=text(left-6,py(y)+5,fmt(y),'end');
    for(const [pts,color] of series)b+=path(pts.map(([x,y],i)=>(i?'L':'M')+px(x).toFixed(2)+','+py(y).toFixed(2)).join(' '),color,2.5);
    return svg(title,b,height);
  }
  const read=(el,name)=>Number(el.querySelector('[data-control="'+name+'"]').value);
  function weighted(el){
    const w=read(el,'weight')/100,side=(1-w)/2,value=2+6*w;
    let b=text(180,22,'Readings around the current time','middle');
    [2,8,2].forEach((v,i)=>{
      const x=26+i*112;
      b+=rect(x,42,84,46,i===1?'#dfefe6':'#e9f0f7',8)+text(x+42,71,v,'middle')+text(x+42,115,'× '+fmt(i===1?w:side),'middle');
    });
    b+=text(180,153,fmt(2*side)+' + '+fmt(8*w)+' + '+fmt(2*side)+' = '+fmt(value),'middle');
    return {svg:svg('Center-weighted moving average',b,170),output:'Center weight '+fmt(w*100)+'%; each neighbor '+fmt(side*100)+'%. The estimated center value is '+fmt(value)+'.'};
  }
  function phase(el){
    const deg=read(el,'phase'),a=deg*Math.PI/180;
    return {svg:plot('Changing phase shifts the wave without changing its amplitude or frequency',[
      [points(100,(i,n)=>[i/n,Math.sin(2*Math.PI*i/n)]),GRAY],
      [points(100,(i,n)=>[i/n,Math.sin(2*Math.PI*i/n+a)]),GREEN]
    ],'Position across the interval','Signal value',0,1,-1,1),
    output:'Phase shift: '+deg+'°. Amplitude remains 1 and frequency remains one cycle across this interval. Peak positions change.'};
  }
  const noise=Array.from({length:31},(_,i)=>1+(i>=10&&i<=20?3:0)+.7*Math.sin(i*2.7)+.35*Math.cos(i*1.3));
  function average(a,w){
    const half=Math.floor(w/2);
    return a.map((_,i)=>{
      let sum=0;for(let j=-half;j<=half;j++)sum+=a[Math.max(0,Math.min(a.length-1,i+j))];
      return sum/w;
    });
  }
  function noiseLab(el){
    const w=read(el,'width');
    return {svg:plot('Spatial averaging reduces fixed illustrative noise and broadens an edge',[
      [noise.map((v,i)=>[i,v]),ORANGE],[average(noise,w).map((v,i)=>[i,v]),GREEN]
    ],'Position (pixels)','Brightness',0,30,0,6),
    output:w+'-pixel average. Orange is the recorded signal; green is its local average. '+(w===1?'No averaging is applied.':'A wider window reduces fluctuations but spreads each transition over more pixels.')};
  }
  function gaussian(el){
    const s=read(el,'sigma'),response=f=>Math.exp(-2*Math.PI*Math.PI*s*s*f*f);
    return {svg:plot('A wider Gaussian suppresses more spatial frequencies',[[points(100,i=>[i/200,response(i/200)]),GREEN]],'Frequency (cycles/pixel)','Fraction retained',0,.5,0,1),
    output:'At σ = '+fmt(s)+' pixels, a 0.05-cycle/pixel component retains '+fmt(response(.05)*100,1)+'% of its amplitude; a 0.25-cycle/pixel component retains '+fmt(response(.25)*100,1)+'%. Constant brightness retains 100%.'};
  }
  function median(el){
    const v=read(el,'outlier'),vals=[20,21,19,20,20,20,21,19,v];
    let b=text(180,20,'One 3 × 3 pixel window','middle');
    vals.forEach((value,i)=>{
      const x=95+(i%3)*57,y=32+Math.floor(i/3)*43;
      b+=rect(x,y,53,39,i===8?'#f8e7d8':'#e8f1eb',5)+text(x+26.5,y+26,value,'middle');
    });
    b+=text(180,185,'Only the orange pixel is changed','middle');
    const m=vals.reduce((a,b)=>a+b,0)/9,med=[...vals].sort((a,b)=>a-b)[4];
    return {svg:svg('An extreme pixel changes the mean more than the median',b,205),output:'Mean = '+fmt(m,1)+'; median = '+med+'. Sorted values: '+[...vals].sort((a,b)=>a-b).join(', ')+'.'};
  }
  const pcPoints=[[-3,-2.4],[-2,-1.7],[-1,-1],[0,.2],[1,1.1],[2,1.9],[3,2.1]];
  const pcMean=pcPoints.reduce((a,p)=>a+p[1],0)/pcPoints.length;
  const centered=pcPoints.map(([x,y])=>[x,y-pcMean]);
  function pca(el){
    const deg=read(el,'angle'),theta=deg*Math.PI/180,u=[Math.cos(theta),Math.sin(theta)];
    const length=Math.min(145/Math.max(Math.abs(u[0]),.001),95/Math.max(Math.abs(u[1]),.001));
    let b=text(180,20,'Centered image measurements','middle')+path('M30 135H335M180 35V230','#b0bcb5',1);
    b+=path('M'+(180-length*u[0])+' '+(135+length*u[1])+'L'+(180+length*u[0])+' '+(135-length*u[1]),GREEN,3);
    let err=0;
    for(const [x,y] of centered){
      const a=x*u[0]+y*u[1],qx=a*u[0],qy=a*u[1];err+=(x-qx)**2+(y-qy)**2;
      b+=path('M'+(180+37*x)+' '+(135-37*y)+'L'+(180+37*qx)+' '+(135-37*qy),'#b39b81',2,'3 3')+circle(180+37*x,135-37*y,4.7,BLUE);
    }
    b+=text(331,158,'Feature 1','end')+text(17,43,'Feature 2');
    return {svg:svg('Orthogonal projection onto a candidate PCA direction',b,250),output:'Angle '+deg+'°. Mean squared reconstruction error = '+fmt(err/centered.length,3)+' in these feature units. Seek the direction with the smallest error; a horizontal line keeps only feature 1.'};
  }
  function spots(el){
    const d=read(el,'separation'),g=x=>Math.exp(-x*x/2);
    return {svg:plot('Two blurred point sources overlap as separation decreases',[
      [points(200,i=>[-5+i/20,g(-5+i/20-d/2)]),BLUE],
      [points(200,i=>[-5+i/20,g(-5+i/20-d/2)+g(-5+i/20+d/2)]),GREEN]
    ],'Position (spot-width units)','Recorded brightness',-5,5,0,2),
    output:'Separation = '+fmt(d)+' spot-width units. Green is the sum of both equally bright sources. '+(d<=2?'Their central responses merge strongly.':'Distinct peaks become easier to distinguish.')+' Neither source has changed its own brightness.'};
  }
  const emitterPositions=[[55,66],[79,72],[102,78],[125,84],[148,91],[172,99],[197,107],[220,114],[246,122],[271,130],[295,138]];
  function activation(el){
    const frame=read(el,'frame');
    const title=frame===0?'All emitters active':frame===4?'Combined localizations':'Sparse frame '+frame;
    let b=text(180,20,title,'middle');
    emitterPositions.forEach(([x,y],i)=>{
      if(frame===0||frame===4||i%3===frame-1){
        if(frame!==4)for(const [r,o] of [[26,.09],[18,.16],[10,.25]])b+=circle(x,y,r,GREEN,o);
        b+=circle(x,y,frame===4?3:2,GREEN);
      }
    });
    b+=text(180,191,'Same underlying labeled arrangement','middle');
    return {svg:svg('Sparse activation separates overlapping emitters across frames',b,210),
    output:frame===0?'All emitters are active: their broad spots overlap.':frame===4?'The final map combines coordinates found in the three sparse frames. Its dots represent localized positions, not smaller optical point-spread functions.':'Only subset '+frame+' is active. The more separated spots can be localized, while the other emitters remain dark.'};
  }
  function fluxcounts(el){
    const left=read(el,'left'),right=100-left,net=(left-right)/10;
    let b=rect(22,34,147,102,'#e1efe6',8)+rect(191,34,147,102,'#edf2f7',8)+path('M180 31V139','#71877a',2,'4 4');
    [[0,left],[1,right]].forEach(([side,count])=>{
      for(let i=0;i<Math.round(count/4);i++)b+=circle(37+side*169+(i%7)*18,53+Math.floor(i/7)*21,4,side===0?GREEN:BLUE);
    });
    b+=text(95,23,left+' molecules','middle')+text(264,23,right+' molecules','middle')+text(180,162,fmt(left/10)+' rightward; '+fmt(right/10)+' leftward','middle')+text(180,190,'Expected crossings in one interval','middle');
    return {svg:svg('Unequal populations produce net movement with equal crossing probabilities',b,210),
    output:'Each molecule has a 10% crossing probability during this illustrative interval. Expected net flow: '+(net===0?'zero; both directions still have crossings':fmt(Math.abs(net))+' molecules to the '+(net>0?'right':'left'))+'.'};
  }
  function binomial(n,k){
    let c=1;for(let j=1;j<=k;j++)c*=((n-j+1)/j);return c;
  }
  function walk(el){
    const n=read(el,'steps');
    let b=path('M40 28V169H346','#98aaa0',1)+text(40,18,'Probability');
    for(let k=0;k<=n;k++){
      const x=2*k-n,p=binomial(n,k)/2**n,px=40+(x+30)/60*306,h=p/.5*141;
      b+=rect(px-3,169-h,6,h,GREEN);
    }
    for(const x of [-30,0,30])b+=text(40+(x+30)/60*306,190,x,'middle');
    b+=text(31,174,'0','end')+text(31,36,'0.5','end')+text(193,215,'Displacement (step-length units)','middle');
    return {svg:svg('Exact endpoint distribution for an unbiased one-dimensional random walk',b,230),output:n+' steps: mean = 0, mean-squared displacement = '+n+', RMS distance = '+fmt(Math.sqrt(n))+' step lengths. The distribution is wider for more steps, while its center stays at zero.'};
  }
  function slope(el){
    const m=read(el,'slope'),j=-m;
    return {svg:plot('The concentration slope determines the sign of diffusive flux',[[points(40,i=>[(i-20)/10,10+m*(i-20)/10]),GREEN]],'Position x (μm)','Concentration (arbitrary units)',-2,2,0,20),
    output:'For D = 1 μm²/s, slope '+fmt(m)+' concentration-units/μm gives flux '+(j>0?'+':'')+fmt(j)+' concentration-units·μm/s: '+(j===0?'zero net flow, although molecules still move':j>0?'rightward':'leftward')+'.'};
  }
  function lowcopy(el){
    const n=read(el,'count'),none=.5**n,any=1-none;
    const b=text(180,22,'One interval; each molecule activates','middle')+text(180,43,'independently with probability ½','middle')+rect(43,74,274*none,41,'#e5e9e6')+rect(43+274*none,74,274*any,41,'#69a681')+text(180,144,'No activation: '+fmt(none*100,1)+'%','middle')+text(180,171,'At least one: '+fmt(any*100,1)+'%','middle');
    return {svg:svg('Average counts can hide distinct on-off outcomes',b,195),output:n+' molecule'+(n===1?'':'s')+': the average activated count is '+fmt(n/2)+', but '+fmt(none*100,1)+'% of runs have none activated and '+fmt(any*100,1)+'% have at least one. These are probabilities across repeated runs.'};
  }
  const renderers={window:weighted,phase,noise:noiseLab,gaussian,median,pca,spots,activation,fluxcounts,walk,slope,lowcopy};
  function init(root){
    root.querySelectorAll('[data-imaging]').forEach(el=>{
      if(el.dataset.imagingReady)return;
      const render=renderers[el.dataset.imaging];
      if(!render)return;
      const controls=el.querySelector('.lab-controls');
      const update=()=>{
        const result=render(el);
        el.querySelector('[data-view]').innerHTML=result.svg;
        el.querySelector('[data-output]').textContent=result.output;
      };
      el.dataset.imagingReady='true';
      controls.hidden=false;
      controls.addEventListener('input',update);
      controls.addEventListener('change',update);
      update();
    });
  }
  window.CS279Imaging={init};
})();
