/* Shared Design Framework · "What the sites share" comparison.
   The panel pins while the page scrolls; scrolling moves through Hero → Content → Call to action → Button corners.
   The pills jump to a pattern. Without JS every pattern is listed in order, and the full table is always available. */
(() => {
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.querySelectorAll('[data-sdf-compare]').forEach(root => {
    const track = root.querySelector('.sc-track');
    const pin = root.querySelector('.sc-pin');
    const slides = [...root.querySelectorAll('.sc-slide')];
    const tabs = [...root.querySelectorAll('.sc-tab')];
    const bar = root.querySelector('.sc-progress i');
    const n = slides.length;
    let current = -1;
    root.classList.add('is-ready');

    const headerH = () => (document.querySelector('header')?.getBoundingClientRect().height || 0);
    const pinTop = () => headerH() + 12;
    const perStep = () => Math.max(260, innerHeight * 0.55);

    function setActive(i) {
      if (i === current) return;
      current = i;
      slides.forEach((s, k) => {
        const on = k === i;
        s.classList.toggle('is-active', on);
        s.setAttribute('aria-hidden', String(!on));
        on ? s.removeAttribute('inert') : s.setAttribute('inert', '');
      });
      tabs.forEach((t, k) => t.setAttribute('aria-current', k === i ? 'step' : 'false'));
    }

    function layout() {
      root.style.setProperty('--sc-top', pinTop() + 'px');
      track.style.height = (pin.offsetHeight + perStep() * (n - 1)) + 'px';
      update();
    }

    function update() {
      const r = track.getBoundingClientRect();
      const span = Math.max(1, r.height - pin.offsetHeight);
      const p = Math.min(1, Math.max(0, (pinTop() - r.top) / span));
      bar.style.transform = `scaleX(${p})`;
      setActive(Math.min(n - 1, Math.round(p * (n - 1))));
    }

    tabs.forEach((t, k) => t.addEventListener('click', () => {
      const r = track.getBoundingClientRect();
      const span = r.height - pin.offsetHeight;
      scrollTo({ top: scrollY + r.top - pinTop() + span * (k / (n - 1)) + 1, behavior: reduced ? 'auto' : 'smooth' });
    }));

    let queued = false;
    addEventListener('scroll', () => {
      if (queued) return;
      queued = true;
      requestAnimationFrame(() => { queued = false; update(); });
    }, { passive: true });
    addEventListener('resize', layout);
    addEventListener('load', layout);
    document.fonts?.ready.then(layout);
    layout();

    const dialog = root.querySelector('.sc-dialog');
    const open = root.querySelector('.sc-open');
    open?.addEventListener('click', () => dialog.showModal());
    root.querySelector('.sc-close')?.addEventListener('click', () => dialog.close());
    dialog?.addEventListener('click', e => { if (e.target === dialog) { const r=dialog.getBoundingClientRect(); if(e.clientX<r.left || e.clientX>r.right || e.clientY<r.top || e.clientY>r.bottom) dialog.close(); } });
    dialog?.addEventListener('close', () => open.focus());
  });

  /* Site recordings in the hero: the shared scrollytelling script marks the active step;
     this plays the matching video, pauses the others, and honours the pause button and reduced motion. */
  document.querySelectorAll('[data-sdf-videos]').forEach(block => {
    const steps = [...block.querySelectorAll('.fb-sty__step')];
    const vids = [...block.querySelectorAll('video')];
    const btn = block.querySelector('.sdf-vid-toggle');
    let paused = reduced, visible = false, active = -1;
    const label = () => { btn.dataset.paused = String(paused); btn.setAttribute('aria-label', paused ? 'Play preview' : 'Pause preview'); };
    const sync = () => {
      const i = Math.max(0, steps.findIndex(s => s.classList.contains('is-active')));
      vids.forEach((v, k) => {
        const on = k === i;
        v.classList.toggle('is-active', on);
        v.setAttribute('aria-hidden', String(!on));
        if (on && visible && !paused && !document.hidden) v.play().catch(() => {}); else v.pause();
        if (!on && i !== active) v.currentTime = 0;
      });
      active = i;
    };
    const mo = new MutationObserver(sync);
    steps.forEach(s => mo.observe(s, { attributes: true, attributeFilter: ['class'] }));
    new IntersectionObserver(([e]) => { visible = e.isIntersecting; sync(); }, { threshold: .25 }).observe(block.querySelector('.fb-sty__frame'));
    btn.addEventListener('click', () => { paused = !paused; label(); sync(); });
    vids.forEach((v, k) => v.addEventListener('play', () => {
      if (k !== active || paused || !visible || document.hidden) v.pause();
    }));
    document.addEventListener('visibilitychange', sync);
    matchMedia('(prefers-reduced-motion: reduce)').addEventListener('change', e => {
      if (e.matches) { paused = true; label(); sync(); }
    });
    label(); sync();
  });
})();

