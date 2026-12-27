{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const b=$('.burger'),m=$('.menu');
const ferme=()=>{m.classList.remove('ouvert');b.setAttribute('aria-expanded','false');b.textContent='Menu'};
b.addEventListener('click',()=>{const o=m.classList.toggle('ouvert');b.setAttribute('aria-expanded',o);b.textContent=o?'Fermer':'Menu'});
document.addEventListener('keydown',e=>{if(e.key==='Escape')ferme()});
m.addEventListener('click',e=>{if(e.target.closest('a'))ferme()});

// Filtre des loulous : on masque les « non », on signale ce qui reste à vérifier
const f=$('#filtres');
if(f){
  const maj=()=>{
    const esp=$('input[name=espece]:checked',f).value,cri=$$('input[type=checkbox]:checked',f).map(i=>i.value);
    let n=0;
    $$('#liste li').forEach(li=>{
      const ok=(!esp||li.dataset.espece===esp)&&cri.every(c=>li.dataset[c]!=='non');
      li.hidden=!ok;n+=ok;
      const q=cri.filter(c=>li.dataset[c]==='?').map(c=>({chien:'chiens',chat:'chats',enfants:'enfants'})[c]);
      $('.verif',li).textContent=q.length?'Entente avec '+q.join(' et ')+' : à vérifier avec nous':'';
    });
    $('#compte').textContent=n===0?'Aucun loulou pour ces critères':n===1?'1 fiche':n+' fiches';
    $('#vide').hidden=n>0;
  };
  f.addEventListener('change',maj);maj();
}
$$('[data-copie]').forEach(k=>{const t=k.textContent;k.addEventListener('click',async()=>{
  try{await navigator.clipboard.writeText(k.dataset.copie);k.textContent='Copié'}catch{k.textContent='Copie impossible'}
  setTimeout(()=>k.textContent=t,2200)})});
}
