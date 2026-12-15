/* Thirukkural (#kural) and Word drills (#words) — data from ChatGPT-made CSVs (assets/data/kural.json, words.json). */
(function(){
const A = window.APP; const {$, esc, store, shuffle} = A;
const U = (en,ta) => A.lang==='ta' ? ta : en;
let K=null, WD=null;
const loadK = async () => K || (K = await fetch('assets/data/kural.json').then(r=>r.json()));
const loadW = async () => WD || (WD = await fetch('assets/data/words.json').then(r=>r.json()));
const empty = (box, what) => box.innerHTML += `<div class="card">${U(`No ${what} added yet — they will appear here once imported from the study material.`,`இன்னும் ${what} சேர்க்கப்படவில்லை — கல்விப் பொருளிலிருந்து சேர்த்ததும் இங்கே தோன்றும்.`)}</div>`;

/* ---------- generic 10-question quiz ---------- */
function quiz(box, items, title, onDone){
  let n=0, right=0;
  const step=()=>{ const it=items[n];
    box.innerHTML=`<div class="card"><div class="qbar"><div id="tqf" style="width:${n/items.length*100}%"></div></div><div class="muted">${title} · ${n+1}/${items.length} · ✔ ${right}</div>
      <div class="cq">${it.q}</div><div class="copts">${it.o.map((o,i)=>`<button class="opt" data-i="${i}">${o}</button>`).join('')}</div><div id="tqx"></div></div>`;
    box.querySelectorAll('.opt').forEach(b=>b.onclick=()=>{ if(box.querySelector('.opt[disabled]')) return; const i=+b.dataset.i, ok=i===it.a; if(ok) right++;
      box.querySelectorAll('.opt').forEach((x,j)=>{ x.disabled=true; if(j===it.a) x.classList.add('right'); }); if(!ok) b.classList.add('wrong');
      $('#tqx').innerHTML=`<p>${ok?'✅ '+U('Correct!','சரி!'):'❌ '+U('Answer','விடை')+': <b>'+it.o[it.a]+'</b>'}</p>${it.x?`<p class="muted">${it.x}</p>`:''}<button class="btn" id="tqn">${n+1<items.length?U('Next →','அடுத்து →'):U('Finish','முடி')}</button>`;
      $('#tqn').onclick=()=>{ n++; n<items.length?step():done(); }; }); };
  const done=()=>{ box.innerHTML=`<div class="card result"><div class="bigstars">${right>=9?'🏆':right>=6?'👏':'💪'}</div><h2>${right}/${items.length}</h2><button class="btn" id="tqa">${U('Another round','மீண்டும்')}</button></div>`; $('#tqa').onclick=onDone; };
  step();
}
const pick3 = (pool, avoid) => shuffle(pool.filter(x=>x!==avoid)).slice(0,3);
const mcq = (q, right, wrongs, x) => { const o=shuffle([right,...wrongs]); return {q, o, a:o.indexOf(right), x}; };

/* ---------- Thirukkural ---------- */
const kCard = (k, open) => `<div class="card kural" id="k${k.n}"><div class="kmeta">${U('Kural','குறள்')} <b>${k.n}</b> · ${esc(k.adh)} (${k.an})${k.paal?` · ${esc(k.paal)}`:''}</div>
  <div class="klines">${esc(k.l1)}<br>${esc(k.l2)}</div>
  <details ${open?'open':''}><summary>${U('Meaning','பொருள்')}</summary>${k.mta?`<p>${esc(k.mta)}</p>`:''}${k.men?`<p class="muted">${esc(k.men)}</p>`:''}${k.kw?`<p class="small">🔑 ${esc(k.kw)}</p>`:''}</details></div>`;
function kQuiz(box){
  const ks=K; const items=shuffle(ks).slice(0,Math.min(10,ks.length)).map((k,i)=>{
    const t=i%3;
    if(t===0) return mcq(`${U('Complete the kural','குறளை நிறைவு செய்க')}:<br><b>${esc(k.l1)}</b> …`, esc(k.l2), pick3(ks.map(x=>esc(x.l2)), esc(k.l2)), `${U('Kural','குறள்')} ${k.n} · ${esc(k.adh)}`);
    if(t===1) return mcq(`${U('Which அதிகாரம் is this kural from?','இக்குறள் எந்த அதிகாரத்தைச் சேர்ந்தது?')}<br><b>${esc(k.l1)}<br>${esc(k.l2)}</b>`, esc(k.adh), pick3([...new Set(ks.map(x=>esc(x.adh)))], esc(k.adh)), `${U('Kural','குறள்')} ${k.n}`);
    return mcq(`${U('Which kural means','இப்பொருள் தரும் குறள் எது')}: “${esc(k.mta||k.men)}”`, esc(k.l1), pick3(ks.map(x=>esc(x.l1)), esc(k.l1)), `${U('Kural','குறள்')} ${k.n} · ${esc(k.adh)}`);
  });
  quiz(box, items, U('Thirukkural quiz','திருக்குறள் வினாடி வினா'), ()=>kQuiz(box));
}
async function kural(){
  const box=$('#kuralBody'); const p=new URLSearchParams(location.hash.split('?')[1]||'');
  box.innerHTML=`<h1>📜 ${U('Thirukkural','திருக்குறள்')}</h1><p class="lead">${U('TNPSC asks Thirukkural every year: complete the kural, which அதிகாரம், and the meaning.','TNPSC ஒவ்வோர் ஆண்டும் திருக்குறள் கேட்கும்: குறளை நிறைவு செய்க, எந்த அதிகாரம், பொருள்.')}</p>`;
  const ks=await loadK(); if(!ks.length) return empty(box, U('kurals','குறள்கள்'));
  const day=ks[Math.floor(Date.now()/864e5)%ks.length];
  const adh=[...new Map(ks.map(k=>[k.an,k.adh])).entries()].sort((a,b)=>a[0]-b[0]);
  box.innerHTML+=`<div class="kday"><div class="chead">☀️ ${U('Kural of the day','இன்றைய குறள்')}</div>${kCard(day,false)}</div>
   <div class="card kbar"><input id="kq" class="wide" placeholder="${U('Search by number, word or meaning…','எண், சொல் அல்லது பொருளால் தேடு…')}">
   <select id="ka"><option value="">${U('All அதிகாரங்கள்','அனைத்து அதிகாரங்களும்')} (${ks.length})</option>${adh.map(([n,a])=>`<option value="${n}">${n}. ${esc(a)}</option>`).join('')}</select>
   <button class="btn" id="kz">🏆 ${U('Quiz me','வினாடி வினா')}</button></div><div id="kl"></div>`;
  const draw=()=>{ const q=$('#kq').value.trim().toLowerCase(), a=$('#ka').value;
    const list=ks.filter(k=>(!a||k.an==a)&&(!q||String(k.n)===q||(k.l1+k.l2+k.mta+k.men+k.kw+k.adh).toLowerCase().includes(q)));
    $('#kl').innerHTML = list.slice(0,60).map(k=>kCard(k,false)).join('') + (list.length>60?`<p class="muted">${U('Showing 60 of','காட்டப்படுவது 60 /')} ${list.length}</p>`:'') || `<p class="muted">${U('No match.','பொருத்தம் இல்லை.')}</p>`; };
  $('#kq').oninput=draw; $('#ka').onchange=draw; $('#kz').onclick=()=>kQuiz($('#kl'));
  if(p.get('n')){ $('#kq').value=p.get('n'); } draw();
  if(p.get('n')){ const el=document.getElementById('k'+p.get('n')); if(el){ el.querySelector('details').open=true; el.scrollIntoView({block:'center'}); } }
}

/* ---------- Word drills ---------- */
const WT = {term:['Technical terms','கலைச்சொற்கள்'], synonym:['Synonyms','பொருள் / ஒருபொருட் சொற்கள்'], antonym:['Opposites','எதிர்ச்சொற்கள்'], oneletter:['One-letter words','ஓரெழுத்து ஒருமொழி'],
  marabu:['Traditional usage','மரபுச் சொற்கள்'], idiom:['Idioms','மரபுத்தொடர்கள்'], proverb:['Proverbs','பழமொழிகள்'], plural:['Singular–plural','ஒருமை–பன்மை'], sound:['Animal & object sounds','ஒலி மரபு'], other:['Other','பிற']};
const qText = (t,w) => ({term:U(`Tamil technical term for “${w}”?`,`“${w}” — தமிழ்க் கலைச்சொல்?`), synonym:U(`Meaning of “${w}”?`,`“${w}” — பொருள் தருக`), antonym:U(`Opposite of “${w}”?`,`“${w}” — எதிர்ச்சொல்?`),
  oneletter:U(`Meaning of the one-letter word “${w}”?`,`“${w}” — ஓரெழுத்து ஒருமொழியின் பொருள்?`), marabu:U(`Correct traditional usage for “${w}”?`,`“${w}” — மரபுச் சொல்?`), idiom:U(`Meaning of the idiom “${w}”?`,`“${w}” — மரபுத்தொடரின் பொருள்?`),
  proverb:U(`Meaning of the proverb “${w}”?`,`“${w}” — பழமொழி உணர்த்தும் பொருள்?`), plural:U(`Plural / pair of “${w}”?`,`“${w}” — ஒருமை/பன்மை?`), sound:U(`Sound made by “${w}”?`,`“${w}” — ஒலி மரபு?`)}[t] || `“${w}” → ?`);
async function words(){
  const box=$('#wordsBody'); const p=new URLSearchParams(location.hash.split('?')[1]||'');
  box.innerHTML=`<h1>🔤 ${U('Word drills','சொல் பயிற்சி')}</h1><p class="lead">${U('Vocabulary and technical-term questions jumped from about 15 to 54 in the 2025 paper. Flip the cards, then test yourself.','2025 தேர்வில் சொல்லகராதி, கலைச்சொல் வினாக்கள் சுமார் 15-இலிருந்து 54 ஆக உயர்ந்தன. அட்டைகளைத் திருப்பிப் பார்த்துப் பிறகு சோதியுங்கள்.')}</p>`;
  const ws=await loadW(); if(!ws.length) return empty(box, U('word lists','சொல் பட்டியல்கள்'));
  const types=[...new Set(ws.map(w=>w.type))]; let cur=p.get('t')&&types.includes(p.get('t'))?p.get('t'):types[0], mode='cards';
  box.innerHTML+=`<div class="tabs" id="wt">${types.map(t=>`<a href="#words?t=${t}" data-t="${t}" class="${t===cur?'on':''}">${U(...(WT[t]||[t,t]))} (${ws.filter(w=>w.type===t).length})</a>`).join('')}</div>
    <div class="card kbar"><div class="seg" id="wm"><button data-m="cards" class="on">🃏 ${U('Flashcards','அட்டைகள்')}</button><button data-m="list">📋 ${U('List','பட்டியல்')}</button><button data-m="quiz">🏆 ${U('Quiz','வினாடி வினா')}</button></div><input id="wq" placeholder="${U('Search…','தேடு…')}"></div><div id="wb"></div>`;
  const draw=()=>{ const all=ws.filter(w=>w.type===cur), q=$('#wq').value.trim().toLowerCase(); const list=all.filter(w=>!q||(w.word+w.answer+w.detail).toLowerCase().includes(q)); const b=$('#wb');
    if(mode==='list') b.innerHTML=`<div class="tw"><table class="t nt"><tr><th>${U('Word','சொல்')}</th><th>${U('Answer','விடை')}</th><th>${U('Note','குறிப்பு')}</th><th>p.</th></tr>${list.map(w=>`<tr><td>${esc(w.word)}</td><td><b>${esc(w.answer)}</b></td><td>${esc(w.detail)}</td><td>${esc(w.page)}</td></tr>`).join('')}</table></div>`;
    else if(mode==='cards'){ let i=0; const deck=q?list:shuffle(list); const known=store.get('words_known',{});
      const card=()=>{ const w=deck[i]; if(!w){ b.innerHTML=`<p class="muted">${U('No match.','பொருத்தம் இல்லை.')}</p>`; return; }
        b.innerHTML=`<div class="flip" id="fc"><div class="fside front">${esc(w.word)}<small>${U('tap to flip','திருப்பத் தொடு')}</small></div><div class="fside back"><b>${esc(w.answer)}</b>${w.detail?`<small>${esc(w.detail)}</small>`:''}</div></div>
          <div class="nnav"><button class="btn ghost" id="fp">←</button><span class="muted">${i+1}/${deck.length} · ✔ ${Object.keys(known).filter(k=>k.startsWith(cur+'|')).length}</span><button class="btn ghost" id="fk">✔ ${U('I know it','தெரியும்')}</button><button class="btn" id="fn">→</button></div>`;
        $('#fc').onclick=()=>$('#fc').classList.toggle('on'); $('#fp').onclick=()=>{ i=(i-1+deck.length)%deck.length; card(); }; $('#fn').onclick=()=>{ i=(i+1)%deck.length; card(); };
        $('#fk').onclick=()=>{ known[cur+'|'+w.word]=1; store.set('words_known',known); i=(i+1)%deck.length; card(); }; };
      card(); }
    else { if(all.length<4){ b.innerHTML=`<p class="muted">${U('Need at least 4 words for a quiz.','வினாடி வினாவுக்குக் குறைந்தது 4 சொற்கள் தேவை.')}</p>`; return; }
      const go=()=>quiz(b, shuffle(all).slice(0,Math.min(10,all.length)).map(w=>mcq(qText(cur, esc(w.word)), esc(w.answer), pick3([...new Set(all.map(x=>esc(x.answer)))], esc(w.answer)), esc(w.detail))), U(...(WT[cur]||[cur,cur])), go); go(); } };
  box.querySelectorAll('#wt a').forEach(a=>a.onclick=e=>{ e.preventDefault(); cur=a.dataset.t; box.querySelectorAll('#wt a').forEach(x=>x.classList.toggle('on',x===a)); history.replaceState(null,'','#words?t='+cur); draw(); });
  box.querySelectorAll('#wm button').forEach(x=>x.onclick=()=>{ mode=x.dataset.m; box.querySelectorAll('#wm button').forEach(y=>y.classList.toggle('on',y===x)); draw(); });
  $('#wq').oninput=draw; if(p.get('q')){ $('#wq').value=p.get('q'); mode='list'; box.querySelectorAll('#wm button').forEach(y=>y.classList.toggle('on',y.dataset.m==='list')); } draw();
}

async function onRoute(){ const h=location.hash;
  try{ if(h.startsWith('#kural')) await kural(); else if(h.startsWith('#words')) await words(); }
  catch(e){ (h.startsWith('#kural')?$('#kuralBody'):$('#wordsBody')).innerHTML='<p class="card">Could not load: '+esc(e)+'</p>'; } }
window.TAMIL={refresh:onRoute};
addEventListener('hashchange', onRoute); document.addEventListener('bankready', onRoute); if (A.BANK && A.BANK.length) onRoute();
})();
