"""Smoke test for the prototype: run it before every commit.

  python3 prototype/_src/smoke.py

1. Every <script> on every page parses (node --check).
2. Review, Settings and Sources open in a headless Chrome in both workspaces (Drapewell and Oslo)
   with no JavaScript errors, and the inbox actually shows rows.

Needs node, and Chrome or Chromium (set CHROME=/path/to/chrome if it isn't found).
Exits with code 1 when anything fails.
"""
import glob, os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PROTO = os.path.dirname(HERE)
SEED_DW = "{ id: 'w8', name: 'Drapewell', slug: 'drapewell', region: 'Europe · Frankfurt', current: true }, { id: 'w1', name: 'Oslo', slug: 'oslo', region: 'Europe · Frankfurt' }"
SEED_OS = "{ id: 'w8', name: 'Drapewell', slug: 'drapewell', region: 'Europe · Frankfurt' }, { id: 'w1', name: 'Oslo', slug: 'oslo', region: 'Europe · Frankfurt', current: true }"

# page, workspace, JS expression that must be true once the page has settled
CHECKS = [
    ('build.html', 'drapewell', "document.querySelectorAll('#kItems .item[data-id]').length > 10"),
    ('build.html', 'oslo', "document.querySelectorAll('#kItems .item[data-id]').length > 3"),
    ('settings.html', 'drapewell', "!!document.querySelector('#snav a[href=\"#priority\"]')"),
    ('settings.html', 'oslo', "!!document.querySelector('#snav a[href=\"#priority\"]')"),
    ('knowledge.html', 'oslo', "document.body.textContent.includes('Making a claim') && wkViews().includes('distribute.html?art=claim')"),
    ('distribute.html', 'oslo', "wkPubPages(ST.wikiOslo).length === 5"),
    ('settings.html', 'oslo', "!!document.querySelector('#snav a[href=\"#tags\"]')"),
    ('sources.html', 'drapewell', "document.querySelectorAll('.sitem').length > 0"),
    ('sources.html', 'drapewell', "(()=>{const q=s=>document.querySelector(s),n=s=>document.querySelectorAll(s).length;q('.sitem[data-src=notion]').click();if(n('[data-sd]')!==10)return false;q('.sitem[data-src=agents]').click();if(n('[data-sd]')!==4)return false;q('[data-sd]').click();const a=n('.rdp summary')>5;q('[data-rdt=qs]').click();const b=n('.rdq')===12;q('[data-rdback]').click();return a&&b&&n('[data-sd]')===4})()"),
    ('sources.html', 'drapewell', "(()=>{const q=s=>document.querySelector(s);q('.sitem[data-src=website]').click();q('[data-sg=edit]').click();q('[data-sgc]').click();q('[data-sg=save]').click();return /customer questions/.test(q('.sgoal__t').textContent)})()"),
    ('build.html', 'oslo', "(()=>{const id=document.querySelector('#kItems .item[data-id]').dataset.id;ST.valid[id]={k:'season',s:'ramadan'};vRedraw();return !!document.querySelector('.vmark--s')&&seasAll().every(s=>{const r=seasRun(s.id);return r&&r.from<=r.to&&r.to>=vToday()})})()"),
    ('sources.html', 'drapewell', "(()=>{const q=s=>document.querySelector(s);q('.sitem[data-src=agents]').click();q('[data-sdret]').click();q('#riskGo').click();const a=!!q('.sdoc__w.is-ret')&&/1 retired/.test(q('.sitem[data-src=agents]').textContent);q('[data-sdres]').click();return a&&!q('.sdoc__w.is-ret')})()"),
    ('dashboard.html', 'drapewell', "!!document.querySelector('.side')"),
    ('settings.html', 'drapewell', "(()=>{const r=document.createElement('div');document.body.appendChild(r);dsMount(r);const g=r.querySelectorAll('.bkcard').length>=1;r.querySelector('[data-dsedit]').click();const ok=g&&r.querySelectorAll('[data-colopen^=c]').length===6;r.remove();DS_EDIT=null;return ok})()"),
    ('knowledge.html', 'drapewell', "!!document.getElementById('kwiki')"),
    ('distribute.html', 'oslo', "!!document.querySelector('.side')"),
]


