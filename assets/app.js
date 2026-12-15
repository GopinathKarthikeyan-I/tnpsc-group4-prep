/* TNPSC Group 4 Prep — static app. Data: assets/data/bank.json, stats.json */
(() => {
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const L = ['A','B','C','D'];
const UNITS = {
  A: {G:'இலக்கணம் · Grammar', W:'எழுதும் திறன் · Writing skill', V:'சொல்லகராதி · Vocabulary', T:'கலைச்சொற்கள் · Technical terms', R:'புரிந்துகொள்ளுதல் · Comprehension', P:'பழமொழி/மரபு/உவமை · Idioms', L:'இலக்கியம் & அறிஞர்கள் · Literature'},
  B: {S:'General Science', G:'Geography', H:'India History & INM', P:'Indian Polity', E:'Economy & TN Development', T:'TN History, Culture & Thirukkural', C:'Current Affairs', A:'Aptitude', R:'Reasoning'}
};
const unitName = (p,u) => (UNITS[p]||{})[u] || u;
const store = { get(k,d){ try{ return JSON.parse(localStorage.getItem(k)) ?? d }catch(e){ return d } }, set(k,v){ try{ localStorage.setItem(k, JSON.stringify(v)) }catch(e){} } };
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));

/* ---------- i18n (UI chrome) ---------- */
const TA = {tag:'முந்தைய வினாத்தாள் · போக்கு · மாதிரித் தேர்வு', n_home:'முகப்பு', n_syl:'பாடத்திட்டம்', n_tr:'போக்கு ஆய்வு', n_pr:'பயிற்சி', n_mock:'மாதிரித் தேர்வு', n_logic:'நீக்கும் முறை', n_apt:'திறனறிவு வழிகாட்டி', n_notes:'படிப்புக் குறிப்புகள்', n_kural:'திருக்குறள்', n_words:'சொல் பயிற்சி', n_pat:'வினா அமைப்பு', n_pdf:'PDF கற்றல்', n_books:'நூல்கள்', n_rev:'மீள்பார்வை',
 h1:'குரூப் 4 வெற்றி — TNPSC உண்மையில் கேட்பதைப் படியுங்கள்', lead:'விளக்கத்துடன் தீர்க்கப்பட்ட முந்தைய வினாத்தாள்கள், வினாவாரியான போக்கு ஆய்வு, OMR போலவே மதிப்பிடும் நேரக்கட்டுப்பாட்டு மாதிரித் தேர்வுகள்.',
 c1:'மாதிரித் தேர்வு தொடங்கு', c2:'போக்கைப் பார்', next:'அடுத்த தேர்வு — குரூப் 4', plan:'20 டிசம்பர் 2026-க்கு முன் 6 நாள் திட்டம்',
 s1:'பகுதி அ தமிழ் (100 வினா, 150 மதிப்பெண்) + பகுதி ஆ பொது அறிவு 75 & திறனறிவு 25 (150). ஒவ்வொரு வினாவுக்கும் 1.5; எதிர்மறை மதிப்பெண் இல்லை.',
 s2h:'பகுதி அ — நுழைவு வாயில்', s2:'பகுதி அ-வில் குறைந்தது 60/150 (40 வினா) பெறாவிட்டால் பகுதி ஆ மதிப்பிடப்படாது. மொத்தக் குறைந்தபட்சம் 90/300.',
 s3h:'எப்போதும் (E) நிரப்புக', s3:'ஒவ்வொரு வினாவிலும் (E) "விடை தெரியவில்லை". விடாமல் நிரப்பாவிட்டால் மதிப்பெண் குறைக்கப்படும்.'};
let lang = store.get('lang','en'); const EN = {};
$$('[data-i18n]').forEach(e => EN[e.dataset.i18n] = e.innerHTML);
function applyLang(){ $$('[data-i18n]').forEach(e => { const k=e.dataset.i18n; e.innerHTML = (lang==='ta' && TA[k]) ? TA[k] : EN[k]; }); $('#lang').textContent = lang==='ta' ? 'English' : 'தமிழ்'; document.documentElement.lang = lang; if (BANK.length) renderPractice(true); if (M) showQ(); if (window.LEARN) LEARN.refresh(); if (window.NOTES) NOTES.refresh(); if (window.TAMIL) TAMIL.refresh(); }
$('#lang').onclick = () => { lang = lang==='ta'?'en':'ta'; store.set('lang',lang); applyLang(); };

