window.__onb=async function(D){
 for(const s of ['Regular','Medium','Semi Bold','Bold']) await figma.loadFontAsync({family:'Inter',style:s});
 const ST={400:'Regular',500:'Medium',600:'Semi Bold',700:'Bold'};
 const paint=c=>({type:'SOLID',color:{r:c[0],g:c[1],b:c[2]},opacity:c[3]});
 const NM={cta:'Button','cta ghost':'Button / Secondary',fld:'Input',tile:'Option','tile on':'Option / Selected',row:'Row',pill:'Pill button',lk:'Link',note:'Note',dr:'Draft badge',ib:'Icon box'};
 const issues=[],links=[],NOFILL=new Set(); let cur='',count=0;
 const near=(a,b,t=1.2)=>Math.abs(a-b)<=t;
 function T(q){const t=figma.createText();t.fontName={family:'Inter',style:'Regular'};t.characters=q.runs.map(r=>r.s).join('');let i=0;
  for(const r of q.runs){const e=i+r.s.length;t.setRangeFontName(i,e,{family:'Inter',style:ST[r.wt]||'Regular'});t.setRangeFontSize(i,e,r.size);t.setRangeFills(i,e,[paint(r.col)]);t.setRangeLetterSpacing(i,e,{unit:'PIXELS',value:r.ls||0});t.setRangeLineHeight(i,e,{unit:'PIXELS',value:r.lh||Math.round(r.size*121.02)/100});i=e;}
  t.textAlignHorizontal=q.al;t.textAutoResize='WIDTH_AND_HEIGHT';
  const br=q.runs.some(r=>r.s==='\n')&&Math.abs(t.height-q.h)<=2;if(!br&&(q.lines>1||(q.blk&&t.width<q.w-1))){t.textAutoResize='HEIGHT';t.resize(Math.max(1,q.blk?q.w:Math.ceil(q.w+1)),t.height);}
  if(t.textAutoResize==='HEIGHT'){const w0=t.width;for(let d=1;d<=8&&t.height-q.h>2;d++){t.resize(w0+d,t.height);NOFILL.add(t.id)}}
  if(Math.abs(t.height-q.h)>2) issues.push([cur,q.name,'h',q.h,t.height]);
  return t;}
 function svg(s,w,h,name){const n=figma.createNodeFromSvg(s);n.name=name;if(w)n.rescale(w/n.width);n.fills=[];return n;}
 function mk(q){count++;let n;
  if(q.k==='T') n=T(q);
  else if(q.k==='S') n=svg(q.svg,q.w,q.h,'Icon');
  else if(q.k==='L'){n=figma.createFrame();n.fills=[];n.name='Revo logo';n.resize(q.w,q.h);const l=svg(D.logo,q.w,0,'Logo');n.appendChild(l);l.x=0;l.y=(q.h-l.height)/2;}
  else if(q.k==='C'){const b='#0F5AD7',g='#757680';let s;
   if(q.type==='radio') s=q.on?`<circle cx="10" cy="10" r="9" fill="#fff" stroke="${b}" stroke-width="2"/><circle cx="10" cy="10" r="5.5" fill="${b}"/>`:`<circle cx="10" cy="10" r="9.25" fill="#fff" stroke="${g}" stroke-width="1.5"/>`;
   else s=q.on?`<rect width="20" height="20" rx="3" fill="${b}"/><path d="M5 10.3l3.4 3.4L15 7" fill="none" stroke="#fff" stroke-width="2.4"/>`:`<rect x=".75" y=".75" width="18.5" height="18.5" rx="3" fill="#fff" stroke="${g}" stroke-width="1.5"/>`;
   n=svg(`<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 20 20">${s}</svg>`,q.w,q.h,q.type==='radio'?(q.on?'Radio / On':'Radio / Off'):(q.on?'Checkbox / On':'Checkbox / Off'));}
  else if(q.spin){n=svg('<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 20 20" fill="none"><circle cx="10" cy="10" r="8.75" stroke="#D8E2FF" stroke-width="2.5"/><path d="M3.81 3.81A8.75 8.75 0 0 1 16.19 3.81" stroke="#0F5AD7" stroke-width="2.5"/></svg>',q.w,q.h,'Spinner');}
  else {n=figma.createFrame();n.name=NM[q.name]||q.name;n.fills=q.fill?[paint(q.fill)]:[];n.clipsContent=!!q.clip;n.resize(Math.max(.01,q.w),Math.max(.01,q.h));
   if(q.radial)n.fills=[{type:'GRADIENT_RADIAL',gradientTransform:[[.7071,0,.1464],[0,.7071,.1464]],gradientStops:[{position:0,color:{r:.894,g:.91,b:.984,a:1}},{position:.55,color:{r:.945,g:.941,b:.984,a:1}},{position:.72,color:{r:.98,g:.973,b:1,a:0}}]}];
   if(q.rad)n.cornerRadius=q.rad; if(q.op)n.opacity=q.op;
   if(q.bw){n.strokes=[paint(q.bc)];n.strokeAlign='INSIDE';if(new Set(q.bw).size===1)n.strokeWeight=q.bw[0];else{n.strokeTopWeight=q.bw[0];n.strokeRightWeight=q.bw[1];n.strokeBottomWeight=q.bw[2];n.strokeLeftWeight=q.bw[3];}if(q.dash)n.dashPattern=[4,4];}
   const ks=q.ch.map(c=>{const m=mk(c);n.appendChild(m);m.x=c.x;m.y=c.k==='T'?c.y+(c.h-m.height)/2:c.y;return [c,m]});
   const A=q.al;
   if(A){const v=A.v;n.layoutMode=v?'VERTICAL':'HORIZONTAL';n.strokesIncludedInLayout=false;n.itemSpacing=A.gap;
    const [p1,p2,q1,q2]=A.p; if(v){n.paddingTop=p1;n.paddingBottom=p2;n.paddingLeft=q1;n.paddingRight=q2}else{n.paddingLeft=p1;n.paddingRight=p2;n.paddingTop=q1;n.paddingBottom=q2}
    n.counterAxisAlignItems=A.ca; if(A.pc)n.primaryAxisAlignItems='CENTER';
    if(v){n.primaryAxisSizingMode='AUTO';n.counterAxisSizingMode='FIXED'}else{n.primaryAxisSizingMode='FIXED';n.counterAxisSizingMode='AUTO'}
    n.resize(q.w,n.height); if(!v&&A.pc){n.paddingLeft=Math.min(p1,16);n.paddingRight=Math.min(p2,16);}
    const inner=q.w-(v?q1+q2:0);
    for(const [c,m] of ks) if(v&&(c.k==='F'||c.k==='T')&&!c.spin&&near(c.w,inner)&&!NOFILL.has(m.id)&&!(c.k==='T'&&m.textAutoResize==='WIDTH_AND_HEIGHT')) {try{m.layoutSizingHorizontal='FILL'}catch(e){}}
    if(Math.abs(n.height-q.h)>1.5) issues.push([cur,n.name,'frameH',q.h,n.height]);
   }
   if(q.to)links.push([n,q.to]);
  }
  return n;}
 const page=await figma.getNodeByIdAsync('56:2');if(!page||page.name!=='Onboarding app Revo · Editable')throw Error('page');await figma.setCurrentPageAsync(page);for(const c of [...page.children])c.remove();
 const by={};
 for(const b of D.boards){cur=b.id;const X=b.X,Y=b.Y;const n=mk(b);page.appendChild(n);n.name=b.name;n.x=X;n.y=Y;n.clipsContent=true;by[b.id]=n;
  if(!b.al) for(const c of n.children){const wide=c.width>330;const low=c.y+c.height>n.height-40&&c.y>n.height*.55;c.constraints={horizontal:wide?'STRETCH':'MIN',vertical:low?'MAX':'MIN'};}}
 const lab=(s,x,y,size)=>{const t=figma.createText();t.fontName={family:'Inter',style:'Bold'};t.fontSize=size;t.characters=s;t.fills=[{type:'SOLID',color:{r:1,g:1,b:1}}];page.appendChild(t);t.x=x;t.y=y;return t};
 lab('Cuenta',0,-220,64);lab('Tu negocio',0,1024,64);lab('Borrador de Maggie (sugerencias)',0,2268,64);lab('Revisar, plan, número y salir en vivo',0,3708,64);
 const nf=figma.createFrame();nf.name='Nota';nf.layoutMode='VERTICAL';nf.paddingTop=nf.paddingBottom=nf.paddingLeft=nf.paddingRight=24;nf.fills=[{type:'SOLID',color:{r:1,g:.89,b:.45}}];nf.counterAxisSizingMode='FIXED';nf.resize(420,100);nf.primaryAxisSizingMode='AUTO';nf.cornerRadius=8;
 const nt=figma.createText();nt.fontName={family:'Inter',style:'Regular'};nt.fontSize=16;nt.characters=D.note;nf.appendChild(nt);nt.layoutSizingHorizontal='FILL';nt.textAutoResize='HEIGHT';page.appendChild(nf);nf.x=960;nf.y=0;
 page.backgrounds=[{type:'SOLID',color:{r:.118,g:.118,b:.118}}];
 let wired=0;for(const [n,to] of links) if(by[to]){try{await n.setReactionsAsync([{trigger:{type:'ON_CLICK'},actions:[{type:'NODE',destinationId:by[to].id,navigation:'NAVIGATE',transition:null,preserveScrollPosition:false}]}]);wired++}catch(e){issues.push(['link',to,String(e).slice(0,90)])}}
 try{page.flowStartingPoints=[{nodeId:by.Main.id,name:'Onboarding'}]}catch(e){issues.push(['flow',String(e).slice(0,80)])}
 figma.viewport.scrollAndZoomIntoView(page.children);
 return {page:page.id,count,wired,links:links.length,issues};
};
