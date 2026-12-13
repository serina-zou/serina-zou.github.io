(() => {
  // The cat icon is a direct link; other header disclosures keep their behavior.
  document.querySelectorAll('.header-disclosure').forEach(group=>{
    const button=group.querySelector('button.cat-link');
    const destination=group.querySelector('.header-pills a');
    if(!button || !destination)return;
    const link=document.createElement('a');
    link.className=button.className;
    link.href=destination.href;
    link.setAttribute('aria-label',button.getAttribute('aria-label') || 'Meet my cat!');
    link.innerHTML=button.innerHTML;
    group.replaceChildren(link);
  });
  const groups=[...document.querySelectorAll('.header-disclosure')].filter(group=>group.querySelector('button') && group.querySelector('.header-pills'));
  function close(group){clearTimeout(group.closeTimer);group.classList.remove('is-open');group.querySelector('button').setAttribute('aria-expanded','false');group.querySelector('.header-pills').inert=true;}
  function open(group){groups.filter(other=>other!==group).forEach(close);clearTimeout(group.closeTimer);group.classList.add('is-open');group.querySelector('button').setAttribute('aria-expanded','true');group.querySelector('.header-pills').inert=false;}
  groups.forEach(group=>{
    const trigger=group.querySelector('button');
    group.addEventListener('pointerenter',event=>{if(event.pointerType!=='touch')open(group);});
    group.addEventListener('pointerleave',()=>{group.closeTimer=setTimeout(()=>{if(!group.contains(document.activeElement))close(group);},120);});
    group.addEventListener('focusin',()=>open(group));
    group.addEventListener('focusout',event=>{if(!group.contains(event.relatedTarget))close(group);});
    trigger.addEventListener('click',()=>open(group));
    trigger.addEventListener('keydown',event=>{if(event.key==='ArrowDown'){event.preventDefault();open(group);group.querySelector('a').focus();}});
    group.addEventListener('keydown',event=>{if(event.key==='Escape'){event.preventDefault();trigger.focus();close(group);}});
    group.querySelectorAll('a').forEach(link=>{if(new URL(link.href).pathname===location.pathname)link.setAttribute('aria-current','page');});
  });
  document.addEventListener('pointerdown',event=>groups.forEach(group=>{if(!group.contains(event.target))close(group);}));
})();

// Clean URLs: show /about instead of /about.html (GitHub Pages serves both).
(()=>{const p=location.pathname;if(/(^|\.)serinazou\.com$|^serina-zou\.github\.io$/.test(location.hostname)&&/\.html$/.test(p)){const clean=p.replace(/index\.html$/,'').replace(/\.html$/,'');history.replaceState(history.state,'',clean+location.search+location.hash);}})();
