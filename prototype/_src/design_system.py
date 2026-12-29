# Design system, one per company (DES-6, LOJ-170).
# The super admin adds the company website on the invitation; lojo reads it straight away.
# The admin approves it on their first sign-in (auth.html?s=brand) and edits it later in Settings → Design system.
# The Help Center and the wiki's Article and FAQ views use it once approved.

# What lojo found on the invited company's website. Also written to assets/lojo-ds-seed.js for auth.html
DS_DATA = r"""
const DS_LOGO = __OSLO_LOGO__;
const DS_SEED = { site: 'osloinsurance.pet', name: 'Oslo Pet Insurance', short: 'Oslo', nPages: 18,
  colors: { primary: ['#ED1752', 'The logo and links'], accent: ['#368A96', 'Teal gradients on the plan cards'], text: ['#003D4D', 'Headings and body text'], bg: ['#FFFFFF', 'Page background'], button: ['#ED1752', 'The “Get a quote” buttons'], buttonText: ['#FFFFFF', 'Words on the “Get a quote” buttons'] },
  head: ['serif', 'Crimson Pro'], body: ['sans', 'Inter'], corners: ['round', 'Buttons and cards are pill-shaped'],
  tone: ['Warm', 'Reassuring', 'Plain'], we: 'Talks to “pet parents” as “we” and “you”, friendly and simple',
  says: [['Insurance that supports your life every step of the way.', 'Home'], ['Most claims close in 3 working days.', 'Home'], ['Any question. We got you covered.', 'FAQ']], avoid: ['Legal wording outside the policy pages', 'Long paragraphs'], topics: ['Plans and cover', 'Claims', 'Vets', 'Payments'],
  overview: 'Pet insurance for dogs and cats. We help pet parents pick the right cover and get claims paid fast, in plain words.',
  values: ['Pets first', 'Plain words', 'Fast claims'],
  rules: ['Never promise that a claim will be paid. Say what the policy covers.', 'Say “pet parent”, not “owner” or “policyholder”.', 'Keep paragraphs short: three sentences at most.'],
  rulesSug: ['Mention the in-house vet when a question is about health.', 'Give claim times in working days.', 'Keep legal wording on the policy pages.'] };
// rules every brand starts with; the Help Center chat and answer drafts follow them
const DS_RULES0 = [['read', 'Text is always easy to read: at least 4.5:1 contrast.', true], ['brand', 'Use our colours and fonts before anything new.'], ['logo', 'Never stretch, recolour or crop our logo.']];
const DS_SHADOW = { none: 'none', sm: '0 1px 2px rgba(16,24,40,.06),0 1px 3px rgba(16,24,40,.08)', md: '0 4px 12px -2px rgba(16,24,40,.1),0 2px 4px rgba(16,24,40,.06)', lg: '0 16px 32px -8px rgba(16,24,40,.18),0 4px 8px rgba(16,24,40,.06)' };
// the FAQ as the website shows it: one component for the Help Center, the wiki and the preview
const DS_FAQ0 = { style: 'filled', icon: 'chevron' };
const DS_FAQ_ST = [['lines', 'Lines', 'A line between questions'], ['boxes', 'Boxes', 'Each question in a box'], ['filled', 'Filled', 'Each question on a tint']];
const DS_FAQ_IC = [['chevron', 'Chevron'], ['plus', 'Plus']];
function dsFaqCls(d) { const f = (d && d.faq) || DS_FAQ0; return 'dsfaq dsfaq--' + f.style + ' dsfaq--' + f.icon; }
const DS_SPACE = [4, 8, 16, 24, 32, 48, 64];
const DS_RADII = { none: 0, md: 16, lg: 24, xl: 32, full: 50 };
// the Help Center keeps three looks; a radius maps to the nearest one
const dsCornerOf = (px) => px <= 6 ? 'square' : px <= 18 ? 'soft' : 'round';
const DS_VALUES = ['Honest', 'Caring', 'Quick', 'Expert', 'Local', 'Simple'];
const DS_COL = [['primary', 'Main', 'Links, icons and tints'], ['accent', 'Accent', 'Highlights and badges'], ['text', 'Text', 'Headings and body text'], ['bg', 'Background', 'Behind the page'], ['button', 'Buttons', 'Button background'], ['buttonText', 'Button text', 'Words on buttons']];
const DS_FONT = { serif: "Georgia,'Times New Roman',serif", sans: "Geist,system-ui,sans-serif" };
const DS_RAD = { square: '4px', soft: '10px', round: '20px' };
// the fonts found on the website are used by name (with a serif or sans fallback) once lojo can load them
const DS_GF = ['Crimson Pro', 'Inter', 'Outfit', 'Poppins', 'Lora', 'Merriweather', 'Playfair Display', 'DM Sans', 'Manrope', 'Nunito', 'Roboto', 'Open Sans', 'Lato', 'Montserrat', 'Source Serif 4'];
function dsFam(d, which) { const pick = d[which + 'Fam']; if (pick) return "'" + pick + "'," + DS_FONT[d[which]];
  const st = d[which], found = d[which + 'Found'], same = st === d[which + 'Orig'];
  return (same && found && DS_GF.includes(found) ? "'" + found + "'," : '') + DS_FONT[st]; }
function dsLoadFonts(d) { if (!d || typeof document === 'undefined') return; const fam = ['head', 'body'].map(k => d[k + 'Fam'] || (d[k] === d[k + 'Orig'] ? d[k + 'Found'] : null)).filter(f => f && DS_GF.includes(f));
  const id = 'dsgf-' + fam.join('-').replace(/\W+/g, ''); if (!fam.length || document.getElementById(id)) return;
  const l = document.createElement('link'); l.id = id; l.rel = 'stylesheet'; l.href = 'https://fonts.googleapis.com/css2?' + fam.map(f => 'family=' + f.replace(/ /g, '+') + ':wght@400;500;600;700').join('&') + '&display=swap'; document.head.appendChild(l); }
const DS_TONES = ['Warm', 'Plain', 'Reassuring', 'Expert', 'Formal', 'Playful', 'Bold'];
"""

DS_LOGIC = r"""
// ---------- Design system: one per company, read from its website, approved by the Admin
// a site lojo has no seed for still gets a believable result: colours come from its name
function dsGuess(site) {
  let h = 0; for (const c of site) h = (h * 31 + c.charCodeAt(0)) % 360;
  const hx = (l, s) => { const a = s * Math.min(l, 1 - l), f = (n) => { const k = (n + h / 30) % 12, c = l - a * Math.max(-1, Math.min(k - 3, 9 - k, 1)); return Math.round(c * 255).toString(16).padStart(2, '0'); }; return '#' + f(0) + f(8) + f(4); };
  const nm = site.replace(/^www\./, '').split('.')[0], name = nm.charAt(0).toUpperCase() + nm.slice(1);
  return { site, name, short: name, nPages: 9,
    colors: { primary: [hx(.36, .55), 'Links'], accent: [hx(.7, .7), 'Highlights'], text: ['#1E2328', 'Body text'], bg: ['#F7F8F8', 'Page background'], button: [hx(.36, .55), 'Buttons'], buttonText: ['#FFFFFF', 'Words on buttons'] },
    head: ['sans', 'Poppins'], body: ['sans', 'Inter'], corners: ['soft', 'Buttons have slightly rounded corners'],
    tone: ['Plain', 'Warm'], we: 'Speaks as “we” to “you”', says: [['Get in touch and we’ll get back to you within a day.', 'Contact']], avoid: ['Long paragraphs'], logoTxt: name };
}
const dsToday = () => new Date().toLocaleDateString('en-GB', { day: 'numeric', month: 'short' });
const DS_CURTAIN = /(^|\.)(kurtains|drapewell)\.|curtain|drape|blind/i;
const dsIsCurtain = (d) => !!d && (d.kind === 'curtains' || DS_CURTAIN.test(d.site || ''));
const dsSeedFor = (site) => site === DS_SEED.site ? DS_SEED : dsGuess(site);
function dsFrom(site) {
  if (DS_CURTAIN.test(site) && typeof dsDrapewell === 'function' && !dsFrom.inDw) { dsFrom.inDw = true; try { const d = dsDrapewell(); d.site = site; d.status = 'review'; delete d.okAt; d.sources = [{ k: 'web', name: site, n: d.nPages, at: dsToday(), extra: [] }]; return d; } finally { dsFrom.inDw = false; } }
  const s = JSON.parse(JSON.stringify(dsSeedFor(site))), svg = site === DS_SEED.site ? DS_LOGO : '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 36"><rect x="2" y="6" width="24" height="24" rx="6" fill="' + s.colors.primary[0] + '"/><text x="34" y="25" font-family="Arial,sans-serif" font-size="19" font-weight="700" fill="#1E2328">' + s.logoTxt + '</text></svg>';
  return { status: 'review', site: s.site, name: s.name, short: s.short, nPages: s.nPages, at: dsToday(), logo: 'data:image/svg+xml,' + encodeURIComponent(svg), logoFrom: 'Site header',
    colors: Object.fromEntries(Object.entries(s.colors).map(([k, v]) => [k, { v: v[0], from: v[1], orig: v[0] }])),
    head: s.head[0], headFound: s.head[1], headOrig: s.head[0], body: s.body[0], bodyFound: s.body[1], bodyOrig: s.body[0], corners: s.corners[0], cornersOrig: s.corners[0], cornersFrom: s.corners[1],
    tone: s.tone.slice(), toneOrig: s.tone.slice(), we: s.we, says: s.says, avoid: s.avoid, topics: s.topics || ['Getting started', 'Your account', 'Payments', 'Contact'],
    sources: [{ k: 'web', name: s.site, n: s.nPages, at: dsToday(), extra: [] }] };
}
// where the design system came from: the website, a Figma file, a theme file or a brand guide (PDF)
const DS_KIT_URL = 'https://www.figma.com/design/LSJcPkME35cptpLUjeo0cN';
const DS_SRC = { web: 'Website', figma: 'Figma file', file: 'Theme file', pdf: 'Brand guide' };
// a theme file (assets/lojo-theme-sample.json) filled in by the company
function dsFromTheme(j, site) {
  if (!j || typeof j !== 'object' || !j.color || typeof j.color !== 'object') return { err: 'This file has no “color” section. Start from the sample file.' };
  const HEX = /^#[0-9a-f]{6}$/i, M = { primary: 'primary', accent: 'accent', text: 'text', background: 'bg', button: 'button', 'button-text': 'buttonText' };
  const bad = Object.keys(M).filter(k => j.color[k] != null && !HEX.test(String(j.color[k])));
  if (bad.length) return { err: 'Check ' + bad.map(k => 'color.' + k).join(', ') + ': use a 6-digit code like #2F6B4F.' };
  if (!j.color.primary) return { err: 'Add color.primary, your main colour.' };
  site = String(j.website || site || 'yourcompany.com').replace(/^https?:\/\//, '').replace(/\/.*$/, '').toLowerCase();
  const d = dsFrom(site);
  Object.entries(M).forEach(([k, m]) => { if (j.color[k]) { d.colors[m].v = d.colors[m].orig = String(j.color[k]).toLowerCase(); d.colors[m].from = 'Theme file'; } });
  if (!j.color.button) { d.colors.button.v = d.colors.button.orig = d.colors.primary.v; }
  const sty = (f) => f.style === 'serif' || f.style === 'sans' ? f.style : /georgia|times|crimson|playfair|merriweather|lora|garamond|serif/i.test(f.family || '') && !/sans/i.test(f.family || '') ? 'serif' : 'sans';
  const fo = j.font || {};
  if (fo.heading) { d.head = d.headOrig = sty(fo.heading); d.headFound = fo.heading.family || d.headFound; }
  if (fo.body) { d.body = d.bodyOrig = sty(fo.body); d.bodyFound = fo.body.family || d.bodyFound; }
  const r = j.radius; if (r != null) { d.corners = d.cornersOrig = typeof r === 'number' ? (r <= 5 ? 'square' : r <= 14 ? 'soft' : 'round') : DS_RAD[r] ? r : d.corners; d.cornersFrom = 'Theme file'; }
  if (j.name) { d.name = d.short = String(j.name); }
  const v = j.voice || {}, tone = (v.tone || []).filter(t => DS_TONES.includes(t));
  if (tone.length) { d.tone = tone; d.toneOrig = tone.slice(); }
  if (v.we) d.we = String(v.we);
  if (Array.isArray(v.says) && v.says.length) d.says = v.says.map(x => [String(x), 'Theme file']);
  if (Array.isArray(v.avoid)) d.avoid = v.avoid.map(String);
  return { d };
}
// the company the signed-in Admin belongs to; its website came with the invitation
const dsCo = () => (ST.companies || []).find(c => c.id === 'c1') || { site: DS_SEED.site };
ST.ds = ST.ds && ST.ds.co !== undefined && !(ST.ds.co && ST.ds.co.site === 'oslopet.com') ? ST.ds : { co: null };
if (ST.ds.co === null && (dsCo().site || DS_SEED.site)) ST.ds.co = dsFrom(dsCo().site || DS_SEED.site);
// what the Admin decided on the first-sign-in step (auth.html?s=brand)
try { const a = JSON.parse(sessionStorage.getItem('lojo-ds-first'));
  if (a && ST.ds.co) { const d = ST.ds.co; if (a.colors) Object.keys(a.colors).forEach(k => { d.colors[k].v = a.colors[k]; }); ['head', 'corners'].forEach(k => { if (a[k]) d[k] = a[k]; });
    if (a.ok) { d.status = 'ok'; d.okAt = dsToday(); d.by = a.by || 'you'; } d.seenFirst = true; if (a.check) d.firstCheck = a.check; }
  sessionStorage.removeItem('lojo-ds-first'); } catch (e) {}
if (ST.ds.co && !ST.ds.co.colors.button) { const p = ST.ds.co.colors.primary.v; ST.ds.co.colors.button = { v: p, from: 'Buttons on your site', orig: p }; ST.ds.co.colors.buttonText = { v: '#ffffff', from: 'Words on buttons', orig: '#ffffff' }; }
if (ST.ds.co && !ST.ds.co.sources) ST.ds.co.sources = [{ k: 'web', name: ST.ds.co.site, n: ST.ds.co.nPages, at: ST.ds.co.at, extra: [] }];
// newer parts of a brand: overview, core values, rules, shadow, font names and weights
function dsUp(d) {
  if (!d) return d; const sd = d.site === DS_SEED.site ? DS_SEED : null;
  if (d.overview == null) d.overview = sd ? sd.overview : 'We help ' + d.name + ' customers find answers fast.';
  if (!d.values) d.values = sd ? sd.values.slice() : ['Honest', 'Helpful'];
  if (!d.rules) d.rules = DS_RULES0.map(([k, t, lock]) => ({ k, t, on: true, lock: !!lock })).concat((sd ? sd.rules : ['Keep paragraphs short: three sentences at most.']).map(t => ({ t, on: true })));
  if (!d.rulesSug) d.rulesSug = sd ? sd.rulesSug.slice() : ['Answer the question in the first sentence.'];
  if (!d.radii) d.radii = Object.assign({}, DS_RADII); if (!d.rUse) d.rUse = { square: 'none', soft: 'md', round: 'full' }[d.corners] || 'md';
  if (!d.space) d.space = DS_SPACE.slice();
  if (!d.types) d.types = [];
  if (!d.palette) d.palette = [];
  if (!d.faq) d.faq = Object.assign({}, DS_FAQ0);
  if (!d.faqOrig) d.faqOrig = d.kind === 'curtains' ? { style: 'lines', icon: 'plus' } : Object.assign({}, DS_FAQ0);
  if (!d.logos) d.logos = [{ src: d.logo, label: d.logoFrom === 'Site header' ? 'website' : 'logo', site: d.logoFrom === 'Site header' }];
  if (!d.shadow) d.shadow = 'sm'; if (!d.headW) d.headW = '700'; if (!d.bodyW) d.bodyW = '400';
  if (d.headFam == null) d.headFam = ''; if (d.bodyFam == null) d.bodyFam = '';
  return d;
}
dsUp(ST.ds.co);
// ---------- several design systems per workspace; one is the default
// ST.dsLib[workspace] = { items: [...], def: id, hc: id or null (the Help Center can use another one) }
const dsWsKey = () => ((ST.workspaces || []).find(w => w.current) || {}).slug || 'oslo';
const dsNewId = () => 'ds' + Date.now().toString(36) + Math.random().toString(36).slice(2, 6);
function dsDrapewell() {
  const d = dsFrom('drapewell.co'), C = { primary: '#A85A2C', accent: '#F3E3D3', text: '#2B2B2B', bg: '#FAF6F1', button: '#A85A2C', buttonText: '#FFFFFF' };
  Object.keys(C).forEach(k => { d.colors[k] = { v: C[k], from: d.colors[k].from, orig: C[k] }; });
  const svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 176 36"><rect x="4" y="5" width="22" height="26" rx="5" fill="none" stroke="#A85A2C" stroke-width="3"/><path d="M11 10v16M11 18l8-8M14 16l6 10" fill="none" stroke="#A85A2C" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><text x="34" y="25" font-family="Montserrat,Arial,sans-serif" font-size="20" font-weight="700" fill="#2B2B2B">Drapewell</text></svg>';
  Object.assign(d, { kind: 'curtains', name: 'Drapewell', short: 'Drapewell', nPages: 24, says: [['Book a free home visit and we’ll measure every window for you.', 'Home page']], status: 'ok', okAt: dsToday(), by: 'Aisha Rahman', head: 'sans', headOrig: 'sans', headFound: 'Montserrat', body: 'sans', bodyOrig: 'sans', bodyFound: 'Montserrat', corners: 'soft', cornersOrig: 'soft', v2: true,
    logo: 'data:image/svg+xml,' + encodeURIComponent(svg), overview: 'Made-to-measure curtains and blinds, fitted at home.' });
  d.sources = [{ k: 'web', name: d.site, n: d.nPages, at: dsToday(), extra: [] }];
  dsUp(d); d.faq = { style: 'lines', icon: 'plus' }; d.faqOrig = { style: 'lines', icon: 'plus' }; d.logos = [{ src: d.logo, label: 'website', site: true }];
  return d;
}
ST.dsLib = ST.dsLib || {};
function dsLibW(key) {
  const k = key || dsWsKey();
  if (!ST.dsLib[k]) { const first = k === 'drapewell' ? dsDrapewell() : k === 'oslo' ? (ST.ds.co && ST.ds.co.site === DS_SEED.site ? ST.ds.co : dsUp(dsFrom(DS_SEED.site))) : dsUp(dsFrom(k + '.com'));
    first.id = first.id || dsNewId(); ST.dsLib[k] = { items: [first], def: first.id, hc: null }; }
  const L = ST.dsLib[k];
  L.items = L.items.map(x => x.kind === 'curtains' && !x.v2 && x.colors && x.colors.primary.v === '#7A5C3E' ? Object.assign(dsDrapewell(), { id: x.id, name: x.name, site: x.site, status: x.status, okAt: x.okAt, by: x.by }) : x);
  L.items.forEach(x => { if (!x.id) x.id = dsNewId(); dsUp(x); }); if (!L.items.some(x => x.id === L.def)) L.def = L.items[0] && L.items[0].id; if (L.hc && !L.items.some(x => x.id === L.hc)) L.hc = null;
  return L;
}
// which one a page reads: the one being edited in Settings, else the Help Center's pick on the Help Center page, else the default
let DS_EDIT = null;
const DS_ON_HC = /distribute\.html$/.test(location.pathname);
const dsById = (id) => dsLibW().items.find(x => x.id === id) || null;
const dsDefault = () => { const L = dsLibW(); return dsById(L.def) || L.items[0] || null; };
const dsForHc = () => { const L = dsLibW(); return (L.hc && dsById(L.hc)) || dsDefault(); };
(ST.workspaces || []).forEach(w => { if (w.slug) dsLibW(w.slug); }); dsLibW();
ST.ds = {};
Object.defineProperty(ST.ds, 'co', { enumerable: false, configurable: true,
  get() { if (DS_EDIT === '__new') return null; return (DS_EDIT && dsById(DS_EDIT)) || (DS_ON_HC ? dsForHc() : dsDefault()); },
  set(v) { if (!v) return; const L = dsLibW();
    if (DS_EDIT === '__new') { v.id = dsNewId(); L.items.push(v); DS_EDIT = v.id; return; }
    const id = DS_EDIT || (DS_ON_HC ? (L.hc || L.def) : L.def); v.id = id; const i = L.items.findIndex(x => x.id === id); if (i >= 0) L.items[i] = v; else L.items.push(v); } });
const dsCur = () => ST.ds.co;
// the rules that are on, for the Help Center chat and answer drafts
const dsRules = () => { const d = dsCur(); return d && d.rules ? d.rules.filter(r => r.on).map(r => r.t) : DS_RULES0.map(r => r[1]); };
const dsOk = () => !!(dsCur() && dsCur().status === 'ok');
const DS_HREF = 'settings.html#design';
// CSS variables a customer page uses; lojo's neutral look until the Admin approves the design system
// lojo's own design system: the backup any page falls back to when a customer's can't be used
const DS_LOJO = { id: 'lojo', name: 'lojo default', site: 'lojo.ai', head: 'sans', body: 'sans', corners: 'soft',
  colors: { primary: { v: '#C63C54' }, accent: { v: '#FBE1EC' }, text: { v: '#1A1C1F' }, bg: { v: '#FFFFFF' }, button: { v: '#C63C54' }, buttonText: { v: '#FFFFFF' } } };
const DS_HEX = /^#[0-9a-f]{6}$/i;
// checks a design system before a page uses it; anything missing or broken comes from lojo's, one value at a time
function dsSafe(d) {
  if (!d) return { d: DS_LOJO, fb: 'all', why: 'No design system is approved yet' };
  try {
    const bad = [], c = {};
    Object.keys(DS_LOJO.colors).forEach(k => { const v = d.colors && d.colors[k] && d.colors[k].v; if (DS_HEX.test(v || '')) c[k] = { v }; else { c[k] = DS_LOJO.colors[k]; bad.push(k); } });
    const out = Object.assign({}, d, { colors: c });
    ['head', 'body'].forEach(k => { if (!DS_FONT[out[k]]) { out[k] = 'sans'; out[k + 'Fam'] = null; bad.push(k); } });
    if (!DS_RAD[out.corners]) { out.corners = 'soft'; bad.push('corners'); }
    return { d: out, fb: bad.length ? 'some' : '', bad, why: bad.length ? bad.length + ' value' + (bad.length > 1 ? 's' : '') + ' could not be read' : '' };
  } catch (e) { return { d: DS_LOJO, fb: 'all', why: 'Your design system could not be loaded' }; }
}
function dsVars(d) {
  d = dsSafe(d || (dsOk() ? dsCur() : null)).d;
  try { dsLoadFonts(d); } catch (e) {}
  const c = d.colors, fam = (k) => { try { return dsFam(d, k); } catch (e) { return DS_FONT.sans; } };
  return '--ds-p:' + c.primary.v + ';--ds-a:' + c.accent.v + ';--ds-t:' + c.text.v + ';--ds-bg:' + c.bg.v + ';--ds-btn:' + c.button.v + ';--ds-btnt:' + c.buttonText.v + ';--ds-r:' + DS_RAD[d.corners] + ';--ds-hf:' + fam('head') + ';--ds-bf:' + fam('body');
}
// an approved design system fills in the Help Center's logo, colour, headings and corners
function dsApplyHc() {
  const d = dsForHc(); if (!d || !ST.hc) return false;
  ST.hc.color = d.colors.primary.v; ST.hc.font = d.head; ST.hc.corners = d.corners;
  ST.hc.logo = { src: d.logo, name: d.site + ' logo', size: d.logo.length }; ST.hc.dsAt = d.at;
  if (ST.hc.status === 'live') ST.hc.dirty = true;
  return true;
}
// a short record of who changed the design system, and from where
function dsLog(what, via) { const d = dsCur(); if (!d) return; d.hist = d.hist || []; d.hist.unshift({ at: dsToday(), what, via, by: (typeof $ === 'function' && $('meName') || {}).textContent || 'you' }); d.hist.length = Math.min(d.hist.length, 12); }
// lojo reads the website again every month; what changed waits in the Inbox (one check at a time)
function dsSiteCheck() {
  const d = dsCur(); if (!d || d.status !== 'ok' || d.site !== DS_SEED.site || d.siteChk) return d && d.siteChk;
  const ch = [];
  if (d.colors.button.v.toLowerCase() !== '#368a96') ch.push({ k: 'button', kind: 'col', name: 'Buttons', from: d.colors.button.v, to: '#368A96', where: 'The “Get a quote” buttons are teal now' });
  if (d.head !== 'sans') ch.push({ k: 'head', kind: 'font', name: 'Headings', from: d.head, to: 'sans', where: 'The new home page uses a sans font (Outfit)' });
  ch.push({ k: 'says', kind: 'say', name: 'New tagline', to: 'Claims paid in 3 days, or we tell you why.', where: 'Home' });
  d.siteChk = { state: 'new', at: dsToday(), pages: 21, ch };
  return d.siteChk;
}
function dsSiteAccept() {
  const d = dsCur(), c = d && d.siteChk; if (!c) return;
  c.ch.forEach(x => { if (x.kind === 'col') { d.colors[x.k].v = x.to.toLowerCase(); d.colors[x.k].orig = x.to.toLowerCase(); d.colors[x.k].from = x.where; }
    else if (x.kind === 'font') { d[x.k] = x.to; d[x.k + 'Orig'] = x.to; d.headFound = 'Outfit'; }
    else if (x.kind === 'say') d.says = [[x.to, x.where]].concat(d.says); });
  c.state = 'done'; c.doneAt = dsToday(); d.at = dsToday(); d.okAt = dsToday();
  dsLog(c.ch.map(x => x.name.toLowerCase()).join(', '), 'From your website, accepted in the Inbox');
  if (ST.hc && ST.hc.dsLink !== false) dsApplyHc();
}
// the Help Center follows the design system unless someone chose a different look for it in the editor
function dsSyncHc() { const d = dsCur(); if (!d || !ST.hc || ST.hc.dsLink === false || dsHcMatch()) return false; dsApplyHc(); ST.hc.dsLink = true; return true; }
const dsHcMatch = () => { const d = dsCur(), H = ST.hc; return !!(d && H && H.color === d.colors.primary.v && H.font === d.head && H.corners === d.corners && H.logo && H.logo.src === d.logo); };
// Help Center top backgrounds: shared so Settings shows the same banner the Help Center does
const HC_BGS = [['soft', 'Soft', 'color-mix(in srgb,var(--hc) 12%,#fff)'], ['brand', 'Brand', 'linear-gradient(135deg,color-mix(in srgb,var(--hc) 26%,#fff),color-mix(in srgb,var(--hc) 5%,#fff))'],
  ['mint', 'Mint', 'linear-gradient(135deg,#DDF5EE,#D6E8FB)'], ['peach', 'Peach', 'linear-gradient(135deg,#FFE7D9,#FBE1EC)'], ['lilac', 'Lilac', 'linear-gradient(135deg,#ECE5FF,#DCEEFF)'], ['sunrise', 'Sunrise', 'linear-gradient(135deg,#FFF2D2,#FFDEDE)'], ['white', 'White', '#fff']];
const dsHeroBg = (hex) => (HC_BGS.find(b => b[0] === (ST.hc && ST.hc.bg)) || HC_BGS[0])[2].replace(/var\(--hc\)/g, hex);
function dsLum(hex) { const n = parseInt(hex.slice(1), 16), c = [n >> 16, (n >> 8) & 255, n & 255].map(v => { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }); return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]; }
const dsRatio = (a, b) => { const x = dsLum(a), y = dsLum(b); return (Math.max(x, y) + .05) / (Math.min(x, y) + .05); };
"""