def chrome():
    if os.environ.get('CHROME'):
        return os.environ['CHROME']
    cands = glob.glob(os.path.expanduser('~/Library/Caches/ms-playwright/chromium_headless_shell-*/*/chrome-headless-shell'))
    cands += ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '/Applications/Chromium.app/Contents/MacOS/Chromium',
              shutil.which('chromium') or '', shutil.which('google-chrome') or '', shutil.which('chromium-browser') or '']
    return next((c for c in cands if c and os.path.exists(c)), None)


def main():
    bad = []
    # 1. syntax
    for f in sorted(glob.glob(os.path.join(PROTO, '*.html'))):
        for k, js in enumerate(re.findall(r'<script>(.*?)</script>', open(f, encoding='utf-8').read(), re.S)):
            with tempfile.NamedTemporaryFile('w', suffix='.js', delete=False) as t:
                t.write(js)
            r = subprocess.run(['node', '--check', t.name], capture_output=True, text=True)
            os.unlink(t.name)
            if r.returncode:
                bad.append('%s script %d: %s' % (os.path.basename(f), k, (r.stderr.strip().splitlines() or ['?'])[-1]))
    print('syntax: %s' % ('ok' if not bad else '%d problem(s)' % len(bad)))

    # 2. pages in a browser
    exe = chrome()
    if not exe:
        print('browser: skipped (no Chrome found; set CHROME=/path/to/chrome)')
    else:
        tmp = tempfile.mkdtemp(prefix='lojo-smoke-')
        try:
            dst = os.path.join(tmp, 'proto')
            shutil.copytree(PROTO, dst, ignore=shutil.ignore_patterns('_src', 'node_modules'))
            for page, ws, ok in CHECKS:
                h = open(os.path.join(PROTO, page), encoding='utf-8').read()
                if SEED_DW in h and ws == 'oslo':
                    h = h.replace(SEED_DW, SEED_OS)
                elif SEED_OS in h and ws == 'drapewell':
                    h = h.replace(SEED_OS, SEED_DW)
                probe = ('<script>window.__E=[];addEventListener("error",e=>__E.push(e.message+" (line "+e.lineno+")"));</script>')
                h = h.replace('<script>', probe + '<script>', 1)
                i = h.rfind('</body>')
                h = h[:i] + ('<script>setTimeout(()=>{let ok=false;try{ok=!!(%s)}catch(e){__E.push("check: "+e.message)}'
                             'document.body.setAttribute("data-smoke",JSON.stringify({ok,err:__E}))},3000)</script>' % ok) + h[i:]
                path = os.path.join(dst, 'smoke-' + ws + '-' + page)
                open(path, 'w', encoding='utf-8').write(h)
                r = subprocess.run([exe, '--headless', '--disable-gpu', '--allow-file-access-from-files', '--virtual-time-budget=8000',
                                    '--window-size=1440,900', '--dump-dom', 'file://' + path], capture_output=True, text=True, timeout=90)
                m = re.search(r'data-smoke="([^"]*)"', r.stdout)
                res = m.group(1).replace('&quot;', '"') if m else None
                good = res and '"ok":true' in res and '"err":[]' in res
                print('%-14s %-9s %s' % (page, ws, 'ok' if good else 'FAIL ' + (res or 'page did not finish')))
                if not good:
                    bad.append('%s (%s): %s' % (page, ws, res or 'page did not finish'))
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    if bad:
        print('\nFAILED:\n  ' + '\n  '.join(bad))
        sys.exit(1)
    print('\nall good')


if __name__ == '__main__':
    main()
