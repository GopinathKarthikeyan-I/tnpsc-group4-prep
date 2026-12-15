/* Ask-the-site chatbot.
   Always: BM25-style search over our own content (notes, facts, past papers, aptitude guide) — free, offline, instant.
   Optional: if the visitor saved a free Gemini key (PDF study page), Gemini writes a short answer ONLY from the top passages, with [n] citations. */
(function(){
const A = window.APP; const {$, esc, qHTML, reveal} = A;
const U = (en,ta) => A.lang==='ta' ? ta : en;
let DOCS=null, INV=null, DF=null, LEN=null, AVG=0, busy=false;
const TOK = s => (String(s).toLowerCase().match(/[\p{L}\p{M}\p{N}]+/gu)||[]).filter(w=>w.length>1);
const STOP = new Set('the a an of in on to is are was were and or for by with what which who whom when where why how does do did from at as be this that it its about give tell me explain பற்றி என்ன யார் எது எங்கு எப்போது ஏன் எப்படி ஆகும் உள்ள ஒரு மற்றும் கூறுக விளக்குக எத்தனை எவ்வளவு என்றால் எவை எந்த எந்தக் என்று உள்ளன இது அது much many'.split(' '));

async function load(){
  if(DOCS) return;
  DOCS = await fetch('assets/data/search.json').then(r=>r.json());
  INV = new Map(); DF = new Map(); LEN = [];
  DOCS.forEach((d,i)=>{ const toks = TOK(d.t+' '+d.t+' '+d.x); LEN[i]=toks.length; const tf=new Map(); toks.forEach(t=>tf.set(t,(tf.get(t)||0)+1));
    tf.forEach((c,t)=>{ if(!INV.has(t)) INV.set(t,[]); INV.get(t).push([i,c]); DF.set(t,(DF.get(t)||0)+1); }); });
  AVG = LEN.reduce((a,b)=>a+b,0)/LEN.length;
}
function search(q, n=6){
  const qt = [...new Set(TOK(q).filter(t=>!STOP.has(t)))]; if(!qt.length) return [];
  const N=DOCS.length, score=new Float64Array(N), hits=new Uint16Array(N);
  for(const t of qt){
    // exact token, plus prefix matches (Tamil words take many endings: புணர்ச்சி → புணர்ச்சியில்)
    const keys = INV.has(t) ? [t] : [];
    if(t.length>=3) for(const k of INV.keys()) if(k!==t && (k.startsWith(t) || (k.length>=4 && t.startsWith(k)))) keys.push(k);
    // one contribution per passage per query word: the best of its exact / prefix forms (rare words weigh more)
    const best = new Map(); const dfT = keys.reduce((m,k)=>m+DF.get(k),0);
    const idf = Math.log(1+(N-Math.min(N,dfT)+.5)/(Math.min(N,dfT)+.5));
    for(const k of keys){ const w = k===t?1:.8;
      for(const [i,c] of INV.get(k)){ const v = w*idf*(c*2.2)/(c+1.2*(.25+.75*LEN[i]/AVG)); if(v>(best.get(i)||0)) best.set(i,v); } }
    best.forEach((v,i)=>{ score[i]+=v; hits[i]++; });
  }
  const res=[]; for(let i=0;i<N;i++) if(score[i]>0) res.push([i, score[i]*(1+.5*(hits[i]-1))]);
  return res.sort((a,b)=>b[1]-a[1]).slice(0,n).map(([i,s])=>({...DOCS[i], score:s}));
}
const KIND = d => ({note:'📗 '+U('Study notes','குறிப்புகள்'), fact:'🧠 '+U('Fact','தகவல்'), q:'📜 '+U('Past paper','முந்தைய வினா'), sq:'✏️ '+U('Practice question','பயிற்சி வினா'), pyq:'📜 '+U('Real TNPSC (book)','உண்மை TNPSC வினா'), word:'🔤 '+U('Word list','சொல் பட்டியல்'), kural:'📜 '+U('Thirukkural','திருக்குறள்'), apt:'🧮 '+U('Aptitude guide','திறனறிவு')}[d.k]);
function snippet(text, q, len=260){
  const words = TOK(q).filter(t=>!STOP.has(t)); let pos=0;
  for(const w of words){ const p=text.toLowerCase().indexOf(w.slice(0,Math.max(3,w.length-2))); if(p>=0){ pos=Math.max(0,p-60); break; } }
  let s = esc(text.slice(pos, pos+len)) + (text.length>pos+len?'…':''); if(pos>0) s='…'+s;
  for(const w of words){ const stem=w.slice(0,Math.max(3,w.length-2)); if(stem.length>=3) s=s.replace(new RegExp(stem.replace(/[.*+?^${}()|[\]\\]/g,'\\$&'),'giu'), m=>`<mark>${m}</mark>`); }
  return s;
}
function resultCard(d, q, n){
  const open = (d.k==='q'||d.k==='sq'||d.k==='pyq') ? `<button class="linkbtn" data-q="${esc(d.id)}">${U('Open question','வினாவைத் திற')}</button>` : `<a href="${d.l}">${U('Open','திற')} →</a>`;
  return `<div class="cres"><div class="cmeta"><span class="cn">[${n}]</span> ${KIND(d)} · <b>${esc(d.t)}</b></div><div class="csnip">${snippet(d.x,q)}</div>${open}</div>`;
}

async function gemini(q, hits){
  let key=''; try{ key=localStorage.getItem('gemKey')||''; }catch(e){}
  if(!key) return null;
  const model = ($('#gemModel') && $('#gemModel').value) || 'gemini-2.5-flash';
  const ta = /[஀-௿]/.test(q);
  const ctx = hits.map((d,i)=>`[${i+1}] ${d.t}\n${d.x}`).join('\n\n');
  const prompt = `You are a friendly TNPSC Group 4 tutor for a study website. Answer the student's question using ONLY the numbered passages below, which come from the website. If the passages do not contain the answer, say clearly that the website does not cover it yet — do not use outside knowledge.
Answer in ${ta?'Tamil':'English (keep Tamil terms in Tamil script)'}. Be short and clear: 2–6 sentences or a few bullets, with one example if useful. Put the passage number in brackets after each fact, like [2].

Passages:
${ctx}

Question: ${q}`;
  const r = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${encodeURIComponent(model)}:generateContent?key=${encodeURIComponent(key)}`,
    {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify({contents:[{parts:[{text:prompt}]}], generationConfig:{temperature:.2, maxOutputTokens:700}})});
  const j = await r.json(); if(!r.ok) throw new Error(j.error?.message||r.status);
  return (j.candidates?.[0]?.content?.parts||[]).map(p=>p.text||'').join('');
}
function fmtAI(t){ return esc(t).replace(/\*\*(.+?)\*\*/g,'<b>$1</b>').replace(/^\s*[-*]\s+/gm,'• ').replace(/\[(\d+)\]/g,'<sup class="cite">[$1]</sup>').replace(/\n/g,'<br>'); }

function ui(){
  const w=document.createElement('div'); w.id='chat'; w.innerHTML=`
   <button id="chatBtn" aria-label="Ask">💬 <span>${U('Ask','கேள்')}</span></button>
   <div id="chatPanel" hidden><div class="chead2"><b>🦜 ${U('Ask the site','தளத்திடம் கேளுங்கள்')}</b><button id="chatX" aria-label="Close">✕</button></div>
    <div id="chatLog"></div>
    <form id="chatForm"><input id="chatIn" autocomplete="off" placeholder="${U('Ask in Tamil or English…','தமிழிலோ ஆங்கிலத்திலோ கேளுங்கள்…')}"><button class="btn">➤</button></form>
    <div class="cfootn" id="chatMode"></div></div>`;
  document.body.appendChild(w);
  const panel=$('#chatPanel'), log=$('#chatLog');
  const mode=()=>{ let k=''; try{k=localStorage.getItem('gemKey')||'';}catch(e){} $('#chatMode').innerHTML = k ? '✨ '+U('AI answers on (your Gemini key). Answers use only this site.','AI விடை இயக்கத்தில் (உங்கள் Gemini சாவி). இந்தத் தள உள்ளடக்கம் மட்டும்.') : '🔎 '+U('Search answers. For AI answers, save a free Gemini key in <a href="#pdf">PDF study</a>.','தேடல் விடைகள். AI விடைகளுக்கு <a href="#pdf">PDF படிப்பு</a> பக்கத்தில் இலவச Gemini சாவியைச் சேமிக்கவும்.'); };
  const add=(html,cls)=>{ const d=document.createElement('div'); d.className='msg '+cls; d.innerHTML=html; log.appendChild(d); log.scrollTop=log.scrollHeight; return d; };
  $('#chatBtn').onclick=async()=>{ panel.hidden=!panel.hidden; if(!panel.hidden){ mode(); $('#chatIn').focus(); if(!log.children.length){ add(U('Hi! Ask me anything from this site — a rule, a fact, a past question. Examples: <i>What is திரிதல் விகாரம்?</i> · <i>Who excavated Lothal?</i> · <i>CI − SI formula</i>','வணக்கம்! இந்தத் தளத்திலிருந்து எதையும் கேளுங்கள் — விதி, தகவல், முந்தைய வினா. எ.கா: <i>திரிதல் விகாரம் என்றால் என்ன?</i> · <i>லோத்தலை அகழ்ந்தவர் யார்?</i>'),'bot'); } load(); } };
  $('#chatX').onclick=()=>panel.hidden=true;
  log.addEventListener('click', e=>{ const b=e.target.closest('[data-q]'); if(!b) return; const q=A.BANK.find(x=>x.id===b.dataset.q); if(!q) return;
    const c=document.createElement('div'); c.className='card qcard mini'; c.innerHTML=qHTML(q); c.querySelectorAll('.opt').forEach(x=>x.onclick=()=>reveal(c,q,x.dataset.k)); b.replaceWith(c); });
  $('#chatForm').onsubmit=async e=>{ e.preventDefault(); const q=$('#chatIn').value.trim(); if(!q||busy) return; busy=true; $('#chatIn').value='';
    add(esc(q),'me'); const wait=add('…','bot');
    try{ await load(); const hits=search(q,6);
      if(!hits.length){ wait.innerHTML=U('I could not find that on the site yet. Try other words, or a key term in Tamil/English.','இதைத் தளத்தில் இன்னும் காணவில்லை. வேறு சொற்களில், அல்லது முக்கியச் சொல்லைத் தமிழில்/ஆங்கிலத்தில் முயலுங்கள்.'); busy=false; return; }
      let ai=null; try{ ai = await gemini(q, hits); }catch(err){ ai=null; wait.dataset.err=String(err.message||err); }
      const src = hits.slice(0, ai?6:3).map((d,i)=>resultCard(d,q,i+1)).join('');
      wait.innerHTML = (ai ? `<div class="aians">${fmtAI(ai)}</div><div class="srch">${U('Sources','ஆதாரங்கள்')}</div>` : (wait.dataset.err?`<div class="muted small">AI: ${esc(wait.dataset.err)} — ${U('showing search results','தேடல் முடிவுகள்')}</div>`:`<div class="muted small">${U('Best matches on the site:','தளத்தில் பொருந்தியவை:')}</div>`)) + src;
      log.scrollTop=log.scrollHeight;
    }catch(err){ wait.textContent='Error: '+(err.message||err); }
    busy=false; };
}
if(document.readyState!=='loading') ui(); else document.addEventListener('DOMContentLoaded', ui);
window.CHAT = { search: async (q)=>{ await load(); return search(q); } };
})();
