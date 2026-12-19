// Make the printed molecular ticks inspectable without changing any data.
(() => {
  let active;
  const page = document.querySelector('.page');
  // One clock keeps the planet, curve, caption and molecular markers in sync.
  if (page?.querySelector('.world')) window.setInterval(() => {
    if (active?.closest('.profile')) close();
    page.querySelectorAll('.profile .preview-band').forEach(el => el.classList.remove('preview-band'));
    page.classList.toggle('is-thermal');
  }, 5000);
  function close() {
    if (!active) return;
    active.setAttribute('aria-expanded','false');
    active=null;
  }
  document.querySelectorAll('.profile .mol, .spectrum-plot .mol').forEach((tick,index)=>{
    const label=tick.querySelector('.band-name');
    const button=document.createElement('button');
    const info=document.createElement('span');
    info.id='band-info-'+index;
    info.className='band-info';
    info.textContent=tick.dataset.name+' at '+tick.dataset.um+' µm';
    button.type='button';
    button.textContent=label.textContent;
    button.setAttribute('aria-label',tick.dataset.name+', '+tick.dataset.um+' micrometers');
    button.setAttribute('aria-controls',info.id);
    button.setAttribute('aria-expanded','false');
    button.addEventListener('pointerenter',event=>{
      if(event.pointerType==='mouse') { close(); button.classList.add('preview-band'); }
    });
    button.addEventListener('pointerleave',()=>button.classList.remove('preview-band'));
    button.addEventListener('click',()=>{
      button.classList.remove('preview-band');
      const toggle=active!==button;
      close();
      if(toggle){ active=button; button.setAttribute('aria-expanded','true'); }
    });
    label.replaceWith(button,info);
  });
  document.addEventListener('pointerdown',event=>{if(event.target!==active) close()});
  document.addEventListener('focusin',event=>{if(event.target!==active) close()});
  document.addEventListener('keydown',event=>{if(event.key==='Escape'){close();document.querySelectorAll('.preview-band').forEach(el=>el.classList.remove('preview-band'))}});
})();