import json, os as _os
DS_DATA = DS_DATA.replace('__OSLO_LOGO__', json.dumps(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', 'assets', 'oslo-logo.svg')).read()))
DS_JS = DS_DATA + DS_LOGIC

DS_UI_JS = r"""const DS_PIN = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z"/></svg>';
const DS_SVGI = (d) => '<svg viewBox="0 0 24 24" aria-hidden="true">' + d + '</svg>';
const DS_STEPS = [['Opening the website', ''], ['Reading pages', 'pages'], ['Finding the logo', 'In the site header'], ['Picking colours', 'cols'], ['Reading fonts and corners', '']];
// contrast between two colours (WCAG), to warn before customers get unreadable text
const dsEdited = (d) => DS_COL.some(([k]) => d.colors[k].v !== d.colors[k].orig) || d.head !== d.headOrig || d.body !== d.bodyOrig || d.corners !== d.cornersOrig || d.tone.join() !== d.toneOrig.join() || d.logoFrom !== 'Site header';
const dsChg = (on, reset) => on ? '<span class="dsed">Changed by you</span><button type="button" class="dsreset" data-reset="' + reset + '">Use the website’s</button>' : '';

// the design system editor: Settings → Design system. One per company
function dsMount(root) {
  root.innerHTML = '<div class="dsbar2"><div><p class="bkcrumb" data-dscrumb hidden></p><h2>Design system</h2><p class="dsstat" data-dsstat></p></div><span class="dsrow" data-dsacts></span></div><div data-dsbody></div>';
  const A = root.querySelector('[data-dsacts]'), B = root.querySelector('[data-dsbody]');
  let run = null, drop = false, urlErr = '';
  let view = 'list', menuId = '';
  DS_EDIT = null;
  // opened from the Help Center: go straight to the design system it uses
  try { const o = sessionStorage.getItem('lojo-ds-open'); if (o && root.id === 'dsPane') { sessionStorage.removeItem('lojo-ds-open'); if (dsById(o)) { DS_EDIT = o; view = 'edit'; } } } catch (e) {}
  // you edit a draft; nothing changes for customers until Save changes
  let colOpen = '', draft = null, palSug = false, ruleEd = -1, creating = false, cDesc = '', cLogo = null, cFiles = [], bkErr = {};
  const clone = (o) => JSON.parse(JSON.stringify(o));
  const ed = () => { if (!draft) draft = clone(dsCur()); return draft; };
  const d0 = () => draft || dsCur();
  const GRP = [['logo', 'logos', d => [d.logo, d.logos.map(l => l.src)]], ['fonts', 'fonts', d => [d.head, d.body, d.headFam, d.bodyFam, d.headW, d.bodyW, d.types]],
    ['colors', 'colours', d => [DS_COL.map(([k]) => d.colors[k].v), d.palette]], ['corners', 'corner radius', d => [d.radii, d.rUse]], ['space', 'spacing', d => d.space], ['faq', 'FAQ style', d => d.faq], ['shadow', 'shadow', d => d.shadow]];
  const changed = () => draft ? GRP.filter(([, , f]) => JSON.stringify(f(draft)) !== JSON.stringify(f(dsCur()))) : [];
  const unsaved = (k) => changed().some(g => g[0] === k);
  const ic = (p) => DS_SVGI(p).replace('<svg ', '<svg class="dsi" ');
  const IC = { check: '<path d="M5 12l5 5 9-10"/>', x: '<path d="M6 6l12 12M18 6L6 18"/>', plus: '<path d="M12 5v14M5 12h14"/>', redo: '<path d="M21 12a9 9 0 1 1-2.6-6.4M21 4v5h-5"/>', lock: '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>', spark: '<path d="M12 3l1.8 4.7 4.7 1.8-4.7 1.8L12 16l-1.8-4.7L5.5 9.5l4.7-1.8z"/>', up: '<path d="M12 16V4M7 9l5-5 5 5"/><path d="M4 16v3a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-3"/>', warn: '<path d="M12 9v4M12 17h.01"/><circle cx="12" cy="12" r="9"/>' };
  const serifOf = (f) => /serif|crimson|lora|merriweather|playfair|georgia/i.test(f) && !/sans/i.test(f) ? 'serif' : 'sans';
  // colours, nudged: three palettes close to the brand, never far from it
  const hsl = (hex) => { const n = parseInt(hex.slice(1), 16), r = (n >> 16) / 255, g = ((n >> 8) & 255) / 255, b = (n & 255) / 255, mx = Math.max(r, g, b), mn = Math.min(r, g, b), l = (mx + mn) / 2; let h = 0, s = 0;
    if (mx !== mn) { const dd = mx - mn; s = l > .5 ? dd / (2 - mx - mn) : dd / (mx + mn); h = mx === r ? (g - b) / dd + (g < b ? 6 : 0) : mx === g ? (b - r) / dd + 2 : (r - g) / dd + 4; h *= 60; } return [h, s, l]; };
  const hex = (h, s, l) => { s = Math.max(0, Math.min(1, s)); l = Math.max(0, Math.min(1, l)); const a = s * Math.min(l, 1 - l), f = (n) => { const k = (n + h / 30) % 12; return Math.round((l - a * Math.max(-1, Math.min(k - 3, 9 - k, 1))) * 255).toString(16).padStart(2, '0'); }; return '#' + f(0) + f(8) + f(4); };
  const tweak = (c, ds, dl) => { const [h, s, l] = hsl(c); return hex(h, s * ds, l + dl); };
  const PALS = [['Calmer', 'Softer colours, same family', (c, k) => k === 'bg' || k === 'buttonText' ? c : tweak(c, .7, k === 'text' ? 0 : .04)], ['Brighter', 'More energy on buttons and links', (c, k) => k === 'bg' || k === 'buttonText' || k === 'text' ? c : tweak(c, 1.15, -.02)], ['Easier to read', 'Darker text and buttons', (c, k) => k === 'bg' || k === 'buttonText' ? c : tweak(c, 1, k === 'accent' ? -.06 : -.1)]];
  // a sample answer in the brand's tone, so a change of tone shows straight away
  function sample(d) {
    if (dsIsCurtain(d)) return 'Yes. Book a free home visit and our fitter measures every window, then brings samples of the fabrics you like. Made-to-measure curtains are ready in about 2 weeks.';
    const t = d.tone, has = (x) => t.includes(x);
    let a = has('Formal') ? 'Dental cleaning is covered under the Plus and Premium plans, up to AED 500 per year. It is not included in Basic.'
      : has('Playful') ? 'Yes! Plus and Premium keep those teeth sparkling, with up to AED 500 a year for dental cleaning.'
      : has('Warm') ? 'Good news: yes, if you’re on Plus or Premium. We pay up to AED 500 a year for dental cleaning, so your pet’s teeth stay healthy.'
      : 'Yes, on Plus and Premium. We pay up to AED 500 a year for dental cleaning. Basic doesn’t cover it.';
    if (has('Expert')) a += ' Cleaning under anaesthesia counts too, if your vet recommends it.';
    if (has('Reassuring')) a += ' Not sure which plan you have? We can check for you.';
    if (has('Bold')) a = a.replace(/^(Good news: yes|Yes)/, 'Yes, absolutely');
    return a;
  }
  // a dropdown in lojo's own style (not the browser's): a field-like button and a menu of options
  let ddOpen = '';
  const dd = (key, label, val, opts, cls) => { const cur = opts.find(o => o[0] === val) || opts[0], on = ddOpen === key;
    return '<div class="bkdd ' + (cls || '') + '"><button type="button" class="bkdd__b" data-dd="' + key + '" aria-haspopup="listbox" aria-expanded="' + on + '" aria-label="' + esc(label) + ': ' + esc(cur[1]) + '"><span style="' + cur[2] + '">' + esc(cur[1]) + '</span>' + DS_SVGI('<path d="M6 9l6 6 6-6"/>') + '</button>' +
      (on ? '<div class="bkdd__m" role="listbox" aria-label="' + esc(label) + '">' + opts.map(o => '<button type="button" role="option" aria-selected="' + (o[0] === cur[0]) + '" data-ddv="' + esc(o[0]) + '" data-ddk="' + key + '"><span style="' + o[2] + '">' + esc(o[1]) + '</span>' + (o[0] === cur[0] ? DS_SVGI('<path d="M5 12l5 5 9-10"/>') : '') + '</button>').join('') + '</div>' : '') + '</div>'; };
  const ddPick = (key, v) => { const [kind, w] = key.split(':'), d = ed(); ddOpen = '';
    if (kind === 'fam') { if (v === d[w + 'Found']) { d[w + 'Fam'] = ''; d[w] = d[w + 'Orig']; } else { d[w + 'Fam'] = v; d[w] = serifOf(v); } dsLoadFonts(d); }
    else d[w + 'W'] = v;
    draw(); keepFocus('[data-dd="' + key + '"]'); };
  // New corner radius: a name, a value and an optional note on when to use it
  function radDlg() {
    let dl = document.getElementById('bkRadDlg'); if (dl) dl.remove();
    dl = document.createElement('dialog'); dl.id = 'bkRadDlg'; dl.className = 'dlg bkdlg'; dl.setAttribute('aria-labelledby', 'bkRadH');
    dl.innerHTML = '<form method="dialog" novalidate><div class="dlg__b"><div class="bkdlg__h"><h3 id="bkRadH">New corner radius</h3><button type="button" class="bkdlg__x" data-rdx aria-label="Close">' + DS_SVGI('<path d="M6 6l12 12M18 6L6 18"/>') + '</button></div>' +
      '<div class="bkdlg__pv" aria-hidden="true"><i id="bkRadPv" style="border-radius:4px"></i></div>' +
      '<div class="bkdlg__g"><label for="bkRadN">Name</label><div><input class="text bkdlg__in bkdlg__mono" id="bkRadN" placeholder="e.g. radius-card" maxlength="24" autocomplete="off" aria-describedby="bkRadE"><small class="bkdlg__err" id="bkRadE" hidden></small></div>' +
      '<label for="bkRadV">Value</label><label class="bkrad__in bkdlg__px"><input type="number" id="bkRadV" min="0" max="99" value="4" inputmode="numeric"><span>px</span></label>' +
      '<label for="bkRadU">Usage note</label><textarea class="text bkdlg__in" id="bkRadU" rows="2" maxlength="120" placeholder="Optional. When should lojo use it?"></textarea></div></div>' +
      '<div class="dlg__f"><button class="btn btn--secondary" type="button" data-rdx>Cancel</button><button class="btn btn--primary" type="submit" id="bkRadGo" disabled>Add</button></div></form>';
    document.body.appendChild(dl);
    const N = dl.querySelector('#bkRadN'), V = dl.querySelector('#bkRadV'), U = dl.querySelector('#bkRadU'), E = dl.querySelector('#bkRadE'), GO = dl.querySelector('#bkRadGo'), PV = dl.querySelector('#bkRadPv');
    const slug = () => N.value.trim().toLowerCase().replace(/\s+/g, '-');
    const check = () => { const n = slug(), v = V.value === '' ? NaN : Math.round(+V.value), d = d0(); let err = '';
      if (n && !/^[a-z][a-z0-9-]*$/.test(n)) err = 'Use letters, numbers and dashes, starting with a letter.';
      else if (n && d.radii[n] !== undefined) err = 'There is already a radius called ' + n + '.';
      E.textContent = err; E.hidden = !err; N.setAttribute('aria-invalid', err ? 'true' : 'false');
      if (v >= 0 && v <= 99) PV.style.borderRadius = v + 'px';
      GO.disabled = !n || !!err || !(v >= 0 && v <= 99); };
    N.oninput = check; V.oninput = check; check();
    dl.addEventListener('click', (e) => { if (e.target.closest('[data-rdx]') || e.target === dl) dl.close(); });
    dl.addEventListener('close', () => { dl.remove(); keepFocus('[data-radadd]'); });
    dl.querySelector('form').onsubmit = (e) => { e.preventDefault(); check(); if (GO.disabled) return;
      const d = ed(), n = slug(), v = Math.round(+V.value); d.radii[n] = v; d.rNotes = d.rNotes || {}; if (U.value.trim()) d.rNotes[n] = U.value.trim();
      dl.close(); draw(); toast('Added ' + n + ' (' + v + ' px). Click it to use it.'); };
    dl.showModal(); N.focus();
  }
  // shared pieces of the "New …" dialogs
  const dlgOpen = (id, title, pv, rows, go) => {
    let dl = document.getElementById(id); if (dl) dl.remove();
    dl = document.createElement('dialog'); dl.id = id; dl.className = 'dlg bkdlg'; dl.setAttribute('aria-labelledby', id + 'H');
    dl.innerHTML = '<form novalidate><div class="dlg__b"><div class="bkdlg__h"><h3 id="' + id + 'H">' + title + '</h3><button type="button" class="bkdlg__x" data-rdx aria-label="Close">' + DS_SVGI('<path d="M6 6l12 12M18 6L6 18"/>') + '</button></div>' +
      '<div class="bkdlg__pv" aria-hidden="true">' + pv + '</div><div class="bkdlg__g">' + rows + '</div></div>' +
      '<div class="dlg__f"><button class="btn btn--secondary" type="button" data-rdx>Cancel</button><button class="btn btn--primary" type="submit" data-go disabled>Add</button></div></form>';
    document.body.appendChild(dl);
    dl.addEventListener('click', (e) => { if (e.target.closest('[data-rdx]') || e.target === dl) dl.close(); });
    dl.addEventListener('close', () => { dl.remove(); keepFocus(go); });
    return dl; };
  const slugOk = (n) => /^[a-z][a-z0-9-]*$/.test(n);
  // a small lojo dropdown inside a dialog
  const dpick = (dl, key, opts, val, onPick) => { const box = dl.querySelector('[data-dp="' + key + '"]'); let cur = val, open = false; box.classList.add('bkdd');
    const paint = () => { const o = opts.find(x => x[0] === cur) || opts[0];
      box.innerHTML = '<button type="button" class="bkdd__b" aria-haspopup="listbox" aria-expanded="' + open + '"><span style="' + (o[2] || '') + '">' + esc(o[1]) + '</span>' + DS_SVGI('<path d="M6 9l6 6 6-6"/>') + '</button>' +
        (open ? '<div class="bkdd__m" role="listbox">' + opts.map(x => '<button type="button" role="option" aria-selected="' + (x[0] === cur) + '" data-v="' + esc(x[0]) + '"><span style="' + (x[2] || '') + '">' + esc(x[1]) + '</span>' + (x[0] === cur ? DS_SVGI('<path d="M5 12l5 5 9-10"/>') : '') + '</button>').join('') + '</div>' : ''); };
    box.addEventListener('click', (e) => { const v = e.target.closest('[data-v]'); if (v) { cur = v.dataset.v; open = false; paint(); onPick(cur); box.querySelector('.bkdd__b').focus(); return; }
      if (e.target.closest('.bkdd__b')) { open = !open; paint(); const s = box.querySelector('[aria-selected=true]'); if (s) s.focus(); } });
    box.addEventListener('keydown', (e) => { if (!open) return; const it = [...box.querySelectorAll('[role=option]')], i = it.indexOf(document.activeElement);
      if (e.key === 'Escape') { e.preventDefault(); e.stopPropagation(); open = false; paint(); box.querySelector('.bkdd__b').focus(); }
      else if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); it[(i + (e.key === 'ArrowDown' ? 1 : -1) + it.length) % it.length].focus(); } });
    paint(); return { get: () => cur }; };
  // New type style: a set, a name, a font, weight, size, line height, letter spacing and a note
  function tyDlg() {
    const d = d0(), sets = [...new Set(d.types.map(x => x.set))], NEW = '__new';
    const dl = dlgOpen('bkTyDlg', 'New type style', '<span class="bkdlg__aa" id="bkTyPv">Aa<small>How can we help?</small></span>',
      '<label>Set</label><div data-dp="set"></div>' +
      '<label for="bkTyS" class="bkty__sn">Set name</label><div class="bkty__sn"><input class="text bkdlg__in" id="bkTyS" value="Styles" maxlength="24" autocomplete="off"></div>' +
      '<label for="bkTyN">Style name</label><div><input class="text bkdlg__in bkdlg__mono" id="bkTyN" placeholder="e.g. heading-lg" maxlength="24" autocomplete="off"><small class="bkdlg__err" id="bkTyE" hidden></small></div>' +
      '<label>Font</label><div data-dp="fam"></div>' +
      '<label>Weight</label><div class="bkdlg__two"><div data-dp="w"></div><label class="bkrad__in bkdlg__px"><input type="number" id="bkTySz" min="8" max="96" value="16" aria-label="Size in pixels"><span>px</span></label></div>' +
      '<label>Line height</label><div class="bkdlg__two"><label class="bkrad__in bkdlg__px"><span class="bkdlg__ic" title="Line height">↕</span><input type="number" id="bkTyLh" min="0.8" max="3" step="0.05" value="1.5" aria-label="Line height"></label><label class="bkrad__in bkdlg__px"><span class="bkdlg__ic" title="Letter spacing">↔</span><input type="number" id="bkTyLs" min="-0.1" max="0.5" step="0.01" value="0" aria-label="Letter spacing in em"><span>em</span></label></div>' +
      '<label for="bkTyU">Usage note</label><textarea class="text bkdlg__in" id="bkTyU" rows="2" maxlength="120" placeholder="Optional. When should lojo use it?"></textarea>', '[data-tyadd]');
    const $d = (x) => dl.querySelector(x), N = $d('#bkTyN'), S = $d('#bkTyS'), E = $d('#bkTyE'), GO = $d('[data-go]'), PV = $d('#bkTyPv');
    const fams = [...new Set([d.headFam || d.headFound, d.bodyFam || d.bodyFound].filter(Boolean).concat(DS_GF))];
    let fam = d.bodyFam || d.bodyFound || fams[0], w = '400', set = sets[0] || NEW;
    const showSet = () => dl.querySelectorAll('.bkty__sn').forEach(n => { n.hidden = set !== NEW; });
    const check = () => { const n = N.value.trim().toLowerCase().replace(/\s+/g, '-'), setName = set === NEW ? S.value.trim() : set; let err = '';
      if (n && !slugOk(n)) err = 'Use letters, numbers and dashes, starting with a letter.'; else if (n && d.types.some(x => x.name === n)) err = 'There is already a style called ' + n + '.';
      E.textContent = err; E.hidden = !err; N.setAttribute('aria-invalid', err ? 'true' : 'false');
      const sz = +$d('#bkTySz').value, lh = +$d('#bkTyLh').value, ls = +$d('#bkTyLs').value;
      dsLoadFonts({ headFam: fam, bodyFam: '' });
      PV.style.cssText = "font-family:'" + fam + "';font-weight:" + w + ';font-size:' + Math.min(sz || 16, 40) + 'px;line-height:' + (lh || 1.5) + ';letter-spacing:' + (ls || 0) + 'em';
      GO.disabled = !n || !!err || !setName || !(sz >= 8 && sz <= 96) || !(lh >= 0.8 && lh <= 3) || !(ls >= -0.1 && ls <= 0.5);
      return { n, setName, sz, lh, ls }; };
    dpick(dl, 'set', sets.map(x => [x, x]).concat([[NEW, 'New set…']]), set, (v) => { set = v; showSet(); check(); });
    dpick(dl, 'fam', fams.map(f => [f, f, "font-family:'" + f + "'"]), fam, (v) => { fam = v; check(); });
    dpick(dl, 'w', [['400', 'Regular'], ['500', 'Medium'], ['600', 'Semibold'], ['700', 'Bold']], w, (v) => { w = v; check(); });
    dl.querySelectorAll('input').forEach(i => { i.oninput = check; }); showSet(); check();
    dl.querySelector('form').onsubmit = (e) => { e.preventDefault(); const r = check(); if (GO.disabled) return;
      ed().types.push({ set: r.setName, name: r.n, fam, w, size: r.sz, lh: r.lh, ls: r.ls, note: $d('#bkTyU').value.trim() }); dl.close(); draw(); toast('Added ' + r.n + '.'); };
    dl.showModal(); N.focus();
  }
  // New colour: a group, a name, a value and a note
  function plDlg() {
    const d = d0(), GR = [...new Set(['Palette', 'Neutrals', 'Status'].concat(d.palette.map(x => x.group)))];
    const dl = dlgOpen('bkPlDlg', 'New colour', '<i class="bkdlg__sw" id="bkPlPv" style="background:#888888"></i>',
      '<label>Group</label><div data-dp="g"></div>' +
      '<label for="bkPlN">Colour name</label><div><input class="text bkdlg__in bkdlg__mono" id="bkPlN" placeholder="e.g. sand" maxlength="24" autocomplete="off"><small class="bkdlg__err" id="bkPlE" hidden></small></div>' +
      '<label for="bkPlV">Value</label><div><label class="bkrad__in bkdlg__px bkdlg__col"><span class="bkdlg__dot" id="bkPlDot" style="background:#888888"><input type="color" id="bkPlC" value="#888888" aria-label="Pick a colour"></span><input class="bkdlg__mono" id="bkPlV" value="#888888" maxlength="7" spellcheck="false" autocomplete="off"></label><small class="bkdlg__err" id="bkPlE2" hidden></small></div>' +
      '<label for="bkPlU">Usage note</label><textarea class="text bkdlg__in" id="bkPlU" rows="2" maxlength="120" placeholder="Optional. When should lojo use it?"></textarea>', '[data-pladd]');
    const $d = (x) => dl.querySelector(x), N = $d('#bkPlN'), V = $d('#bkPlV'), C = $d('#bkPlC'), E = $d('#bkPlE'), E2 = $d('#bkPlE2'), GO = $d('[data-go]');
    let g = 'Palette';
    const check = () => { const n = N.value.trim().toLowerCase().replace(/\s+/g, '-'), raw = V.value.trim(), v = (raw.startsWith('#') ? raw : '#' + raw).toUpperCase(), okV = /^#[0-9A-F]{6}$/.test(v); let err = '';
      if (n && !slugOk(n)) err = 'Use letters, numbers and dashes, starting with a letter.'; else if (n && d.palette.some(x => x.name === n)) err = 'There is already a colour called ' + n + '.';
      E.textContent = err; E.hidden = !err; N.setAttribute('aria-invalid', err ? 'true' : 'false');
      E2.textContent = raw && !okV ? 'Use a 6-digit colour code, like #1F7A7A.' : ''; E2.hidden = !(raw && !okV);
      if (okV) { $d('#bkPlPv').style.background = v; $d('#bkPlDot').style.background = v; C.value = v.toLowerCase(); }
      GO.disabled = !n || !!err || !okV; return { n, v }; };
    dpick(dl, 'g', GR.map(x => [x, x]), g, (v) => { g = v; });
    N.oninput = check; V.oninput = check; C.oninput = () => { V.value = C.value.toUpperCase(); check(); }; check();
    dl.querySelector('form').onsubmit = (e) => { e.preventDefault(); const r = check(); if (GO.disabled) return;
      ed().palette.push({ group: g, name: r.n, v: r.v, note: $d('#bkPlU').value.trim() }); dl.close(); draw(); toast('Added ' + r.n + '.'); };
    dl.showModal(); N.focus();
  }
  // ---------- the gallery: every design system in this workspace, one is the default
  const wsName = () => ((ST.workspaces || []).find(w => w.current) || {}).name || 'this workspace';
  function card(x, L) {
    const isDef = x.id === L.def, C = x.colors, hf = dsFam(x, 'head'), open = menuId === x.id, n = L.items.length;
    dsLoadFonts(x);
    const menu = open ? '<div class="bkpop__m bkcard__m" role="menu" aria-label="' + esc(x.name) + '">' +
      '<button type="button" role="menuitem" data-dsedit="' + x.id + '"><i>' + DS_SVGI('<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13 7l4 4"/>') + '</i><span><b>Edit</b></span></button>' +
      '<button type="button" role="menuitem" data-dsdup="' + x.id + '"><i>' + DS_SVGI('<rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 8V5a1 1 0 0 0-1-1H5a1 1 0 0 0-1 1v10a1 1 0 0 0 1 1h3"/>') + '</i><span><b>Duplicate</b></span></button>' +
      (isDef ? (n > 1 ? '<button type="button" role="menuitem" data-dsundef="' + x.id + '"><i>' + DS_SVGI('<path d="M7 3h10v18l-5-4-5 4z"/><path d="M4 4l16 16"/>') + '</i><span><b>Remove default</b></span></button>' : '')
        : '<button type="button" role="menuitem" data-dsdef="' + x.id + '"><i>' + DS_SVGI('<path d="M7 3h10v18l-5-4-5 4z"/>') + '</i><span><b>Set as default</b></span></button>') +
      '<hr>' + (isDef ? '<button type="button" role="menuitem" class="is-del" aria-disabled="true" data-dsdelno title="' + (n > 1 ? 'Set another design system as default first.' : 'A workspace needs one design system.') + '"><i>' + DS_SVGI('<path d="M4 7h16M10 11v6M14 11v6M6 7l1 13h10l1-13M9 7V4h6v3"/>') + '</i><span><b>Delete</b><small>' + (n > 1 ? 'Set another as default first' : 'A workspace needs one') + '</small></span></button>'
        : '<button type="button" role="menuitem" class="is-del" data-dsdel="' + x.id + '"><i>' + DS_SVGI('<path d="M4 7h16M10 11v6M14 11v6M6 7l1 13h10l1-13M9 7V4h6v3"/>') + '</i><span><b>Delete</b></span></button>') + '</div>' : '';
    const tags = (isDef ? '<span class="bkcard__tag">Default</span>' : '') + (L.hc === x.id ? '<span class="bkcard__tag is-hc">Help Center</span>' : '') + (x.status !== 'ok' ? '<span class="bkcard__st"><i></i>Waiting for approval</span>' : '');
    return '<article class="bkcard" aria-label="' + esc(x.name) + '"><header class="bkcard__h"><button type="button" class="bkcard__n" data-dsedit="' + x.id + '">' + esc(x.name) + '</button>' + tags +
      '<span class="bkpop"><button type="button" class="bkcard__more" data-dsmenu="' + x.id + '" aria-haspopup="menu" aria-expanded="' + open + '" aria-label="More for ' + esc(x.name) + '">' + DS_SVGI('<circle cx="5" cy="12" r="1.6"/><circle cx="12" cy="12" r="1.6"/><circle cx="19" cy="12" r="1.6"/>') + '</button>' + menu + '</span></header>' +
      '<button type="button" class="bkcard__g" data-dsedit="' + x.id + '" aria-label="Edit ' + esc(x.name) + '" style="--p:' + C.primary.v + ';--bg:' + C.bg.v + ';--t:' + C.text.v + ';--btn:' + C.button.v + ';--btnt:' + C.buttonText.v + ';--hf:' + hf + '">' +
      '<span class="bkcard__lg"><img src="' + x.logo + '" alt=""></span>' +
      '<span class="bkcard__col">' + ['primary', 'bg', 'accent', 'text'].map(k => '<i style="background:' + C[k].v + ';color:' + (dsRatio(C[k].v, '#ffffff') >= 3 ? '#fff' : '#1E2328') + '"><em>' + C[k].v.toUpperCase() + '</em></i>').join('') + '</span>' +
      '<span class="bkcard__hd"><b>Help Center</b><span class="bkcard__q">Search…</span><span class="bkcard__btn">Ask</span></span>' +
      '<span class="bkcard__aa"><b>Aa</b></span><span class="bkcard__ft"><small>' + esc(x.headFam || x.headFound || 'Heading') + '</small><b>AaBb</b></span></button></article>';
  }
  function drawList() {
    const L = dsLibW(); DS_EDIT = null; draft = null;
    root.querySelector('h2').textContent = 'Design system'; root.querySelector('[data-dscrumb]').hidden = true;
    root.querySelector('[data-dsstat]').innerHTML = 'Each workspace has its own. The default one dresses the Help Center, wiki articles and answer drafts in ' + esc(wsName()) + '.';
    A.innerHTML = '<button class="btn btn--primary btn--sm" type="button" data-dsnew>' + ic(IC.plus) + 'New design system</button>';
    B.innerHTML = '<div class="bkgal">' + L.items.slice().sort((a, b) => (b.id === L.def) - (a.id === L.def)).map(x => card(x, L)).join('') + '</div>';
  }
  const openEdit = (id) => { DS_EDIT = id; view = 'edit'; creating = false; draft = null; menuId = ''; draw(); window.scrollTo(0, 0); const h = root.querySelector('h2'); if (h) { h.setAttribute('tabindex', '-1'); h.focus(); } };
  const backToList = () => { if (draft && changed().length) { toast('Save or discard your changes first.'); return; } view = 'list'; creating = false; DS_EDIT = null; menuId = ''; draw(); };
  // a yes/no dialog in lojo's style
  function askDlg(title, body, go, danger, onGo, extra) {
    let dl = document.getElementById('bkAskDlg'); if (dl) dl.remove();
    dl = document.createElement('dialog'); dl.id = 'bkAskDlg'; dl.className = 'dlg bkdlg'; dl.setAttribute('aria-labelledby', 'bkAskH');
    dl.innerHTML = '<form novalidate><div class="dlg__b"><div class="bkdlg__h"><h3 id="bkAskH">' + title + '</h3><button type="button" class="bkdlg__x" data-rdx aria-label="Close">' + DS_SVGI('<path d="M6 6l12 12M18 6L6 18"/>') + '</button></div><p class="bkdlg__p">' + body + '</p>' + (extra || '') + '</div>' +
      '<div class="dlg__f"><button class="btn btn--secondary" type="button" data-rdx>Cancel</button><button class="btn ' + (danger ? 'btn--danger' : 'btn--primary') + '" type="submit">' + go + '</button></div></form>';
    document.body.appendChild(dl);
    dl.addEventListener('click', (e) => { if (e.target.closest('[data-rdx]') || e.target === dl) dl.close(); });
    dl.addEventListener('close', () => dl.remove());
    dl.querySelector('form').onsubmit = (e) => { e.preventDefault(); const v = (dl.querySelector('input[name=bkpick]:checked') || {}).value; dl.close(); onGo(v); };
    dl.showModal(); const f = dl.querySelector('input[name=bkpick]:checked') || dl.querySelector('[type=submit]'); f.focus();
  }
  const snapLib = () => JSON.stringify(ST.dsLib[dsWsKey()]);
  const undoTo = (snap) => () => { ST.dsLib[dsWsKey()] = JSON.parse(snap); dsApplyHc(); save(); draw(); };
  const say = (msg, snap) => { if (typeof toastUndo === 'function') toastUndo(msg, undoTo(snap)); else toast(msg); };
  function setDefault(id) {
    const L = dsLibW(), x = dsById(id);
    askDlg('Make ' + esc(x.name) + ' the default?', (L.hc ? 'Wiki articles and answer drafts will use it. The Help Center keeps the one picked there.' : 'The Help Center, wiki articles and answer drafts will switch to it.') + (x.status !== 'ok' ? ' It isn’t approved yet, so it is approved now.' : ''), 'Make default', false, () => {
      const snap = snapLib(); if (x.status !== 'ok') { x.status = 'ok'; x.okAt = dsToday(); x.by = ($('meName') || {}).textContent || 'you'; }
      L.def = id; dsApplyHc(); save(); draw(); say(x.name + ' is now the default.', snap); });
  }
  function removeDefault(id) {
    const L = dsLibW(), others = L.items.filter(x => x.id !== id);
    askDlg('Which one becomes the default?', 'A workspace always has a default design system.', 'Make default', false, (v) => {
      const snap = snapLib(), x = dsById(v); if (!x) return; if (x.status !== 'ok') { x.status = 'ok'; x.okAt = dsToday(); }
      L.def = v; dsApplyHc(); save(); draw(); say(x.name + ' is now the default.', snap); },
      '<div class="bkpick" role="radiogroup">' + others.map((x, i) => '<label class="bkpick__o"><input type="radio" name="bkpick" value="' + x.id + '"' + (i === 0 ? ' checked' : '') + '><img src="' + x.logo + '" alt=""><span><b>' + esc(x.name) + '</b><small>' + (x.status === 'ok' ? 'Approved' : 'Waiting for approval') + '</small></span></label>').join('') + '</div>');
  }
  function delDs(id) {
    const L = dsLibW(), x = dsById(id), usedHc = L.hc === id;
    askDlg('Delete ' + esc(x.name) + '?', (usedHc ? 'The Help Center uses this one. It will switch to the default, ' + esc(dsDefault().name) + '. ' : 'Nothing uses it right now. ') + 'You can undo this for a few seconds.', 'Delete', true, () => {
      const snap = snapLib(); L.items = L.items.filter(y => y.id !== id); if (usedHc) { L.hc = null; dsApplyHc(); } save(); draw(); say(x.name + ' deleted.', snap); });
  }
  function dupDs(id, fromKey) {
    const src = fromKey ? (ST.dsLib[fromKey].items || []).find(y => y.id === id) : dsById(id); if (!src) return;
    const L = dsLibW(), c = clone(src); c.id = dsNewId(); c.name = src.name + (fromKey && fromKey !== dsWsKey() ? '' : ' copy'); c.status = 'review'; delete c.okAt; c.hist = [];
    const i = L.items.findIndex(y => y.id === id); L.items.splice(i >= 0 ? i + 1 : L.items.length, 0, c); save(); return c;
  }
  function draw() {
    const d = d0();
    if (run) return drawRun();
    if (view === 'list') return drawList();
    if (!d || creating) return drawEmpty();
    dsUp(d); dsUp(dsCur());
    const ch = changed(), C = d.colors, tOnBg = dsRatio(C.text.v, C.bg.v), wOnP = dsRatio(C.buttonText.v, C.button.v);
    root.querySelector('h2').textContent = d.name; const cr = root.querySelector('[data-dscrumb]'); cr.hidden = false;
    cr.innerHTML = '<button type="button" class="bkcrumb__a" data-dslist>Design system</button>' + DS_SVGI('<path d="M9 6l6 6-6 6"/>') + '<span aria-current="page">' + esc(d.name) + '</span>';
    root.querySelector('[data-dsstat]').innerHTML = (dsCur().status === 'ok' ? '<span class="bkst is-ok">' + ic(IC.check) + 'Approved by ' + esc(dsCur().by || 'you') + ' · ' + esc(dsCur().okAt || dsCur().at) + '</span>' : '<span class="bkst"><i></i>Waiting for your approval</span>') +
      '<span class="bkused">Used in <a href="distribute.html#hc">Help Center</a>, <a href="knowledge.html#wiki">wiki articles</a> and <a href="build.html">answer drafts</a></span>';
    A.innerHTML = ch.length ? '<span class="bkn" role="status">' + ch.length + ' unsaved change' + (ch.length === 1 ? '' : 's') + '</span><button class="btn btn--ghost btn--sm" type="button" data-bkdiscard>Discard</button><button class="btn btn--primary btn--sm" type="button" data-bksave>' + ic(IC.check) + (dsCur().status === 'ok' ? 'Save changes' : 'Save and approve') + '</button>'
      : '<button class="btn btn--secondary btn--sm" type="button" data-bknew>' + ic(IC.plus) + 'Start again</button><button class="btn btn--secondary btn--sm" type="button" data-refetch>' + ic(IC.redo) + 'Read the website again</button>' + (dsCur().status === 'ok' ? '' : '<button class="btn btn--primary btn--sm" type="button" data-confirm>' + ic(IC.check) + 'Approve</button>');
    const warn = drop ? '<div class="dsban is-rev">' + DS_SVGI(IC.warn) + '<div><b>Read ' + esc(d.site) + ' again?</b><span>Your changes are replaced with what lojo finds on the website now.</span></div><button class="btn btn--ghost btn--sm" type="button" data-dropx>Cancel</button><button class="btn btn--primary btn--sm" type="button" data-dropgo>Read it again</button></div>' : '';
    const BK_IC = { logo: '<rect x="3" y="5" width="18" height="14" rx="3"/><circle cx="9" cy="10" r="1.6"/><path d="M21 16l-5-5-8 8"/>', fonts: '<path d="M4 19L9.5 5h1L16 19M6.3 14h7.4"/><path d="M17 19v-6a2.5 2.5 0 0 1 5 0v6M17 16h5"/>',
      colors: '<path d="M12 3a9 9 0 1 0 0 18c1.1 0 1.8-.8 1.8-1.8 0-.5-.2-.9-.5-1.2-.3-.3-.5-.7-.5-1.2 0-1 .8-1.8 1.8-1.8H17a4 4 0 0 0 4-4c0-4.4-4-8-9-8z"/><circle cx="7.5" cy="11" r="1"/><circle cx="10" cy="7" r="1"/><circle cx="14.5" cy="7" r="1"/>',
      corners: '<path d="M4 20v-8a8 8 0 0 1 8-8h8"/>', space: '<path d="M4 4v16M20 4v16M8 12h8M10 9l-2 3 2 3M14 9l2 3-2 3"/>', faq: '<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.6v.6M12 17h.01"/>',
      shadow: '<rect x="3" y="3" width="13" height="13" rx="3"/><path d="M8 21h9a4 4 0 0 0 4-4V8"/>', preview: '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>' };
    const sec = (k, title, sub, body, reset) => '<section class="bk" id="bk-' + k + '" aria-labelledby="bkh-' + k + '"><header class="bk__h"><span class="bk__ic" aria-hidden="true">' + DS_SVGI(BK_IC[k] || BK_IC.logo) + '</span><div><h3 id="bkh-' + k + '">' + title + (unsaved(k) ? '<i class="bk__dot" title="Not saved yet"><span class="sr-only">, not saved yet</span></i>' : '') + '</h3>' + (sub ? '<p class="bk__sub">' + sub + '</p>' : '') + '</div>' + (reset || '') + '</header><div class="bk__b">' + body + '</div></section>';
    const back = (on, k, label) => on ? '<button type="button" class="bk__reset" data-reset="' + k + '">' + ic(IC.redo) + (label || 'Use the website’s') + '</button>' : '';
    const err = (k) => bkErr[k] ? '<p class="dserr" id="bkErr-' + k + '" role="alert">' + bkErr[k] + '</p>' : '';
    const chips = (k, list, sug, label) => '<div class="bkch" role="group" aria-label="' + label + '">' + list.map((t, i) => '<span class="bkch__c">' + esc(t) + '<button type="button" data-bkx="' + k + '" data-i="' + i + '" aria-label="Remove ' + esc(t) + '">' + ic(IC.x) + '</button></span>').join('') +
      '<input class="bkch__in" data-bkadd="' + k + '" placeholder="+ Add ' + (k === 'tone' ? 'a word' : 'a value') + '" aria-label="Add ' + (k === 'tone' ? 'a tone of voice word' : 'a core value') + '" maxlength="24"></div>' +
      (sug.length ? '<p class="bksug"><span>' + ic(IC.spark) + 'Suggested</span>' + sug.map(t => '<button type="button" data-bksug="' + k + '" data-v="' + esc(t) + '">+ ' + esc(t) + '</button>').join('') + '</p>' : '');
    let L = warn;
    // 2. logo
    L += sec('logo', 'Logos', '', '<div class="bklg" role="radiogroup" aria-label="Primary logo">' + d.logos.map((l, i) => { const on = l.src === d.logo;
        return '<div class="bklg__i"><button type="button" class="bklg__t' + (on ? ' is-on' : '') + '" role="radio" aria-checked="' + on + '" data-lgp="' + i + '" title="' + (on ? 'Primary logo' : 'Make this the primary logo') + '"><img src="' + l.src + '" alt="' + esc(l.label) + '">' + (on ? '<span class="bksel" aria-hidden="true">' + DS_SVGI('<path d="M5 12l5 5 9-10"/>') + '</span>' : '') + '</button>' +
          (l.site || d.logos.length < 2 ? '' : '<button type="button" class="bklg__x" data-lgrm="' + i + '" aria-label="Remove ' + esc(l.label) + '">' + ic(IC.x || '<path d="M6 6l12 12M18 6L6 18"/>') + '</button>') + '<span class="bklg__n">' + (on ? '<b>Primary</b> · ' : '') + esc(l.label) + '</span></div>'; }).join('') + '</div>' +
      '<input type="file" id="dsLogo" accept="image/png,image/svg+xml,image/jpeg,image/webp" hidden>',
      '<span class="bk__acts">' + back(d.logoFrom !== 'Site header' || d.logos.length > 1, 'logo') + '<button class="btn btn--secondary btn--sm" type="button" data-logo>Add logo</button></span>');
    // 3. fonts, by name and weight
    const fRow = (w, lab) => { const fam = d[w + 'Fam'] || d[w + 'Found'], W = w === 'head' ? [['500', 'Medium'], ['600', 'Semibold'], ['700', 'Bold']] : [['400', 'Regular'], ['500', 'Medium']];
      return '<div class="bkf"><span class="bkf__aa" style="font-family:' + dsFam(d, w) + ';font-weight:' + d[w + 'W'] + '" aria-hidden="true">Aa</span><div class="bkf__m"><b>' + lab + '</b><div class="bk__row">' +
        dd('fam:' + w, lab + ' font', fam, [...new Set([d[w + 'Found']].concat(DS_GF))].map(f => [f, f, "font-family:'" + f + "'"]), '') +
        dd('w:' + w, lab + ' weight', d[w + 'W'], W.map(([v, l]) => [v, l + ' ' + v, 'font-weight:' + v]), 'bkdd--w') + '</div></div></div>'; };
    const WN = { 400: 'Regular', 500: 'Medium', 600: 'Semibold', 700: 'Bold' };
    const tyList = d.types.length ? [...new Set(d.types.map(x => x.set))].map(set => '<div class="bkty"><p class="bkty__set">' + esc(set) + '</p>' + d.types.map((x, i) => x.set !== set ? '' : '<div class="bkty__r"><span class="bkty__aa" style="font-family:\'' + esc(x.fam) + '\';font-weight:' + x.w + ';font-size:' + Math.min(x.size, 30) + 'px;line-height:' + x.lh + ';letter-spacing:' + x.ls + 'em">Aa</span><span class="bkty__t"><b>' + esc(x.name) + '</b><small>' + esc(x.fam) + ' · ' + WN[x.w] + ' · ' + x.size + '/' + x.lh + (x.ls ? ' · ' + x.ls + 'em' : '') + '</small>' + (x.note ? '<small class="bkty__n">' + esc(x.note) + '</small>' : '') + '</span><button type="button" class="bkty__x" data-tyrm="' + i + '" aria-label="Remove ' + esc(x.name) + '">' + ic(IC.x) + '</button></div>').join('') + '</div>').join('') : '';
    L += sec('fonts', 'Fonts', '', fRow('head', 'Headings') + fRow('body', 'Body text') + tyList, '<span class="bk__acts">' + back(!!(d.headFam || d.bodyFam) || d.head !== d.headOrig || d.body !== d.bodyOrig || d.types.length > 0, 'fonts') + '<button class="btn btn--secondary btn--sm" type="button" data-tyadd>' + ic(IC.plus) + 'Add style</button></span>');
    // 4. colours: a row each, with readability where it matters
    // colours: a grid of swatches; click one for shades, its code and a readability check
    const mix = (h, t) => { const n = parseInt(h.slice(1), 16), c = [n >> 16, n >> 8 & 255, n & 255].map(v => Math.round(t < 0 ? v * (1 + t) : v + (255 - v) * t)); return '#' + c.map(v => v.toString(16).padStart(2, '0')).join(''); };
    const COLN = { primary: ['Primary', 'Links, icons and tints'], accent: ['Accent', 'Highlights and badges'], text: ['Text', 'Headings and body text'], bg: ['Background', 'Behind the page'], button: ['Button', 'Button background'], buttonText: ['On button', 'Words on buttons'] };
    const tile = (key, name, use, v, opts) => { const o = opts || {}, open = colOpen === key;
      return '<div class="bkcs__t' + (open ? ' is-open' : '') + '"><button type="button" class="bkcs__sw" data-colopen="' + key + '" aria-expanded="' + open + '" aria-label="' + esc(name) + ', ' + v.toUpperCase() + '" style="background:' + v + '">' +
        (o.bad ? '<span class="bkcs__bad" title="Hard to read">!</span>' : '') + (o.changed ? '<span class="bkcs__ch" title="Changed from the website"></span>' : '') + '</button>' +
        '<span class="bkcs__n" title="' + esc(name) + '">' + esc(name) + '</span><span class="bkcs__v">' + v.toUpperCase() + '</span>' +
        (open ? '<div class="bkcs__pop" role="dialog" aria-label="' + esc(name) + '"><p class="bkcs__ph"><b>' + esc(name) + '</b><small>' + esc(use) + '</small></p>' +
          '<div class="bkcs__sh" role="group" aria-label="Shades">' + [-.5, -.32, -.16, 0, .25, .5, .75].map(t => { const c = t ? mix(v, t) : v; return '<button type="button" data-colset="' + key + '|' + c + '" style="background:' + c + '" aria-label="' + c.toUpperCase() + '"' + (t ? '' : ' aria-pressed="true"') + '></button>'; }).join('') + '</div>' +
          '<label class="bkcs__hex"><i style="background:' + v + '"></i><input class="text" value="' + v.toUpperCase() + '" ' + o.hexAttr + ' maxlength="7" spellcheck="false" autocomplete="off" aria-label="' + esc(name) + ' colour code"></label>' +
          (o.ratio ? '<p class="bkcs__rt ' + (o.ratio[0] >= 4.5 ? 'ok' : 'bad') + '">' + (o.ratio[0] >= 4.5 ? '✓ Easy to read ' : '! Hard to read ') + o.ratio[1] + ' · ' + o.ratio[0].toFixed(1) + ':1</p>' : '') +
          (o.foot || '') + '</div>' : '') + '</div>'; };
    const core = DS_COL.map(([k]) => { const r = k === 'text' ? [tOnBg, 'on the background'] : k === 'buttonText' ? [wOnP, 'on buttons'] : k === 'button' ? [wOnP, 'with its text'] : null, ch = C[k].v !== C[k].orig;
      return tile('c:' + k, COLN[k][0], COLN[k][1] + (C[k].from ? ' · ' + C[k].from : ''), C[k].v, { bad: r && r[0] < 4.5, changed: ch, ratio: r, hexAttr: 'data-hex="' + k + '"',
        foot: ch ? '<button type="button" class="dslink2" data-colreset="' + k + '">Use the website’s ' + C[k].orig.toUpperCase() + '</button>' : '' }); }).join('');
    const extra = d.palette.map((x, i) => tile('p:' + i, x.name, (x.group || 'Your colours') + (x.note ? ' · ' + x.note : ''), x.v, { hexAttr: 'data-plhex="' + i + '"',
      foot: '<button type="button" class="dslink2 is-del" data-plrm="' + i + '">Remove ' + esc(x.name) + '</button>' })).join('');
    L += sec('colors', 'Colour palette', '', '<div class="bkcs">' + core + extra + '<div class="bkcs__t"><button type="button" class="bkcs__sw bkcs__add" data-pladd aria-label="Add colour">' + ic(IC.plus) + '</button><span class="bkcs__n">Add colour</span></div></div>' +
      (wOnP < 4.5 || tOnBg < 4.5 ? '<p class="bt__warn">' + ic(IC.warn) + (wOnP < 4.5 ? 'Button text is hard to read (' + wOnP.toFixed(1) + ':1). Pick a darker button or a lighter text colour.' : 'Text is hard to read on the background. Try a darker text colour.') + '</p>' : '') +
      (palSug ? '<div class="bkpal">' + PALS.map(([n, sub, f], i) => '<div class="bkpal__o"><span class="bkpal__dots">' + DS_COL.map(([k]) => '<i style="background:' + f(C[k].v, k) + '"></i>').join('') + '</span><span><b>' + n + '</b><small>' + sub + '</small></span><button class="btn btn--secondary btn--sm" type="button" data-paluse="' + i + '">Use</button></div>').join('') + '</div>' : ''),
      '<span class="bk__acts">' + back(DS_COL.some(([k]) => C[k].v !== C[k].orig), 'colors') + '<button class="btn btn--secondary btn--sm" type="button" data-palsug aria-expanded="' + palSug + '">' + ic(IC.spark) + 'Generate palette</button></span>');
    // 8. corners and 9. shadow
    L += sec('corners', 'Corner radius', 'Click one to use it on buttons, search and cards.', '<div class="bkrad" role="radiogroup" aria-label="Corner radius used on the Help Center">' + Object.keys(d.radii).map(k => { const px = d.radii[k], on = d.rUse === k, mine = !(k in DS_RADII), note = (d.rNotes || {})[k];
        return '<div class="bkrad__i' + (on ? ' is-on' : '') + '"><button type="button" class="bkrad__sw" role="radio" aria-checked="' + on + '" data-rad="' + k + '" aria-label="' + k + ', ' + px + ' px"><i style="border-radius:' + px + 'px"></i>' + (on ? '<span class="bksel" aria-hidden="true">' + DS_SVGI('<path d="M5 12l5 5 9-10"/>') + '</span>' : '') + '</button><span class="bkrad__n">' + (on ? '<b>' + k + '</b> · in use' : k) + '</span>' +
          '<label class="bkrad__in"><input type="number" min="0" max="99" step="1" inputmode="numeric" value="' + px + '" data-radpx="' + k + '" aria-label="' + k + ' radius in pixels"><span>px</span></label>' + (note ? '<small class="bkrad__note">' + esc(note) + '</small>' : '') + (mine ? '<button type="button" class="bklg__x bkrad__x" data-radrm="' + esc(k) + '" aria-label="Remove ' + esc(k) + '">' + ic(IC.x) + '</button>' : '') + '</div>'; }).join('') + '</div>',
      '<span class="bk__acts">' + back(JSON.stringify(d.radii) !== JSON.stringify(DS_RADII) || d.corners !== d.cornersOrig, 'corners') + '<button class="btn btn--secondary btn--sm" type="button" data-radadd>' + ic(IC.plus) + 'Add radius</button></span>');
    const spMax = Math.max(...d.space, 1);
    L += sec('space', 'Spacing scale', 'Space inside and between buttons, fields, questions and articles.', '<div class="bksp" role="table" aria-label="Spacing scale" style="--ds-p:' + C.primary.v + '"><div class="bksp__r bksp__hd" role="row"><span role="columnheader">Token</span><span role="columnheader">Size</span><span role="columnheader">Value</span></div>' + d.space.map((px, i) => '<div class="bksp__r" role="row"><span class="bksp__n" role="cell"><code>--sp-' + (i + 1) + '</code><small>' + (px / 16) + ' rem</small></span><span class="bksp__bar" role="cell"><i style="width:' + Math.max(2, Math.min(px, 128)) + 'px"></i></span>' +
      '<label class="bkrad__in bksp__in" role="cell"><input type="number" min="0" max="128" step="1" inputmode="numeric" value="' + px + '" data-sppx="' + i + '" aria-label="--sp-' + (i + 1) + ' in pixels"><span>px</span></label></div>').join('') + '</div>',
      back(d.space.join() !== DS_SPACE.join(), 'space', 'Use the default'));
    const fqDemo = (st, icn) => '<div class="' + dsFaqCls({ faq: { style: st, icon: icn } }) + ' bkfq__demo" aria-hidden="true"><details><summary><span></span><i></i></summary></details><details><summary><span></span><i></i></summary></details></div>';
    L += sec('faq', 'FAQ', 'Used on the Help Center and wiki.', '<div class="bkfq" role="radiogroup" aria-label="FAQ style">' + DS_FAQ_ST.map(([k, l, x]) => { const on = d.faq.style === k;
        return '<button type="button" class="bkfq__t' + (on ? ' is-on' : '') + '" role="radio" aria-checked="' + on + '" data-fqs="' + k + '">' + fqDemo(k, d.faq.icon) + '<b>' + (on ? '<span class="bksel bksel--in" aria-hidden="true">' + DS_SVGI('<path d="M5 12l5 5 9-10"/>') + '</span>' : '') + l + '</b><span>' + x + '</span>' + (k === d.faqOrig.style ? '<small class="bkfq__web">On your website</small>' : '') + '</button>'; }).join('') + '</div>',
      '<span class="bk__acts">' + back(d.faq.style !== d.faqOrig.style || d.faq.icon !== d.faqOrig.icon, 'faq', 'Use the website’s') + '<span class="bkseg bkseg--sm" role="radiogroup" aria-label="FAQ icon">' + DS_FAQ_IC.map(([k, l]) => '<button type="button" role="radio" aria-checked="' + (d.faq.icon === k) + '" data-fqi="' + k + '">' + l + '</button>').join('') + '</span></span>');
    L += sec('shadow', 'Shadow', 'How much cards lift off the page.', '<div class="bkt bkt--sh" role="group" aria-label="Shadow">' + [['none', 'None'], ['sm', 'Small'], ['md', 'Medium'], ['lg', 'Large']].map(([v, l]) => '<button type="button" data-shadow="' + v + '" aria-pressed="' + (d.shadow === v) + '"><i style="box-shadow:' + DS_SHADOW[v] + '"></i>' + l + '</button>').join('') + '</div>');
    // 10. sources and history
    const srcRow = (x, i) => { const sub = x.k === 'web' ? 'Website · ' + (x.n || d.nPages) + ' pages · read ' + esc(x.at || d.at) : x.k === 'figma' ? 'Figma · ' + x.n + ' variables and styles · read ' + esc(x.at) : x.k === 'file' ? 'Theme file · uploaded ' + esc(x.at) : 'Brand guide (PDF) · ' + x.n + ' pages · read ' + esc(x.at);
      const title = x.k === 'web' ? '<a href="https://' + esc(x.name) + '" target="_blank" rel="noopener">' + esc(x.name) + '</a>' : x.k === 'figma' && x.url ? '<a href="' + esc(x.url) + '" target="_blank" rel="noopener">' + esc(x.name) + '</a>' : esc(x.name);
      return '<li class="src"><span class="src__i src__i--' + x.k + '">' + DS_SVGI(SI[x.k]) + '</span><span class="src__t"><b>' + title + '</b><small>' + sub + '</small>' +
        (x.k === 'web' && x.extra && x.extra.length ? '<span class="src__x">' + x.extra.map((u, j) => '<span>' + esc(u) + '<button type="button" data-xrm="' + j + '" aria-label="Stop reading ' + esc(u) + '">×</button></span>').join('') + '</span>' : '') + '</span>' +
        (x.k === 'web' ? '<button class="btn btn--ghost btn--sm" type="button" data-refetch>Read again</button>' : '<button class="btn btn--ghost btn--sm" type="button" data-srcrm="' + i + '">Remove</button>') + '</li>'; };
    const has = (k) => d.sources.some(x => x.k === k);
    // the live preview: real lojo parts in this brand
    const P = '<div class="bkpv__b" id="bkPv" style="' + dsVars(d) + ';--ds-r:' + d.radii[d.rUse] + 'px;' + d.space.map((v, i) => '--sp-' + (i + 1) + ':' + v + 'px').join(';') + ';--ds-sh:' + DS_SHADOW[d.shadow] + ';--ds-hw:' + d.headW + ';--ds-bw:' + d.bodyW + '">' + preview(d) + '</div>';
    B.innerHTML = '<div class="bkw"><div class="bkl">' + L + '</div><aside class="bkpv" aria-label="Preview"><div class="bkpv__h"><span class="bk__ic" aria-hidden="true">' + DS_SVGI(BK_IC.preview) + '</span><span class="bkpv__t"><b>Preview</b><small>Your brand on the Help Center’s parts</small></span><small>' + (ch.length ? '<i class="bk__dot"></i>Unsaved' : '<i class="live"></i>Live') + '</small></div>' + P + '</aside></div>';
  }
  // the preview: every part the Help Center uses, in this brand, grouped like a component sheet
  const PV_GROUPS = [['header', 'Header', ''], ['search', 'Search', ''], ['topics', 'Topic cards', ''], ['articles', 'Article cards', ''], ['faq', 'FAQ', ''], ['answer', 'Answer page', ''], ['recent', 'Recently updated', ''], ['help', 'Still need help', '']];
  const PI = { home: '<path d="M4 4h16M6 4v16M18 4v16M6 4c3 4 3 12 0 16M18 4c-3 4-3 12 0 16"/>', search: '<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/>', spark: '<path d="M12 3l1.8 4.7 4.7 1.8-4.7 1.8L12 16l-1.8-4.7L5.5 9.5l4.7-1.8z"/>', chev: '<path d="M6 9l6 6 6-6"/>', arrow: '<path d="M5 12h14M13 6l6 6-6 6"/>', back: '<path d="M19 12H5M11 18l-6-6 6-6"/>', ext: '<path d="M7 17L17 7M9 7h8v8"/>',
    copy: '<rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 8V5a1 1 0 0 0-1-1H5a1 1 0 0 0-1 1v10a1 1 0 0 0 1 1h3"/>', listen: '<path d="M11 5L6 9H3v6h3l5 4z"/><path d="M15.5 8.5a5 5 0 0 1 0 7M18.5 5.5a9 9 0 0 1 0 13"/>', share: '<circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4"/>',
    up: '<path d="M7 10v11M3 10h4l4-7a2 2 0 0 1 3 2l-1 5h6a2 2 0 0 1 2 2l-2 7a2 2 0 0 1-2 2H7"/>', down: '<path d="M17 14V3M21 14h-4l-4 7a2 2 0 0 1-3-2l1-5H5a2 2 0 0 1-2-2l2-7a2 2 0 0 1 2-2h10"/>', mic: '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/>',
    check: '<path d="M5 12l5 5 9-10"/>', info: '<circle cx="12" cy="12" r="9"/><path d="M12 16v-4M12 8h.01"/>', warn: '<path d="M12 9v4M12 17h.01"/><path d="M10.3 3.9L2 18a2 2 0 0 0 1.7 3h16.6a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"/>', clock: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    shield: '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/>', file: '<path d="M7 3h8l4 4v14H7z"/><path d="M15 3v4h4M10 12h5M10 16h5"/>', heart: '<path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1-1.1a5.5 5.5 0 0 0-7.8 7.8l1 1.1L12 21l7.8-7.5 1-1.1a5.5 5.5 0 0 0 0-7.8z"/>', card: '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 10h18"/>',
    paw: '<circle cx="7" cy="9" r="2"/><circle cx="12" cy="6" r="2"/><circle cx="17" cy="9" r="2"/><path d="M8 16c0-2.5 1.8-4 4-4s4 1.5 4 4c0 1.7-1.3 2.5-4 2.5S8 17.7 8 16z"/>', mail: '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>', chat: '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/>', phone: '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>' };
  let pvOpen = { header: true, search: true, topics: true, articles: true, faq: true, answer: true, recent: true, help: true };
  const pi = (k, cls) => '<svg class="pvi' + (cls ? ' ' + cls : '') + '" viewBox="0 0 24 24" aria-hidden="true">' + PI[k] + '</svg>';
  // one example on the sheet: a small name and variant, then the part itself
  const item = (name, variant, body, wide) => '<div class="pvc' + (wide ? ' pvc--w' : '') + '"><p class="pvc__n">' + name + (variant ? '<small>' + variant + '</small>' : '') + '</p><div class="pvc__b">' + body + '</div></div>';
  function preview(d) {
    const tp = d.topics || ['Plans and cover', 'Claims', 'Vets', 'Payments'], ans = sample(d), K = dsIsCurtain(d);
    const X = K ? { cta: 'Book a visit', chips: ['Measuring', 'Delivery', 'Fabrics'], tops: [['shield', 'Measuring and fitting', 2], ['card', 'Orders and payments', 2], ['home', 'Fabrics and care', 1]],
        arts: [['Your order', 'Measuring and fitting', 'How a home visit works, from measuring to fitting.'], ['Delivery', 'When your curtains arrive', 'Making times, delivery and what to expect.']],
        q1: ['How long do made-to-measure curtains take?', 'About 2 weeks from your home visit. We call you to book the fitting as soon as they are ready.', 'When your curtains arrive'], q2: ['Can I wash blackout curtains?', 'Most can be dry cleaned. Check the label sewn into the hem.'],
        ah: 'Free home visit', recent: [['Do you fit curtain rails too?', 'Tue 29 Sep'], ['Can I return made-to-measure curtains?', 'Mon 28 Sep']], help: [['phone', 'Book a home visit', 'We come to you'], ['mail', 'Email us', 'Reply within a day']] }
      : { cta: 'Get a quote', chips: ['Claims', 'Plans', 'Payments'], tops: [['shield', 'Plans', 2], ['card', 'Payments', 2], ['paw', 'Vets and care', 1]],
        arts: [['Your plan', 'Plans and cover', 'What Oslo covers for cats and dogs.'], ['Claims', 'Making a claim', 'How to send a claim and get paid.']],
        q1: ['How long does a claim take?', 'Most claims are paid within 3 working days. You get an email as soon as it is done.', 'Making a claim'], q2: ['Can I visit any vet?', 'Yes, any licensed vet in the UAE.'],
        ah: 'Dental cleaning', recent: [['Which payment methods can I use?', 'Tue 29 Sep'], ['When does my policy start?', 'Mon 28 Sep']], help: [['phone', 'Request a callback', 'We call you back'], ['mail', 'Email us', 'Reply within a few hours']] };
    const G = {
      header: item('Top bar', '', '<div class="pt-hdr"><img src="' + esc(d.logo) + '" alt="' + esc(d.name) + ' logo"><span class="pt-btn pt-btn--s">' + X.cta + '</span></div>', true),
      search: item('Search or ask', '', '<p class="pt-h1 pt-h1--c">How can we help?</p><div class="pt-q">' + pi('search', 'pt-q__i') + '<span>Search or ask anything…</span><em>' + pi('spark', 'pvi--s') + 'Ask AI</em></div><span class="pt-chips">' + X.chips.map(c => '<span>' + c + '</span>').join('') + '</span>', true),
      topics: item('Topic', '', '<div class="pt-tops">' + X.tops.map(([ic, t, n]) => '<span class="pt-top"><i>' + pi(ic) + '</i><b>' + t + '</b><small>' + n + (n > 1 ? ' answers' : ' answer') + '</small></span>').join('') + '</div>', true),
      articles: item('Article', '', '<div class="pt-arts">' + X.arts.map(([c, t, x]) => '<span class="pt-art"><small>' + c + '</small><b>' + t + '</b><span>' + x + '</span><em>Updated 18 Dec · 2 sections</em></span>').join('') + '</div>', true),
      faq: item('Question', '', '<div class="' + dsFaqCls(d) + '"><details open><summary><span>' + X.q1[0] + '</span><i aria-hidden="true"></i></summary><div><p>' + X.q1[1] + '</p><span class="pt-a">Read the article: ' + X.q1[2] + ' ' + pi('arrow', 'pvi--s') + '</span></div></details><details><summary><span>' + X.q2[0] + '</span><i aria-hidden="true"></i></summary><div><p>' + X.q2[1] + '</p></div></details></div>', true),
      answer: item('Answer', '', '<span class="pt-badge pt-badge--ok">' + pi('check', 'pvi--s') + 'Verified · ' + esc(d.at) + '</span><p class="pt-h1">' + X.ah + '</p><p class="pt-body">' + esc(ans) + '</p>' +
        '<span class="pt-fb">Was this helpful? <span class="pt-btn o pt-btn--s">' + pi('up', 'pvi--s') + 'Yes</span><span class="pt-btn o pt-btn--s">' + pi('down', 'pvi--s') + 'No</span></span>', true),
      recent: item('List', '', '<div class="pt-rel">' + X.recent.map(([q, at]) => '<span><span class="pt-rel__t">' + q + '<small>Updated ' + at + '</small></span>' + pi('arrow', 'pvi--s pt-rel__a') + '</span>').join('') + '</div>', true),
      help: item('Ways to reach you', '', '<div class="pt-help">' + X.help.map(([ic, t, x]) => '<span class="pt-hc"><i>' + pi(ic) + '</i><span><b>' + t + '</b><small>' + x + '</small></span>' + pi('arrow', 'pvi--s') + '</span>').join('') + '</div>', true),
    };
    return PV_GROUPS.map(([k, t, sub]) => '<section class="pvg"><button type="button" class="pvg__h" data-pvg="' + k + '" aria-expanded="' + pvOpen[k] + '"><span><b>' + t + '</b><small>' + sub + '</small></span>' + pi('chev') + '</button>' + (pvOpen[k] ? '<div class="pvg__b">' + G[k] + '</div>' : '') + '</section>').join('');
  }
  // four ways to bring in a design system: the website, Figma, a theme file, a brand guide
  let srcMenu = false;
  let tab = 'web', extra = [], figConn = false, figBusy = false, addKind = null, busy = '';
  const SI = { web: '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z"/>',
    figma: '<path d="M9 3h3v6H9a3 3 0 0 1 0-6zM12 3h3a3 3 0 0 1 0 6h-3zM9 9h3v6H9a3 3 0 0 1 0-6zM12 12a3 3 0 1 1 6 0 3 3 0 0 1-6 0zM9 15h3v3a3 3 0 1 1-3-3z"/>',
    file: '<path d="M7 3h8l4 4v14H7z"/><path d="M15 3v4h4M10 13l-2 2 2 2M14 13l2 2-2 2"/>', pdf: '<path d="M7 3h8l4 4v14H7z"/><path d="M15 3v4h4M10 12h5M10 16h5"/>' };
  const TABS = [['web', 'Website'], ['figma', 'Figma'], ['file', 'Theme file'], ['pdf', 'Brand guide']];
  const syncExtra = () => { B.querySelectorAll('[data-xurl]').forEach(i => { extra[+i.dataset.xurl] = i.value; }); };
  const cleanUrl = (v) => v.trim().replace(/^https?:\/\//, '').replace(/\/+$/, '').toLowerCase();
  const okUrl = (v) => /^[a-z0-9-]+(\.[a-z0-9-]+)+(\/\S*)?$/.test(v);
  function srcForm(k, mode) {
    const add = mode === 'add', err = '<p class="dserr" id="dsErr" role="alert">' + esc(urlErr) + '</p>', I = (p) => DS_SVGI(p).replace('<svg ', '<svg class="dsi" ');
    const cancel = add ? '<button class="btn btn--ghost btn--sm" type="button" data-srccancel>Cancel</button>' : '';
    if (k === 'web') return '<form class="dssf" data-sf="web" novalidate>' +
      (add ? '' : '<label class="dsfl" for="dsUrl">Website</label><div class="dsin"><span>https://</span><input id="dsUrl" placeholder="yourcompany.com" autocomplete="off" value="' + esc(run && run.site || '') + '"' + (urlErr ? ' aria-invalid="true" aria-describedby="dsErr"' : '') + '></div>') +
      '<div class="dsfl dsfl--row"><label for="dsX0">' + (add ? 'Another website or page' : 'More pages <small>(optional)</small>') + '</label>' + (add ? '' : '<button type="button" class="dslink2" data-addurl>+ Add URL</button>') + '</div>' +
      (add ? '<div class="dsin"><span>https://</span><input id="dsX0" data-xurl="0" placeholder="help.yourcompany.com" autocomplete="off" value="' + esc(extra[0] || '') + '"></div>'
        : (extra.length ? extra : ['']).map((v, i) => '<div class="dsin"><span>https://</span><input id="dsX' + i + '" data-xurl="' + i + '" placeholder="' + (i ? 'yourcompany.com/brand' : 'help.yourcompany.com') + '" autocomplete="off" value="' + esc(v || '') + '">' + (i ? '<button type="button" class="dsin__x" data-rmurl="' + i + '" aria-label="Remove this URL">×</button>' : '') + '</div>').join('')) +
      '<p class="dshint">Your help center, a style page, or any page that shows your brand.</p>' + err +
      '<div class="dssf__a">' + cancel + '<button class="btn btn--primary' + (add ? ' btn--sm' : ' dssf__go') + '" type="submit">' + (add ? 'Add' : 'Read my website') + '</button></div></form>';
    if (k === 'figma') return '<form class="dssf" data-sf="figma" novalidate>' + (!figConn ? '<div class="dsfig"><span class="dsfig__i">' + DS_SVGI(SI.figma) + '</span><div><b>Connect Figma</b><p>lojo reads colour variables, text styles, corners and your logo from one file. It only reads; it never changes your file.</p></div></div>' +
        '<div class="dssf__a">' + cancel + '<button class="btn btn--primary' + (add ? ' btn--sm' : ' dssf__go') + '" type="button" data-figconn' + (figBusy ? ' disabled' : '') + '>' + (figBusy ? 'Connecting…' : 'Connect Figma') + '</button></div>'
      : '<p class="dsconn">' + I('<path d="M5 12l5 5 9-10"/>') + 'Figma connected</p><label class="dsfl" for="dsFig">Figma file link</label><div class="dsin"><input id="dsFig" placeholder="https://www.figma.com/design/…" autocomplete="off"' + (urlErr ? ' aria-invalid="true" aria-describedby="dsErr"' : '') + '></div>' +
        '<p class="dshint">Open your brand file in Figma, choose Share → Copy link, and paste it here.</p>' + err +
        '<div class="dssf__a">' + cancel + '<button class="btn btn--primary' + (add ? ' btn--sm' : ' dssf__go') + '" type="submit"' + (busy === 'figma' ? ' disabled' : '') + '>' + (busy === 'figma' ? 'Reading…' : 'Read the file') + '</button></div>') +
      (DS_KIT_URL ? '<p class="dskit">No brand file yet? <a href="' + DS_KIT_URL + '" target="_blank" rel="noopener">Duplicate the lojo starter kit</a>, put in your colours and fonts, then paste its link.</p>' : '') + '</form>';
    if (k === 'file') return '<div class="dssf" data-sf="file"><div class="dsdl"><span class="dsfig__i">' + DS_SVGI(SI.file) + '</span><div><b>Start from the sample</b><p>A short file with your colours, fonts, corners and tone of voice. Change the values, keep the names.</p></div><a class="btn btn--secondary btn--sm" href="assets/lojo-theme-sample.json" download="lojo-theme.json">' + I('<path d="M12 4v12M7 11l5 5 5-5"/><path d="M4 20h16"/>') + 'Download sample</a></div>' +
      '<label class="dsdrop"><input type="file" id="dsTheme" accept=".json,application/json">' + I('<path d="M12 16V4M7 9l5-5 5 5"/><path d="M4 16v3a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-3"/>') + '<b>Upload your theme file</b><small>lojo-theme.json · up to 1 MB</small></label>' + err +
      (add ? '<div class="dssf__a">' + cancel + '</div>' : '') + '</div>';
    return '<div class="dssf" data-sf="pdf"><label class="dsdrop"><input type="file" id="dsPdf" accept=".pdf,application/pdf">' + I('<path d="M12 16V4M7 9l5-5 5 5"/><path d="M4 16v3a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-3"/>') + '<b>' + (busy === 'pdf' ? 'Reading your brand guide…' : 'Upload your brand guide') + '</b><small>PDF · up to 20 MB · lojo reads colours, fonts and tone of voice</small></label>' + err +
      (add ? '<div class="dssf__a">' + cancel + '</div>' : '') + '</div>';
  }
  function drawEmpty() {
    const isNew = DS_EDIT === '__new', again = creating && dsCur();
    root.querySelector('h2').textContent = isNew ? 'New design system' : 'Design system'; const crb = root.querySelector('[data-dscrumb]'); crb.hidden = false;
    crb.innerHTML = '<button type="button" class="bkcrumb__a" data-dslist>Design system</button>' + DS_SVGI('<path d="M9 6l6 6-6 6"/>') + '<span aria-current="page">' + (isNew ? 'New' : esc((dsCur() || {}).name || '')) + '</span>';
    A.innerHTML = again || isNew ? '<button class="btn btn--secondary btn--sm" type="button" data-bkcancel>Cancel</button>' : '';
    root.querySelector('[data-dsstat]').innerHTML = isNew ? 'It isn’t used anywhere until you approve it and make it the default, or pick it in the Help Center.' : again ? 'Your current brand stays as it is until lojo has read the new one and you save it.' : 'Your logo, colours and fonts, in one place.';
    const all = []; Object.keys(ST.dsLib).forEach(k => (ST.dsLib[k].items || []).forEach(x => all.push([k, x])));
    const copyRow = isNew && all.length ? '<p class="dsfl bkcr__h">Copy one you have <small>(optional)</small></p><div class="bkcopy">' + all.map(([k, x]) => '<button type="button" class="bkcopy__b" data-dscopy="' + k + '|' + x.id + '"><img src="' + x.logo + '" alt=""><span><b>' + esc(x.name) + '</b><small>' + (k === dsWsKey() ? 'This workspace' : esc(((ST.workspaces || []).find(w => w.slug === k) || {}).name || k)) + '</small></span></button>').join('') + '</div><p class="dsfl bkcr__or">Or start from</p>' : '';
    B.innerHTML = '<section class="dscard dsempty bkcr"><h2>Create your design system</h2><p class="sub">Tell lojo who you are and where to look. It builds your logo, colours and fonts in a few seconds.</p>' +
      '<div class="bkcr__desc"><div class="bkcr__lg"><p class="dsfl">Logo</p><button type="button" class="bkcr__logo" data-bklogo aria-label="' + (cLogo ? 'Change your logo' : 'Add your logo') + '">' + (cLogo ? '<img src="' + cLogo + '" alt="">' : ic(IC.up) + '<span>Upload</span>') + '</button></div>' +
      '<div><label class="dsfl" for="bkDesc">Describe your brand <small>(optional)</small></label><textarea class="text" id="bkDesc" rows="3" maxlength="400" placeholder="e.g. Pet insurance for dogs and cats. Friendly, plain words, fast claims.">' + esc(cDesc) + '</textarea>' + (cLogo ? '<button type="button" class="dslink2" data-bklogorm>Remove logo</button>' : '') + '</div>' +
      '<input type="file" id="bkLogoIn" accept="image/png,image/svg+xml,image/jpeg,image/webp" hidden></div>' +
      '<p class="dsfl bkcr__h">Add files <small>(optional, up to 10)</small></p><label class="dsdrop bkcr__drop"><input type="file" id="bkFiles" multiple accept=".pdf,.png,.jpg,.jpeg,.svg,.webp,.ttf,.otf,.woff,.woff2,.md,.txt">' + ic(IC.up) + '<b>Images, fonts or brand notes</b><small>PDF, PNG, SVG, font files or a .md file</small></label>' +
      (cFiles.length ? '<ul class="bkcr__files">' + cFiles.map((f, i) => '<li>' + ic('<path d="M7 3h8l4 4v14H7z"/><path d="M15 3v4h4"/>') + '<span>' + esc(f.name) + '</span><button type="button" data-bkfrm="' + i + '" aria-label="Remove ' + esc(f.name) + '">' + ic(IC.x) + '</button></li>').join('') + '</ul>' : '') +
      (copyRow || '<p class="dsfl bkcr__h">Start from</p>') + '<div class="dstabs" role="tablist" aria-label="Where your brand comes from">' + TABS.map(([k, l]) => '<button type="button" role="tab" data-dstab="' + k + '" aria-selected="' + (tab === k) + '">' + DS_SVGI(SI[k]) + l + '</button>').join('') + '</div>' +
      srcForm(tab, 'new') + '<p class="dsnote">' + (tab === 'web' ? 'lojo only reads public pages. Nothing changes on your website.' : tab === 'figma' ? 'Read only. You can disconnect Figma in Settings → Connections.' : tab === 'file' ? 'The file stays private to your company.' : 'The PDF stays private to your company.') + '</p></section>';
  }
  // what was typed or added in Create your brand goes into the new brand
  function applyCreate(data) { dsUp(data); if (cDesc.trim()) data.overview = cDesc.trim(); if (cLogo) { data.logo = cLogo; data.logoFrom = 'File you uploaded'; } if (cFiles.length) data.files = cFiles.slice(); cDesc = ''; cLogo = null; cFiles = []; draft = null; creating = false; return data; }
  const RUN_STEPS = { web: DS_STEPS, figma: [['Opening the file', ''], ['Reading colour variables', 'cols'], ['Reading text styles', 'Headings and body'], ['Reading corners and spacing', ''], ['Finding the logo', 'On the Foundations page']],
    pdf: [['Opening the PDF', 'pages'], ['Finding the logo', ''], ['Picking colours', 'cols'], ['Reading fonts', '']] };
  function drawRun() {
    const steps = RUN_STEPS[run.k || 'web'];
    A.innerHTML = ''; root.querySelector('[data-dsstat]').innerHTML = 'Reading ' + esc(run.label || run.site) + '…';
    const s = run.step, seed = run.data, pct = Math.round(s / steps.length * 100);
    B.innerHTML = '<section class="dscard dsrun" aria-live="polite"><h2>Reading ' + esc(run.label || run.site) + '</h2><p class="sub">This takes a few seconds. You can leave this page; lojo keeps going.</p><div class="dsbar" role="progressbar" aria-valuemin="0" aria-valuemax="100" aria-valuenow="' + pct + '" aria-label="Reading"><i style="width:' + pct + '%"></i></div><ol class="dssteps">' +
      steps.map(([t, x], i) => { const st = i < s ? 'is-done' : i === s ? 'is-now' : '';
        const ex = i < s ? (x === 'pages' ? '<em>' + seed.nPages + ' pages</em>' : x === 'cols' ? '<span class="dsmini">' + DS_COL.map(([k]) => '<b style="background:' + seed.colors[k].v + '"></b>').join('') + '</span>' : x ? '<em>' + x + '</em>' : '') : '';
        return '<li class="' + st + '"><i>' + (i < s ? '✓' : '') + '</i>' + t + ex + '</li>'; }).join('') + '</ol></section>';
  }
  function startRun(k, label, data, src, done) {
    run = { k, site: data.site, label, step: 0, data }; draw();
    const n = RUN_STEPS[k].length;
    const tick = () => { run.step++; if (run.step >= n) { data.sources = [src].concat(done || []); ST.ds.co = applyCreate(data); const co = dsCo(); if (co && k === 'web') co.site = data.site; save(); run = null; drop = false; extra = []; draw(); toast('Done. Check what lojo found, then save it.'); const b = root.querySelector('[data-confirm]'); if (b) b.focus(); return; } draw(); setTimeout(tick, 650); };
    setTimeout(tick, 650);
  }
  function fetchSite(site, more) {
    const old = d0(), keep = old ? (old.sources || []).filter(x => x.k !== 'web') : [], ex = more || (old && old.sources && (old.sources.find(x => x.k === 'web') || {}).extra) || [];
    const data = dsFrom(site); startRun('web', site, data, { k: 'web', name: site, n: data.nPages, at: dsToday(), extra: ex }, keep);
  }
  const figName = (u) => { const m = u.match(/figma\.com\/(?:design|file)\/[A-Za-z0-9]+\/([^?#/]+)/); return m ? decodeURIComponent(m[1]).replace(/-/g, ' ') : 'Brand file'; };
  function touch() { draw(); }
  B.addEventListener('submit', (e) => {
    e.preventDefault(); const f = e.target.closest('[data-sf]'), k = f && f.dataset.sf, add = !!addKind, d = d0(); syncExtra();
    const fail = (msg, id) => { urlErr = msg; draw(); const i = $(id); if (i) i.focus(); };
    if (k === 'web') {
      const xs = extra.map(cleanUrl).filter(Boolean), badX = xs.find(x => !okUrl(x));
      if (add) { if (!xs.length) return fail('Type a website address first.', 'dsX0'); if (badX) return fail('That doesn’t look like a website address. Try something like help.yourcompany.com.', 'dsX0');
        const w = d.sources.find(x => x.k === 'web'); w.extra = (w.extra || []).concat(xs.filter(x => !w.extra.includes(x))); dsLog('added ' + xs.join(', '), 'Sources'); urlErr = ''; extra = []; addKind = null; save(); draw(); toast('lojo reads ' + xs[0] + ' too. Changes it finds wait in your Inbox.'); return; }
      const v = cleanUrl($('dsUrl').value).replace(/\/.*$/, '');
      if (!okUrl(v)) return fail(v ? 'That doesn’t look like a website address. Try something like yourcompany.com.' : 'Type your website address first.', 'dsUrl');
      if (badX) return fail('Check ' + badX + ': it doesn’t look like a website address.', 'dsX0');
      urlErr = ''; fetchSite(v, xs); return;
    }
    if (k === 'figma') {
      const u = $('dsFig').value.trim();
      if (!/figma\.com\/(design|file)\/[A-Za-z0-9]{10,}/.test(u)) return fail(u ? 'That isn’t a Figma file link. In Figma, choose Share → Copy link.' : 'Paste the link to your Figma file first.', 'dsFig');
      urlErr = ''; const name = figName(u), src = { k: 'figma', name, n: 22, at: dsToday(), url: u };
      if (add) { busy = 'figma'; draw(); setTimeout(() => { busy = ''; d.sources.push(src); dsLog('Figma file added: ' + name, 'Sources'); addKind = null; save(); draw(); toast('Read 10 colour variables, 8 text styles and 4 corner sizes from ' + name + '. They match your brand.'); }, 1200); return; }
      startRun('figma', name, dsFrom(dsCo().site || DS_SEED.site), src);
    }
  });
  root.addEventListener('click', (e) => {
    const t = e.target, d = d0(); let q;
    if ((q = t.closest('[data-dstab]'))) { syncExtra(); tab = q.dataset.dstab; urlErr = ''; draw(); const n = root.querySelector('[data-dstab="' + tab + '"]'); if (n) n.focus(); return; }
    if (t.closest('[data-addurl]')) { syncExtra(); if (extra.length >= 4) { toast('Up to 4 more pages.'); return; } if (!extra.length) extra.push(''); extra.push(''); draw(); const i = $('dsX' + (extra.length - 1)); if (i) i.focus(); return; }
    if ((q = t.closest('[data-rmurl]'))) { syncExtra(); extra.splice(+q.dataset.rmurl, 1); draw(); return; }
    if (t.closest('[data-figconn]')) { figBusy = true; draw(); setTimeout(() => { figBusy = false; figConn = true; draw(); const i = $('dsFig'); if (i) i.focus(); toast('Figma connected. lojo can read your files; it never changes them.'); }, 900); return; }
    if (t.closest('[data-radadd]')) { radDlg(); return; }
    if (t.closest('[data-tyadd]')) { tyDlg(); return; }
    if (t.closest('[data-pladd]')) { plDlg(); return; }
    if ((q = t.closest('[data-tyrm]'))) { const d = ed(), x = d.types.splice(+q.dataset.tyrm, 1)[0]; draw(); toast('Removed ' + x.name + '.'); return; }
    if ((q = t.closest('[data-colopen]'))) { const k = q.dataset.colopen; colOpen = colOpen === k ? '' : k; draw(); keepFocus(colOpen ? '.bkcs__pop [aria-pressed="true"]' : '[data-colopen="' + k + '"]'); return; }
    if ((q = t.closest('[data-colset]'))) { const [k, c] = q.dataset.colset.split('|'), d = ed(); if (k[0] === 'c') d.colors[k.slice(2)].v = c; else d.palette[+k.slice(2)].v = c; draw(); keepFocus('[data-colset="' + k + '|' + c + '"]'); return; }
    if ((q = t.closest('[data-colreset]'))) { const k = q.dataset.colreset, d = ed(); d.colors[k].v = d.colors[k].orig; draw(); keepFocus('[data-colopen="c:' + k + '"]'); return; }
    if (colOpen && !t.closest('.bkcs__pop')) { colOpen = ''; draw(); }
    if ((q = t.closest('[data-plrm]'))) { colOpen = ''; const d = ed(), x = d.palette.splice(+q.dataset.plrm, 1)[0]; draw(); toast('Removed ' + x.name + '.'); return; }
    if ((q = t.closest('[data-radrm]'))) { const d = ed(), k = q.dataset.radrm; delete d.radii[k]; if (d.rNotes) delete d.rNotes[k]; if (d.rUse === k) { d.rUse = 'md'; d.corners = dsCornerOf(d.radii.md); } draw(); toast('Removed ' + k + '.'); return; }
    if ((q = t.closest('[data-fqs]'))) { ed().faq.style = q.dataset.fqs; draw(); keepFocus('[data-fqs="' + q.dataset.fqs + '"]'); return; }
    if ((q = t.closest('[data-fqi]'))) { ed().faq.icon = q.dataset.fqi; draw(); keepFocus('[data-fqi="' + q.dataset.fqi + '"]'); return; }
    if (t.closest('[data-dsnew]')) { DS_EDIT = '__new'; view = 'edit'; creating = true; tab = 'web'; draw(); keepFocus('#bkDesc'); return; }
    if (t.closest('[data-dslist]')) { backToList(); return; }
    if ((q = t.closest('[data-dsmenu]'))) { menuId = menuId === q.dataset.dsmenu ? '' : q.dataset.dsmenu; draw(); keepFocus(menuId ? '.bkcard__m [role=menuitem]' : '[data-dsmenu="' + q.dataset.dsmenu + '"]'); return; }
    if ((q = t.closest('[data-dsedit]'))) { openEdit(q.dataset.dsedit); return; }
    if ((q = t.closest('[data-dsdup]'))) { menuId = ''; const c = dupDs(q.dataset.dsdup); draw(); toast(c.name + ' made. It isn’t used anywhere until you make it the default.'); return; }
    if ((q = t.closest('[data-dsdef]'))) { menuId = ''; draw(); setDefault(q.dataset.dsdef); return; }
    if ((q = t.closest('[data-dsundef]'))) { menuId = ''; draw(); removeDefault(q.dataset.dsundef); return; }
    if ((q = t.closest('[data-dsdel]'))) { menuId = ''; draw(); delDs(q.dataset.dsdel); return; }
    if (t.closest('[data-dsdelno]')) { toast(dsLibW().items.length > 1 ? 'Set another design system as default first.' : 'A workspace needs one design system.'); return; }
    if ((q = t.closest('[data-dscopy]'))) { const [k, id] = q.dataset.dscopy.split('|'); DS_EDIT = null; creating = false; const c = dupDs(id, k); openEdit(c.id); toast('Copied. Change what you need, then approve it.'); return; }
    if (menuId && !t.closest('.bkcard__m')) { menuId = ''; draw(); }
    if ((q = t.closest('[data-ddv]'))) { ddPick(q.dataset.ddk, q.dataset.ddv); return; }
    if ((q = t.closest('[data-dd]'))) { const k = q.dataset.dd; ddOpen = ddOpen === k ? '' : k; draw(); keepFocus(ddOpen ? '.bkdd__m [aria-selected=true]' : '[data-dd="' + k + '"]'); if (ddOpen) { const m = root.querySelector('.bkdd__m [aria-selected=true]'); if (m) m.scrollIntoView({ block: 'nearest' }); } return; }
    if (ddOpen && !t.closest('.bkdd__m')) { ddOpen = ''; draw(); }
    if (t.closest('[data-srcmenu]')) { srcMenu = !srcMenu; draw(); keepFocus(srcMenu ? '.bkpop__m [role=menuitem]' : '[data-srcmenu]'); return; }
    if (srcMenu && !t.closest('.bkpop__m')) { srcMenu = false; draw(); }
    if ((q = t.closest('[data-srcadd]'))) { srcMenu = false; addKind = q.dataset.srcadd; urlErr = ''; extra = []; draw(); const f = root.querySelector('.bt--src .dssf input:not([type=file]), .bt--src .dssf button, .bt--src .dsdrop'); if (f) f.focus(); return; }
    if (t.closest('[data-srccancel]')) { addKind = null; urlErr = ''; draw(); return; }
    if ((q = t.closest('[data-srcrm]'))) { const i = +q.dataset.srcrm, x = d.sources[i]; if (!x) return; d.sources.splice(i, 1); dsLog('removed ' + DS_SRC[x.k].toLowerCase() + ' ' + x.name, 'Sources'); save(); draw(); toast(DS_SRC[x.k] + ' removed. Your brand stays as it is.'); return; }
    if ((q = t.closest('[data-xrm]'))) { const w = d.sources.find(x => x.k === 'web'); w.extra.splice(+q.dataset.xrm, 1); save(); draw(); return; }
    if (t.closest('[data-confirm]')) { d.status = 'ok'; d.okAt = dsToday(); d.by = ($('meName') || {}).textContent || 'you'; const hc = dsApplyHc(); save(); draw(); toast('Approved. The Help Center and wiki articles now use it.'); return; }
    if (t.closest('[data-refetch]')) { if (d && dsEdited(d)) { drop = true; draw(); root.scrollIntoView({ block: 'start', behavior: 'smooth' }); } else fetchSite(d ? d.site : ''); return; }
    if (t.closest('[data-dropx]')) { drop = false; draw(); return; }
    if (t.closest('[data-dropgo]')) { fetchSite(d.site); return; }
    if (t.closest('[data-hcapply]')) { dsApplyHc(); save(); draw(); toast('The Help Center uses your brand again.' + (ST.hc.status === 'live' ? ' Publish it to put it live.' : '')); return; }
    if (t.closest('[data-logo]')) { $('dsLogo').click(); return; }
    if ((b = t.closest('[data-lgp]'))) { const d = ed(), l = d.logos[+b.dataset.lgp]; d.logo = l.src; d.logoFrom = l.site ? 'Site header' : 'File you uploaded'; draw(); keepFocus('[data-lgp="' + b.dataset.lgp + '"]'); return; }
    if ((b = t.closest('[data-lgrm]'))) { const d = ed(), i = +b.dataset.lgrm, l = d.logos[i]; d.logos.splice(i, 1); if (d.logo === l.src) { const w = d.logos.find(x => x.site) || d.logos[0]; d.logo = w.src; d.logoFrom = w.site ? 'Site header' : 'File you uploaded'; } draw(); toast('Logo removed.'); return; }
  });
  root.addEventListener('change', (e) => {
    if (e.target.id === 'dsTheme') { const f = e.target.files[0]; if (!f) return;
      if (f.size > 1024 * 1024) { urlErr = 'That file is over 1 MB. A theme file is usually a few KB.'; draw(); return; }
      f.text().then(txt => { let j; try { j = JSON.parse(txt); } catch (err) { urlErr = 'lojo couldn’t read ' + f.name + '. Check it’s a JSON file, or start again from the sample.'; draw(); return; }
        const cur = addKind ? ed() : d0(), r = dsFromTheme(j, cur ? cur.site : dsCo().site); if (r.err) { urlErr = r.err; draw(); return; }
        const src = { k: 'file', name: f.name, at: dsToday() }; urlErr = '';
        if (addKind && cur) { const n = r.d; ['colors', 'head', 'headOrig', 'headFound', 'body', 'bodyOrig', 'bodyFound', 'corners', 'cornersOrig', 'cornersFrom', 'tone', 'toneOrig', 'we', 'says', 'avoid'].forEach(k => { cur[k] = n[k]; });
          cur.sources = cur.sources.filter(x => x.k !== 'file').concat(src); dsLog('theme file ' + f.name, 'Sources'); addKind = null; touch(cur); toast('Theme file applied. Check it, then approve it.'); return; }
        r.d.sources = [src]; ST.ds.co = applyCreate(r.d); save(); draw(); toast('Read your theme file. Check it, then approve it.'); const b = root.querySelector('[data-confirm]'); if (b) b.focus(); });
      return; }
    if (e.target.id === 'dsPdf') { const f = e.target.files[0]; if (!f) return;
      if (f.size > 20 * 1024 * 1024) { urlErr = 'That file is over 20 MB. Try a smaller export of your brand guide.'; draw(); return; }
      urlErr = ''; const src = { k: 'pdf', name: f.name, n: 24, at: dsToday() }, cur = d0();
      if (addKind && cur) { busy = 'pdf'; draw(); setTimeout(() => { busy = ''; cur.sources = cur.sources.filter(x => x.k !== 'pdf').concat(src); dsLog('brand guide ' + f.name, 'Sources'); addKind = null; save(); draw(); toast('Read 24 pages. Your tone of voice and phrases to avoid match what lojo had.'); }, 1200); return; }
      startRun('pdf', f.name, dsFrom(dsCo().site || DS_SEED.site), src); return; }
    if (e.target.id === 'dsLogo') { const f = e.target.files[0]; if (!f) return;
      if (f.size > 1024 * 1024) { toast('That file is over 1 MB. Try a smaller one.'); return; }
      const nm = f.name.replace(/\.[^.]+$/, '').slice(0, 24) || 'logo'; const r = new FileReader(); r.onload = () => { const d = ed(); d.logos.push({ src: r.result, label: nm }); d.logo = r.result; d.logoFrom = 'File you uploaded'; draw(); toast('Logo added and set as primary. Save to use it.'); }; r.readAsDataURL(f); e.target.value = ''; }
  });
  // ---------- editing the draft
  const keepFocus = (sel) => { const n = root.querySelector(sel); if (n) n.focus(); };
  const livePv = () => { const d = d0(), pv = $('bkPv'); if (pv) { pv.setAttribute('style', dsVars(d) + ';--ds-r:' + d.radii[d.rUse] + 'px;' + d.space.map((v, i) => '--sp-' + (i + 1) + ':' + v + 'px').join(';') + ';--ds-sh:' + DS_SHADOW[d.shadow] + ';--ds-hw:' + d.headW + ';--ds-bw:' + d.bodyW); pv.innerHTML = preview(d); } };
  const head = () => { const ch = changed(); if (!ch.length) return draw(); const n = A.querySelector('.bkn'); if (n) n.textContent = ch.length + ' unsaved change' + (ch.length === 1 ? '' : 's'); else { const f = document.activeElement && document.activeElement.id; draw(); if (f) keepFocus('#' + f); } };
  function bkSave() {
    const d = draft; if (!d) return;
    bkErr = {};
    const what = changed().map(g => g[1]), first = dsCur().status !== 'ok';
    d.at = dsToday();
    if (first) { d.status = 'ok'; d.okAt = dsToday(); d.by = ($('meName') || {}).textContent || 'you'; }
    ST.ds.co = d; draft = null; dsLog(what.join(', ').replace(/, ([^,]*)$/, ' and $1'), 'Design system page');
    if (ST.hc && ST.hc.dsLink !== false) dsApplyHc();
    save(); draw(); toast(first ? 'Approved. The Help Center, wiki articles and answer drafts use your brand now.' : 'Saved. The Help Center, wiki articles and answer drafts use it now.');
  }
  function bkAdd(k, v) {
    v = (v || '').trim().replace(/\s+/g, ' '); if (!v) return false; const d = ed();
    if (k === 'rules') { if (d.rules.some(r => r.t.toLowerCase() === v.toLowerCase())) { toast('You already have that rule.'); return false; } d.rules.push({ t: v.charAt(0).toUpperCase() + v.slice(1), on: true }); return true; }
    const list = k === 'tone' ? d.tone : d.values, nv = v.charAt(0).toUpperCase() + v.slice(1);
    if (list.some(x => x.toLowerCase() === v.toLowerCase())) return false; if (list.length >= 8) { toast('Up to 8. Remove one first.'); return false; }
    list.push(nv); return true;
  }
  root.addEventListener('click', (e) => {
    const t = e.target; let b;
    if (t.closest('[data-bksave]')) { bkSave(); return; }
    if (t.closest('[data-bkdiscard]')) { draft = null; bkErr = {}; ruleEd = -1; draw(); toast('Changes discarded.'); return; }
    if (t.closest('[data-bknew]')) { creating = true; tab = 'web'; draw(); keepFocus('#bkDesc'); return; }
    if (t.closest('[data-bkcancel]')) { creating = false; cDesc = ''; cLogo = null; cFiles = []; if (DS_EDIT === '__new') { DS_EDIT = null; view = 'list'; } draw(); return; }
    if ((b = t.closest('[data-pvg]'))) { const k = b.dataset.pvg; pvOpen[k] = !pvOpen[k]; livePv(); keepFocus('[data-pvg="' + k + '"]'); return; }
    if (t.closest('[data-palsug]')) { palSug = !palSug; draw(); keepFocus('[data-palsug]'); return; }
    if ((b = t.closest('[data-paluse]'))) { const d = ed(), f = PALS[+b.dataset.paluse][2]; DS_COL.forEach(([k]) => { d.colors[k].v = f(d.colors[k].v, k); }); palSug = false; draw(); toast(PALS[+b.dataset.paluse][0] + ' palette. Save to use it.'); return; }
    if ((b = t.closest('[data-bkx]'))) { const d = ed(), k = b.dataset.bkx, list = k === 'tone' ? d.tone : d.values; if (k === 'tone' && list.length === 1) { toast('Keep at least one word for your tone.'); return; } list.splice(+b.dataset.i, 1); draw(); keepFocus('[data-bkadd="' + k + '"]'); return; }
    if ((b = t.closest('[data-bksug]'))) { if (bkAdd(b.dataset.bksug, b.dataset.v)) { draw(); keepFocus('[data-bkadd="' + b.dataset.bksug + '"]'); } return; }
    if ((b = t.closest('[data-bkron]'))) { const r = ed().rules[+b.dataset.bkron]; r.on = !r.on; draw(); keepFocus('[data-bkron="' + b.dataset.bkron + '"]'); return; }
    if ((b = t.closest('[data-bkred]'))) { ruleEd = +b.dataset.bkred; draw(); const i = root.querySelector('[data-bkrin]'); if (i) { i.focus(); i.select(); } return; }
    if ((b = t.closest('[data-bkrrm]'))) { const d = ed(), i = +b.dataset.bkrrm, r = d.rules[i]; d.rules.splice(i, 1); draw(); toast('Rule deleted: “' + r.t.slice(0, 40) + (r.t.length > 40 ? '…' : '') + '”. Discard to bring it back.'); keepFocus('[data-bkadd="rules"]'); return; }
    if (t.closest('[data-bkradd]')) { const i = root.querySelector('[data-bkadd="rules"]'); if (bkAdd('rules', i.value)) { draw(); keepFocus('[data-bkadd="rules"]'); } else i.focus(); return; }
    if ((b = t.closest('[data-bkrsug]'))) { const d = ed(), v = d.rulesSug[+b.dataset.bkrsug]; if (bkAdd('rules', v)) { d.rulesSug.splice(+b.dataset.bkrsug, 1); draw(); } return; }
    if ((b = t.closest('[data-rad]'))) { const d = ed(); d.rUse = b.dataset.rad; d.corners = dsCornerOf(d.radii[d.rUse]); draw(); keepFocus('[data-rad="' + b.dataset.rad + '"]'); return; }
    if ((b = t.closest('[data-shadow]'))) { ed().shadow = b.dataset.shadow; draw(); keepFocus('[data-shadow="' + b.dataset.shadow + '"]'); return; }
    if ((b = t.closest('[data-reset]'))) { const d = ed(), k = b.dataset.reset;
      if (k === 'colors') DS_COL.forEach(([c]) => { d.colors[c].v = d.colors[c].orig; });
      else if (k === 'tone') d.tone = d.toneOrig.slice();
      else if (k === 'logo') { const f = dsFrom(d.site); d.logo = f.logo; d.logoFrom = 'Site header'; d.logos = [{ src: f.logo, label: 'website', site: true }]; }
      else if (k === 'fonts') { d.head = d.headOrig; d.body = d.bodyOrig; d.headFam = ''; d.bodyFam = ''; d.headW = '700'; d.bodyW = '400'; }
      else if (k === 'space') d.space = DS_SPACE.slice();
      else if (k === 'faq') d.faq = Object.assign({}, d.faqOrig || DS_FAQ0);
      if (k === 'fonts') d.types = []; if (k === 'colors') d.palette = [];
      else if (k === 'corners') { d.corners = d.cornersOrig; d.radii = Object.assign({}, DS_RADII); d.rNotes = {}; d.rUse = { square: 'none', soft: 'md', round: 'full' }[d.corners] || 'md'; }
      else d[k] = d[k + 'Orig'];
      draw(); return; }
    if (t.closest('[data-bklogo]')) { $('bkLogoIn').click(); return; }
    if (t.closest('[data-bklogorm]')) { cLogo = null; draw(); return; }
    if ((b = t.closest('[data-bkfrm]'))) { cFiles.splice(+b.dataset.bkfrm, 1); draw(); return; }
  });
  root.addEventListener('input', (e) => {
    const t = e.target, f = t.dataset && t.dataset.bkf;
    if (f) { ed()[f] = t.value; if (bkErr[f] && t.value.trim()) { bkErr[f] = ''; t.removeAttribute('aria-invalid'); const m = $('bkErr-' + f); if (m) m.remove(); } head(); if (f !== 'we') livePv(); return; }
    if (t.id === 'bkDesc') { cDesc = t.value; return; }
    if (t.dataset && t.dataset.col) { const d = ed(); d.colors[t.dataset.col].v = t.value; t.parentNode.style.background = t.value; const h = root.querySelector('[data-hex="' + t.dataset.col + '"]'); if (h) h.value = t.value.toUpperCase(); livePv(); return; }
    if (t.dataset && t.dataset.sppx) { const n = Math.round(+t.value); if (t.value === '' || !(n >= 0 && n <= 128)) { t.setAttribute('aria-invalid', 'true'); return; } t.removeAttribute('aria-invalid');
      const d = ed(); d.space[+t.dataset.sppx] = n; const mx = Math.max(...d.space, 1); root.querySelectorAll('.bksp__bar i').forEach((b, i) => { b.style.width = Math.max(2, Math.min(d.space[i], 128)) + 'px'; const r = b.closest('.bksp__r').querySelector('.bksp__n small'); if (r) r.textContent = (d.space[i] / 16) + ' rem'; }); livePv(); head(); return; }
    if (t.dataset && t.dataset.radpx) { const n = Math.round(+t.value); if (t.value === '' || !(n >= 0 && n <= 99)) { t.setAttribute('aria-invalid', 'true'); return; } t.removeAttribute('aria-invalid');
      const d = ed(), k = t.dataset.radpx; d.radii[k] = n; if (d.rUse === k) d.corners = dsCornerOf(n); const sw = t.closest('.bkrad__i').querySelector('.bkrad__sw i'); if (sw) sw.style.borderRadius = n + 'px'; livePv(); head(); return; }
    if (t.dataset && t.dataset.plhex) { const v = t.value.trim(); if (!/^#?[0-9a-f]{6}$/i.test(v)) { t.setAttribute('aria-invalid', 'true'); return; } t.removeAttribute('aria-invalid'); ed().palette[+t.dataset.plhex].v = (v[0] === '#' ? v : '#' + v).toLowerCase(); livePv(); return; }
    if (t.dataset && t.dataset.hex) { const v = t.value.trim(); if (!/^#?[0-9a-f]{6}$/i.test(v)) { t.setAttribute('aria-invalid', 'true'); return; } t.removeAttribute('aria-invalid');
      const c = (v[0] === '#' ? v : '#' + v).toLowerCase(), k = t.dataset.hex; ed().colors[k].v = c; const p = root.querySelector('[data-col="' + k + '"]'); if (p) { p.value = c; p.parentNode.style.background = c; } livePv(); }
  });
  root.addEventListener('change', (e) => {
    const t = e.target;
    if (t.dataset && t.dataset.plhex) { draw(); keepFocus('[data-plhex="' + t.dataset.plhex + '"]'); return; }
    if (t.dataset && (t.dataset.col || t.dataset.hex)) { const k = t.dataset.col || t.dataset.hex, sel = t.dataset.col ? '[data-col="' + k + '"]' : '[data-hex="' + k + '"]'; draw(); keepFocus(sel); return; }
    if (t.dataset && t.dataset.bkfam) { const d = ed(), w = t.dataset.bkfam, v = t.value; if (v === d[w + 'Found']) { d[w + 'Fam'] = ''; d[w] = d[w + 'Orig']; } else { d[w + 'Fam'] = v; d[w] = serifOf(v); } dsLoadFonts(d); draw(); keepFocus('[data-bkfam="' + w + '"]'); return; }
    if (t.dataset && t.dataset.sppx) { const i = +t.dataset.sppx, n = Math.round(+t.value); if (t.value === '' || !(n >= 0 && n <= 128)) { t.value = d0().space[i]; toastError('Use a number from 0 to 128.'); } draw(); keepFocus('[data-sppx="' + i + '"]'); return; }
    if (t.dataset && t.dataset.radpx) { const k = t.dataset.radpx, n = Math.round(+t.value); if (t.value === '' || !(n >= 0 && n <= 99)) { t.value = d0().radii[k]; t.removeAttribute('aria-invalid'); toastError('Use a number from 0 to 99.'); } draw(); keepFocus('[data-radpx="' + k + '"]'); return; }
    if (t.dataset && t.dataset.bkw) { ed()[t.dataset.bkw + 'W'] = t.value; draw(); keepFocus('[data-bkw="' + t.dataset.bkw + '"]'); return; }
    if (t.dataset && t.dataset.bkf) { draw(); return; }
    if (t.id === 'bkLogoIn') { const fl = t.files[0]; t.value = ''; if (!fl) return; if (fl.size > 1024 * 1024) { toastError('That logo is over 1 MB. Try a smaller file.'); return; } const r = new FileReader(); r.onload = () => { cLogo = r.result; draw(); }; r.readAsDataURL(fl); return; }
    if (t.id === 'bkFiles') { const fs = [...t.files]; t.value = ''; const room = 10 - cFiles.length; if (fs.length > room) toast('Up to 10 files. Added the first ' + Math.max(0, room) + '.'); fs.slice(0, Math.max(0, room)).forEach(fl => cFiles.push({ name: fl.name, at: dsToday() })); draw(); }
  });
  root.addEventListener('keydown', (e) => {
    if (colOpen && e.key === 'Escape') { const k = colOpen; colOpen = ''; draw(); keepFocus('[data-colopen="' + k + '"]'); return; }
    if (menuId && e.key === 'Escape') { const k = menuId; menuId = ''; draw(); keepFocus('[data-dsmenu="' + k + '"]'); return; }
    if (menuId && (e.key === 'ArrowDown' || e.key === 'ArrowUp') && e.target.closest('.bkcard__m')) { e.preventDefault(); const it = [...root.querySelectorAll('.bkcard__m [role=menuitem]')], i = it.indexOf(e.target); it[(i + (e.key === 'ArrowDown' ? 1 : -1) + it.length) % it.length].focus(); return; }
    if (ddOpen && e.key === 'Escape') { const k = ddOpen; ddOpen = ''; draw(); keepFocus('[data-dd="' + k + '"]'); return; }
    if (ddOpen && (e.key === 'ArrowDown' || e.key === 'ArrowUp' || e.key === 'Home' || e.key === 'End') && e.target.closest('.bkdd__m')) { e.preventDefault(); const it = [...root.querySelectorAll('.bkdd__m [role=option]')], i = it.indexOf(e.target);
      const n = e.key === 'Home' ? 0 : e.key === 'End' ? it.length - 1 : (i + (e.key === 'ArrowDown' ? 1 : -1) + it.length) % it.length; it[n].focus(); return; }
    if (!ddOpen && (e.key === 'ArrowDown' || e.key === 'ArrowUp') && e.target.matches('[data-dd]')) { e.preventDefault(); e.target.click(); return; }
    if (srcMenu && e.key === 'Escape') { srcMenu = false; draw(); keepFocus('[data-srcmenu]'); return; }
    if (srcMenu && (e.key === 'ArrowDown' || e.key === 'ArrowUp') && e.target.closest('.bkpop__m')) { e.preventDefault(); const it = [...root.querySelectorAll('.bkpop__m [role=menuitem]')], i = it.indexOf(e.target); (it[(i + (e.key === 'ArrowDown' ? 1 : -1) + it.length) % it.length]).focus(); return; }
    const t = e.target;
    if (t.dataset && t.dataset.bkadd && e.key === 'Enter') { e.preventDefault(); const k = t.dataset.bkadd; if (bkAdd(k, t.value)) { draw(); keepFocus('[data-bkadd="' + k + '"]'); } return; }
    if (t.dataset && t.dataset.bkadd && e.key === 'Backspace' && !t.value && t.dataset.bkadd !== 'rules') { const d = ed(), list = t.dataset.bkadd === 'tone' ? d.tone : d.values; if (list.length > (t.dataset.bkadd === 'tone' ? 1 : 0)) { list.pop(); draw(); keepFocus('[data-bkadd="' + t.dataset.bkadd + '"]'); } return; }
    if (t.dataset && t.dataset.bkrin) { const i = +t.dataset.bkrin;
      if (e.key === 'Enter') { e.preventDefault(); const v = t.value.trim(); if (v) ed().rules[i].t = v; ruleEd = -1; draw(); keepFocus('[data-bkred="' + i + '"]'); }
      if (e.key === 'Escape') { e.preventDefault(); e.stopPropagation(); ruleEd = -1; draw(); keepFocus('[data-bkred="' + i + '"]'); } }
  });
  root.addEventListener('focusout', (e) => { const t = e.target; if (t.dataset && t.dataset.bkrin && ruleEd === +t.dataset.bkrin) { const v = t.value.trim(), d = d0(); if (v && v !== d.rules[ruleEd].t) ed().rules[ruleEd].t = v; ruleEd = -1; setTimeout(draw, 0); } });
  window.addEventListener('beforeunload', (e) => { if (changed().length) { e.preventDefault(); e.returnValue = ''; } });
  // the first time the Brand tab opens in a session, show lojo reading the website for a few seconds
  let seen = false; try { seen = sessionStorage.getItem('lojo-brand-read') === '1'; } catch (e) {}
  const cur0 = d0();
  if (cur0 && !seen && !run && root.id === 'dsPane') {
    run = { k: 'web', site: cur0.site, label: cur0.site, step: 0, data: cur0, intro: true }; draw();
    const n = RUN_STEPS.web.length, tick = () => { if (!run || !run.intro) return; run.step++; if (run.step >= n) { run = null; try { sessionStorage.setItem('lojo-brand-read', '1'); } catch (e) {} draw(); return; } draw(); setTimeout(tick, 600); };
    setTimeout(tick, 600);
  } else draw();
}
"""

DS_CSS = r"""
  .bkrad{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px 12px}
  @media (max-width:1250px){.bkrad{grid-template-columns:repeat(3,minmax(0,1fr))}}
  .bkrad__i{display:grid;gap:6px;min-width:0}
  .bkrad__sw{position:relative;height:84px;display:grid;place-items:center;border:0;border-radius:12px;background:var(--bg-soft);cursor:pointer;box-shadow:inset 0 0 0 1px transparent;transition:box-shadow .15s}
  .bkrad__sw:hover{box-shadow:inset 0 0 0 1px var(--line-2)}
  .bkrad__i.is-on .bkrad__sw{box-shadow:inset 0 0 0 2px var(--ink)}
  .bkrad__sw i{display:block;width:62%;max-width:72px;height:44px;border:1px solid #D9D6D0;background:#EEEBE6}
  .bkrad__sw b{position:absolute;top:6px;right:6px;padding:1px 6px;border-radius:999px;background:var(--ink);color:#fff;font-size:.6rem;font-weight:700}
  .bkrad__n{font-size:.8rem;color:var(--muted)}
  .bkrad__in{display:flex;align-items:center;height:36px;padding:0 10px 0 12px;border:1px solid var(--line-2);border-radius:9px;background:var(--panel)}
  .bkrad__in:focus-within{border-color:var(--ink)}
  .bkrad__in input{flex:1;min-width:0;width:100%;border:0;outline:0;background:none;font:inherit;font-size:.86rem;color:var(--ink);-moz-appearance:textfield}
  .bkrad__in input::-webkit-inner-spin-button,.bkrad__in input::-webkit-outer-spin-button{-webkit-appearance:none;margin:0}
  .bkrad__in input[aria-invalid="true"]{color:#B42318}
  .bkrad__in span{font-size:.82rem;color:var(--muted)}

  /* preview as a component sheet: groups you can fold, each example named with its variant */
  .bkpv__t{display:grid}.bkpv__t b{font-size:.9rem;color:var(--ink)}.bkpv__t small{font-size:.74rem;color:var(--muted)}
  .bkpv__b{padding:12px}
  .pvg{margin-bottom:10px;border-radius:14px;background:var(--panel);border:1px solid var(--line)}
  .pvg__h{display:flex;align-items:center;gap:10px;width:100%;padding:12px 14px;border:0;background:none;font:inherit;text-align:left;cursor:pointer;color:var(--ink);font-family:var(--body)}
  .pvg__h > span{flex:1;display:grid}.pvg__h b{font-size:.86rem}.pvg__h small{font-size:.72rem;color:var(--muted);font-weight:400}
  .pvg__h .pvi{width:16px;height:16px;color:var(--muted);transition:transform .15s}
  .pvg__h[aria-expanded="false"] .pvi{transform:rotate(-90deg)}
  .pvg__b{display:grid;grid-template-columns:1fr 1fr;gap:8px;padding:0 12px 12px}
  .pvc{min-width:0;padding:10px 12px 14px;border-radius:12px;background:var(--ds-bg);border:1px solid var(--line)}
  .pvc--w{grid-column:1/-1}
  .pvc__n{display:flex;align-items:baseline;gap:6px;margin:0 0 10px;font-family:var(--body);font-size:.62rem;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
  .pvc__n small{font-size:.6rem;font-weight:600;letter-spacing:.04em;opacity:.75}
  .pvc__b{font-family:var(--ds-bf);font-weight:var(--ds-bw);color:var(--ds-t)}
  .pvi{width:18px;height:18px;flex:none;fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}
  .pvi--s{width:14px;height:14px}
  .pt-btn{gap:6px}.pt-btn .pvi{width:15px;height:15px}
  .pt-btn--s{height:30px;padding:0 12px;font-size:.78rem;box-shadow:none}
  .pt-btn--full{display:flex;justify-content:center}
  .pt-a{display:inline-flex;align-items:center;gap:4px}
  .pt-seg{display:inline-flex;padding:3px;border-radius:calc(var(--ds-r) + 3px);background:color-mix(in srgb,var(--ds-p) 8%,#fff);font-size:.8rem}
  .pt-seg > *{padding:6px 14px;border-radius:var(--ds-r)}.pt-seg b{background:#fff;color:var(--ds-p);box-shadow:var(--ds-sh)}.pt-seg span{color:var(--ds-t);opacity:.7}
  .pt-fb{display:flex;align-items:center;gap:8px;flex-wrap:wrap;font-size:.84rem}
  .pt-faq{border:1px solid rgba(0,0,0,.08);border-radius:var(--ds-r);background:var(--ds-bg);box-shadow:var(--ds-sh)}
  .pt-faq summary{display:flex;align-items:center;gap:10px;padding:12px 14px;font-family:var(--ds-hf);font-weight:var(--ds-hw);font-size:.9rem;color:var(--ds-t);cursor:pointer;list-style:none}
  .pt-faq summary::-webkit-details-marker{display:none}
  .pt-faq summary .pvi{margin-left:auto;width:26px;height:26px;padding:5px;border-radius:50%;background:color-mix(in srgb,var(--ds-p) 10%,#fff);color:var(--ds-p);transition:transform .15s;box-sizing:border-box}
  .pt-faq[open] summary .pvi{transform:rotate(180deg)}
  .pt-faq p{margin:0;padding:0 14px 14px;font-size:.84rem;line-height:1.6}
  .pt-faql{display:grid;gap:6px}.pt-faq--l{box-shadow:none}
  .pt-crumb{display:inline-flex;align-items:center;gap:5px;font-size:.82rem;font-weight:600;color:var(--ds-p)}
  .pt-meta{display:flex;align-items:center;gap:8px;flex-wrap:wrap;font-size:.74rem;opacity:.85}
  .pt-h3{margin:12px 0 4px;font-family:var(--ds-hf);font-weight:var(--ds-hw);font-size:1rem}
  .pt-ul{margin:0;padding-left:20px;font-size:.84rem;line-height:1.6}.pt-ul li::marker{color:var(--ds-p)}
  .pt-call{display:flex;gap:10px;padding:12px 14px;border-radius:var(--ds-r);background:color-mix(in srgb,var(--ds-a) 12%,#fff);font-size:.82rem;line-height:1.5}
  .pt-call .pvi{color:var(--ds-a)}.pt-call b{display:block}
  .pt-tools{display:flex;gap:6px;flex-wrap:wrap}.pt-tools > span{display:inline-flex;align-items:center;gap:5px;height:30px;padding:0 12px;border:1px solid rgba(0,0,0,.1);border-radius:999px;font-size:.78rem;font-weight:600}
  .pt-rel{display:grid}.pt-rel > span{display:flex;align-items:center;gap:8px;padding:9px 2px;border-top:1px solid rgba(0,0,0,.07);font-size:.84rem;color:var(--ds-p);font-weight:600}
  .pt-rel > span:first-child{border-top:0}.pt-rel__a{margin-left:auto}
  .pt-q{gap:10px}.pt-q__i{color:var(--ds-p)}.pt-q__m{color:var(--ds-t);opacity:.5}
  .pt-q.is-on{border-color:var(--ds-p);box-shadow:0 0 0 3px color-mix(in srgb,var(--ds-p) 18%,transparent)}
  .pt-q__v{color:var(--ds-t)}.pt-caret{display:inline-block;width:1.5px;height:1em;margin-left:1px;vertical-align:-2px;background:var(--ds-t)}
  .pt-sug{display:grid;margin-top:4px;padding:4px;border:1px solid rgba(0,0,0,.08);border-radius:var(--ds-r);box-shadow:var(--ds-sh);font-size:.82rem}
  .pt-sug span{padding:7px 10px;border-radius:calc(var(--ds-r) - 4px)}.pt-sug span:first-child{background:color-mix(in srgb,var(--ds-p) 7%,#fff)}
  .pt-chips{display:flex;align-items:center;gap:6px;flex-wrap:wrap}.pt-chips small{font-size:.74rem;opacity:.7}
  .pt-chips span{height:28px;display:inline-flex;align-items:center;padding:0 12px;border-radius:999px;border:1px solid color-mix(in srgb,var(--ds-p) 28%,#fff);color:var(--ds-p);font-size:.78rem;font-weight:600}
  .pt-f{display:grid;gap:5px;font-size:.78rem;font-weight:600}
  .pt-in{display:flex;align-items:center;justify-content:space-between;height:38px;padding:0 12px;border:1px solid rgba(0,0,0,.14);border-radius:calc(var(--ds-r) * .5 + 4px);font-weight:400;font-size:.84rem;background:#fff}
  .pt-in.is-err{border-color:#C0392B;box-shadow:0 0 0 3px rgba(192,57,43,.12)}
  .pt-in--ta{height:64px;align-items:flex-start;padding-top:9px;opacity:.85}
  .pt-err{display:flex;align-items:center;gap:4px;color:#B42318;font-weight:500;font-size:.72rem}
  .pt-ch{display:grid;gap:8px;font-size:.84rem}.pt-ch > span{display:flex;align-items:center;gap:8px}
  .pt-rd{width:16px;height:16px;border-radius:50%;border:1.5px solid rgba(0,0,0,.3);box-sizing:border-box}.pt-rd.is-on{border:5px solid var(--ds-btn)}
  .pt-cb{width:16px;height:16px;border-radius:4px;display:grid;place-items:center;background:var(--ds-btn);color:var(--ds-btnt)}.pt-cb .pvi{width:12px;height:12px;stroke-width:3}
  .pt-badge{display:inline-flex;align-items:center;gap:4px;height:24px;padding:0 9px;border-radius:999px;background:rgba(0,0,0,.05);font-size:.72rem;font-weight:600}
  .pt-badge--ok{background:color-mix(in srgb,var(--ds-a) 16%,#fff);color:color-mix(in srgb,var(--ds-a) 70%,#000)}
  .pt-badge--hi{background:var(--ds-p);color:#fff}
  .pt-icons{display:flex;flex-wrap:wrap;gap:6px}
  .pt-icons + .pt-icons{margin-top:8px}
  .pvc__b > * + *{margin-top:10px}
  .pvc__b .pt-faq + .pt-faq{margin-top:6px}
  .pt-icons span{width:38px;height:38px;display:grid;place-items:center;border-radius:10px;border:1px solid rgba(0,0,0,.07);color:var(--ds-t)}
  .pt-icons--t span{border:0;border-radius:50%;background:color-mix(in srgb,var(--ds-p) 10%,#fff);color:var(--ds-p)}
  @media (max-width:1250px){.pvg__b{grid-template-columns:1fr}}

  /* Brand: settings on the left, a live preview on the right; edits wait for Save changes */
  .sec.spane:has(#dsPane){max-width:1280px}
  .dsstat{display:flex;flex-wrap:wrap;align-items:center;gap:6px 14px}
  .bkst{display:inline-flex;align-items:center;gap:6px;font-size:.8rem;font-weight:600;color:var(--ink)}
  .bkst i{width:7px;height:7px;border-radius:50%;background:#E8A400;box-shadow:0 0 0 3px rgba(232,164,0,.18)}
  .bkst.is-ok{color:#1F6B3E}
  .bkused{font-size:.8rem;color:var(--muted)}.bkused a{color:var(--ink);font-weight:600;text-decoration:underline;text-decoration-color:var(--line-2);text-underline-offset:3px}
  .bkn{font-size:.8rem;font-weight:600;color:#9A6B00;padding:4px 10px;border-radius:999px;background:#FFF6DD}
  .bkw{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.08fr);gap:20px;align-items:start}
  @media (max-width:1050px){.bkw{grid-template-columns:1fr}.bkpv{position:static!important;max-height:none!important}}
  .bkl{display:grid;gap:12px;min-width:0}
  .bk{background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:18px 20px;min-width:0;scroll-margin-top:16px}
  .bk__h{display:flex;align-items:center;gap:10px;margin-bottom:4px}
  .bk__h h3{display:flex;align-items:center;gap:8px;margin:0;font-size:.95rem;font-weight:700;color:var(--ink)}
  .bk__dot{display:inline-block;width:7px;height:7px;border-radius:50%;background:#E8A400}
  .bk .sr-only{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}
  .bk__reset{margin-left:auto;display:inline-flex;align-items:center;gap:5px;padding:4px 8px;border:0;border-radius:8px;background:none;font:inherit;font-size:.74rem;font-weight:600;color:var(--muted);cursor:pointer}
  .bk__reset:hover{background:var(--bg-soft);color:var(--ink)}
  .bk__reset .dsi{width:13px;height:13px}
  .bk__sub{margin:0 0 12px;font-size:.8rem;line-height:1.5;color:var(--muted)}
  .bk__h + .bk__sub{margin-top:0}
  .bk__h:has(+ :not(.bk__sub)){margin-bottom:12px}
  .bk__l{display:block;margin:12px 0 6px;font-size:.78rem;font-weight:600;color:var(--ink)}
  .bk__l:first-of-type{margin-top:4px}
  .bk__in,.bk__ta,.bk__sel{width:100%;box-sizing:border-box}
  .bk__ta{resize:vertical;min-height:72px;line-height:1.5}
  .bk__row{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
  .bk__hint{font-size:.74rem;color:var(--muted)}
  .bk__lg{display:grid!important;grid-template-columns:1fr 1fr;gap:8px;margin-bottom:12px}
  .bk__lg > div{height:72px!important;padding:0!important;display:grid;place-items:center;border-radius:12px}
  .bk__lg img{max-height:34px;max-width:70%}
  .bkf{display:flex;align-items:center;gap:16px;padding:10px 0}
  .bkf + .bkf{border-top:1px solid var(--line)}
  .bkf__aa{flex:none;width:64px;height:64px;display:grid;place-items:center;border-radius:12px;background:var(--bg-soft);font-size:2rem;line-height:1;color:var(--ink)}
  .bkf__m{flex:1;min-width:0;display:grid;gap:6px}.bkf__m b{font-size:.8rem}
  .bkf__m .bk__sel{flex:1;min-width:120px;width:auto}.bkf__m .bk__sel--w{flex:0 0 150px}
  .bkc{display:grid;gap:2px}
  .bkc__r{display:flex;align-items:center;gap:12px;padding:6px 6px 6px 0;border-radius:10px}
  .bkc__sw{position:relative;flex:none;width:36px;height:36px;border-radius:10px;box-shadow:inset 0 0 0 1px rgba(0,0,0,.1);cursor:pointer}
  .bkc__sw input{position:absolute;inset:0;width:100%;height:100%;opacity:0;cursor:pointer}
  .bkc__sw:focus-within{outline:2px solid var(--ink);outline-offset:2px}
  .bkc__t{flex:1;min-width:0;display:grid}.bkc__t b{font-size:.84rem}.bkc__t small{font-size:.74rem;color:var(--muted)}
  .bkc__t em{font-style:normal;font-size:.64rem;font-weight:700;padding:1px 6px;border-radius:999px;background:#F1ECFF;color:#5B3FC4;margin-left:4px;vertical-align:1px}
  .bkc__ok{flex:none;font-size:.68rem;font-weight:700;padding:2px 7px;border-radius:999px;white-space:nowrap}
  .bkc__ok.ok{background:#E7F5EC;color:#1F6B3E}.bkc__ok.bad{background:#FDECEC;color:#B42318}
  .bkc__hex{flex:none;width:92px!important;height:32px;font-family:ui-monospace,monospace;font-size:.78rem!important;text-transform:uppercase}
  .bkc__hex[aria-invalid="true"]{border-color:#C0392B}
  .bk__more{display:inline-flex;align-items:center;gap:6px;margin-top:10px;padding:6px 10px;border:1px dashed var(--line-2);border-radius:999px;background:none;font:inherit;font-size:.78rem;font-weight:600;color:var(--ink);cursor:pointer}
  .bk__more:hover,.bk__more[aria-expanded="true"]{background:var(--bg-soft);border-style:solid}
  .bkpal{display:grid;gap:6px;margin-top:10px}
  .bkpal__o{display:flex;align-items:center;gap:12px;padding:10px 12px;border:1px solid var(--line);border-radius:12px}
  .bkpal__o > span:nth-child(2){flex:1;display:grid}.bkpal__o b{font-size:.82rem}.bkpal__o small{font-size:.74rem;color:var(--muted)}
  .bkpal__dots{display:flex}.bkpal__dots i{width:20px;height:20px;border-radius:50%;margin-left:-5px;box-shadow:0 0 0 2px var(--panel),inset 0 0 0 1px rgba(0,0,0,.1)}.bkpal__dots i:first-child{margin-left:0}
  .bkch{display:flex;flex-wrap:wrap;align-items:center;gap:6px;padding:6px;border:1px solid var(--line-2);border-radius:12px;background:var(--panel)}
  .bkch:focus-within{border-color:var(--ink)}
  .bkch__c{display:inline-flex;align-items:center;gap:2px;height:28px;padding:0 4px 0 11px;border-radius:999px;background:var(--bg-soft);font-size:.8rem;font-weight:600;color:var(--ink)}
  .bkch__c button{width:22px;height:22px;border:0;border-radius:50%;background:none;display:grid;place-items:center;color:var(--muted);cursor:pointer}
  .bkch__c button:hover{background:rgba(0,0,0,.06);color:var(--ink)}
  .bkch__c .dsi{width:12px;height:12px}
  .bkch__in{flex:1;min-width:110px;height:28px;border:0;outline:0;background:none;font:inherit;font-size:.8rem;color:var(--ink)}
  .bksug{display:flex;flex-wrap:wrap;align-items:center;gap:6px;margin:10px 0 0}
  .bksug > span{display:inline-flex;align-items:center;gap:4px;font-size:.72rem;font-weight:600;color:var(--muted);margin-right:2px}
  .bksug > span .dsi{width:12px;height:12px}
  .bksug button{height:26px;padding:0 10px;border:1px dashed var(--line-2);border-radius:999px;background:none;font:inherit;font-size:.76rem;color:var(--ink);cursor:pointer}
  .bksug button:hover{background:var(--bg-soft);border-style:solid}
  .bksug--col{flex-direction:column;align-items:flex-start}
  .bksug--col button{height:auto;min-height:28px;padding:5px 12px;text-align:left;border-radius:10px}
  .bkr{list-style:none;margin:0;padding:0;display:grid;gap:4px}
  .bkr__i{display:flex;align-items:center;gap:10px;padding:6px 6px 6px 8px;border:1px solid var(--line);border-radius:12px}
  .bkr__i.is-off .bkr__t{color:var(--muted);text-decoration:line-through;text-decoration-color:var(--line-2)}
  .bkr__lock{flex:none;width:32px;display:grid;place-items:center;color:var(--muted)}
  .bkr__t{flex:1;min-width:0;padding:4px 6px;border:0;border-radius:8px;background:none;font:inherit;font-size:.84rem;line-height:1.45;color:var(--ink);text-align:left;cursor:text}
  .bkr__t:hover:not(:disabled){background:var(--bg-soft)}.bkr__t:disabled{cursor:default}
  .bkr__in{flex:1;min-width:0;height:32px}
  .bkr__tag{flex:none;font-size:.68rem;font-weight:600;color:var(--muted);padding-right:6px}
  .bkr__x{flex:none;width:28px;height:28px;border:0;border-radius:8px;background:none;display:grid;place-items:center;color:var(--muted);cursor:pointer;opacity:.6}
  .bkr__i:hover .bkr__x,.bkr__x:focus-visible{opacity:1}.bkr__x:hover{background:var(--bg-soft);color:#B42318}
  .bkr__add{display:flex;gap:8px;margin-top:8px}.bkr__add input{flex:1;min-width:0}
  .bkt{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
  .bkt--sh{grid-template-columns:repeat(4,1fr)}
  .bkt button{display:grid;justify-items:center;gap:8px;padding:12px 6px 10px;border:1px solid var(--line);border-radius:12px;background:var(--panel);font:inherit;font-size:.76rem;font-weight:600;color:var(--muted);cursor:pointer}
  .bkt button:hover{border-color:var(--line-2)}
  .bkt button[aria-pressed="true"]{border-color:var(--ink);color:var(--ink);box-shadow:0 0 0 1px var(--ink)}
  .bkt i{display:block;width:34px;height:26px;border-top:2px solid currentColor;border-left:2px solid currentColor}
  .bkt--sh i{width:44px;height:30px;border:0;border-radius:6px;background:var(--panel);outline:1px solid var(--line)}
  .bkt--sh button{background:var(--bg-soft)}
  /* preview */
  .bkpv{position:sticky;top:12px;max-height:calc(100vh - 24px);display:flex;flex-direction:column;border:1px solid var(--line);border-radius:18px;background:var(--bg-soft);overflow:hidden;min-width:0}
  .bkpv__h{display:flex;align-items:center;gap:10px;padding:10px 12px;border-bottom:1px solid var(--line);background:var(--panel)}
  .bkpv__h small{margin-left:auto;display:inline-flex;align-items:center;gap:6px;font-size:.74rem;font-weight:600;color:var(--muted)}
  .bkpv__h .live{display:inline-block;width:7px;height:7px;border-radius:50%;background:#2DB36A}
  .bkpv__tabs{display:inline-flex;gap:2px;padding:3px;border-radius:999px;background:var(--bg-soft)}
  .bkpv__tabs button{height:28px;padding:0 12px;border:0;border-radius:999px;background:none;font:inherit;font-size:.78rem;font-weight:600;color:var(--muted);cursor:pointer;white-space:nowrap}
  .bkpv__tabs button[aria-selected="true"]{background:var(--panel);color:var(--ink);box-shadow:0 1px 3px rgba(0,0,0,.1)}
  .bkpv__b{flex:1;overflow:auto;padding:16px;font-family:var(--ds-bf);font-weight:var(--ds-bw);color:var(--ds-t)}
  .bkpv__b h3,.bkpv__b h4,.bkpv__b .pt-h1,.bkpv__b .dspv__art b,.bkpv__b .bka__card h4{font-family:var(--ds-hf);font-weight:var(--ds-hw)}
  .bkhc{border-radius:14px;overflow:hidden;background:var(--ds-bg);box-shadow:0 1px 2px rgba(0,0,0,.05)}
  .bkhc .dspv__tp > div,.bkhc .dspv__art{box-shadow:var(--ds-sh)}
  .bka{display:grid;gap:12px}
  .bka__q{margin:0;display:grid;gap:2px;padding:12px 14px;border-radius:14px;background:var(--panel);font-size:.9rem;font-weight:600;color:var(--ds-t)}
  .bka__q span{font-size:.7rem;font-weight:600;color:var(--muted);font-family:var(--body)}
  .bka__card{padding:18px 20px;border-radius:var(--ds-r);background:var(--ds-bg);box-shadow:var(--ds-sh);border:1px solid rgba(0,0,0,.06)}
  .bka__card h4{margin:10px 0 6px;font-size:1.15rem;color:var(--ds-t)}
  .bka__card p{margin:0 0 10px;font-size:.88rem;line-height:1.6}
  .bka__card a{font-size:.84rem;font-weight:600;color:var(--ds-p)}
  .bka__why{display:grid;gap:6px;padding:12px 14px;border-radius:12px;background:var(--panel);font-family:var(--body);font-size:.76rem;color:var(--muted)}
  .bka__why b{display:flex;align-items:center;gap:6px;font-size:.78rem;color:var(--ink)}
  .bka__why span{display:flex;align-items:flex-start;gap:6px;line-height:1.4}
  .bka__why .dsi{width:13px;height:13px;color:#1F6B3E;margin-top:1px}
  .bkchat{position:relative;min-height:420px;padding-bottom:56px}
  .bkchat__w{width:min(320px,100%);margin-left:auto;border-radius:18px;background:var(--ds-bg);box-shadow:var(--ds-sh),0 12px 30px -16px rgba(0,0,0,.3);overflow:hidden;border:1px solid rgba(0,0,0,.06)}
  .bkchat__top{display:flex;align-items:center;gap:10px;padding:12px 14px;background:var(--ds-p);color:#fff}
  .bkchat__top img{height:22px;padding:4px 6px;border-radius:8px;background:#fff}
  .bkchat__top span{display:grid}.bkchat__top b{font-size:.84rem}.bkchat__top small{font-size:.7rem;opacity:.85}
  .bkchat__log{display:grid;gap:8px;padding:14px}
  .bkchat__me{justify-self:end;max-width:80%;margin:0;padding:8px 12px;border-radius:16px 16px 4px 16px;background:var(--ds-btn);color:var(--ds-btnt);font-size:.82rem}
  .bkchat__ai{max-width:90%;margin:0;padding:9px 12px;border-radius:16px 16px 16px 4px;background:color-mix(in srgb,var(--ds-p) 7%,#fff);font-size:.82rem;line-height:1.5}
  .bkchat__src{font-size:.68rem;color:var(--muted)}
  .bkchat__in{display:flex;align-items:center;gap:8px;margin:0 12px 12px;padding:6px 6px 6px 12px;border:1px solid rgba(0,0,0,.12);border-radius:var(--ds-r);font-size:.8rem;color:var(--muted)}
  .bkchat__in span{flex:1}.bkchat__in em{width:28px;height:28px;border-radius:50%;display:grid;place-items:center;background:var(--ds-btn);color:var(--ds-btnt)}
  .bkchat__fab{position:absolute;right:0;bottom:0;width:46px;height:46px;border-radius:50%;display:grid;place-items:center;background:var(--ds-btn);color:var(--ds-btnt);box-shadow:var(--ds-sh)}
  .bkchat__fab .dsi{width:20px;height:20px}
  .bkparts{padding:16px 18px;border-radius:14px;background:var(--ds-bg)}
  .bkparts h5{margin:16px 0 8px;font-family:var(--body);font-size:.68rem;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
  .bkparts h5:first-child{margin-top:0}
  .pt-btn{display:inline-flex;align-items:center;height:36px;padding:0 16px;border-radius:var(--ds-r);background:var(--ds-btn);color:var(--ds-btnt);font-size:.84rem;font-weight:600;box-shadow:var(--ds-sh)}
  .pt-btn.o{background:none;color:var(--ds-btn);box-shadow:inset 0 0 0 1.5px var(--ds-btn)}
  .pt-a{font-size:.84rem;font-weight:600;color:var(--ds-p)}
  .pt-q{display:flex;align-items:center;gap:8px;padding:5px 5px 5px 14px;border:1px solid rgba(0,0,0,.12);border-radius:var(--ds-r);font-size:.82rem;color:var(--muted);box-shadow:var(--ds-sh)}
  .pt-q span{flex:1}.pt-q em{font-style:normal;padding:6px 14px;border-radius:calc(var(--ds-r) - 3px);background:var(--ds-btn);color:var(--ds-btnt);font-weight:600}
  .pt-card{padding:14px 16px;border:1px solid rgba(0,0,0,.06);border-radius:var(--ds-r);box-shadow:var(--ds-sh)}
  .pt-card b{display:block;margin:8px 0 4px;font-family:var(--ds-hf);font-weight:var(--ds-hw)}.pt-card p{margin:0;font-size:.84rem;line-height:1.5}
  .pt-h1{margin:0;font-size:1.5rem;line-height:1.2}.pt-body{margin:6px 0 0;font-size:.86rem;line-height:1.55}
  .pt-tag{display:inline-flex;align-items:center;height:24px;padding:0 10px;border-radius:999px;background:color-mix(in srgb,var(--ds-a) 16%,#fff);color:color-mix(in srgb,var(--ds-a) 70%,#000);font-size:.74rem;font-weight:600}
  /* Create your brand */
  .bkcr{max-width:640px;margin:0 auto}
  .bkcr__desc{display:flex;gap:14px;align-items:flex-start;margin:18px 0 4px;text-align:left}
  .bkcr__desc > div{flex:1;min-width:0}.bkcr__desc textarea{width:100%;box-sizing:border-box;resize:vertical;min-height:84px}
  .bkcr__logo{flex:none;width:96px;height:96px;margin-top:24px;border:1px dashed var(--line-2);border-radius:16px;background:var(--bg-soft);display:grid;place-items:center;align-content:center;gap:4px;font:inherit;font-size:.74rem;font-weight:600;color:var(--muted);cursor:pointer;overflow:hidden}
  .bkcr__logo:hover{border-color:var(--ink);color:var(--ink)}
  .bkcr__logo img{max-width:80px;max-height:60px}
  .bkcr__h{margin:20px 0 8px!important;text-align:left}
  .bkcr__drop{padding:16px!important}
  .bkcr__files{list-style:none;margin:8px 0 0;padding:0;display:grid;gap:4px;text-align:left}
  .bkcr__files li{display:flex;align-items:center;gap:8px;padding:6px 6px 6px 10px;border:1px solid var(--line);border-radius:10px;font-size:.8rem}
  .bkcr__files li span{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
  .bkcr__files button{width:24px;height:24px;border:0;border-radius:6px;background:none;display:grid;place-items:center;color:var(--muted);cursor:pointer}
  .bkcr__files button:hover{background:var(--bg-soft);color:var(--ink)}

  /* the board brings its own tiles, so the settings frame goes */
  .sec.spane:has(#dsPane){border:0;background:none;box-shadow:none;padding:0}
  .dsi{width:15px;height:15px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;flex:none}
  .dsbar2{display:flex;align-items:flex-end;gap:10px;flex-wrap:wrap;margin-bottom:18px}
  .dsbar2 > div{flex:1;min-width:260px}
  .dsbar2 h2{font-family:var(--display);font-weight:700;font-size:1.5rem;letter-spacing:-.01em;margin:0 0 4px}
  .dsstat{margin:0;font-size:.86rem;color:var(--muted)}
  .dsrow{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
  .dsban{display:flex;align-items:center;gap:14px;padding:14px 18px;border-radius:14px;margin-bottom:16px;border:1px solid;background:#FFF8E6;border-color:#F3DFA6}
  .dsban > svg{width:20px;height:20px;flex:none;fill:none;stroke:#9A6B00;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}
  .dsban div{flex:1;min-width:0}.dsban b{display:block;font-size:.9rem}.dsban span{font-size:.82rem;color:var(--muted)}
  .dsed{font-size:.64rem;font-weight:700;padding:2px 7px;border-radius:999px;background:#F1ECFF;color:#5B3FC4;text-transform:none;letter-spacing:0}
  .dsreset{border:0;background:none;padding:0;font:inherit;font-size:.72rem;font-weight:600;color:var(--muted);text-decoration:underline;cursor:pointer;text-transform:none;letter-spacing:0}
  /* the board */
  .bento{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));grid-template-areas:"hero hero pv" "pal pal pv" "type comp pv" "voice voice logo" "src src hist" "use use use";gap:14px}
  @media (max-width:1100px){.bento{grid-template-columns:repeat(2,minmax(0,1fr));grid-template-areas:"hero hero" "pal pal" "type comp" "voice logo" "pv pv" "src src" "hist hist" "use use"}}
  @media (max-width:700px){.bento{grid-template-columns:1fr;grid-template-areas:"hero" "pal" "type" "comp" "voice" "logo" "pv" "src" "hist" "use"}}
  .bt{position:relative;background:var(--panel);border:1px solid var(--line);border-radius:20px;padding:18px;min-width:0;transition:box-shadow .2s,border-color .2s}
  .bt:hover{border-color:var(--line-2);box-shadow:0 10px 30px -18px rgba(20,20,30,.25)}
  .bt__h{display:flex;align-items:center;gap:8px;margin-bottom:14px;font-size:.7rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
  .bt__h > span{display:inline-flex;align-items:center;gap:8px}
  .bt__h small{margin-left:auto;font-size:.7rem;letter-spacing:0;text-transform:none;font-weight:600}
  .bt__hint{margin:12px 0 0;font-size:.76rem;color:var(--muted)}
  .bt__warn{display:flex;align-items:center;gap:8px;margin:12px 0 0;font-size:.78rem;color:#A12828}
  .bt--hero{grid-area:hero;min-height:190px;display:flex;flex-direction:column;justify-content:flex-end;border:0;overflow:hidden;
    box-shadow:inset 0 0 0 1px rgba(0,0,0,.05)}
  .hero__top{position:absolute;top:18px;left:20px;right:18px;display:flex;align-items:center;gap:10px;z-index:1}
  .hero__top img{height:34px}
  .hero__st{margin-left:auto;display:inline-flex;align-items:center;gap:6px;height:28px;padding:0 12px;border-radius:999px;background:rgba(255,255,255,.75);backdrop-filter:blur(6px);font-size:.74rem;font-weight:700}
  .hero__st i{width:7px;height:7px;border-radius:50%;background:#FFD166;box-shadow:0 0 0 3px rgba(255,209,102,.35)}
  .hero__st.is-ok{background:rgba(255,255,255,.92);color:#1F6B3E}
  .bento .bt--hero h3{font-family:var(--hf)!important;font-weight:700}
  .bt--hero h3{position:relative;z-index:1;margin:0;font-size:2.1rem;line-height:1.1;letter-spacing:-.01em}
  .bt--hero p{position:relative;z-index:1;margin:6px 0 0;font-size:.82rem;opacity:.85}
  /* palette: bars that grow on hover */
  .bt--pal{grid-area:pal}
  .pal{display:flex;height:160px;border-radius:14px;overflow:hidden;box-shadow:inset 0 0 0 1px rgba(0,0,0,.06)}
  .pal__s{position:relative;flex:1;min-width:0;padding:12px;display:flex;flex-direction:column;justify-content:space-between;transition:flex .25s ease}
  .pal:hover .pal__s{flex:.85}.pal .pal__s:hover,.pal .pal__s:focus-within{flex:1.9}
  .pal__s + .pal__s{box-shadow:inset 1px 0 0 rgba(0,0,0,.06)}
  .pal__pick{position:absolute;inset:0;cursor:pointer}
  .pal__pick input{position:absolute;inset:0;width:100%;height:100%;opacity:0;cursor:pointer}
  .pal__pick i{display:none}
  .pal__pick:focus-within{outline:3px solid var(--ink);outline-offset:-3px}
  .pal__n{position:relative;font-size:.72rem;font-weight:700;letter-spacing:.02em;pointer-events:none;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  .pal__ft{position:relative;display:grid;gap:6px;justify-items:start}
  .pal__ok{font-size:.62rem;font-weight:800;padding:2px 6px;border-radius:6px;pointer-events:none;white-space:nowrap}
  .pal__ok.ok{background:rgba(255,255,255,.85);color:#1F6B3E}.pal__ok.bad{background:#FFF;color:#C0392B}
  .pal__hex{position:relative;width:100%;max-width:84px;min-width:0;height:26px;padding:0 5px;font-size:.68rem!important;border:1px solid transparent;border-radius:7px;background:rgba(255,255,255,.14);font:600 .74rem ui-monospace,Menlo,monospace;text-transform:uppercase}
  .pal__hex:hover,.pal__hex:focus{border-color:currentColor;outline:0;background:rgba(255,255,255,.25)}
  .pal__hex[aria-invalid="true"]{border-color:#C0392B}
  /* type */
  .bt--type{grid-area:type}
  .spec{display:flex;align-items:center;gap:14px}
  .spec__aa{font-size:4rem;line-height:1;font-weight:700;color:var(--ink);letter-spacing:-.02em}
  .ds .spec__aa,.bento .spec__aa{font-family:inherit}
  .spec > div{display:grid;gap:2px;justify-items:start}
  .spec b{font-size:.88rem}.spec small{font-size:.72rem;color:var(--muted);margin-bottom:6px}
  .spec--b{margin-top:16px;padding-top:14px;border-top:1px dashed var(--line);align-items:flex-start}
  .spec--b p{flex:1;margin:0;font-size:.86rem;line-height:1.5;color:var(--ink)}
  .dsseg{display:inline-flex;border:1px solid var(--line-2);border-radius:999px;padding:2px}
  .dsseg button{height:24px;padding:0 10px;border:0;border-radius:999px;background:none;font:inherit;font-size:.72rem;font-weight:600;color:var(--muted);cursor:pointer}
  .dsseg button[aria-pressed="true"]{background:var(--ink);color:#fff}
  /* components */
  .bt--comp{grid-area:comp}
  .comp{display:grid;gap:10px;padding:14px;border-radius:14px;background:#F7F7F8}
  .comp__row{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
  .comp__btn{height:34px;padding:0 14px;display:inline-flex;align-items:center;font-size:.8rem;font-weight:700}
  .comp__btn.o{background:#fff;border:1.5px solid}
  .comp__q{display:flex;align-items:center;gap:8px;background:#fff;border:1px solid rgba(0,0,0,.1);padding:4px 4px 4px 12px;font-size:.76rem;color:#888}
  .comp__q span{flex:1}
  .comp__q em{font-style:normal;font-weight:700;padding:6px 12px}
  .comp__tag{font-size:.66rem;font-weight:700;padding:3px 9px;border-radius:999px}
  .comp__a{font-size:.76rem;font-weight:700;text-decoration:none}
  .shape{display:flex;gap:6px;margin-top:12px}
  .shape button{flex:1;display:inline-flex;align-items:center;justify-content:center;gap:7px;height:32px;border:1px solid var(--line-2);border-radius:10px;background:var(--panel);font:inherit;font-size:.74rem;font-weight:600;color:var(--muted);cursor:pointer}
  .shape i{width:14px;height:14px;border:2px solid currentColor;border-right:0;border-bottom:0}
  .shape button[aria-pressed="true"]{border-color:var(--ink);color:var(--ink);box-shadow:inset 0 0 0 1px var(--ink)}
  /* voice */
  .bt--voice{grid-area:voice}
  .dschips{display:flex;gap:6px;flex-wrap:wrap}
  .dschips button{height:30px;padding:0 12px;border-radius:999px;border:1px solid var(--line-2);background:var(--panel);font:inherit;font-size:.78rem;font-weight:600;color:var(--muted);cursor:pointer;display:inline-flex;align-items:center;gap:6px;transition:all .15s}
  .dschips button[aria-pressed="true"]{border-color:var(--ink);color:#fff;background:var(--ink)}
  .dschips button[aria-pressed="true"]::before{content:"✓";font-size:.7rem}
  .voice__q{margin:16px 0 4px;font-size:1.5rem;line-height:1.25;font-weight:700;color:var(--ink);letter-spacing:-.01em}
  .bento .voice__q{font-family:inherit}
  .voice__we{margin:0;font-size:.8rem;color:var(--muted)}
  .dsavoid{display:flex;align-items:center;gap:6px;flex-wrap:wrap;margin:12px 0 0;font-size:.74rem}
  .dsavoid b{font-size:.66rem;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);margin-right:2px}
  .dsavoid span{padding:3px 9px;border-radius:999px;background:#FDECEC;color:#8A2A2A;text-decoration:line-through;text-decoration-color:rgba(138,42,42,.4)}
  /* logo */
  .bt--logo{grid-area:logo;display:flex;flex-direction:column}
  .lg{display:grid;gap:8px;flex:1;margin-bottom:10px}
  .lg > div{min-height:56px;border-radius:12px;display:grid;place-items:center;border:1px solid var(--line);background:#fff}
  .lg img{max-height:28px;max-width:80%}
  .lg .is-dark{background:#15171A;border-color:#15171A}
  .lg .is-dark img{filter:brightness(0) invert(1)}
  .dslink{align-self:flex-start;display:inline-flex;align-items:center;gap:6px;height:30px;padding:0 12px;border:1px solid var(--line-2);border-radius:999px;background:var(--panel);font:inherit;font-size:.76rem;font-weight:600;color:var(--ink);cursor:pointer}
  .dslink:hover{background:#F6F6F6}
  /* preview */
  .bt--pv{grid-area:pv;background:#F4F4F6;align-self:stretch;display:flex;flex-direction:column}
  .bt--pv .dspv{flex:1}
  .live{width:7px;height:7px;border-radius:50%;background:#2FB36B;box-shadow:0 0 0 3px #DDF3E6;animation:dslive 2s ease-in-out infinite}
  @keyframes dslive{50%{box-shadow:0 0 0 6px rgba(47,179,107,.12)}}
  /* used in */
  .bt--use{grid-area:use}
  .bt--src{grid-area:src}
  .bt--hist{grid-area:hist}
  .bt__h small{margin-left:auto;font-size:.74rem;font-weight:500;letter-spacing:0;text-transform:none}
  .srcs{list-style:none;margin:0;padding:0;display:grid;gap:2px}
  .src{display:flex;align-items:center;gap:12px;padding:10px 4px;border-bottom:1px solid var(--line)}
  .src__i{flex:none;width:36px;height:36px;border-radius:10px;display:grid;place-items:center;background:#F1F3F5;color:var(--ink,#1E2328)}
  .src__i svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linejoin:round}
  .src__i--figma{background:#F3EEFF;color:#7B4DFF}
  .src__i--file{background:#EAF4EE;color:#2F6B4F}
  .src__i--pdf{background:#FDECEC;color:#C0392B}
  .src__t{flex:1;min-width:0;display:grid;gap:2px}
  .src__t b{font-size:.9rem}
  .src__t b a{color:inherit;text-decoration:none}
  .src__t b a:hover{text-decoration:underline}
  .src__t small{font-size:.76rem;color:var(--muted)}
  .src__x{display:flex;flex-wrap:wrap;gap:6px;margin-top:4px}
  .src__x span{display:inline-flex;align-items:center;gap:4px;height:24px;padding:0 4px 0 9px;border-radius:999px;background:#F1F3F5;font-size:.74rem}
  .src__x button{border:0;background:none;width:18px;height:18px;border-radius:50%;cursor:pointer;color:var(--muted);font-size:.9rem;line-height:1}
  .src__x button:hover{background:#E3E5E8;color:var(--ink,#111)}
  .src__more{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}
  .src__b{height:32px;padding:0 12px;border:1px dashed var(--line-2,#D5D8DD);border-radius:999px;background:none;font:inherit;font-size:.8rem;font-weight:600;color:var(--muted);cursor:pointer}
  .src__b:hover{border-style:solid;color:var(--ink,#111);background:#F6F7F8}
  .src__add{margin-top:12px;padding:14px;border:1px solid var(--line);border-radius:12px;background:#FAFAFB}
  .hist{list-style:none;margin:0;padding:0;display:grid;gap:10px}
  .hist li{display:grid;gap:1px;padding-left:14px;border-left:2px solid var(--line)}
  .hist b{font-size:.84rem;font-weight:600}
  .hist small,.hist__e{font-size:.76rem;color:var(--muted)}
  .hist__e{margin:0}
  /* where the brand comes from: tabs like a segmented control, then a short form */
  .dstabs{display:grid;grid-template-columns:repeat(4,1fr);gap:4px;margin:22px 0 18px;padding:4px;border-radius:14px;background:#F1F1F3}
  .dstabs button{display:inline-flex;align-items:center;justify-content:center;gap:7px;height:42px;border:0;border-radius:10px;background:none;font:inherit;font-size:.86rem;font-weight:600;color:var(--muted);cursor:pointer}
  .dstabs button svg{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linejoin:round}
  .dstabs button[aria-selected="true"]{background:var(--panel);color:var(--ink,#111);box-shadow:0 1px 3px rgba(16,18,24,.1)}
  .dssf{text-align:left;display:grid;gap:8px}
  .dsfl{font-size:.84rem;font-weight:600;margin-top:6px}
  .dsfl small{font-weight:500;color:var(--muted)}
  .dsfl--row{display:flex;align-items:center;justify-content:space-between}
  .dslink2{border:0;background:none;padding:0;font:inherit;font-size:.8rem;font-weight:600;color:var(--muted);cursor:pointer}
  .dslink2:hover{color:var(--ink,#111)}
  .dsin{display:flex;align-items:center;border:1px solid var(--line-2,#D5D8DD);border-radius:12px;padding:0 12px;background:var(--panel)}
  .dsin:focus-within{border-color:var(--ink,#111)}
  .dsin span{color:var(--muted);font-size:.88rem}
  .dsin input{flex:1;border:0;outline:0;background:none;font:inherit;font-size:.92rem;height:44px;min-width:0;color:inherit}
  .dsin input[aria-invalid="true"]{color:var(--error,#C0392B)}
  .dsin__x{border:0;background:none;width:24px;height:24px;border-radius:50%;cursor:pointer;color:var(--muted);font-size:1.1rem}
  .dsin__x:hover{background:#F1F3F5}
  .dshint{margin:0;font-size:.78rem;color:var(--muted)}
  .dssf__a{display:flex;gap:8px;justify-content:flex-end;margin-top:4px}
  .dssf__go{width:100%;height:46px;justify-content:center}
  .dsfig,.dsdl{display:flex;gap:14px;align-items:center;padding:16px;border:1px solid var(--line);border-radius:14px;background:var(--panel)}
  .dsfig b,.dsdl b{font-size:.92rem}
  .dsfig p,.dsdl p{margin:2px 0 0;font-size:.8rem;color:var(--muted)}
  .dsdl > div{flex:1}
  .dsdl .btn svg{width:14px;height:14px;fill:none;stroke:currentColor;stroke-width:2;margin-right:4px}
  .dsfig__i{flex:none;width:44px;height:44px;border-radius:12px;display:grid;place-items:center;background:#F3EEFF;color:#7B4DFF}
  .dsdl .dsfig__i{background:#EAF4EE;color:#2F6B4F}
  .dsfig__i svg{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:1.6;stroke-linejoin:round}
  .dsconn{display:inline-flex;align-items:center;gap:6px;margin:0;font-size:.8rem;font-weight:600;color:#2F6B4F}
  .dsconn .dsi{width:14px;height:14px;fill:none;stroke:currentColor;stroke-width:2.2}
  .dskit{margin:6px 0 0;font-size:.8rem;color:var(--muted)}
  .dskit a{color:var(--ink,#111);font-weight:600}
  .dsdrop{position:relative;display:grid;justify-items:center;gap:4px;padding:26px 16px;border:1.5px dashed var(--line-2,#D5D8DD);border-radius:14px;background:#FAFAFB;cursor:pointer;text-align:center}
  .dsdrop:hover,.dsdrop:focus-within{border-color:var(--ink,#111);background:var(--panel)}
  .dsdrop input{position:absolute;inset:0;opacity:0;cursor:pointer}
  .dsdrop .dsi{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:1.7;color:var(--muted)}
  .dsdrop b{font-size:.9rem}
  .dsdrop small{font-size:.76rem;color:var(--muted)}
  @media (max-width:640px){.dstabs{grid-template-columns:repeat(2,1fr)}.dsdl{flex-wrap:wrap}}
  .uses{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
  @media (max-width:700px){.uses{grid-template-columns:1fr}}
  .use{display:flex;align-items:center;gap:12px;padding:12px;border:1px solid var(--line);border-radius:14px;color:var(--ink);text-decoration:none;transition:background .15s}
  .use:hover{background:#F7F7F8}
  .use > span:nth-child(2){flex:1;min-width:0;display:grid}
  .use b{font-size:.84rem}.use small{font-size:.72rem;color:var(--muted);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  .use__i{width:34px;height:34px;border-radius:10px;display:grid;place-items:center;background:#F1F1F3;flex:none}
  .use > .dsi:last-child{color:var(--muted)}
  /* empty and fetching */
  .dsempty{max-width:640px;margin:20px auto;text-align:center;padding:40px 36px}
  .dsempty .ic{width:56px;height:56px;margin:0 auto 14px;border-radius:16px;display:grid;place-items:center;background:var(--brand-gradient,linear-gradient(135deg,#C63C54,#FFB199));color:#fff}
  .dsempty .ic svg{width:26px;height:26px;fill:none;stroke:currentColor;stroke-width:1.8}
  .dsempty h2{justify-content:center;font-size:1.3rem}
  .dsurl{display:flex;gap:8px;margin:20px auto 6px;max-width:460px}
  .dsurl label{flex:1;display:flex;align-items:center;border:1px solid var(--line-2);border-radius:12px;padding:0 12px;background:var(--panel)}
  .dsurl label:focus-within{border-color:var(--ink)}
  .dsurl label span{color:var(--muted);font-size:.9rem}
  .dsurl input{flex:1;border:0;outline:0;background:none;font:inherit;font-size:.95rem;height:42px;min-width:0}
  .dserr{color:var(--error);font-size:.82rem;min-height:1.2em;margin:4px 0 0}
  .dsreads{display:flex;flex-wrap:wrap;justify-content:center;gap:8px;margin-top:18px}
  .dsreads span{font-size:.78rem;padding:5px 11px;border-radius:999px;background:#F4F4F5;color:var(--muted)}
  .dsnote{font-size:.78rem;color:var(--muted);margin-top:14px}
  .dsrun{max-width:560px;margin:20px auto;padding:32px 34px}
  .dsrun h2{margin-bottom:4px}
  .dsbar{height:6px;border-radius:999px;background:#EFEFEF;overflow:hidden;margin:16px 0 18px}
  .dsbar i{display:block;height:100%;background:var(--ink);border-radius:inherit;transition:width .45s ease}
  .dssteps{list-style:none;margin:0;padding:0;display:grid;gap:10px}
  .dssteps li{display:flex;align-items:center;gap:10px;font-size:.9rem;color:var(--muted)}
  .dssteps li i{width:20px;height:20px;border-radius:50%;border:1.5px solid var(--line-2);display:grid;place-items:center;flex:none;font-style:normal;font-size:.7rem}
  .dssteps li.is-now{color:var(--ink);font-weight:600}
  .dssteps li.is-now i{border-color:var(--ink);border-right-color:transparent;animation:spin .8s linear infinite}
  .dssteps li.is-done{color:var(--ink)}
  .dssteps li.is-done i{background:var(--success);border-color:var(--success);color:#fff}
  .dssteps li em{margin-left:auto;font-style:normal;font-size:.76rem;color:var(--muted);font-weight:400}
  .dsmini{display:inline-flex;gap:4px;margin-left:auto}
  .dsmini b{width:16px;height:16px;border-radius:5px;border:1px solid rgba(0,0,0,.08)}
  @keyframes spin{to{transform:rotate(360deg)}}
  /* preview: a small Help Center in the brand */
  .dspv{border:1px solid var(--line);border-radius:18px;overflow:hidden;background:var(--ds-bg);color:var(--ds-t);font-family:var(--ds-bf)}
  .dspv__top{display:flex;align-items:center;gap:10px;padding:12px 16px;background:#fff;border-bottom:1px solid rgba(0,0,0,.06)}
  .dspv__top img{height:30px}
  .dspv__top span{margin-left:auto;font-size:.7rem;font-weight:700;color:var(--ds-btnt);background:var(--ds-btn);padding:5px 10px;border-radius:var(--ds-r)}
  .dspv__hero{padding:26px 20px 22px;text-align:center;background:color-mix(in srgb,var(--ds-p) 10%,var(--ds-bg))}
  .bento .dspv__hero h3,.dspv__hero h3{font-family:var(--ds-hf)!important;font-size:1.35rem;margin:0 0 4px;color:var(--ds-t)}
  .dspv__hero p{margin:0 0 14px;font-size:.78rem;opacity:.75}
  .dspv__q{display:flex;align-items:center;gap:8px;background:#fff;border:1px solid rgba(0,0,0,.1);border-radius:var(--ds-r);padding:6px 6px 6px 12px;font-size:.76rem;color:#888;text-align:left}
  .dspv__q span{flex:1}
  .dspv__q em{font-style:normal;font-weight:700;color:var(--ds-btnt);background:var(--ds-btn);padding:6px 10px;border-radius:calc(var(--ds-r) - 2px)}
  .dspv__b{padding:16px 18px 18px}
  .dspv__b h4{font-family:var(--ds-hf);font-size:.95rem;margin:0 0 10px}
  .dspv__tp{display:grid;grid-template-columns:1fr 1fr;gap:8px}
  .dspv__tp div{background:#fff;border:1px solid rgba(0,0,0,.07);border-radius:var(--ds-r);padding:10px 12px;font-size:.76rem;font-weight:600}
  .dspv__tp i{display:block;width:22px;height:22px;border-radius:calc(var(--ds-r) / 2 + 2px);background:color-mix(in srgb,var(--ds-p) 16%,#fff);margin-bottom:6px}
  .dspv__tp small{display:block;font-weight:400;opacity:.65;margin-top:2px}
  .dspv__badge{display:inline-block;font-size:.66rem;font-weight:700;padding:2px 8px;border-radius:999px;background:var(--ds-a);color:var(--ds-t);margin-bottom:6px}
  .dspv__art{margin-top:14px;background:#fff;border:1px solid rgba(0,0,0,.07);border-radius:var(--ds-r);padding:14px}
  .dspv__art b{font-family:var(--ds-hf);font-size:.9rem;display:block;margin-bottom:4px}
  .dspv__art p{margin:0;font-size:.76rem;line-height:1.5}
  .dspv__art a{color:var(--ds-p);font-weight:700;font-size:.74rem;text-decoration:none;display:inline-block;margin-top:8px}
  /* the page scrolls as one; #FAFAFA behind two white panels; each section's title sits above a line */
  .wrap:has(#dsPane){background:#FAFAFA;max-width:1480px}
  .bkw{gap:24px}
  .bkl{gap:16px}
  .bk{padding:0;border-radius:16px;background:#fff;border-color:#ECECEC;box-shadow:0 1px 2px rgba(16,24,40,.03)}
  .bk__h{display:flex;align-items:flex-start;gap:10px;margin:0!important;padding:18px 22px 16px;border-bottom:1px solid #ECECEC}
  .bk__h > div{flex:1;min-width:0}
  .bk__h h3{font-size:1rem}
  .bk__h .bk__sub{margin:3px 0 0;font-size:.82rem}
  .bk__b{padding:18px 22px 20px}
  .bkpv{position:static!important;max-height:none!important;overflow:visible;background:#fff;border-color:#ECECEC;box-shadow:0 1px 2px rgba(16,24,40,.03)}
  .bkpv__h{padding:16px 20px;border-bottom:1px solid #ECECEC;border-radius:16px 16px 0 0}
  .bkpv__b{overflow:visible;padding:0}
  .pvg{margin:0;border:0;border-bottom:1px solid #ECECEC;border-radius:0;background:none}
  .pvg:last-child{border-bottom:0}
  .pvg__h{padding:16px 20px}
  .pvg__b{padding:0 20px 20px}
  .pvc{background:#FAFAFA;border-color:#EFEFEF}

  .bksp{display:grid;gap:8px}
  .bksp__r{display:flex;align-items:center;gap:16px}
  .bksp__n{flex:0 0 52px;font-family:ui-monospace,monospace;font-size:.78rem;color:var(--muted)}
  .bksp__bar{flex:1;min-width:0}
  .bksp__bar i{display:block;height:14px;border-radius:5px;background:var(--ink);transition:width .15s}
  .bksp__in{flex:0 0 120px}
  /* the preview's parts take their space from the scale */
  #bkPv .pt-btn{padding:0 var(--sp-4,16px)}
  #bkPv .pt-btn--s{padding:0 var(--sp-3,12px)}
  #bkPv .bk__row{gap:var(--sp-2,8px)}
  #bkPv .pt-q{padding:var(--sp-1,4px) var(--sp-1,4px) var(--sp-1,4px) var(--sp-3,14px);gap:var(--sp-2,10px)}
  #bkPv .pt-chips{gap:var(--sp-2,6px)}
  #bkPv .pt-faq summary{padding:var(--sp-3,12px) var(--sp-4,14px)}
  #bkPv .pt-faq p{padding:0 var(--sp-4,14px) var(--sp-4,14px)}
  #bkPv .pt-faq + .pt-faq{margin-top:var(--sp-2,6px)}
  #bkPv .pvc__b > * + *{margin-top:var(--sp-3,10px)}
  #bkPv .pt-in{padding:0 var(--sp-3,12px)}
  #bkPv .pt-f{gap:var(--sp-1,5px)}
  #bkPv .pt-rel > span{padding:var(--sp-2,9px) 2px}

  /* the title bar stays on top while the panels scroll under it */
  #dsPane .dsbar2{position:sticky;top:var(--headH,43px);z-index:30;margin:0 0 4px;padding:16px 0 18px;background:#FAFAFA;align-items:flex-end}
  #dsPane .dsbar2::after{content:"";position:absolute;left:0;right:0;bottom:-12px;height:12px;background:linear-gradient(#FAFAFA,rgba(250,250,250,0));pointer-events:none}
  .bkcrumb{display:flex;align-items:center;gap:6px;margin:0 0 8px;font-size:.82rem;color:var(--muted)}
  .bkcrumb svg{width:14px;height:14px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
  .bkcrumb [aria-current]{color:var(--ink);font-weight:500}
  #dsPane .dsbar2 h2{font-size:1.75rem;margin:0 0 6px}

  /* Help Center parts in the preview */
  #bkPv .pt-hdr{display:flex;align-items:center;justify-content:space-between;gap:12px}
  #bkPv .pt-hdr img{height:26px;max-width:120px;object-fit:contain}
  #bkPv .pt-h1--c{text-align:center;margin-bottom:var(--sp-3,12px)}
  #bkPv .pt-q em{display:inline-flex;align-items:center;gap:4px}
  #bkPv .pt-chips{justify-content:center}
  #bkPv .pt-tops,#bkPv .pt-arts,#bkPv .pt-help{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:var(--sp-2,8px)}
  #bkPv .pt-top,#bkPv .pt-art,#bkPv .pt-hc{display:flex;flex-direction:column;gap:4px;padding:var(--sp-3,12px);border:1px solid rgba(0,0,0,.08);border-radius:min(var(--ds-r),18px);background:#fff;box-shadow:var(--ds-sh);min-width:0}
  #bkPv .pt-top i,#bkPv .pt-hc i{display:grid;place-items:center;width:32px;height:32px;border-radius:50%;background:color-mix(in srgb,var(--ds-p) 10%,#fff);color:var(--ds-p)}
  #bkPv .pt-top i svg,#bkPv .pt-hc i svg{width:16px;height:16px}
  #bkPv .pt-top b,#bkPv .pt-art b,#bkPv .pt-hc b{font-family:var(--ds-hf);font-weight:var(--ds-hw);font-size:.9rem;color:var(--ds-t)}
  #bkPv .pt-top small,#bkPv .pt-hc small{font-size:.74rem;opacity:.7}
  #bkPv .pt-art small{font-size:.64rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--ds-p)}
  #bkPv .pt-art > span{font-size:.78rem;line-height:1.45}
  #bkPv .pt-art em{font-style:normal;font-size:.7rem;opacity:.6}
  #bkPv .pt-help{grid-template-columns:1fr 1fr}
  #bkPv .pt-hc{flex-direction:row;align-items:center;gap:10px}
  #bkPv .pt-hc > span{display:flex;flex-direction:column;flex:1;min-width:0}
  #bkPv .pt-hc > svg{color:var(--ds-p)}
  #bkPv .pt-rel__t{display:flex;flex-direction:column;flex:1;min-width:0;color:var(--ds-t)}
  #bkPv .pt-rel__t small{font-weight:400;font-size:.72rem;opacity:.65}
  #bkPv .pt-faq{border-radius:min(var(--ds-r),18px)}
  #bkPv .pt-faq .pt-a{display:inline-flex;margin:0 var(--sp-4,14px) var(--sp-4,14px)}

  .bk__acts{display:flex;align-items:center;gap:8px}
  .bklg{display:grid;grid-template-columns:repeat(auto-fill,minmax(120px,1fr));gap:16px 12px}
  .bklg__i{position:relative;display:grid;gap:8px}
  .bklg__t{position:relative;aspect-ratio:1;display:grid;place-items:center;padding:18%;border:0;border-radius:12px;background:#F5F5F4;cursor:pointer;box-shadow:inset 0 0 0 1px transparent;transition:box-shadow .15s}
  .bklg__t:hover{box-shadow:inset 0 0 0 1px var(--line-2)}
  .bklg__t.is-on{box-shadow:inset 0 0 0 2px var(--ink)}
  .bklg__t img{max-width:100%;max-height:100%;object-fit:contain}
  .bklg__t b{position:absolute;top:8px;left:8px;padding:2px 8px;border-radius:6px;background:#E4E2DE;color:var(--ink);font-size:.72rem;font-weight:500}
  .bklg__x{position:absolute;top:6px;right:6px;display:grid;place-items:center;width:24px;height:24px;border:0;border-radius:50%;background:#fff;box-shadow:0 1px 3px rgba(0,0,0,.15);cursor:pointer;opacity:0;transition:opacity .15s}
  .bklg__i:hover .bklg__x,.bklg__x:focus-visible{opacity:1}
  .bklg__x svg{width:12px;height:12px}
  .bklg__n{font-size:.84rem;color:var(--muted)}

  .bkpop{position:relative}
  .bkpop__m{position:absolute;top:calc(100% + 6px);right:0;z-index:40;width:264px;padding:6px;border:1px solid var(--line);border-radius:12px;background:#fff;box-shadow:0 12px 32px rgba(16,24,40,.14)}
  .bkpop__m button{display:flex;align-items:center;gap:10px;width:100%;padding:8px;border:0;border-radius:8px;background:none;text-align:left;cursor:pointer;font:inherit;color:var(--ink)}
  .bkpop__m button:hover,.bkpop__m button:focus-visible{background:var(--bg-soft);outline:0}
  .bkpop__m i{display:grid;place-items:center;flex:0 0 30px;height:30px;border-radius:8px;background:var(--bg-soft)}
  .bkpop__m i svg{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
  .bkpop__m span{display:flex;flex-direction:column;min-width:0}
  .bkpop__m b{font-size:.86rem;font-weight:600}
  .bkpop__m small{font-size:.76rem;color:var(--muted)}

  /* lojo dropdown */
  .bkdd{position:relative;flex:1;min-width:0}
  .bkdd--w{flex:0 0 150px}
  .bkdd__b{display:flex;align-items:center;justify-content:space-between;gap:8px;width:100%;height:40px;padding:0 12px 0 14px;border:1px solid var(--line-2);border-radius:12px;background:var(--panel);font:inherit;font-size:.9rem;color:var(--ink);cursor:pointer;text-align:left}
  .bkdd__b:hover{border-color:#C9C4BE}
  .bkdd__b[aria-expanded="true"],.bkdd__b:focus-visible{border-color:var(--ink);outline:0}
  .bkdd__b span{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
  .bkdd__b svg{flex:none;width:16px;height:16px;fill:none;stroke:var(--muted);stroke-width:2;stroke-linecap:round;stroke-linejoin:round;transition:transform .15s}
  .bkdd__b[aria-expanded="true"] svg{transform:rotate(180deg)}
  .bkdd__m{position:absolute;top:calc(100% + 6px);left:0;right:0;z-index:45;max-height:280px;overflow:auto;padding:6px;border:1px solid var(--line);border-radius:14px;background:var(--panel);box-shadow:0 24px 50px -24px rgba(36,26,20,.45)}
  .bkdd__m button{display:flex;align-items:center;justify-content:space-between;gap:8px;width:100%;height:36px;padding:0 10px;border:0;border-radius:9px;background:none;font:inherit;font-size:.9rem;color:var(--ink);cursor:pointer;text-align:left}
  .bkdd__m button:hover,.bkdd__m button:focus-visible{background:var(--bg-soft);outline:0}
  .bkdd__m button[aria-selected="true"]{font-weight:600}
  .bkdd__m svg{flex:none;width:16px;height:16px;fill:none;stroke:var(--ink);stroke-width:2;stroke-linecap:round;stroke-linejoin:round}

  .bkfq{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
  .bkfq__t{display:flex;flex-direction:column;align-items:flex-start;gap:4px;padding:10px 10px 12px;border:0;border-radius:12px;background:#F5F5F4;cursor:pointer;text-align:left;font:inherit;color:var(--ink);box-shadow:inset 0 0 0 1px transparent}
  .bkfq__t:hover{box-shadow:inset 0 0 0 1px var(--line-2)}
  .bkfq__t.is-on{box-shadow:inset 0 0 0 2px var(--ink)}
  .bkfq__t b{font-size:.86rem;font-weight:600;margin-top:6px}
  .bkfq__t b small{margin-left:4px;padding:1px 6px;border-radius:6px;background:#E4E2DE;font-size:.66rem;font-weight:500}
  .bkfq__t > span{font-size:.76rem;color:var(--muted)}
  .bkfq__demo{width:100%;pointer-events:none;--fq-p:var(--ink);--fq-a:#9AA3A8;--fq-r:8px;--sp-2:5px}
  .bkfq__demo.dsfaq.dsfaq.dsfaq summary{padding:9px 8px;min-height:0}
  .bkfq__demo summary span{display:block;height:6px;border-radius:3px;background:#CFCBC5;max-width:70%}
  .bkfq__demo.dsfaq.dsfaq.dsfaq summary i{width:16px;height:16px}
  .bkfq__demo.dsfaq.dsfaq.dsfaq.dsfaq--boxes details{background:#fff}
  .bkfq__demo.dsfaq.dsfaq.dsfaq.dsfaq--filled details{background:#DCE3E6}
  .bkfq__demo{height:76px;align-content:start}
  .bkfq__ic{display:flex;align-items:center;gap:14px;margin-top:16px}
  .bkfq__ic > b{font-size:.86rem;font-weight:600}
  .bkseg{display:inline-flex;padding:3px;border-radius:10px;background:#F0EFED}
  .bkseg button{height:30px;padding:0 14px;border:0;border-radius:8px;background:none;font:inherit;font-size:.84rem;color:var(--muted);cursor:pointer}
  .bkseg button[aria-checked="true"]{background:#fff;color:var(--ink);font-weight:600;box-shadow:0 1px 2px rgba(0,0,0,.08)}
  #bkPv .dsfaq{--fq-p:var(--ds-p);--fq-a:var(--ds-a);--fq-r:min(var(--ds-r),18px);--fq-hf:var(--ds-hf);--fq-t:var(--ds-t)}

  .bkrad__i{position:relative}
  .bkrad__note{font-size:.74rem;color:var(--muted);line-height:1.35}
  .bkrad__i:hover .bkrad__x,.bkrad__x:focus-visible{opacity:1}
  .bkdlg{width:min(480px,calc(100vw - 32px))}
  .bkdlg__h{display:flex;align-items:center;justify-content:space-between;margin-bottom:16px}
  .bkdlg__h h3{margin:0;font-family:var(--body);font-weight:600;font-size:1.1rem}
  .bkdlg__x{display:grid;place-items:center;width:32px;height:32px;border:0;border-radius:8px;background:none;cursor:pointer;color:var(--ink)}
  .bkdlg__x:hover{background:var(--bg-soft)}
  .bkdlg__x svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round}
  .bkdlg__pv{display:grid;place-items:center;height:150px;margin-bottom:18px;border:1px solid var(--line);border-radius:12px;background-color:#F4F4F3;background-image:radial-gradient(#C9C6C1 1px,transparent 1.3px);background-size:16px 16px}
  .bkdlg__pv i{display:block;width:130px;height:80px;background:#fff;border:1px solid #D9D6D0;transition:border-radius .15s}
  .bkdlg__g{display:grid;grid-template-columns:110px minmax(0,1fr);gap:10px 14px;align-items:start}
  .bkdlg__g > label{margin:10px 0 0!important;font-weight:500!important;color:var(--muted)}
  .bkdlg__g > label.bkdlg__px{margin:0!important;color:var(--ink)}
  .bkdlg__in{width:100%;border-radius:10px}
  .bkdlg__mono{font-family:ui-monospace,Menlo,monospace;font-size:.86rem}
  .bkdlg__in[aria-invalid="true"]{border-color:var(--error)}
  .bkdlg__err{display:block;margin-top:6px;font-size:.78rem;color:var(--error)}
  .bkdlg__err[hidden]{display:none}
  .bkdlg textarea{resize:vertical;min-height:64px}

  .bkty{margin-top:16px;padding-top:12px;border-top:1px solid var(--line)}
  .bkty__set{margin:0 0 8px;font-size:.74rem;font-weight:600;letter-spacing:.04em;text-transform:uppercase;color:var(--muted)}
  .bkty__r{display:flex;align-items:center;gap:14px;padding:8px 0}
  .bkty__r + .bkty__r{border-top:1px solid #F0EFED}
  .bkty__aa{display:grid;place-items:center;flex:0 0 56px;height:48px;border-radius:10px;background:var(--bg-soft);color:var(--ink);overflow:hidden}
  .bkty__t{display:flex;flex-direction:column;flex:1;min-width:0}
  .bkty__t b{font-family:ui-monospace,Menlo,monospace;font-size:.84rem;font-weight:600}
  .bkty__t small{font-size:.76rem;color:var(--muted)}
  .bkty__n{font-style:italic}
  .bkty__x{display:grid;place-items:center;width:28px;height:28px;border:0;border-radius:8px;background:none;color:var(--muted);cursor:pointer}
  .bkty__x:hover{background:var(--bg-soft);color:var(--ink)}
  .bkty__x svg{width:14px;height:14px}
  .bkpl{margin-top:16px;padding-top:12px;border-top:1px solid var(--line)}
  .bkpl__g{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:8px}
  .bkpl__c{display:flex;align-items:center;gap:10px;padding:6px 6px 6px 8px;border:1px solid var(--line);border-radius:10px}
  .bkpl__c i{flex:0 0 28px;height:28px;border-radius:8px;box-shadow:inset 0 0 0 1px rgba(0,0,0,.08)}
  .bkpl__c > span{display:flex;flex-direction:column;flex:1;min-width:0}
  .bkpl__c b{font-family:ui-monospace,Menlo,monospace;font-size:.8rem;font-weight:600}
  .bkpl__c small{font-size:.72rem;color:var(--muted);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
  .bkdlg__aa{display:flex;flex-direction:column;align-items:center;gap:6px;color:var(--ink);font-size:16px}
  .bkdlg__aa small{font-size:.5em;opacity:.6;font-weight:inherit}
  .bkdlg__sw{display:block;width:72px;height:72px;border-radius:16px;box-shadow:inset 0 0 0 1px rgba(0,0,0,.1)}
  .bkdlg__two{display:grid;grid-template-columns:1fr 1fr;gap:10px}
  .bkdlg__ic{flex:none;margin-right:8px;color:var(--muted);font-size:.9rem}
  .bkdlg__col{gap:10px;padding-left:8px}
  .bkdlg__col input:not([type=color]){font-size:.86rem}
  .bkdlg__dot{position:relative;flex:0 0 24px;height:24px;border-radius:6px;box-shadow:inset 0 0 0 1px rgba(0,0,0,.12);overflow:hidden;cursor:pointer}
  .bkdlg__dot input{position:absolute;inset:0;opacity:0;cursor:pointer;width:100%;height:100%}
  .bkdlg .bkdd{flex:none}
  .bkdlg .bkdd__m{max-height:220px}
  .bkdlg [hidden]{display:none!important}
  .bkdlg__g > label{margin:10px 0 0!important}

  /* create form: logo and description side by side, same top and same height */
  .bkcr__desc{align-items:stretch}
  .bkcr__lg{flex:none!important;display:flex;flex-direction:column}
  .bkcr__desc .dsfl{margin:0 0 8px!important;display:block}
  .bkcr__logo{width:120px;height:120px;margin-top:0}
  .bkcr__desc textarea{height:120px;min-height:120px}
  .bkcr__h{margin:24px 0 10px!important}
  .bkcr .dstabs{margin-top:0}

  /* gallery of design systems */
  .bkgal{display:grid;grid-template-columns:repeat(auto-fill,minmax(340px,1fr));gap:20px}
  .bkcard{padding:18px;border:1px solid #ECECEC;border-radius:18px;background:#fff;box-shadow:0 1px 2px rgba(16,24,40,.03)}
  .bkcard__h{display:flex;align-items:center;gap:8px;margin-bottom:14px}
  .bkcard__n{flex:1;min-width:0;padding:0;border:0;background:none;font:600 1.1rem/1.3 var(--body);color:var(--ink);text-align:left;cursor:pointer;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
  .bkcard__n:hover{text-decoration:underline}
  .bkcard__tag{flex:none;padding:3px 10px;border:1px solid #DAD7D2;border-radius:8px;background:#F0EFED;font-size:.76rem;font-weight:500}
  .bkcard__tag.is-hc{background:#fff}
  .bkcard__st{display:inline-flex;align-items:center;gap:5px;flex:none;font-size:.74rem;color:var(--muted)}
  .bkcard__st i{width:7px;height:7px;border-radius:50%;background:#E0A21B}
  .bkcard__more{display:grid;place-items:center;width:32px;height:32px;border:0;border-radius:8px;background:none;cursor:pointer;color:var(--ink)}
  .bkcard__more:hover,.bkcard__more[aria-expanded="true"]{background:var(--bg-soft)}
  .bkcard__more svg{width:18px;height:18px;fill:currentColor}
  .bkcard__m{width:220px}
  .bkcard__m hr{margin:6px 4px;border:0;border-top:1px solid var(--line)}
  .bkcard__m .is-del{color:#B42318}
  .bkcard__m .is-del[aria-disabled="true"]{color:var(--muted);cursor:not-allowed}
  .bkcard__m .is-del i{background:none}
  .bkcard__m i{background:none!important;border:0!important;width:20px!important}
  .bkcard__m b{font-weight:500}
  .bkcard__m i svg{fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
  .bkcard__g{display:grid;grid-template-columns:1fr 1fr;grid-template-rows:96px 96px 110px;gap:10px;width:100%;padding:0;border:0;background:none;cursor:pointer;text-align:left;font:inherit}
  .bkcard__g > span{min-width:0;border:1px solid #ECECEC;border-radius:12px;overflow:hidden}
  .bkcard__lg{display:grid;place-items:center;padding:14px;background:#fff}
  .bkcard__lg img{max-width:80%;max-height:44px;object-fit:contain}
  .bkcard__col{grid-row:span 2;display:flex;border:0!important}
  .bkcard__col i{flex:1;display:flex;align-items:flex-end;justify-content:center;padding-bottom:10px}
  .bkcard__col i:nth-child(2){box-shadow:inset 0 1px 0 #ECECEC,inset 0 -1px 0 #ECECEC}
  .bkcard__col em{font-style:normal;font:500 .66rem ui-monospace,Menlo,monospace;writing-mode:vertical-rl;transform:rotate(180deg)}
  .bkcard__hd{display:flex;align-items:center;gap:6px;padding:0 10px;background:var(--bg);color:var(--t)}
  .bkcard__hd b{font:600 .72rem var(--hf);flex:none}
  .bkcard__q{flex:1;min-width:0;height:22px;display:flex;align-items:center;padding:0 8px;border-radius:999px;background:#fff;box-shadow:inset 0 0 0 1px rgba(0,0,0,.08);font-size:.62rem;color:#888}
  .bkcard__btn{flex:none;padding:3px 8px;border-radius:999px;background:var(--btn);color:var(--btnt);font-size:.62rem;font-weight:600}
  .bkcard__aa{display:flex;align-items:flex-end;padding:0 12px;background:var(--p);border:0!important}
  .bkcard__aa b{font:700 4.4rem/0.9 var(--hf);color:#fff;letter-spacing:-.02em}
  .bkcard__ft{display:flex;flex-direction:column;justify-content:space-between;padding:12px 14px;background:#fff}
  .bkcard__ft small{font:400 .86rem var(--hf);color:var(--ink)}
  .bkcard__ft b{font:400 2.4rem/1 var(--hf);color:var(--ink)}
  .bkcard__g:focus-visible{outline:2px solid var(--ink);outline-offset:4px;border-radius:12px}
  .bkcrumb__a{padding:0;border:0;background:none;font:inherit;color:inherit;cursor:pointer}
  .bkcrumb__a:hover{color:var(--ink);text-decoration:underline}
  .bkdlg__p{margin:0 0 6px!important;font-size:.9rem!important;line-height:1.5;color:var(--muted)}
  .bkpick{display:grid;gap:8px;margin-top:14px}
  .bkpick__o{display:flex!important;align-items:center;gap:12px;margin:0!important;padding:10px 12px;border:1px solid var(--line);border-radius:12px;cursor:pointer;font-weight:400!important}
  .bkpick__o:has(input:checked){border-color:var(--ink);box-shadow:inset 0 0 0 1px var(--ink)}
  .bkpick__o img{width:56px;height:24px;object-fit:contain}
  .bkpick__o span{display:flex;flex-direction:column}
  .bkpick__o b{font-size:.9rem}
  .bkpick__o small{font-size:.76rem;color:var(--muted)}
  .bkcopy{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:8px}
  .bkcopy__b{display:flex;align-items:center;gap:10px;padding:10px 12px;border:1px solid var(--line-2);border-radius:12px;background:#fff;cursor:pointer;font:inherit;text-align:left;color:var(--ink)}
  .bkcopy__b:hover{border-color:var(--ink)}
  .bkcopy__b img{width:56px;height:22px;object-fit:contain}
  .bkcopy__b span{display:flex;flex-direction:column;min-width:0}
  .bkcopy__b b{font-size:.86rem}
  .bkcopy__b small{font-size:.74rem;color:var(--muted)}
  .bkcr__or{margin:22px 0 10px!important;text-align:left}

  /* panels: no borders, an icon on each */
  .bk,.bkpv,.bkcard{border:0!important;box-shadow:none!important}
  .bk__h{border-bottom:0!important;align-items:center!important}
  .bk__h > div{flex:1;min-width:0}
  .bk__ic{flex:none;display:grid;place-items:center;width:36px;height:36px;border-radius:10px;background:#F4F2EF;color:var(--ink)}
  .bk__ic svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}
  .bkpv__h{border-bottom:0!important;padding:18px 22px 10px!important;background:transparent!important}

  /* colour palette: swatch grid */
  .bkcs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px 14px;padding:4px 0 2px}
  .bkcs__t{position:relative;display:flex;flex-direction:column;gap:6px;min-width:0}
  .bkcs__sw{position:relative;width:100%;aspect-ratio:1.45;border:0;border-radius:10px;box-shadow:inset 0 0 0 1px rgba(16,24,40,.12);cursor:pointer;padding:0}
  .bkcs__sw:hover{box-shadow:inset 0 0 0 1px rgba(16,24,40,.25),0 2px 8px rgba(16,24,40,.08)}
  .bkcs__sw:focus-visible,.bkcs__t.is-open .bkcs__sw{outline:2px solid var(--ink);outline-offset:2px}
  .bkcs__add{display:grid;place-items:center;background:#fff;box-shadow:inset 0 0 0 1px var(--line-2);color:var(--muted)}
  .bkcs__add:hover{color:var(--ink);box-shadow:inset 0 0 0 1px var(--ink)}
  .bkcs__add svg{width:20px;height:20px}
  .bkcs__n{font-size:.86rem;color:var(--ink);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;line-height:1.2}
  .bkcs__v{margin-top:-4px;font:500 .72rem ui-monospace,Menlo,monospace;color:var(--muted)}
  .bkcs__bad{position:absolute;top:6px;right:6px;display:grid;place-items:center;width:18px;height:18px;border-radius:50%;background:#B42318;color:#fff;font-size:.7rem;font-weight:700}
  .bkcs__ch{position:absolute;top:8px;left:8px;width:8px;height:8px;border-radius:50%;background:#E0A21B;box-shadow:0 0 0 2px #fff}
  .bkcs__pop{position:absolute;z-index:30;top:calc(100% + 6px);left:0;width:248px;padding:14px;border-radius:14px;background:#fff;box-shadow:0 12px 32px rgba(16,24,40,.16),0 0 0 1px rgba(16,24,40,.06);display:flex;flex-direction:column;gap:12px}
  .bkcs__t:nth-child(4n) .bkcs__pop,.bkcs__t:nth-child(4n-1) .bkcs__pop{left:auto;right:0}
  .bkcs__ph{margin:0;display:flex;flex-direction:column;gap:2px}
  .bkcs__ph b{font-size:.9rem}
  .bkcs__ph small{font-size:.76rem;color:var(--muted)}
  .bkcs__sh{display:grid;grid-template-columns:repeat(7,1fr);gap:4px}
  .bkcs__sh button{aspect-ratio:1;border:0;border-radius:6px;box-shadow:inset 0 0 0 1px rgba(16,24,40,.1);cursor:pointer;padding:0}
  .bkcs__sh button[aria-pressed="true"]{outline:2px solid var(--ink);outline-offset:1px}
  .bkcs__hex{display:flex;align-items:center;gap:8px;height:38px;padding:0 10px;border:1px solid var(--line-2);border-radius:10px}
  .bkcs__hex:focus-within{border-color:var(--ink)}
  .bkcs__hex i{flex:none;width:18px;height:18px;border-radius:5px;box-shadow:inset 0 0 0 1px rgba(16,24,40,.12)}
  .bkcs__hex input{flex:1;min-width:0;height:auto!important;padding:0!important;border:0!important;box-shadow:none!important;background:none;font:500 .84rem ui-monospace,Menlo,monospace;text-transform:uppercase}
  .bkcs__rt{margin:0;font-size:.76rem;font-weight:500}
  .bkcs__rt.ok{color:#067647}.bkcs__rt.bad{color:#B42318}
  .bkcs__pop .dslink2{align-self:flex-start;margin:0}
  .bkcs__pop .is-del{color:#B42318}
  @media (max-width:1250px){.bkcs{grid-template-columns:repeat(3,minmax(0,1fr))}.bkcs__t:nth-child(4n) .bkcs__pop,.bkcs__t:nth-child(4n-1) .bkcs__pop{left:0;right:auto}.bkcs__t:nth-child(3n) .bkcs__pop{left:auto;right:0}}

  /* selected tile: a thin ring set off from the tile, a check badge, the caption says so */
  .bklg__t.is-on,.bkrad__i.is-on .bkrad__sw{box-shadow:0 0 0 2px #fff,0 0 0 3.5px var(--ink)!important;background:#fff}
  .bklg__t.is-on{background:#FAFAF9}
  .bksel{position:absolute;top:8px;right:8px;display:grid;place-items:center;width:20px;height:20px;border-radius:50%;background:var(--ink);color:#fff}
  .bksel svg{width:12px;height:12px;fill:none;stroke:currentColor;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}
  .bklg__n b,.bkrad__n b{font-weight:600;color:var(--ink)}
  .bklg__t b,.bkrad__sw b{display:none}

  /* spacing scale: a quiet table, bars at their real size */
  .bksp{display:block!important;gap:0!important}
  .bksp__r{display:grid!important;grid-template-columns:120px 1fr 92px;align-items:center;gap:16px!important;min-height:48px;border-top:1px solid #F0EFED}
  .bksp__r:first-child{border-top:0}
  .bksp__hd{min-height:30px!important;font-size:.7rem;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
  .bksp__hd + .bksp__r{border-top:1px solid #ECEBE8}
  .bksp__n{display:flex!important;flex-direction:column;gap:1px}
  .bksp__n code{font:500 .8rem ui-monospace,Menlo,monospace;color:var(--ink);background:none;padding:0}
  .bksp__n small{font-size:.72rem;color:var(--muted)}
  .bksp__bar{display:flex;align-items:center;height:20px}
  .bksp__bar i{display:block;height:16px;border-radius:3px;background:repeating-linear-gradient(-45deg,color-mix(in srgb,var(--ds-p,#6B6B6B) 30%,#fff) 0 3px,color-mix(in srgb,var(--ds-p,#6B6B6B) 14%,#fff) 3px 6px);box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--ds-p,#6B6B6B) 45%,#fff);transition:width .15s}
  .bksp__in{flex:none!important;width:92px;height:34px!important}
  .bksp__in input{font-size:.86rem!important}

  .bkfq__t.is-on{box-shadow:0 0 0 2px #fff,0 0 0 3.5px var(--ink)!important}
  .bksel--in{position:static;display:inline-grid;width:16px;height:16px;margin-right:6px;vertical-align:-3px}
  .bksel--in svg{width:10px;height:10px}

  /* white panels: a light border; grey boxes: a lighter one */
  .bk,.bkpv,.bkcard{border:1px solid #EAE9E6!important}
  .pvc{border-color:#F3F2F0!important}
  .pvg{border-bottom-color:#F1F0EE!important}
  .bkcard__g > span{border-color:#F1F0EE!important}
  .bkrad__in,.bkcs__hex{border-color:#E7E6E3!important}
  .bksp__r{border-top-color:#F4F3F1!important}
  .bksp__hd + .bksp__r{border-top-color:#EFEEEB!important}
  #bkPv .pt-top,#bkPv .pt-art,#bkPv .pt-help > *,#bkPv .pt-rel > span{border-color:rgba(0,0,0,.06)!important}

  .bkfq__web{margin-top:2px;padding:2px 8px;border-radius:999px;background:#EDEBE7;font-size:.7rem;font-weight:500;color:var(--ink);white-space:nowrap}
  .bkseg--sm button{height:28px;padding:0 12px;font-size:.8rem}
  .bkseg button:focus-visible{outline:2px solid var(--ink);outline-offset:1px}

  .bkt--sh button[aria-pressed="true"]{box-shadow:0 0 0 2px #fff,0 0 0 3.5px var(--ink)!important;border-color:transparent!important;background:#fff!important}
  .bk__h .bk__acts{flex-wrap:wrap;justify-content:flex-end}
"""


# Help Center editor: the "Using your brand" bar and Fix mode (click a part of the page to change it)
VE_BRAND_CSS = r"""
  .vebb{display:flex;align-items:center;gap:12px;padding:10px 14px;border-bottom:1px solid var(--line);background:linear-gradient(90deg,var(--color-bg-brand-faint,#FFF2EF),var(--panel) 70%)}
  .vebb.is-no{background:linear-gradient(90deg,#FFF6E5,var(--panel) 70%)}
  .vebb.is-fix{background:#F4F1FF;border-bottom-color:#DCD3FB}
  .vebb__logo{height:22px;max-width:90px;flex:none;padding-right:12px;border-right:1px solid var(--line)}
  .vebb__i{flex:none;width:30px;height:30px;border-radius:9px;display:grid;place-items:center;background:#7C5CFA;color:#fff}
  .vebb__i svg{width:15px;height:15px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
  .vebb__t{flex:1;min-width:0;display:grid;gap:1px}
  .vebb__t b{font-size:.86rem}
  .vebb__t small{font-size:.76rem;color:var(--muted);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  .vebb__sw{display:flex;flex:none}
  .vebb__sw i{width:16px;height:16px;border-radius:50%;border:2px solid var(--panel);margin-left:-5px;box-shadow:0 0 0 1px rgba(0,0,0,.08)}
  .ve__stage.is-fix .pv__site{cursor:crosshair}
  .ve__stage.is-fix .pv__site *{cursor:pointer}
  .ve__stage.is-fix .blk__tag,.ve__stage.is-fix .blk__tools{display:none}
  .ve__stage.is-fix .fx-hov{outline:2px dashed #7C5CFA;outline-offset:3px;border-radius:6px}
  .ve__stage.is-fix .fx-on{outline:2px solid #7C5CFA;outline-offset:3px;border-radius:6px}
  .vefx{position:fixed;z-index:80;width:300px;background:var(--panel);border:1px solid var(--line);border-radius:14px;box-shadow:0 24px 48px -20px rgba(16,18,24,.35),0 2px 6px rgba(16,18,24,.06);padding:6px 0 0;font-size:.84rem}
  .vefx__h{display:flex;align-items:center;justify-content:space-between;padding:4px 8px 6px 14px}
  .vefx__h b{font-size:.84rem}
  .vefx__r{display:grid;gap:7px;padding:10px 14px;border-top:1px solid var(--line)}
  .vefx__r > b{font-size:.72rem;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
  .vefx__c{display:flex;align-items:center;gap:8px}
  .vefx__sw{position:relative;width:32px;height:32px;border-radius:9px;border:1px solid rgba(0,0,0,.15);flex:none;cursor:pointer}
  .vefx__sw input{position:absolute;inset:0;width:100%;height:100%;opacity:0;cursor:pointer}
  .vefx__hex{width:96px;height:32px;padding:0 9px;border:1px solid var(--line-2,var(--line));border-radius:8px;font:500 .8rem ui-monospace,Menlo,monospace;text-transform:uppercase;background:var(--panel);color:inherit}
  .vefx__hex[aria-invalid="true"]{border-color:#C0392B}
  .vefx__seg{display:inline-flex;width:max-content;border:1px solid var(--line);border-radius:999px;padding:2px;background:var(--bg-soft,#F6F7F8)}
  .vefx__seg button{height:28px;padding:0 12px;border:0;border-radius:999px;background:none;font:inherit;font-size:.8rem;font-weight:600;color:var(--muted);cursor:pointer}
  .vefx__seg button[aria-pressed="true"]{background:var(--panel);color:var(--ink,#111);box-shadow:0 1px 3px rgba(0,0,0,.12)}
  .vefx__r--logo{grid-template-columns:auto 1fr;align-items:center}
  .vefx__lg{display:grid;place-items:center;width:96px;height:52px;border:1px solid var(--line);border-radius:10px;background:#fff}
  .vefx__lg img{max-width:80px;max-height:34px}
  .vefx__r--logo > span:last-child{display:grid;gap:6px;justify-items:start}
  .vefx__r--logo .btn svg{width:14px;height:14px;fill:none;stroke:currentColor;stroke-width:2;margin-right:4px}
  .vefx__rs{justify-self:start;border:0;background:none;padding:0;font:inherit;font-size:.76rem;color:var(--muted);text-decoration:underline;cursor:pointer}
  .vefx__n{display:flex;gap:7px;align-items:flex-start;margin:0;padding:10px 14px 12px;border-top:1px solid var(--line);background:var(--bg-soft,#F6F7F8);border-radius:0 0 14px 14px;font-size:.74rem;color:var(--muted);line-height:1.4}
  .vefx__n svg{flex:none;width:14px;height:14px;margin-top:1px;fill:none;stroke:currentColor;stroke-width:1.8}
  @media (max-width:900px){.vebb__sw,.vebb__logo{display:none}.vebb__t small{white-space:normal}}
"""

# Inbox: "Your website changed" card above the list
KBC_CSS = r"""
  .kbc{display:grid;grid-template-columns:auto 1fr auto;gap:16px;align-items:start;margin:0 0 16px;padding:16px 18px;background:var(--panel);border:1px solid var(--line);border-radius:16px;box-shadow:0 1px 2px rgba(16,18,24,.04)}
  .kbc__i{width:38px;height:38px;border-radius:11px;display:grid;place-items:center;background:var(--color-bg-brand-soft,#FDE8EC);color:var(--color-text-brand,#C63C54)}
  .kbc__i svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:1.8}
  .kbc__m{margin:0 0 2px;font-size:.74rem;color:var(--muted)}
  .kbc h3{margin:0 0 10px;font-size:1rem;font-weight:700;letter-spacing:-.005em}
  .kbc__ch{list-style:none;margin:0;padding:0;display:grid;gap:8px}
  .kbc__ch li{display:grid;grid-template-columns:150px auto 1fr;gap:12px;align-items:center;font-size:.84rem}
  .kbc__ch li > b{font-weight:600}
  .kbc__d{display:inline-flex;align-items:center;gap:8px}
  .kbc__d i{width:22px;height:22px;border-radius:6px;border:1px solid rgba(0,0,0,.12)}
  .kbc__d .is-old{opacity:.55}
  .kbc__d .is-old i,.kbc__d i.is-old{opacity:.55}
  .kbc__d svg{width:14px;height:14px;fill:none;stroke:var(--muted);stroke-width:2}
  .kbc__f{font-size:1rem;font-weight:700;line-height:1}
  .kbc__q{font-style:italic}
  .kbc__ch small{color:var(--muted);font-size:.76rem}
  .kbc__u{margin:12px 0 0;font-size:.76rem;color:var(--muted)}
  .kbc__a{display:grid;gap:6px;justify-items:stretch;min-width:170px}
  @media (max-width:900px){.kbc{grid-template-columns:1fr}.kbc__i{display:none}.kbc__ch li{grid-template-columns:1fr}.kbc__a{grid-auto-flow:column;justify-content:start}}
"""

# Help Center: the whole design system (buttons, accent, text, background, fonts by name) and article tools
HC_DS_CSS = r"""
  .pv__site.is-ds{color:var(--htx);background:var(--hpage);font-family:var(--hbody)}
  .pv__site.is-ds :is(h1,h2,h3,h4),.pv__site.is-ds .pv__arts b{font-family:var(--hfont)!important}
  .pv__site.is-ds .pv__btn,.pv__site.is-ds .pv__search em,.pv__site.is-ds .pv__go2,.pv__site.is-ds .pv__mail button,.pv__site.is-ds .pv__fba button{background:var(--hc2);color:var(--hbt)}
  .pv__meta{display:flex;flex-wrap:wrap;align-items:center;gap:8px 10px;margin:0 0 18px;font-size:.78rem;color:#5F6670}
  .pv__ver{display:inline-flex;align-items:center;gap:5px;height:24px;padding:0 10px 0 7px;border-radius:999px;background:#E8F5EC;color:#23774A;font-weight:700}
  .pv__site.is-ds .pv__ver{background:color-mix(in srgb,var(--hacc) 16%,#fff);color:color-mix(in srgb,var(--hacc) 55%,#0B2B20)}
  .pv__ver svg{width:13px;height:13px;fill:none;stroke:currentColor;stroke-width:2;stroke-linejoin:round}
  .pv__mb{display:inline-flex;align-items:center;gap:5px;height:26px;padding:0 10px;border:1px solid #E3E5E8;border-radius:999px;background:#fff;font:inherit;font-size:.76rem;font-weight:600;color:inherit;cursor:pointer}
  .pv__mb:hover{border-color:#C9CDD2;background:#F7F8F8}
  .pv__mb[aria-pressed="true"]{border-color:var(--hc);color:var(--hc)}
  .pv__mb svg{width:13px;height:13px;fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}
  .pv__nope small{display:block;margin:12px 0 6px;font-size:.72rem;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#7A8288}
  .pv__nope ul{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:6px}
  .pv__nope li button{height:32px;padding:0 14px;border:1px solid color-mix(in srgb,var(--hc) 35%,#fff);border-radius:var(--hpill,999px);background:#fff;font:inherit;font-size:.82rem;color:var(--hc);cursor:pointer}
  .pv__nope li button:hover{background:color-mix(in srgb,var(--hc) 8%,#fff)}
  .vqs{display:grid;gap:3px;padding:10px 12px;border-radius:10px;background:var(--bg-soft,#F6F7F8);font-size:.8rem}
  .vqs b{font-size:.82rem}
  .vqs span{color:var(--ink,#1E2328)}
  .vqs small{color:var(--muted);font-size:.76rem;line-height:1.4}
"""

# one FAQ component, styled by the design system; the Help Center, the wiki and the preview all use it
DS_FAQ_CSS = r"""
  .dsfaq.dsfaq.dsfaq{display:grid;gap:var(--sp-2,8px);border:0}
  .dsfaq.dsfaq.dsfaq details{margin:0;border:0;border-radius:var(--fq-r,12px);background:transparent;box-shadow:none;transition:background .15s,border-color .15s}
  .dsfaq.dsfaq.dsfaq summary{display:flex;align-items:center;gap:16px;min-height:0;padding:var(--sp-3,14px) var(--sp-4,18px);list-style:none;cursor:pointer;font-family:var(--fq-hf,inherit);font-weight:600;font-size:1rem;color:var(--fq-t,inherit);border-radius:inherit}
  .dsfaq.dsfaq.dsfaq summary::-webkit-details-marker{display:none}
  .dsfaq.dsfaq.dsfaq summary > span:not(.kwc__q){flex:1;min-width:0}
  .dsfaq.dsfaq.dsfaq summary:hover > span{color:var(--fq-p)}
  .dsfaq.dsfaq.dsfaq summary:focus-visible{outline:2px solid var(--fq-p);outline-offset:2px}
  .dsfaq.dsfaq.dsfaq .kwc__q{display:none}
  .dsfaq.dsfaq.dsfaq details > :not(summary){padding:0 var(--sp-4,18px) var(--sp-4,18px);line-height:1.6;font-size:.94rem;opacity:1}
  .dsfaq.dsfaq.dsfaq details > :not(summary) p{margin:0 0 8px}
  /* lines: a rule between questions */
  .dsfaq--lines.dsfaq.dsfaq{gap:0;border-top:1px solid color-mix(in srgb,var(--fq-t,#000) 12%,transparent)}
  .dsfaq--lines.dsfaq.dsfaq details{border-radius:0;border-bottom:1px solid color-mix(in srgb,var(--fq-t,#000) 12%,transparent)}
  .dsfaq--lines.dsfaq.dsfaq summary{padding-left:4px;padding-right:4px}
  .dsfaq--lines.dsfaq.dsfaq details > :not(summary){padding-left:4px;padding-right:4px}
  /* boxes: a white card per question */
  .dsfaq--boxes.dsfaq.dsfaq details{background:#fff;border:1px solid color-mix(in srgb,var(--fq-t,#000) 12%,transparent)}
  .dsfaq--boxes.dsfaq.dsfaq details[open]{border-color:color-mix(in srgb,var(--fq-p) 45%,transparent)}
  /* filled: each question on a tint of the accent colour, as on the website */
  .dsfaq--filled.dsfaq.dsfaq details{background:color-mix(in srgb,var(--fq-a,#888) 16%,#fff)}
  .dsfaq--filled.dsfaq.dsfaq details[open]{background:color-mix(in srgb,var(--fq-a,#888) 22%,#fff)}
  /* the icon on the right */
  .dsfaq.dsfaq.dsfaq summary i{position:relative;display:block;flex:none;width:30px;height:30px;margin:0;border:0;border-radius:50%;transform:none;transition:transform .2s ease,background .15s}
  .dsfaq--chevron.dsfaq.dsfaq summary i{background:color-mix(in srgb,var(--fq-p) 12%,#fff)}
  .dsfaq--filled.dsfaq--chevron.dsfaq summary i{background:var(--fq-a,var(--fq-p))}
  .dsfaq--chevron.dsfaq.dsfaq summary i::before{content:'';position:absolute;left:50%;top:45%;width:7px;height:7px;border-right:2px solid var(--fq-p);border-bottom:2px solid var(--fq-p);transform:translate(-50%,-50%) rotate(45deg)}
  .dsfaq--filled.dsfaq--chevron.dsfaq summary i::before{border-color:#fff}
  .dsfaq--chevron.dsfaq.dsfaq details[open] summary i{transform:rotate(180deg)}
  .dsfaq--chevron.dsfaq.dsfaq summary i::before{background:none;border-radius:0}
  .dsfaq--chevron.dsfaq.dsfaq summary i::after{content:none}
  .dsfaq--plus.dsfaq.dsfaq summary i{width:18px;height:18px;border-radius:0;background:none}
  .dsfaq--plus.dsfaq.dsfaq summary i::before,.dsfaq--plus.dsfaq.dsfaq summary i::after{content:'';position:absolute;left:50%;top:50%;width:14px;height:2px;border:0;border-radius:1px;background:var(--fq-p);transform:translate(-50%,-50%)}
  .dsfaq--plus.dsfaq.dsfaq summary i::after{transform:translate(-50%,-50%) rotate(90deg)}
  .dsfaq--plus.dsfaq.dsfaq details[open] summary i{transform:none}
  .dsfaq--plus.dsfaq.dsfaq details[open] summary i::after{transform:translate(-50%,-50%) rotate(0deg)}
  .dsfaq--plus.dsfaq.dsfaq summary i::after{transition:transform .2s}
  /* where the colours come from on each page */
  .kwc .dsfaq{--fq-p:var(--ds-p);--fq-a:var(--ds-a);--fq-r:min(var(--ds-r),18px);--fq-hf:var(--ds-hf);--fq-t:var(--ds-t)}
  .pv__site .dsfaq{--fq-p:var(--hc);--fq-a:var(--hacc,var(--hc));--fq-r:min(var(--hr,12px),18px);--fq-hf:var(--hfont,inherit);--fq-t:var(--htx,#1A2626)}
"""