/* ---------- routing ---------- */
function route(){ const id=(location.hash||'#home').slice(1).split('?')[0]; const pg=document.getElementById(id)?id:'home';
  $$('.page').forEach(p=>p.classList.toggle('on',p.id===pg)); $$('#nav a').forEach(a=>a.classList.toggle('on',a.getAttribute('href')==='#'+pg)); window.scrollTo(0,0); }
addEventListener('hashchange', route);

/* ---------- countdown ---------- */
(function(){ const d=new Date('2026-12-20T09:30:00+05:30'), now=new Date(); const days=Math.ceil((d-now)/864e5);
  if(days>0){ $('#countdown').textContent = days+' days'; } else { const d2=new Date('2027-12-11T09:30:00+05:30'); $('#countdown').textContent=Math.ceil((d2-now)/864e5)+' days'; $('#examdate').textContent='Next: 11 Dec 2027 (tentative, TNPSC planner 2027)'; } })();

/* ---------- question rendering ---------- */
function qHTML(q, i, opts={}){
  const both = q.qt && lang==='ta' ? `<div class="q">${esc(q.qt)}</div><div class="qt">${esc(q.q)}</div>` : `<div class="q">${esc(q.q)}</div>${q.qt?`<div class="qt">${esc(q.qt)}</div>`:''}`;
  const meta = `<div class="meta"><span class="tag">${esc(q.src)}</span><span class="tag">Part ${q.part}</span><span class="tag">${esc(unitName(q.part,q.unit))}</span>${i!=null?`<span>#${i}</span>`:''}</div>`;
  const op = q.o.map((t,k)=>`<button class="opt" data-k="${L[k]}"><b>(${L[k]})</b>${esc(t)}${q.ot&&q.ot[k]!==t?`<span class="ot">${esc(q.ot[k])}</span>`:''}</button>`).join('');
  return meta + both + op + `<button class="opt" data-k="E"><b>(E)</b>${lang==='ta'?'விடை தெரியவில்லை':'Answer not known'}</button>`;
}
function reveal(card, q, chosen){
  card.querySelectorAll('.opt').forEach(b=>{ const k=b.dataset.k; b.disabled=true; if(okSet(q).includes(k)) b.classList.add('right'); else if(k===chosen) b.classList.add('wrong'); });
  const x=document.createElement('div'); x.className='exp';
  x.innerHTML = (q.a? `<b>${lang==='ta'?'விடை':'Answer'}: (${q.a})</b> ` : '<b>No single valid option.</b> ') + esc((lang==='ta'&&q.xt)||q.x||'')
    + (q.e ? `<div class="elim"><b>${lang==='ta'?'தவறானவற்றை நீக்கும் முறை':'How to eliminate'}:</b> ${esc((lang==='ta'&&q.et)||q.e)}</div>` : '')
    + (q.k ? `<div class="kbadge">${q.k==='official'?'✔ Verified with TNPSC final answer key':q.k==='all'?'✔ TNPSC awarded marks for all options (faulty question)':'✔ TNPSC accepted: '+q.k.slice(6).replace(/\//g,' or ')}</div>` : '')
    + (q.s ? `<div class="src">${lang==='ta'?'மூலம்':'Source'}: ${esc(q.s)}</div>` : '');
  card.appendChild(x);
}

/* ---------- practice ---------- */
let BANK=[], STATS={}, pShown=20;
function pFiltered(){ const s=$('#fSrc').value,p=$('#fPart').value,u=$('#fUnit').value; return BANK.filter(q=>(!s||q.src===s)&&(!p||q.part===p)&&(!u||(q.part+':'+q.unit)===u)); }
function fillUnits(){ const p=$('#fPart').value; const cur=$('#fUnit').value; let h='<option value="">All units</option>';
  for(const part of (p?[p]:['A','B'])) for(const [k,v] of Object.entries(UNITS[part])) h+=`<option value="${part}:${k}">${part} · ${v}</option>`;
  $('#fUnit').innerHTML=h; if([...$('#fUnit').options].some(o=>o.value===cur)) $('#fUnit').value=cur; }
function renderPractice(keep){ if(!keep) pShown=20; const list=pFiltered(); $('#fCount').textContent=list.length+' questions';
  $('#plist').innerHTML=''; list.slice(0,pShown).forEach((q,i)=>{ const c=document.createElement('div'); c.className='card qcard'; c.innerHTML=qHTML(q,i+1);
    c.querySelectorAll('.opt').forEach(b=>b.onclick=()=>reveal(c,q,b.dataset.k)); $('#plist').appendChild(c); });
  $('#pmore').hidden = pShown>=list.length; }
