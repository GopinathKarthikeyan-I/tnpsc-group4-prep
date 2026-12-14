/* Interactive lessons: one idea per card — story → guess → play → spot the rule → try → trap → boss.
   Uses window.APP (from app.js). Exposes window.LESSON. */
(function(){
const A = window.APP; const {$, esc, qHTML, reveal, isRight, store} = A;
const T = o => o==null ? '' : (typeof o==='string' ? o : (A.lang==='ta' ? (o.ta||o.en) : (o.en||o.ta)));
const U = (en,ta) => A.lang==='ta' ? ta : en;
const kili = (msg, mood='') => `<div class="kili ${mood}"><span class="bird" aria-hidden="true">🦜</span><div class="bubble">${msg}</div></div>`;
const done = () => store.get('apt_lessons', {});
const inr = v => (Math.round(v*100)/100).toLocaleString('en-IN');

/* ---------- read aloud ---------- */
function speak(html){
  if(!('speechSynthesis' in window)) return alert(U('Read-aloud is not supported in this browser.','இந்த உலாவியில் வாசித்துக் காட்டும் வசதி இல்லை.'));
  const d=document.createElement('div'); d.innerHTML=html; const text=d.innerText.replace(/[🦜💰🍵⚖️✅❌👏💪🎯🔥]/gu,'');
  speechSynthesis.cancel(); const u=new SpeechSynthesisUtterance(text); const want=A.lang==='ta'?'ta':'en';
  const v=speechSynthesis.getVoices().find(v=>v.lang.toLowerCase().startsWith(want+'-in'))||speechSynthesis.getVoices().find(v=>v.lang.toLowerCase().startsWith(want));
  if(!v && want==='ta'){ alert('இந்தச் சாதனத்தில் தமிழ்க் குரல் இல்லை. Settings → Text-to-speech-இல் தமிழைச் சேர்க்கலாம்.'); return; }
  if(v) u.voice=v; u.lang = want==='ta'?'ta-IN':'en-IN'; u.rate=.95; speechSynthesis.speak(u);
}
if('speechSynthesis' in window) speechSynthesis.getVoices();

/* ---------- widgets ---------- */
const W = {
 /* SI/CI coin tower: grey = principal, gold = interest on principal, orange = interest on interest */
 coins(el, p, onTouch){
  const P=p.P||1000, R=p.R||10; let N=p.N||1, mode=p.mode||'si';
  el.innerHTML = `<div class="wtop">${p.toggle?`<div class="seg"><button data-m="si">${U('Simple','தனிவட்டி')}</button><button data-m="ci">${U('Compound','கூட்டுவட்டி')}</button>${p.both?`<button data-m="both">${U('Both','இரண்டும்')}</button>`:''}</div>`:''}
    <label class="sl">${U('Years','ஆண்டுகள்')} <b id="wn">${N}</b><input type="range" id="wy" min="1" max="${p.max||5}" value="${N}"></label></div><div class="towers" id="tw"></div><div class="wnote" id="wt"></div>`;
  const draw=()=>{ const r=R/100; let html=''; const maxI=P*r*Math.pow(1+r,N-1), sc=130/maxI;
    const col=(m)=>{ let s='', bal=P, tot=0; for(let y=1;y<=N;y++){ const base=P*r, extra=m==='ci'?(bal-P)*r:0; tot+=base+extra; bal+=base+extra;
        s+=`<div class="yr"><div class="stack">${extra>0.001?`<i class="c ex" style="height:${Math.max(5,extra*sc)}px" title="${inr(extra)}"></i>`:''}<i class="c base" style="height:${base*sc}px"></i></div><small>${U('Y','ஆ')}${y}<br>₹${inr(base+extra)}</small></div>`; }
      return {s, tot}; };
    const ms = mode==='both'?['si','ci']:[mode];
    html = ms.map(m=>{ const c=col(m); return `<div class="tower"><div class="tname">${m==='si'?U('Simple','தனிவட்டி'):U('Compound','கூட்டுவட்டி')}</div><div class="yrs">${c.s}</div><div class="ttot">${U('Total interest','மொத்த வட்டி')}: <b>₹${inr(c.tot)}</b></div></div>`; }).join('');
    $('#tw').innerHTML=html; $('#wn').textContent=N;
    $('#wt').innerHTML = `<span class="lg"><i class="c base"></i>${U('interest on ₹'+inr(P),'₹'+inr(P)+'-க்கு வட்டி')}</span> ${mode!=='si'?`<span class="lg"><i class="c ex"></i>${U('interest on old interest','பழைய வட்டிக்கு வட்டி')}</span>`:''}`;
    el.querySelectorAll('[data-m]').forEach(b=>b.classList.toggle('on',b.dataset.m===mode)); };
  el.querySelector('#wy').oninput=e=>{ N=+e.target.value; draw(); onTouch(); };
  el.querySelectorAll('[data-m]').forEach(b=>b.onclick=()=>{ mode=b.dataset.m; draw(); onTouch(); });
  draw();
 },
 /* recipe: milk:water glasses */
 recipe(el, p, onTouch){
  const a=p.a||3, b=p.b||1; let k=p.k||1;
  el.innerHTML=`<label class="sl">${U('Batches','தொகுதிகள்')} <b id="wk">${k}</b><input type="range" id="wr" min="1" max="${p.max||6}" value="${k}"></label><div id="cups" class="cups"></div><div class="wnote" id="wt"></div>`;
  const draw=()=>{ $('#wk').textContent=k;
    $('#cups').innerHTML=`<div>${'🥛'.repeat(a*k)}</div><div>${'💧'.repeat(b*k)}</div>`;
    $('#wt').innerHTML=U(`Milk ${a*k} cups : water ${b*k} cups = <b>${a*k} : ${b*k}</b> = still <b>${a} : ${b}</b>. Total ${(a+b)*k} cups.`,`பால் ${a*k} : தண்ணீர் ${b*k} = <b>${a*k} : ${b*k}</b> = இன்னும் <b>${a} : ${b}</b>. மொத்தம் ${(a+b)*k} கப்.`); };
  el.querySelector('#wr').oninput=e=>{ k=+e.target.value; draw(); onTouch(); }; draw();
 },
 /* bar model: tap blocks to reveal value */
 bars(el, p, onTouch){
  const parts=p.parts, names=p.names||parts.map((_,i)=>String.fromCharCode(65+i)), tot=p.total, s=parts.reduce((x,y)=>x+y,0), unit=tot/s; let shown=false;
  const cols=['#d9825f','#3b82a0','#6a9f4b','#a35fb4'];
  el.innerHTML=`<div class="bm">${parts.map((n,i)=>`<div class="bmrow"><b>${names[i]}</b><div class="blocks">${Array.from({length:n},()=>`<span class="blk" style="background:${cols[i%4]}">?</span>`).join('')}</div><span class="bmval" data-i="${i}"></span></div>`).join('')}</div>
   <p class="wnote">${U(`Total = ${tot} · Blocks = ${parts.join(' + ')} = ${s}`,`மொத்தம் = ${tot} · கட்டங்கள் = ${parts.join(' + ')} = ${s}`)}</p>
   <button class="btn ghost sm" id="split">${U('Tap to split equally 👆','சமமாகப் பிரிக்கத் தொடு 👆')}</button>`;
  el.querySelector('#split').onclick=()=>{ if(shown) return; shown=true; el.querySelector('#split').hidden=true; el.querySelectorAll('.blk').forEach((b,i)=>setTimeout(()=>{ b.textContent=inr(unit); b.classList.add('pop'); },i*60));
    setTimeout(()=>{ el.querySelectorAll('.bmval').forEach(v=>v.innerHTML=`= <b>${inr(parts[+v.dataset.i]*unit)}</b>`);
      el.querySelector('.wnote').innerHTML += U(` → one block = ${tot} ÷ ${s} = <b>${inr(unit)}</b>`,` → ஒரு கட்டம் = ${tot} ÷ ${s} = <b>${inr(unit)}</b>`); onTouch(); }, s*60+100); };
 }
};

/* ---------- card renderer ---------- */
function renderCard(c, box, next){
  let tries=0, ok=false;
  const foot = `<div class="cfoot"><button class="btn speak" title="${U('Read aloud','வாசித்துக் காட்டு')}">🔊</button><div id="fb" class="fb"></div><button class="btn" id="cont" disabled>${U('Continue','தொடர்')} →</button></div>`;
  const enable = () => { const b=box.querySelector('#cont'); b.disabled=false; b.focus({preventScroll:true}); };
  const fb = (html, cls='') => { box.querySelector('#fb').innerHTML = html; box.querySelector('#fb').className='fb '+cls; };
  const head = c.type==='boss' ? '👑 '+U('Boss question — from a real TNPSC paper','இறுதிச் சவால் — உண்மையான TNPSC வினா')
     : {story:'📖 '+U('Story','கதை'), guess:'🤔 '+U('Guess first!','முதலில் ஊகியுங்கள்!'), play:'🎮 '+U('Play','விளையாடு'), rule:'💡 '+U('You found the rule','நீங்கள் கண்ட விதி'), input:'✏️ '+U('Your turn','உங்கள் முறை'), mcq:'✏️ '+U('Your turn','உங்கள் முறை'), trap:'⚠️ '+U('Spot the mistake','தவறைக் கண்டுபிடி')}[c.type]||'';
  let body='';
  if(c.art) body += `<div class="art">${c.art}</div>`;
  if(c.text) body += `<div class="ctext">${T(c.text)}</div>`;
  if(c.q) body += `<div class="cq">${T(c.q)}</div>`;
  if(c.widget) body += `<div class="widget" id="wg"></div>`;
  if(c.formula) body += `<div class="formula">${c.formula}</div>`;
  if(c.opts) body += `<div class="copts">${c.opts.map((o,i)=>`<button class="opt" data-i="${i}">${T(o)}</button>`).join('')}</div>`;
  if(c.type==='input') body += `<div class="cin"><input id="ans" inputmode="decimal" placeholder="${U('Type your answer','விடையை எழுதுங்கள்')}" autocomplete="off">${c.unit?`<span>${T(c.unit)}</span>`:''}<button class="btn" id="chk">${U('Check','சரிபார்')}</button></div>`;
  if(c.type==='boss') body += `<div id="bossq" class="card qcard"></div>`;
  box.innerHTML = `<div class="lcard ${c.type}"><div class="chead">${head}</div>${body}</div>${foot}`;
  box.querySelector('.speak').onclick = () => speak(box.querySelector('.lcard').innerHTML + (box.querySelector('#fb').innerHTML||''));
  box.querySelector('#cont').onclick = () => next(ok || tries===0);
  const explain = () => c.explain ? `<div class="cexp">${T(c.explain)}</div>` : '';

  if(c.widget) W[c.widget](box.querySelector('#wg'), c.wp||{}, ()=>{ if(!c.opts) enable(); });
  if(['story','rule'].includes(c.type) || (c.type==='play' && !c.opts && c.free)) enable();
  if(c.type==='guess') box.querySelectorAll('.copts .opt').forEach(b=>b.onclick=()=>{ if(!box.querySelector('#cont').disabled) return;
      const right = +b.dataset.i===c.a; b.classList.add(right?'right':'wrong'); box.querySelectorAll('.copts .opt')[c.a].classList.add('right');
      box.querySelectorAll('.copts .opt').forEach(x=>x.disabled=true);
      fb(kili((right?U('Great guess! 🎯 ','அருமையான ஊகம்! 🎯 '):U('Good try — most people guess that! ','நல்ல முயற்சி — பெரும்பாலானோர் அப்படித்தான் ஊகிப்பார்கள்! '))+T(c.reveal)), right?'ok':''); ok=true; enable(); });
  if(['mcq','trap','play'].includes(c.type) && c.opts) box.querySelectorAll('.copts .opt').forEach(b=>b.onclick=()=>{ if(ok) return; tries++;
      if(+b.dataset.i===c.a){ ok=true; b.classList.add('right'); box.querySelectorAll('.copts .opt').forEach(x=>x.disabled=true); fb(kili(U('Correct! 👏','சரி! 👏'))+explain(),'ok'); enable(); }
      else { b.classList.add('wrong','shake'); b.disabled=true;
        if(tries>=2){ box.querySelectorAll('.copts .opt')[c.a].classList.add('right'); box.querySelectorAll('.copts .opt').forEach(x=>x.disabled=true); fb(kili(U('Here is the answer — read why, then carry on. 💪','இதோ விடை — ஏன் என்று படித்துத் தொடருங்கள். 💪'))+explain(),'no'); enable(); }
        else fb(kili(`${U('Hint','குறிப்பு')}: ${T(c.hint)||U('Look at the picture again.','படத்தை மீண்டும் பாருங்கள்.')}`),'hint'); } });
  if(c.type==='input'){ const inp=box.querySelector('#ans');
    const check=()=>{ if(ok) return; const v=parseFloat(inp.value.replace(/[,₹\s]/g,'')); if(isNaN(v)) return; tries++;
      if(Math.abs(v-c.answer) < 0.011){ ok=true; inp.classList.add('right'); fb(kili(U('Spot on! 👏','மிகச் சரி! 👏'))+explain(),'ok'); enable(); }
      else if(tries>=2){ inp.classList.add('wrong'); fb(kili(U(`The answer is <b>${inr(c.answer)}</b>.`,`விடை <b>${inr(c.answer)}</b>.`))+explain(),'no'); ok=false; enable(); }
      else { inp.classList.add('shake'); setTimeout(()=>inp.classList.remove('shake'),400); fb(kili(`${U('Not yet','இன்னும் இல்லை')} — ${T(c.hint)}`),'hint'); } };
    box.querySelector('#chk').onclick=check; inp.onkeydown=e=>{ if(e.key==='Enter') check(); }; }
  if(c.type==='boss'){ const q=A.BANK.find(x=>x.id===c.id); const card=box.querySelector('#bossq');
    if(!q){ card.innerHTML='…'; enable(); return; }
    card.innerHTML=qHTML(q); card.querySelectorAll('.opt').forEach(b=>b.onclick=()=>{ ok=isRight(q,b.dataset.k); tries++; reveal(card,q,b.dataset.k);
      fb(kili(ok?U('Boss defeated! 👑 You can solve real exam questions now.','இறுதிச் சவால் வென்றீர்கள்! 👑 இனி உண்மையான தேர்வு வினாக்களைத் தீர்க்கலாம்.'):U('Close! Read the explanation above — you will get the next one.','அருகில் வந்துவிட்டீர்கள்! மேலே உள்ள விளக்கத்தைப் படியுங்கள்.'), ok?'party':''), ok?'ok':'no'); enable(); }); }
}

/* ---------- lesson path & player ---------- */
function renderPath(t, box){
  const d=done()[t.id]||[]; const n=t.lessons.length; const all=d.filter(Boolean).length;
  box.innerHTML = kili(U(`${n} short lessons, about 5 minutes each. Every screen asks you to <b>do</b> something — guess, slide, tap or type. Finish one to unlock the next.`,`${n} சிறு பாடங்கள், ஒவ்வொன்றும் சுமார் 5 நிமிடம். ஒவ்வொரு திரையிலும் நீங்கள் ஏதாவது <b>செய்வீர்கள்</b> — ஊகி, நகர்த்து, தொடு, எழுது. ஒன்றை முடித்தால் அடுத்தது திறக்கும்.`))
   + `<div class="path">${t.lessons.map((l,i)=>{ const st = d[i]?'done':(i===0||d[i-1])?'open':'locked';
      return `<a class="pnode ${st}" ${st!=='locked'?`href="#learn?t=${t.id}&v=lesson&l=${i}"`:''}><span class="pdot">${st==='done'?'✔':st==='locked'?'🔒':i+1}</span><span><b>${T(l.title)}</b><small>${T(l.sub)}</small></span><span class="pic">${l.icon||''}</span></a>`; }).join('')}</div>`
   + (all===n?kili(U('All lessons done! Now try the 🏆 Quiz for stars, and keep the 📌 Cheat sheet for revision.','எல்லாப் பாடங்களும் முடிந்தன! இப்போது 🏆 வினாடி வினாவில் நட்சத்திரம் பெறுங்கள்; 📌 சுருக்கக் குறிப்பை மீள்பார்வைக்கு வைத்துக்கொள்ளுங்கள்.'),'party'):'');
}
function playLesson(t, li, box){
  const L=t.lessons[li]; if(!L) return renderPath(t, box); let k=0, firstTry=0;
  box.innerHTML = `<div class="player"><div class="ptop"><a href="#learn?t=${t.id}&v=lessons" class="pclose" title="${U('Back to lessons','பாடங்களுக்குத் திரும்பு')}">✕</a><div class="pbar"><div id="pfill"></div></div><span id="pcount" class="muted"></span></div><h2 class="ptitle">${L.icon||''} ${T(L.title)}</h2><div id="pcard"></div></div>`;
  const step = () => { $('#pfill').style.width = (k/L.cards.length*100)+'%'; $('#pcount').textContent = `${k+1}/${L.cards.length}`;
    renderCard(L.cards[k], $('#pcard'), (good)=>{ if(good) firstTry++; k++; window.speechSynthesis?.cancel(); k<L.cards.length ? step() : finish(); }); window.scrollTo({top:0,behavior:'smooth'}); };
  const finish = () => { const d=done(); (d[t.id]=d[t.id]||[])[li]=true; store.set('apt_lessons',d);
    const p=store.get('apt',{}); p[t.id]=p[t.id]||{stars:0,xp:0,best:0}; p[t.id].xp=(p[t.id].xp||0)+10+firstTry*2; store.set('apt',p);
    $('#pfill').style.width='100%'; $('#pcount').textContent='';
    const nxt = t.lessons[li+1];
    $('#pcard').innerHTML = `<div class="lcard result"><div class="bigstars">🎉</div><h2>${U('Lesson complete!','பாடம் முடிந்தது!')}</h2><p>+${10+firstTry*2} XP</p>
      ${kili(T(L.recap), 'party')}
      <div class="cta">${nxt?`<a class="btn" href="#learn?t=${t.id}&v=lesson&l=${li+1}">${U('Next lesson','அடுத்த பாடம்')}: ${T(nxt.title)} →</a>`:`<a class="btn" href="#learn?t=${t.id}&v=quiz">🏆 ${U('Take the quiz','வினாடி வினா')}</a>`}<a class="btn ghost" href="#learn?t=${t.id}&v=lessons">${U('Lesson path','பாடப் பாதை')}</a></div></div>`;
    if(window.LEARN && LEARN.confetti) LEARN.confetti(); };
  step();
}
window.LESSON = { path: renderPath, play: playLesson };
})();
