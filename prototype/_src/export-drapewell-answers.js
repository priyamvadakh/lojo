// Drapewell — export the draft answers of the Review queue (To review tab)
// Paste into the DevTools Console on https://app-poc.lojo.ai/drapewell/review while signed in.
// Read-only: it only sends GET requests. At the end it downloads drapewell-review-answers.md,
// which goes in prototype/_src/data/ in the lojo repo.
// Quick test first: window.__EXPORT_MAX = 20 before pasting.
(async () => {
  const API = 'https://api.poc.lojo.ai/v1/';
  const MAX = window.__EXPORT_MAX || Infinity;
  const started = Date.now();

  // GET with retries for rate limits and server hiccups
  const raw = async (path, ws, tries = 5) => {
    for (let t = 1; ; t++) {
      const r = await fetch(API + path, { credentials: 'include', headers: ws ? { 'X-Workspace': ws } : {} });
      if (r.ok) return r.json();
      if (t >= tries || !(r.status === 429 || r.status >= 500)) throw new Error(path + ' → ' + r.status);
      const wait = Number(r.headers.get('Retry-After')) * 1000 || 800 * 2 ** (t - 1);
      await new Promise(res => setTimeout(res, wait));
    }
  };

  const wsList = await raw('workspaces?limit=200');
  const ws = (wsList.items || wsList).find(w => w.slug === 'drapewell');
  if (!ws) throw new Error('Drapewell workspace not found. Are you signed in to app-poc.lojo.ai?');
  const get = (p) => raw(p, ws.id);

  const all = async (path, label) => {
    const items = []; let cursor = null;
    do {
      const sep = path.includes('?') ? '&' : '?';
      const page = await get(path + sep + 'limit=100' + (cursor ? '&cursor=' + encodeURIComponent(cursor) : ''));
      if (!page.items) return Array.isArray(page) ? page : [];
      items.push(...page.items);
      cursor = page.next_cursor;
      console.log(label, items.length);
    } while (cursor && items.length < MAX);
    return items.slice(0, MAX);
  };
  const pool = async (list, n, fn) => {
    const out = new Array(list.length); let i = 0;
    await Promise.all(Array.from({ length: n }, async () => { while (i < list.length) { const k = i++; out[k] = await fn(list[k], k); } }));
    return out;
  };

  // tags: question → tag name
  const errors = [];
  let tags = [];
  try { const t = await get('tags'); tags = t.items || t || []; } catch (e) { errors.push('tags: ' + e.message); }
  const tagName = Object.fromEntries(tags.map(t => [t.id, t.name]));
  const qTag = {};
  try { (await all('questions', 'questions')).forEach(q => { qTag[q.id] = q.tag_id; }); } catch (e) { errors.push('questions: ' + e.message); }

  // the queue, then each item's draft and citations
  const queue = await all('review', 'review queue');
  console.log('Fetching', queue.length, 'drafts…');
  const details = await pool(queue, 6, async (it, k) => {
    if (k && k % 100 === 0) console.log('drafts', k, '/', queue.length);
    try { return await get('review/' + it.id); } catch (e) { errors.push('review/' + it.id + ': ' + e.message); return null; }
  });

  // write the same block format as the Approved tab of drapewell-review-full-prompt.md
  const one = (v) => String(v == null ? '' : v).replace(/\s+/g, ' ').trim();
  const blocks = []; let skipped = 0;
  details.forEach((d, k) => {
    if (!d) { skipped++; return; }
    const q = d.question || queue[k].question || {};
    const body = (d.version && d.version.body_md) || '';
    if (!body.trim()) { skipped++; return; }
    const cites = d.citations || [];
    const tid = q.tag_id !== undefined ? q.tag_id : qTag[q.id];
    const lines = cites.map((c, i) => {
      const title = one(c.title || c.document_title || c.filename || 'Untitled');
      const origin = one(c.origin || 'upload').toLowerCase().replace(/[^a-z_]/g, '') || 'upload';
      const heading = one(c.location && c.location.heading);
      return '[' + (i + 1) + '] ' + title + ' (' + origin + ')' + (heading ? ' — ' + heading : '') + ' — "' + one(c.quote || c.passage) + '"';
    });
    blocks.push('#### R' + (k + 1) + '. ' + one(q.text) + '\n' +
      'Tag: ' + (tagName[tid] || 'No tag') + ' · Sources: ' + cites.length + '\n\n' +
      // a line that is exactly "Sources:" would end the answer early
      body.replace(/\r/g, '').replace(/^Sources:$/gm, 'Sources :').trim() + '\n\n' +
      'Sources:\n' + lines.join('\n'));
  });

  const md = '# Drapewell — draft answers for the To review tab\n' +
    'Exported ' + new Date().toISOString() + ' from app-poc.lojo.ai · ' + blocks.length + ' answers\n\n' + blocks.join('\n\n') + '\n';
  window.__DRAPEWELL_ANSWERS = md;
  const a = Object.assign(document.createElement('a'), { href: URL.createObjectURL(new Blob([md], { type: 'text/markdown' })), download: 'drapewell-review-answers.md' });
  document.body.appendChild(a); a.click(); a.remove();
  console.log('Done in ' + Math.round((Date.now() - started) / 1000) + 's.', { queue: queue.length, answers: blocks.length, skipped, errors: errors.length });
  if (errors.length) console.warn('Errors:', errors);
})();