$('#pmore').onclick=()=>{ pShown+=20; renderPractice(true); };
['#fSrc','#fPart','#fUnit'].forEach(s=>$(s).onchange=()=>{ if(s==='#fPart') fillUnits(); renderPractice(); });

/* ---------- charts ---------- */
function bars(el, series, cats, label){
  const years=Object.keys(series); const max=Math.max(1,...years.flatMap(y=>cats.map(c=>series[y][c]||0)));
  el.innerHTML = `<div class="legend">${years.map(y=>`<span><i class="y${y}"></i>${y}</span>`).join('')}</div>` +
   cats.map(c=>`<div class="row"><div>${esc(label(c))}</div><div class="set">${years.map(y=>{const v=series[y][c]||0;return `<div class="b y${y}" style="width:${Math.max(3,v/max*100)}%">${v}</div>`}).join('')}</div></div>`).join('');
}

/* ---------- mock engine ---------- */
const SETS = () => {
  const by = f => BANK.filter(f);
  const years = [...new Set(BANK.map(q=>q.src).filter(s=>/^G4-\d{4}$/.test(s)))].sort().reverse();
  const list = [];
  for (const y of years) {
    const yr = y.slice(3);
    const qa = by(q=>q.src===y&&q.part==='A'), qb = by(q=>q.src===y&&q.part==='B');
    if (qa.length && qb.length) list.push({id:`${y}`, title:`Group 4 ${yr} — actual paper`, sub:'200 Q · 3 hours · full OMR scoring', qs:by(q=>q.src===y), min:180});
    if (qa.length) list.push({id:`${y}-a`, title:`${yr} Part A only (Tamil)`, sub:'100 Q · 90 min · checks the 60-mark gate', qs:qa, min:90});
    if (qb.length) list.push({id:`${y}-b`, title:`${yr} Part B only (GS + Aptitude)`, sub:'100 Q · 90 min', qs:qb, min:90});
  }
  const f1 = by(q=>q.src==='Fresh-1');
  list.push({id:'fresh1', title:'Fresh Set 1 — predicted topics', sub:`${f1.length} new Q · bilingual GS`, qs:f1, min:Math.round(f1.length*0.9)});
  list.push({id:'mix100', title:'Mixed mock — 100 random', sub:'50 Part A + 50 Part B from all years · 90 min', qs:null, mix:true, min:90});
  list.push({id:'apt', title:'Aptitude & Reasoning sprint', sub:'25 random aptitude/reasoning Q (past papers + Aptitude Guide) · 25 min', qs:shuffle(by(q=>q.part==='B'&&(q.unit==='A'||q.unit==='R')&&q.a)).slice(0,25), min:25});
  return list;
};
const okSet = q => q.k==='all' ? ['A','B','C','D'] : (q.k&&q.k.startsWith('multi:') ? q.k.slice(6).split('/') : [q.a]);
const isRight = (q,ans) => !!ans && ans!=='E' && okSet(q).includes(ans);
const shuffle = a => { a=[...a]; for(let i=a.length-1;i>0;i--){const j=Math.random()*(i+1)|0;[a[i],a[j]]=[a[j],a[i]]} return a; };
let M=null;
function renderSetup(){
  $('#mockCards').innerHTML = SETS().map(s=>`<div class="card"><h3>${esc(s.title)}</h3><p class="muted">${esc(s.sub)}</p><button class="btn" data-set="${s.id}">Start</button></div>`).join('');
  $$('#mockCards [data-set]').forEach(b=>b.onclick=()=>startMock(b.dataset.set));
  const h=store.get('history',[]); $('#hist').innerHTML = h.length? '<table class="t">'+h.slice(-10).reverse().map(r=>`<tr><td>${esc(r.when)} · ${esc(r.title)}</td><td>${r.score}/${r.max} (${r.pct}%)</td></tr>`).join('')+'</table>' : 'No attempts yet.';
}
function startMock(id){
  const s=SETS().find(x=>x.id===id); let qs = s.qs || [...shuffle(BANK.filter(q=>q.a&&q.part==='A')).slice(0,50), ...shuffle(BANK.filter(q=>q.a&&q.part==='B')).slice(0,50)];
  qs = qs.filter(q=>q.a||q.k==='all'); const min = s.min || qs.length;
  M={s, qs, ans:{}, i:0, end:Date.now()+min*60e3};
  $('#mockSetup').hidden=true; $('#mockResult').hidden=true; $('#mockRun').hidden=false; $('#mTitle').textContent=s.title;
  $('#mGrid').innerHTML = qs.map((_,i)=>`<button data-i="${i}">${i+1}</button>`).join('');
  $$('#mGrid button').forEach(b=>b.onclick=()=>{M.i=+b.dataset.i;showQ()});
  clearInterval(M.t); M.t=setInterval(tick,1000); tick(); showQ();
}
function tick(){ const r=Math.max(0,M.end-Date.now()); const h=r/36e5|0,m=(r%36e5)/6e4|0,s=(r%6e4)/1e3|0; $('#mTimer').textContent=`${h}:${String(m).padStart(2,'0')}:${String(s).padStart(2,'0')}`; if(r<=0) finish(); }
function showQ(){ const q=M.qs[M.i]; const c=$('#mQ'); c.innerHTML=qHTML(q,M.i+1);
  c.querySelectorAll('.opt').forEach(b=>{ if(M.ans[q.id]===b.dataset.k) b.classList.add('sel'); b.onclick=()=>{ M.ans[q.id]=b.dataset.k; showQ(); }; });
  $('#mProg').textContent=`${M.i+1} / ${M.qs.length} · answered ${Object.keys(M.ans).length}`;
  $$('#mGrid button').forEach((b,i)=>{ const a=M.ans[M.qs[i].id]; b.className=(a?(a==='E'?'e':'ans'):'')+(i===M.i?' cur':''); });
  $('#mPrev').disabled=M.i===0; $('#mNext').disabled=M.i===M.qs.length-1; }
