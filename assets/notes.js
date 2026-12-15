/* Study notes — chapter pages built from ChatGPT-made notes (HTML is sanitised at build time). */
(function(){
const A = window.APP; const {$, esc, qHTML, reveal, isRight, store} = A;
const U = (en,ta) => A.lang==='ta' ? ta : en;
const T = o => o==null ? '' : (typeof o==='string' ? o : (A.lang==='ta' ? (o.ta||o.en) : (o.en||o.ta)));
let IDX=null; const C={};
const idx = async () => IDX || (IDX = await fetch('assets/data/notes/index.json').then(r=>r.json()));
const topic = async id => C[id] || (C[id] = await fetch(`assets/data/notes/${id}.json`).then(r=>r.json()));
const done = () => store.get('notes_done', {});
const TABS = [['start','🌱','Start here','தொடக்கம்'],['learn','📘','Learn','கற்க'],['memory','🧠','Remember','நினைவில்'],['exam','🎯','Exam view','தேர்வுப் பார்வை'],['practice','🏆','Practice','பயிற்சி'],['pyq','📜','Real TNPSC','உண்மை வினாக்கள்'],['recap','📌','Recap','மீள்பார்வை'],['coverage','✅','Coverage','உள்ளடக்கம்']];

async function home(box){
  const list = await idx(); const d = done();
  if(!list.length){ box.innerHTML = `<h1>${U('Study notes','படிப்புக் குறிப்புகள்')}</h1><p class="card">${U('Chapters will appear here as they are added.','பாடங்கள் சேர்க்கப்பட்டதும் இங்கே தோன்றும்.')}</p>`; return; }
  const books = {}; list.forEach(t => (books[t.book] = books[t.book] || {name:t.bookname, items:[]}).items.push(t));
  box.innerHTML = `<h1>${U('Study notes','படிப்புக் குறிப்புகள்')}</h1>
   <p class="lead">${U('Zero to hero, chapter by chapter: start simple, learn every rule with worked examples, remember with tricks, see how TNPSC asks, then practise. Made from the official study material.','அடிப்படையிலிருந்து முழுத் தேர்ச்சி வரை, பாடம் பாடமாக: எளிதாகத் தொடங்கி, ஒவ்வொரு விதியையும் எடுத்துக்காட்டுடன் கற்று, தந்திரங்களால் நினைவில் வைத்து, TNPSC எப்படிக் கேட்கும் என அறிந்து, பயிற்சி செய்யுங்கள்.')}</p>`
   + Object.values(books).map(b => `<h2 class="bookh">📚 ${esc(T(b.name))}</h2><div class="tgrid">${b.items.sort((x,y)=>x.num-y.num).map(t => `
     <a class="card tcard" href="#notes?t=${t.id}"><div class="tnum">${U('Topic','தலைப்பு')} ${t.num||''}${d[t.id]?' · ✔':''}</div><h3>${esc(t.short)}</h3>
     <p class="muted">${t.ns} ${U('sections','பிரிவுகள்')} · ${t.nf} ${U('facts','தகவல்கள்')} · ${t.nq} ${U('questions','வினாக்கள்')}${t.npyq?` · 📜 ${t.npyq} ${U('real TNPSC','உண்மை வினா')}`:''}</p></a>`).join('')}</div>`).join('');
}

async function page(box, id, tab, sec){
  const t = await topic(id); tab = tab || 'start';
  box.innerHTML = `<p><a href="#notes">← ${U('All chapters','அனைத்துப் பாடங்கள்')}</a></p>
   <div class="thead"><span class="ticon">📗</span><div><h1>${esc(t.short)}</h1><p class="muted">${esc(T(t.bookname))}${t.num?` · ${U('Topic','தலைப்பு')} ${t.num}`:''}</p></div></div>
   <div class="tabs">${TABS.filter(([k])=>k==='practice'?t.nq:k==='pyq'?t.npyq:(t[k]||'').length).map(([k,ic,en,ta])=>`<a class="${k===tab?'on':''}" href="#notes?t=${id}&v=${k}">${ic} ${U(en,ta)}</a>`).join('')}</div>
   <div id="nbody"></div>`;
  const b = $('#nbody'); const nav = (prev,next) => `<div class="nnav">${prev?`<a class="btn ghost" href="#notes?t=${id}&v=${prev}">← ${U('Back','முன்')}</a>`:'<span></span>'}${next?`<a class="btn" href="#notes?t=${id}&v=${next}">${U('Next','அடுத்து')} →</a>`:''}</div>`;
  const order = TABS.map(x=>x[0]).filter(k=>k==='practice'?t.nq:k==='pyq'?t.npyq:(t[k]||'').length); const i = order.indexOf(tab);
  const footer = nav(order[i-1], order[i+1]);
  if(tab==='learn'){
    b.innerHTML = `<div class="nlayout"><nav class="toc"><b>${U('In this chapter','இந்தப் பாடத்தில்')}</b>${t.toc.map(s=>`<a href="#notes?t=${id}&v=learn&s=${s.id}" data-s="${s.id}">${esc(s.title)}</a>`).join('')}</nav><article class="card notes">${t.learn}</article></div>` + footer;
    if(sec){ const el=document.getElementById(sec); if(el){ el.scrollIntoView({behavior:'smooth', block:'start'}); el.classList.add('flash'); } }
  } else if(tab==='memory'){
    const facts = t.facts.length ? `<h2>${U('Facts to remember','நினைவில் வைக்க வேண்டியவை')}</h2><input id="ff" class="wide" placeholder="${U('Filter facts…','தேடு…')}"><div class="tw"><table class="t nt" id="ft"><tr><th>${U('Item','உருப்படி')}</th><th>${U('Answer','விடை')}</th><th>${U('Note','குறிப்பு')}</th><th>p.</th></tr>${t.facts.map(f=>`<tr><td>${esc(f.item)}</td><td><b>${esc(f.answer)}</b></td><td>${esc(f.detail)}</td><td>${esc(f.page)}</td></tr>`).join('')}</table></div>` : '';
    b.innerHTML = `<article class="card notes">${t.memory}${facts}</article>` + footer;
    const ff=$('#ff'); if(ff) ff.oninput=()=>{ const v=ff.value.toLowerCase(); [...$('#ft').rows].slice(1).forEach(r=>r.hidden=!r.textContent.toLowerCase().includes(v)); };
  } else if(tab==='practice'||tab==='pyq'){
    const all = A.BANK.filter(q=>q.tp==='sn:'+id && (tab==='pyq' ? !!q.pyq : !q.pyq)).sort((a,b)=>(a.lvl||2)-(b.lvl||2));
    b.innerHTML = `<div class="card"><div class="seg" id="lv"><button data-l="0" class="on">${U('All','அனைத்தும்')} (${all.length})</button>${[1,2,3].map(l=>`<button data-l="${l}">${['','🟢 '+U('Easy','எளிது'),'🟡 '+U('Medium','நடுத்தரம்'),'🔴 '+U('Hard','கடினம்')][l]} (${all.filter(q=>q.lvl===l).length})</button>`).join('')}</div> <span class="muted" id="sc"></span></div><div id="ql"></div>` + footer;
    let right=0, tried=0;
    const show = l => { $('#ql').innerHTML=''; all.filter(q=>!l||q.lvl===l).forEach((q,n)=>{ const c=document.createElement('div'); c.className='card qcard'; c.innerHTML=(q.pyq?`<div class="pyqtag">📜 TNPSC ${esc(q.exam||'')} ${esc(q.pyq)}</div>`:'')+(q.sec?`<div class="muted small">§ ${esc(q.sec)}</div>`:'')+qHTML(q,n+1);
        c.querySelectorAll('.opt').forEach(x=>x.onclick=()=>{ if(c.dataset.done) return reveal(c,q,x.dataset.k); c.dataset.done=1; tried++; if(isRight(q,x.dataset.k)) right++; reveal(c,q,x.dataset.k); $('#sc').textContent=`✔ ${right}/${tried}`;
          if(tried===all.length){ const d=done(); d[id]=true; store.set('notes_done',d); } }); $('#ql').appendChild(c); }); };
    b.querySelectorAll('#lv button').forEach(x=>x.onclick=()=>{ b.querySelectorAll('#lv button').forEach(y=>y.classList.toggle('on',y===x)); show(+x.dataset.l); }); show(0);
  } else {
    b.innerHTML = `<article class="card notes ${tab}">${t[tab]||''}</article>` + footer;
  }
}

async function onRoute(){
  if(!location.hash.startsWith('#notes')) return;
  const q = new URLSearchParams(location.hash.split('?')[1]||''); const box=$('#notesBody');
  try{ q.get('t') ? await page(box, q.get('t'), q.get('v'), q.get('s')) : await home(box); }
  catch(e){ box.innerHTML='<p class="card">Could not load notes: '+esc(e)+'</p>'; }
}
window.NOTES = { refresh: onRoute };
addEventListener('hashchange', onRoute); document.addEventListener('bankready', onRoute);
if (A.BANK && A.BANK.length) onRoute();  // bank may already be loaded before this script ran
})();
