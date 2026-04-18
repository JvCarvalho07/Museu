document.addEventListener('DOMContentLoaded',()=>{
  const mount=document.querySelector('[data-room-list]');
  if(!mount)return;
  const slug=mount.dataset.room;
  const items=MUSEU.byRoom(slug);
  const cat=slug==='cataclysm';
  mount.innerHTML=items.map(item=>cat?
    `<a class="card-link reveal" href="../reliquias/${item.slug}.html">
      <div class="eyebrow">${item.code}</div>
      <h2 class="title" style="margin:14px 0 0">${item.name}</h2>
      <p class="body-copy" style="margin:14px 0 0">${item.publicText}</p>
      <div class="grid-2" style="margin-top:18px">
        <div class="panel"><div class="eyebrow">Objeto gravado</div><div class="body-copy" style="margin-top:10px">${item.object} — ${item.objectDetail}</div></div>
        <div class="panel"><div class="eyebrow">Rumor</div><div class="body-copy" style="margin-top:10px">${item.rumor}</div></div>
      </div>
    </a>`:
    `<a class="card-link reveal" href="../reliquias/${item.slug}.html"><div class="eyebrow">${item.code}</div><h2 class="title" style="font-size:42px;margin:18px 0 0">${item.name}</h2><p class="body-copy" style="max-width:42ch;margin:18px 0 0">${item.publicText}</p><div class="grid-2" style="margin-top:24px"><div class="panel"><div class="eyebrow">Objeto gravado</div><div class="title" style="font-size:28px;margin-top:14px">${item.object}</div><div class="body-copy" style="margin-top:8px">${item.objectDetail}</div></div><div class="panel"><div class="eyebrow">Rumor</div><div class="body-copy" style="margin-top:14px">${item.rumor}</div></div></div></a>`
  ).join('');
  document.querySelectorAll('.reveal').forEach(el=>setTimeout(()=>el.classList.add('is-in'),20));
});