$('#mPrev').onclick=()=>{M.i--;showQ()}; $('#mNext').onclick=()=>{M.i++;showQ()};
$('#mSkip').onclick=()=>{ M.ans[M.qs[M.i].id]=M.ans[M.qs[M.i].id]||'E'; if(M.i<M.qs.length-1) M.i++; showQ(); };
$('#mSubmit').onclick=()=>{ const un=M.qs.length-Object.keys(M.ans).length; if(un && !confirmInline(un)) return; finish(); };
function confirmInline(un){ const b=$('#mSubmit'); if(b.dataset.armed){ return true; } b.dataset.armed=1; b.textContent=`${un} unanswered — click again to submit`; setTimeout(()=>{delete b.dataset.armed;b.textContent='Submit'},4000); return false; }
function finish(){
  if(!M) return; clearInterval(M.t); const r={A:[0,0],B:[0,0]}, units={}; let unshaded=0;
  M.qs.forEach(q=>{ const a=M.ans[q.id]; if(!a) unshaded++; const ok=isRight(q,a); r[q.part][0]+=ok?1:0; r[q.part][1]++; const k=q.part+':'+q.unit; units[k]=units[k]||[0,0]; units[k][0]+=ok?1:0; units[k][1]++; });
  const marks = p => r[p][0]*1.5; const total=marks('A')+marks('B'); const max=M.qs.length*1.5; const pct=Math.round(total/max*100);
  const gate = r.A[1]===100 ? (marks('A')>=60) : null;
  let note=''; if(gate===false) note=`<p class="fail"><b>Part A ${marks('A')}/150 is below 60 — in the real exam Part B would not be evaluated.</b></p>`;
  if(gate===true) note=`<p class="pass">Part A ${marks('A')}/150 clears the 60-mark gate.</p>`;
  if(unshaded) note+=`<p class="fail">${unshaded} question(s) left without any bubble — in the real OMR shade (E) to avoid deduction.</p>`;
  const urows=Object.entries(units).sort((a,b)=>a[1][0]/a[1][1]-b[1][0]/b[1][1]).map(([k,[c,n]])=>{const [p,u]=k.split(':');return `<tr><td>${esc(unitName(p,u))}</td><td>${c}/${n} (${Math.round(c/n*100)}%)</td></tr>`}).join('');
  $('#mockRun').hidden=true; const R=$('#mockResult'); R.hidden=false;
  R.innerHTML=`<div class="card"><h3>${esc(M.s.title)}</h3><div class="score">${total} / ${max} <small class="muted">(${pct}%)</small></div>
    <p>Part A: ${r.A[0]}/${r.A[1]} correct · Part B: ${r.B[0]}/${r.B[1]} correct</p>${note}
    <button class="btn" id="again">Back to mock list</button> <button class="btn ghost" id="review">Review wrong answers</button></div>
    <div class="card"><h3>Unit-wise (weakest first)</h3><table class="t">${urows}</table></div><div id="rev"></div>`;
  const h=store.get('history',[]); h.push({when:new Date().toLocaleString(),title:M.s.title,score:total,max,pct}); store.set('history',h.slice(-50));
  const done=M; M=null;
  $('#again').onclick=()=>{ R.hidden=true; $('#mockSetup').hidden=false; renderSetup(); };
  $('#review').onclick=()=>{ const box=$('#rev'); box.innerHTML=''; done.qs.forEach((q,i)=>{ const a=done.ans[q.id]; if(isRight(q,a)) return; const c=document.createElement('div'); c.className='card qcard'; c.innerHTML=qHTML(q,i+1); box.appendChild(c); reveal(c,q,a); }); };
}


