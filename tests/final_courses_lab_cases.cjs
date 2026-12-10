/* Concrete mathematical cases for the two final PETS courses. */
module.exports=async({course,page,assert,initialLabValues,lab,set,eq,geometry})=>{
  if(course==='anon') {
    assert.deepEqual(Object.keys(initialLabValues).sort(),['ages','groups','hadamard','profile','witness']);
    let root=await lab('groups');
    for(const [level,k] of [['exact',1],['decades',2],['hidden',4]]) {
      await set(root,'level',level);
      await eq(root,'k',k);
      await geometry(root,'released age precision '+level);
    }
    root=await lab('profile');
    const records=['1011','1001','1110','0011'];
    for(let known=0;known<=4;known++) {
      await set(root,'known',known);
      const observed=records[0].slice(0,known);
      await eq(root,'matches',records.filter(row=>row.startsWith(observed)).length);
      await geometry(root,'known fixed prefix '+known);
    }
    root=await lab('ages');
    for(const younger of [0,20,30]) {
      await set(root,'younger',younger);
      const older=132-30-younger;
      assert(older>=30 && older<=125);
      await eq(root,'older',older);
      await eq(root,'sum',132);
      await eq(root,'mean',44);
      await geometry(root,'youngest age '+younger);
    }
    root=await lab('witness');
    for(const [up,down] of [[0,0],[2,2],[3,1],[4,4]]) {
      await set(root,'upward',up);await set(root,'downward',down);
      // Selecting only upward or only downward mistakes attains the largest gap.
      const signs=[...Array(up).fill(1),...Array(down).fill(-1),...Array(8-up-down).fill(0)];
      const gap=Math.max(...Array.from({length:256},(_,mask)=>Math.abs(signs.reduce((sum,value,j)=>sum+((mask>>j)&1)*value,0))))/8;
      await eq(root,'mistakes',up+down);
      await eq(root,'gap',gap,.00051);
      const verdict=(await root.locator('[data-value="status"]').innerText()).toLowerCase();
      assert.equal(/incompatible|cannot|ruled out|no common/.test(verdict),gap>1/4,'Compatibility must mean that one bounded-error transcript can fit both candidates');
      await geometry(root,'up/down mistakes '+up+'/'+down);
    }
    root=await lab('hadamard');
    const H=[[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]];
    const secret=[1,0,1,0];
    for(const [E,pattern] of [[0,'mixed'],[.05,'mixed'],[.125,'mixed'],[.2,'mixed'],[.3,'mixed'],[.2,'same']]) {
      await set(root,'error',E);await set(root,'pattern',pattern);
      // Compute actual legal subset queries, add their errors, then decode.
      const query=H.map(row=>secret.reduce((sum,bit,j)=>sum+(row[j]===1?bit:0),0)/4);
      const answer=query.map((q,r)=>q+E*(pattern==='mixed'&&r===0?-1:1));
      const signed=answer.map((a,r)=>r===0?a:2*a-answer[0]);
      const estimate=secret.map((_,j)=>H.reduce((sum,row,r)=>sum+row[j]*signed[r],0));
      for(let j=0;j<4;j++)await eq(root,'estimate'+j,estimate[j],.00051);
      const mistakes=estimate.filter((x,j)=>Number(x>=.5)!==secret[j]).length;
      await eq(root,'errors',mistakes);
      await geometry(root,'Hadamard normalized noise '+E+'/'+pattern);
    }
  } else if(course==='learn') {
    assert.deepEqual(Object.keys(initialLabValues).sort(),['budget','clipping','descent','risk','update']);
    const empirical=theta=>[0,0,1].reduce((sum,y)=>sum+(theta-y)**2/2,0)/3;
    let root=await lab('risk');
    const colors=await root.evaluate(el=>{
      const labels=[...el.querySelectorAll('.pl-legend > span')];
      return {labels:labels.map(x=>getComputedStyle(x).color),math:labels.map(x=>getComputedStyle(x.querySelector('[role="math"]')).color),curves:[...el.querySelectorAll('.pl-curve')].map(x=>getComputedStyle(x).stroke)};
    });
    assert.deepEqual(colors.labels,colors.math,'Risk-legend words and mathematical labels must agree');
    assert.deepEqual(colors.labels,colors.curves,'Risk-legend colors must identify the corresponding curves');
    for(const theta of [0,.33,.4,.5,1]) {
      await set(root,'theta',theta);
      const train=empirical(theta),population=(theta**2+(theta-1)**2)/4;
      await eq(root,'theta',theta,.0051);
      await eq(root,'empirical',train,.000051);
      await eq(root,'population',population,.000051);
      await eq(root,'gap',Math.abs(population-train),.000051);
      const marker=await root.locator('[data-mark="theta"]').getAttribute('d');
      assert(Math.abs(Number(marker.match(/^M([\d.]+)/)[1])-(18+264*theta))<1e-8,'Risk-plot marker must follow the displayed parameter');
      await geometry(root,'constant predictor '+theta);
    }
    root=await lab('descent');
    for(const [theta,eta] of [[.8,0],[.8,.5],[.8,1],[.8,2],[.8,2.5],[-.5,.5],[1.5,.5]]) {
      await set(root,'theta',theta);await set(root,'eta',eta);
      const gradient=theta-1/3,next=theta-eta*gradient;
      await eq(root,'gradient',gradient,.000051);
      await eq(root,'next',next,.000051);
      await eq(root,'before',empirical(theta),.000051);
      await eq(root,'after',empirical(next),.000051);
      await geometry(root,'gradient update '+theta+'/'+eta);
    }
    root=await lab('clipping');
    for(const C of [.5,2,4,7]) {
      await set(root,'C',C);
      const first=[Math.min(6,C),0],second=[0,Math.min(2,C)];
      for(const [key,value] of Object.entries({c1x:first[0],c1y:first[1],c2x:second[0],c2y:second[1],meanx:first[0]/2,meany:second[1]/2}))await eq(root,key,value,.0051);
      assert(Math.hypot(...first)<=C && Math.hypot(...second)<=C);
      for(const [key,v] of [['clipped1',first],['clipped2',second],['mean',[first[0]/2,second[1]/2]]]) {
        const path=await root.locator('[data-vector="'+key+'"]').getAttribute('d');
        const endpoint=path.split('L')[1].trim().split(/[,\s]+/).map(Number);
        assert(Math.abs(endpoint[0]-(30+40*v[0]))<1e-8 && Math.abs(endpoint[1]-(110-40*v[1]))<1e-8,'Clipping arrows must use the same coordinate scale as the reported vectors');
      }
      await geometry(root,'per-example norm limit '+C);
    }
    root=await lab('update');
    for(const [theta,noise] of [[.8,.1],[0,-.5],[1,.5],[.5,0],[.25,-.2]]) {
      await set(root,'theta',theta);await set(root,'noise',noise);
      const raw=[theta,theta-1],clipped=raw.map(x=>Math.max(-.5,Math.min(.5,x)));
      const mean=(clipped[0]+clipped[1])/2,noisy=mean+noise,next=theta-.4*noisy;
      for(const [key,value] of Object.entries({raw1:raw[0],raw2:raw[1],clip1:clipped[0],clip2:clipped[1],mean,noisy,next}))await eq(root,key,value,.00051);
      await geometry(root,'one DP-SGD arithmetic step '+theta+'/'+noise);
    }
    root=await lab('budget');
    for(const [m,T] of [[20,100],[100,1000],[500,2000],[20,2000],[500,100]]) {
      await set(root,'m',m);await set(root,'T',T);
      const rho=m/10000,sigma=(2/m)*Math.sqrt(2*Math.log(1.25/1e-6))/.5;
      const step=Math.log1p(rho*Math.expm1(.5));
      const advanced=step*Math.sqrt(2*T*Math.log(1e5))+T*step*Math.tanh(step/2);
      await eq(root,'rho',rho,.000051);
      await eq(root,'sigma',sigma,.0000051);
      await eq(root,'step_epsilon',step,.00000051);
      await eq(root,'basic',T*step,.00051);
      await eq(root,'advanced',advanced,.00051);
      await eq(root,'total_delta',T*rho*1e-6+1e-5,.000000051);
      await geometry(root,'fixed batch guarantee at m/T '+m+'/'+T);
    }
  } else {
    throw new Error('Unknown final course '+course);
  }
};
