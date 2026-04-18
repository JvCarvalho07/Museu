window.MUSEU = window.MUSEU || {};
MUSEU.byRoom = function(slug){return (window.MUSEU_DATA.relics||[]).filter(r=>r.room===slug)};
MUSEU.room = function(slug){return (window.MUSEU_DATA.rooms||[]).find(r=>r.slug===slug)};
MUSEU.relic = function(slug){return (window.MUSEU_DATA.relics||[]).find(r=>r.slug===slug)};
MUSEU.escape = function(v){return String(v).replace(/[&<>"]/g,s=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[s]))};