/* ---------- pattern generator ---------- */
let FACTS=[], PAT={};
const pick = (arr,n) => shuffle(arr).slice(0,n);
const uniqRight = rows => { const seen=new Set(); return rows.filter(r=>{ const k=String(r[1]); if(seen.has(k)) return false; seen.add(k); return true; }); };
const roman = ['(i)','(ii)','(iii)','(iv)'];
function permOpts(correct){ const set=new Set([correct.join(' ')]); let guard=0; while(set.size<4 && guard++<200){ set.add(shuffle(correct).join(' ')); } return shuffle([...set]); }
function mk(t, q, o, a, x, e){ return {id:'gen-'+Math.random().toString(36).slice(2,8), src:'Generated', part:t.part, unit:t.unit, q, o, a, x, e, s:'Fact table: '+t.en}; }
const GEN = {
  direct(t){ const rows=uniqRight(t.rows); const r=pick(rows,1)[0]; const others=pick(rows.filter(x=>x!==r),3).map(x=>String(x[1]));
    const o=shuffle([String(r[1]),...others]); const a='ABCD'[o.indexOf(String(r[1]))];
    return mk(t, `${t.ta} / ${t.en}: ${r[0]} — ?`, o, a, `${r[0]} → ${r[1]}`, `Recall the pair directly; the other three belong to ${others.length} other items in the same table.`); },
  match(t){ const rows=pick(uniqRight(t.rows),4); const rights=shuffle(rows.map(r=>r[1]));
    const code=rows.map(r=>rights.indexOf(r[1])+1); const o=permOpts(code); const a='ABCD'[o.indexOf(code.join(' '))];
    const q=`${t.ta} — பொருத்துக / Match: ` + rows.map((r,i)=>`(${'abcd'[i]}) ${r[0]}`).join(' ') + ' — ' + rights.map((v,i)=>`${i+1}. ${v}`).join(' ');
    const sure=rows[0]; const left=o.filter(s=>s.split(' ')[0]===String(code[0])).length;
    return mk(t, q, o, a, rows.map(r=>`${r[0]} – ${r[1]}`).join('; '), `Sure pair: ${sure[0]} – ${sure[1]} → (a) = ${code[0]} leaves ${left} option(s).`); },
  wrong(t){ const rows=pick(uniqRight(t.rows),4); const k=Math.floor(Math.random()*4); const swap=pick(uniqRight(t.rows).filter(r=>!rows.includes(r)),1)[0] || rows[(k+1)%4];
    const shown=rows.map((r,i)=> i===k ? [r[0],swap[1]] : r); const o=shown.map(r=>`${r[0]} – ${r[1]}`);
    return mk(t, `${t.ta} — தவறான இணை எது? / Which pair is incorrectly matched?`, o, 'ABCD'[k], `${rows[k][0]} actually goes with ${rows[k][1]}.`, 'Check each pair you are sure of; the planted error is a value from another row of the same table.'); },
  multi(t){ const rows=pick(uniqRight(t.rows),3); const falseIdx=new Set(pick([0,1,2],1+Math.floor(Math.random()*2)));
    const pool=uniqRight(t.rows).filter(r=>!rows.includes(r));
    const st=rows.map((r,i)=> falseIdx.has(i) ? `${r[0]} – ${pick(pool,1)[0][1]}` : `${r[0]} – ${r[1]}`);
    const trueSet=[0,1,2].filter(i=>!falseIdx.has(i)); const label=s=>s.length? s.map(i=>roman[i]).join(' and ')+' only' : 'None';
    const all=[[0],[1],[2],[0,1],[0,2],[1,2],[]]; const correct=label(trueSet);
    const o=shuffle([correct,...pick(all.map(label).filter(x=>x!==correct),3)]);
    return mk(t, `${t.ta} — சரியான கூற்றுகள் / Which statements are true? ` + st.map((s,i)=>`${roman[i]} ${s}`).join('  '), o, 'ABCD'[o.indexOf(correct)],
      rows.map(r=>`${r[0]} – ${r[1]}`).join('; '), 'Find one statement you know is false and delete every option containing it.'); },
  order(t){ if(t.kind!=='dated') return GEN.match(t); const rows=pick(t.rows,4); const sorted=[...rows].sort((p,q)=>p[1]-q[1]);
    const code=sorted.map(r=>rows.indexOf(r)+1); const o=permOpts(code); const a='ABCD'[o.indexOf(code.join(' '))];
    return mk(t, `${t.ta} — காலவரிசைப்படுத்துக / Arrange chronologically: ` + rows.map((r,i)=>`${i+1}. ${r[0]}`).join('  '), o, a,
      sorted.map(r=>`${r[0]} (${r[1]})`).join(' → '), `Anchor the earliest (${sorted[0][0]}) and the latest (${sorted[3][0]}); usually one option has both.`); },
};
function generate(){
  const tid=$('#gTable').value, fmt=$('#gFmt').value, n=+$('#gN').value; const out=[];
  for(let i=0;i<n;i++){ const t= tid ? FACTS.find(x=>x.id===tid) : pick(fmt==='order' ? FACTS.filter(x=>x.kind==='dated') : FACTS,1)[0];
    const fmts = t.kind==='dated' ? ['order','direct','match','multi'] : ['direct','match','wrong','multi'];
    const f = fmt==='mix' ? pick(fmts,1)[0] : (fmt==='order' && t.kind!=='dated' ? 'match' : fmt);
    out.push(GEN[f](t)); }
  $('#gOut').innerHTML=''; out.forEach((q,i)=>{ const c=document.createElement('div'); c.className='card qcard'; c.innerHTML=qHTML(q,i+1);
    c.querySelectorAll('.opt').forEach(b=>b.onclick=()=>reveal(c,q,b.dataset.k)); $('#gOut').appendChild(c); });
}
function renderPatterns(){
  const units=Object.keys(UNITS.B), F=['DIRECT','MULTI','AR','MATCH','ORDER','WRONG']; const B=PAT.B||{};
  $('#patTable').innerHTML='<table class="t"><tr><th>Unit</th>'+F.map(f=>`<th>${f}</th>`).join('')+'</tr>'+units.map(u=>`<tr><td>${esc(unitName('B',u))}</td>${F.map(f=>`<td>${(B[u]||{})[f]||''}</td>`).join('')}</tr>`).join('')+'</table>';
  $('#gTable').innerHTML='<option value="">All topics</option>'+FACTS.map(t=>`<option value="${t.id}">${esc(t.en)}</option>`).join('');
  $('#gGo').onclick=generate;
}
Promise.all([fetch('assets/data/facts.json').then(r=>r.json()), fetch('assets/data/patterns.json').then(r=>r.json())]).then(([f,p])=>{ FACTS=f; PAT=p; renderPatterns(); }).catch(()=>{});