/* Each comparison owns its scroll progress and remains draggable by keyboard or pointer. */
(() => {
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  document.querySelectorAll('[data-sdf-wipe]').forEach(root => {
    const pin = root.querySelector('.comparison-pin');
    const stage = root.querySelector('.comparison-stage');
    const slider = root.querySelector('input[type="range"]');
    let travel=0, top=0, frame=0, manual=false, manualY=0;
    const paint = value => {
      const p=Math.min(100,Math.max(0,value));
      stage.style.setProperty('--after-progress',p+'%');
      slider.value=String(Math.round(p));
      slider.style.setProperty('--slider-progress',p+'%');
      slider.setAttribute('aria-valuetext',Math.round(p)+'% After');
    };
    const update = () => {
      frame=0;
      if(!reduced.matches&&!manual&&travel) paint((top-root.getBoundingClientRect().top)/travel*100);
    };
    const queue = () => {if(!frame) frame=requestAnimationFrame(update);};
    const measure = () => {
      root.classList.toggle('is-scroll-linked',!reduced.matches);
      if(reduced.matches){root.style.removeProperty('height');paint(50);return;}
      const header=document.querySelector('header').getBoundingClientRect().height;
      const height=pin.getBoundingClientRect().height;
      top=Math.max(header+16,header+(innerHeight-header-height)/2);
      travel=Math.max(580,innerHeight*1.1);
      root.style.setProperty('--pin-top',top+'px');
      root.style.height=(height+travel)+'px';queue();
    };
    slider.addEventListener('input',()=>{manual=true;manualY=scrollY;paint(Number(slider.value));});
    addEventListener('scroll',()=>{if(manual&&Math.abs(scrollY-manualY)>2)manual=false;queue();},{passive:true});
    addEventListener('resize',measure,{passive:true});
    new ResizeObserver(measure).observe(pin);
    document.fonts.ready.then(measure);
    reduced.addEventListener('change',()=>{manual=false;measure();});
    measure();
  });
})();

/* Camera keyframes: overview → first → second → third → overview.
   Every frame is derived from scroll position, so reverse scrolling retraces it. */
(() => {
  const reduced=matchMedia('(prefers-reduced-motion: reduce)');
  const clamp=v=>Math.max(0,Math.min(1,v));
  const ease=v=>v*v*(3-2*v);
  document.querySelectorAll('[data-sdf-camera]').forEach(root=>{
    const pin=root.querySelector('.sdf-camera-pin');
    const view=root.querySelector('.sdf-camera-view');
    const stage=root.querySelector('.sdf-camera-stage');
    const world=root.querySelector('.sdf-camera-world');
    const cards=[...root.querySelectorAll('.sdf-camera-card')];
    const labels=[...root.querySelectorAll('.sdf-camera-labels span')];
    let width=0,worldWidth=0,overviewScale=1,baseHeight=0,top=0,travel=0,frame=0,shots=[];
    const frames=[[0,-1],[.08,-1],[.22,0],[.32,0],[.44,1],[.54,1],[.66,2],[.76,2],[.92,-1],[1,-1]];
    const paint=p=>{
      if(!width)return;
      let index=1;while(index<frames.length-1&&p>frames[index][0])index++;
      const [start,a]=frames[index-1], [end,b]=frames[index];
      const t=ease(clamp((p-start)/(end-start)));
      const overview={x:worldWidth/2,scale:overviewScale,height:baseHeight*overviewScale};
      const from=a<0?overview:shots[a],to=b<0?overview:shots[b];
      const mix=k=>from[k]+(to[k]-from[k])*t;
      const scale=mix('scale'),height=mix('height');
      stage.style.height=height+'px';
      world.style.transform=`translate(${width/2-mix('x')*scale}px,${(height-baseHeight*scale)/2}px) scale(${scale})`;
      cards.forEach(card=>card.style.borderRadius=(12/scale)+'px');
      labels.forEach((label,i)=>{const active=(a===i&&t<.5)||(b===i&&t>=.5);label.classList.toggle('is-current',active);label.style.opacity=(scale<overviewScale*1.1||active)?'1':'.45';});
    };
    const update=()=>{frame=0;paint(reduced.matches?0:clamp((top-root.getBoundingClientRect().top)/travel));};
    const queue=()=>{if(!frame)frame=requestAnimationFrame(update);};
    const measure=()=>{
      const available=root.clientWidth;
      const ratios=cards.map(()=>1.6);
      width=Math.min(available,Math.max(140,innerHeight-250)*Math.min(...ratios));
      view.style.width=width+'px';
      const overviewGap=parseFloat(getComputedStyle(root.querySelector('.sdf-camera-labels')).gap);
      overviewScale=(width-overviewGap*2)/(width*3);
      const gap=overviewGap/overviewScale,cardWidth=width;
      worldWidth=width/overviewScale;
      world.style.width=worldWidth+'px';world.style.gap=gap+'px';
      cards.forEach(card=>card.style.flexBasis=cardWidth+'px');
      baseHeight=Math.max(...ratios.map(r=>cardWidth/r));
      world.style.height=baseHeight+'px';
      shots=ratios.map((ratio,i)=>({x:(cardWidth+gap)*i+cardWidth/2,scale:width/cardWidth,height:width/ratio}));
      const extras=view.querySelector('.sdf-camera-labels').offsetHeight+view.querySelector('figcaption').offsetHeight+30;
      const height=Math.max(...shots.map(s=>s.height))+extras;
      const header=document.querySelector('header').getBoundingClientRect().height;
      top=Math.max(header+16,header+(innerHeight-header-height)/2);
      travel=Math.max(2000,innerHeight*3.6);
      root.classList.toggle('is-camera-ready',!reduced.matches);
      root.style.setProperty('--camera-top',top+'px');root.style.setProperty('--camera-height',height+'px');
      root.style.height=reduced.matches?'auto':height+travel+'px';
      queue();
    };
    // Keyboard users can reveal and open any screenshot without chasing a moving card.
    cards.forEach((card,i)=>card.addEventListener('focus',()=>{
      if(!reduced.matches)window.scrollTo({top:scrollY+root.getBoundingClientRect().top-top+frames[3+i*2][0]*travel,behavior:'instant'});
    }));
    addEventListener('scroll',queue,{passive:true});
    addEventListener('resize',measure,{passive:true});
    reduced.addEventListener('change',measure);
    document.fonts.ready.then(measure);
    cards.forEach(card=>card.querySelector('img').addEventListener('load',measure,{once:true}));
    measure();
  });
})();
