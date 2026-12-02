/* Renders The Problem Shelf. The landing page has <body data-page="landing">;
   a type page has <body data-page="type" data-type="fermi">. All content comes from problems.js. */
(() => {
const {STRANDS, TYPES, CODES, CURRICULUM_URL, PROBLEMS} = window.SHELF;
const strandOf = id => STRANDS.find(s => s.id === id);
const yearsText = ys => {
  const a = Math.min(...ys), b = Math.max(...ys);
  return a === b ? `Year ${a}` : `Years ${a}–${b}`;
};
const $ = s => document.querySelector(s);
const page = document.body.dataset.page;

/* ---------- landing ---------- */
if (page === 'landing') {
  $('#tabs').innerHTML = STRANDS.map(s => `<span style="background:var(--${s.id})">${s.name}</span>`).join('');
  $('#types').innerHTML = TYPES.map(t => {
    const ps = PROBLEMS.filter(p => p.type === t.id);
    const tags = STRANDS.filter(s => ps.some(p => p.strand === s.id))
      .map(s => `<span class="tag" style="--c:var(--${s.id})">${s.name} · ${ps.filter(p => p.strand === s.id).length}</span>`).join('');
    return `<a class="type" href="${t.href}">
      <div class="top"><span class="mark" aria-hidden="true">${t.mark}</span><h2>${t.name}</h2></div>
      <div class="body"><p class="what">${t.blurb}</p>
        <div class="count">${tags}</div>
        <span class="go">${ps.length} problem${ps.length === 1 ? '' : 's'} · Open →</span></div></a>`;
  }).join('') + `<div class="type soon"><div class="top"><span class="mark" aria-hidden="true">+</span><h2>More types on the way</h2></div>
      <div class="body"><p class="what">New kinds of problem will be added here.</p></div></div>`;
  return;
}

/* ---------- type page ---------- */
const type = TYPES.find(t => t.id === document.body.dataset.type);
const mine = PROBLEMS.filter(p => p.type === type.id);
document.title = `${type.name} · The Problem Shelf`;
$('#title').textContent = type.name;
$('#blurb').textContent = type.blurb;

const params = new URLSearchParams(location.search);
const state = {strand: params.get('strand') || 'all', year: Number(params.get('year')) || 0};
if (state.strand !== 'all' && !strandOf(state.strand)) state.strand = 'all';

const allYears = [...new Set(mine.flatMap(p => p.years))].sort((a, b) => a - b);

function chips() {
  const pool = mine.filter(p => !state.year || p.years.includes(state.year));
  $('#strands').innerHTML = `<span class="lbl">Strand</span>` +
    `<button class="chip" data-strand="all" aria-pressed="${state.strand === 'all'}">All <span class="n">${pool.length}</span></button>` +
    STRANDS.map(s => {
      const n = pool.filter(p => p.strand === s.id).length;
      return `<button class="chip${n ? '' : ' empty'}" style="--c:var(--${s.id})" data-strand="${s.id}" aria-pressed="${state.strand === s.id}">${s.name} <span class="n">${n}</span></button>`;
    }).join('');
  $('#years').innerHTML = `<span class="lbl">Suits</span>` +
    `<button class="chip" data-year="0" aria-pressed="${!state.year}">Any year</button>` +
    allYears.map(y => `<button class="chip" data-year="${y}" aria-pressed="${state.year === y}">Year ${y}</button>`).join('');
}

function card(p) {
  const s = strandOf(p.strand);
  const li = xs => `<ul>${xs.map(x => `<li>${x}</li>`).join('')}</ul>`;
  const fig = p.figure ? `<figure class="fig">${p.figure.svg}<figcaption>${p.figure.caption}</figcaption></figure>` : '';
  const codes = p.codes.map(c => `<li><b>${c}</b><span>${CODES[c] || ''}</span></li>`).join('');
  const src = p.sources.map(x => `<p>${x.url ? `${x.text} <a href="${x.url}" target="_blank" rel="noopener">Link ↗</a>` : x.text}</p>`).join('');
  return `<article class="card" id="${p.id}" style="--c:var(--${s.id})">
    <div class="meta"><span class="tag">${s.name}</span><span class="yr">${yearsText(p.years)} · written for Year ${p.focus}</span><span class="cds">${p.codes.map(c => `<abbr title="${CODES[c] || ''}">${c}</abbr>`).join('')}</span></div>
    <h3>${p.title}</h3>
    <p class="q">${p.question}</p>${fig}
    <div class="acts"><button class="btn" data-show="${p.id}">Show to class</button><button class="btn" data-link="${p.id}">Copy link</button></div>
    <details><summary>${type.start}</summary><div class="dbody">${li(p.start)}</div></details>
    <details><summary>${type.extend}</summary><div class="dbody">${li(p.extend)}</div></details>
    <details><summary>Teacher notes</summary><div class="dbody">${p.notes}</div></details>
    <details><summary>Curriculum</summary><div class="dbody"><ul class="codes">${codes}</ul>
      <p class="src">Victorian Curriculum F–10 Version 2.0 Mathematics. <a href="${CURRICULUM_URL}" target="_blank" rel="noopener">VCAA curriculum ↗</a></p></div></details>
    <details><summary>Source</summary><div class="dbody src">${src}</div></details>
  </article>`;
}

function render() {
  chips();
  const shown = mine.filter(p => (state.strand === 'all' || p.strand === state.strand) && (!state.year || p.years.includes(state.year)));
  const sName = state.strand === 'all' ? '' : strandOf(state.strand).name + ' ';
  $('#list').innerHTML = shown.length ? shown.map(card).join('')
    : `<p class="empty-note">No ${sName}problems here ${state.year ? `for Year ${state.year} ` : ''}yet. More are on the way.</p>`;
  const q = new URLSearchParams();
  if (state.strand !== 'all') q.set('strand', state.strand);
  if (state.year) q.set('year', state.year);
  history.replaceState(null, '', location.pathname + (q.toString() ? '?' + q : '') + location.hash);
}

document.addEventListener('click', e => {
  const b = e.target.closest('button');
  if (!b) return;
  if (b.dataset.strand) { state.strand = b.dataset.strand; render(); }
  else if (b.dataset.year !== undefined) { state.year = Number(b.dataset.year); render(); }
  else if (b.dataset.show) show(b.dataset.show);
  else if (b.dataset.link) {
    const url = location.origin + location.pathname + '#' + b.dataset.link;
    const done = () => { b.textContent = 'Link copied'; setTimeout(() => b.textContent = 'Copy link', 1600); };
    try { navigator.clipboard.writeText(url).then(done, () => prompt('Copy this link:', url)); }
    catch { prompt('Copy this link:', url); }
  }
});

/* projector view */
const proj = $('#proj');
let lastFocus = null;
function show(id) {
  const p = mine.find(x => x.id === id), s = strandOf(p.strand);
  lastFocus = document.activeElement;
  proj.innerHTML = `<button class="x" id="projx">Close (Esc)</button>
    <span class="ptag">${type.name} · ${s.name}</span><h2>${p.title}</h2><p>${p.question}</p>
    ${p.figure ? `<figure class="fig">${p.figure.svg}<figcaption>${p.figure.caption}</figcaption></figure>` : ''}`;
  proj.classList.add('on');
  $('#projx').onclick = hide;
  $('#projx').focus();
}
function hide() { proj.classList.remove('on'); if (lastFocus) lastFocus.focus(); }
document.addEventListener('keydown', e => { if (e.key === 'Escape' && proj.classList.contains('on')) hide(); });

/* a shared link (#problem-id) shows that problem even if filters would hide it */
const target = mine.find(p => '#' + p.id === location.hash);
if (target) { state.strand = 'all'; state.year = 0; }
render();
if (target) {
  const el = document.getElementById(target.id);
  el.scrollIntoView();
  el.classList.add('flash');
  setTimeout(() => el.classList.remove('flash'), 2500);
}
})();