/* ---------- PDF study assistant (pdf.js + Gemini, user's own key) ---------- */
const PDF = {file:null, b64:null, pages:[], lib:null};
const out = html => { $('#pdfOut').innerHTML = html; };
const busy = msg => out(`<div class="card"><p>⏳ ${esc(msg)}</p></div>`);
try{ const k=localStorage.getItem('gemKey'); if(k){ $('#gemKey').value=k; $('#gemRemember').checked=true; } }catch(e){}
function keySave(){ try{ if($('#gemRemember').checked) localStorage.setItem('gemKey',$('#gemKey').value.trim()); else localStorage.removeItem('gemKey'); }catch(e){} }
$('#gemRemember').onchange=keySave;
async function loadPdfJs(){
  if(PDF.lib) return PDF.lib;
  await new Promise((ok,bad)=>{ const s=document.createElement('script'); s.src='https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js'; s.onload=ok; s.onerror=bad; document.head.appendChild(s); });
  window.pdfjsLib.GlobalWorkerOptions.workerSrc='https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js';
  return PDF.lib=window.pdfjsLib;
}
$('#pdfFile').onchange = async e => {
  const f=e.target.files[0]; if(!f) return;
  if(f.size>18*1024*1024){ $('#pdfInfo').textContent='File is larger than 18 MB — please split it.'; return; }
  PDF.file=f; $('#pdfInfo').textContent=`Reading ${f.name}…`;
  const buf=await f.arrayBuffer(); const bytes=new Uint8Array(buf);
  let bin=''; for(let i=0;i<bytes.length;i+=0x8000) bin+=String.fromCharCode.apply(null, bytes.subarray(i,i+0x8000)); PDF.b64=btoa(bin);
  try{ const lib=await loadPdfJs(); const doc=await lib.getDocument({data:bytes.slice()}).promise; PDF.pages=[];
    for(let p=1;p<=doc.numPages;p++){ const tc=await (await doc.getPage(p)).getTextContent(); PDF.pages.push(tc.items.map(i=>i.str).join(' ')); }
    const chars=PDF.pages.join('').trim().length;
    $('#pdfInfo').textContent=`${f.name}: ${doc.numPages} pages, ${chars ? chars.toLocaleString()+' characters of text' : 'scanned (no text layer) — search won\'t work, but Gemini can read the scan'}.`;
  }catch(err){ PDF.pages=[]; $('#pdfInfo').textContent=`${f.name} loaded (text preview unavailable; Gemini can still read it).`; }
};
async function gemini(prompt, json){
  const key=$('#gemKey').value.trim(); if(!key) throw new Error('Paste your free Gemini API key first (step 2).');
  if(!PDF.b64) throw new Error('Upload a PDF first (step 1).');
  keySave();
  const body={contents:[{parts:[{inline_data:{mime_type:'application/pdf',data:PDF.b64}},{text:prompt}]}]};
  if(json) body.generationConfig={response_mime_type:'application/json'};
  const r=await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${encodeURIComponent($('#gemModel').value)}:generateContent?key=${encodeURIComponent(key)}`,
    {method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});
  const d=await r.json(); if(!r.ok) throw new Error(d.error?.message || ('HTTP '+r.status));
  return (d.candidates?.[0]?.content?.parts||[]).map(p=>p.text||'').join('');
}
const mdLite = s => esc(s).replace(/^### (.*)$/gm,'<h4>$1</h4>').replace(/^## (.*)$/gm,'<h3>$1</h3>').replace(/\*\*(.+?)\*\*/g,'<b>$1</b>').replace(/^[-*] (.*)$/gm,'• $1').replace(/\n/g,'<br>');
const pdfLang = () => $('#pdfLang').value;
async function run(label, fn){ try{ busy(label); await fn(); }catch(e){ out(`<div class="card warn"><b>Couldn't finish:</b> ${esc(e.message)}</div>`); } }
$('#pdfSum').onclick=()=>run('Summarising…', async()=>{
  const t=await gemini(`You are a TNPSC Group 4 tutor. Summarise this PDF in ${pdfLang()} for exam revision: a short overview, then key points as bullets, then important names, dates, numbers and terms likely to be asked. Do not invent facts that are not in the PDF.`);
  out(`<div class="card"><h3>Summary</h3>${mdLite(t)}</div>`); });
$('#pdfAskBtn').onclick=()=>run('Thinking…', async()=>{
  const q=$('#pdfAsk').value.trim(); if(!q) throw new Error('Type a question first.');
  const t=await gemini(`Answer in ${pdfLang()} using only this PDF. If the PDF does not contain the answer, say so clearly. Mention the page number where you found it.\n\nQuestion: ${q}`);
  out(`<div class="card"><h3>${esc(q)}</h3>${mdLite(t)}</div>`); });
$('#pdfQs').onclick=()=>run('Writing questions…', async()=>{
  const n=+$('#pdfQn').value;
  const t=await gemini(`Create ${n} TNPSC Group 4 style multiple-choice questions in ${pdfLang()} strictly from this PDF. Mix formats like the real exam: direct, multi-statement ("Which of the following are true: (i)… (ii)… (iii)…"), match-the-following (options as codes like "2 1 4 3"), Assertion–Reason and chronology. Exactly 4 options each, one correct. Return JSON array: [{"q":"question","o":["A","B","C","D"],"a":"A|B|C|D","x":"why correct (cite page)","e":"how to eliminate the wrong options"}]`, true);
  let qs; try{ qs=JSON.parse(t); }catch(e){ throw new Error('The model did not return valid questions — try again.'); }
  qs=qs.filter(q=>q && q.q && Array.isArray(q.o) && q.o.length===4 && 'ABCD'.includes(q.a));
  $('#pdfOut').innerHTML=`<div class="card"><h3>${qs.length} questions from ${esc(PDF.file.name)}</h3><p class="muted">AI-generated from your PDF — check doubtful answers against the page cited.</p></div>`;
  qs.forEach((q,i)=>{ q.src='Your PDF'; q.part='–'; q.unit=''; const c=document.createElement('div'); c.className='card qcard'; c.innerHTML=qHTML(q,i+1);
    c.querySelectorAll('.opt').forEach(b=>b.onclick=()=>reveal(c,q,b.dataset.k)); $('#pdfOut').appendChild(c); }); });
$('#pdfSearchBtn').onclick=()=>{
  const w=$('#pdfSearch').value.trim().toLowerCase(); if(!w) return;
  if(!PDF.pages.length) return out('<div class="card warn">No text layer to search (scanned PDF) — use the Gemini options instead.</div>');
  const hits=[]; PDF.pages.forEach((t,i)=>{ const L=t.toLowerCase(); let k=L.indexOf(w); while(k>=0 && hits.length<50){ hits.push(`<li><b>Page ${i+1}:</b> …${esc(t.slice(Math.max(0,k-80),k+w.length+80))}…</li>`); k=L.indexOf(w,k+w.length); } });
  out(`<div class="card"><h3>${hits.length} match(es) for "${esc(w)}"</h3><ul>${hits.join('')}</ul></div>`);
};
$('#gemModels').onclick=async()=>{ const key=$('#gemKey').value.trim(); if(!key) return out('<div class="card warn">Paste your key first.</div>');
  try{ const r=await fetch(`https://generativelanguage.googleapis.com/v1beta/models?key=${encodeURIComponent(key)}&pageSize=200`); const d=await r.json(); if(!r.ok) throw new Error(d.error?.message||r.status);
    const ms=(d.models||[]).filter(m=>(m.supportedGenerationMethods||[]).includes('generateContent')).map(m=>m.name.replace('models/','')).filter(n=>/gemini/.test(n));
    if(ms.length){ const cur=$('#gemModel').value; $('#gemModel').innerHTML=ms.map(m=>`<option${m===cur?' selected':''}>${esc(m)}</option>`).join(''); out(`<div class="card"><p>Loaded ${ms.length} models. Pick a "flash" model for the free tier.</p></div>`); }
  }catch(e){ out(`<div class="card warn">Couldn't list models: ${esc(e.message)}</div>`); } };

/* ---------- boot ---------- */
fetch('assets/data/manifest.json').then(r=>r.json()).then(m=>Promise.all([Promise.all(m.map(f=>fetch('assets/data/'+f).then(r=>r.json()))).then(x=>x.flat()), fetch('assets/data/stats.json').then(r=>r.json())])).then(([b,s])=>{
  BANK=b; STATS=s;
  const srcs=[...new Set(b.map(q=>q.src))]; $('#fSrc').innerHTML='<option value="">All sources</option>'+srcs.map(x=>`<option>${x}</option>`).join('');
  fillUnits(); renderPractice(); renderSetup();
  const norm = {}; for(const y in s.gs){ norm[y]={}; for(const k in s.gs[y]) norm[y][k]=Math.round(s.gs[y][k]/s.gs_n[y]*100); }
  bars($('#gsChart'), s.gs, ['T','E','P','H','S','G','C','A','R'], c=>unitName('B',c));
  const cats=[...new Set(Object.values(s.pa_mix).flatMap(o=>Object.keys(o)))];
  bars($('#paChart'), s.pa_mix, cats, c=>c);
  applyLang(); document.dispatchEvent(new Event('bankready'));
}).catch(e=>{ $('#plist').innerHTML='<p class="card">Could not load questions: '+esc(e)+'</p>'; });
route();
window.APP = { $, $$, esc, qHTML, reveal, isRight, store, shuffle, get lang(){return lang}, get BANK(){return BANK} };
})();
