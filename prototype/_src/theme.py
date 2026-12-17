# Shared light/dark theme pieces, used by build.py (app screens) and stamped into onboarding.html / login.html.

HEAD_JS = """<script>
  (function () {
    var pref = 'system';
    try { pref = localStorage.getItem('lojo-theme') || 'system'; } catch (e) {}
    var dark = pref === 'dark' || (pref === 'system' && window.matchMedia && matchMedia('(prefers-color-scheme: dark)').matches);
    document.documentElement.setAttribute('data-theme', dark ? 'dark' : 'light');
    document.documentElement.setAttribute('data-theme-pref', pref);
    // agents and Activity are always shown; ?agents=off hides them on that one page only (nothing is remembered)
    var ag = 'on';
    try { localStorage.removeItem('lojo-agents'); if (new URLSearchParams(location.search).get('agents') === 'off') ag = 'off'; } catch (e) {}
    document.documentElement.setAttribute('data-agents', ag);
  })();
</script>"""

SEG_CSS = r"""
  .theme-toggle{position:relative;display:inline-flex;align-items:center;justify-content:space-between;width:58px;height:30px;padding:0 7px;border-radius:999px;border:1px solid var(--line-2);background:var(--bg-soft);color:var(--muted);cursor:pointer;flex:none}
  .theme-toggle svg{position:relative;z-index:1;width:14px;height:14px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;transition:color .2s ease}
  .theme-toggle::before{content:"";position:absolute;top:3px;left:3px;width:22px;height:22px;border-radius:50%;background:var(--panel);box-shadow:0 1px 3px rgba(0,0,0,.18);transition:transform .25s cubic-bezier(.2,.8,.2,1)}
  .theme-toggle .t-sun{color:#C98A2E}
  :root[data-theme="dark"] .theme-toggle::before{transform:translateX(28px);background:#2E3035}
  :root[data-theme="dark"] .theme-toggle .t-sun{color:var(--muted)}
  :root[data-theme="dark"] .theme-toggle .t-moon{color:#F7F8F8}

  .side .theme-toggle{flex-direction:column;width:30px;height:58px;padding:7px 0}
  :root[data-theme="dark"] .side .theme-toggle::before{transform:translateY(28px)}
"""

SEG_HTML = """<button class="theme-toggle" type="button" data-theme-toggle aria-label="Switch to dark mode" title="Dark mode"><svg class="t-sun" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M4.6 4.6l1.4 1.4M18 18l1.4 1.4M2.5 12h2M19.5 12h2M4.6 19.4 6 18M18 6l1.4-1.4"/></svg><svg class="t-moon" viewBox="0 0 24 24"><path d="M20.5 14.2A8.5 8.5 0 0 1 9.8 3.5a8.5 8.5 0 1 0 10.7 10.7z"/></svg></button>"""

SEG_JS = r"""
(function themeToggle() {
  const root = document.documentElement;
  const sync = () => {
    const dark = root.getAttribute('data-theme') === 'dark';
    document.querySelectorAll('[data-theme-toggle]').forEach(b => { b.setAttribute('aria-pressed', dark); b.setAttribute('aria-label', dark ? 'Switch to light mode' : 'Switch to dark mode'); b.title = dark ? 'Light mode' : 'Dark mode'; });
  };
  sync();
  document.addEventListener('click', (e) => {
    if (!e.target.closest('[data-theme-toggle]')) return;
    const next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    root.setAttribute('data-theme', next);
    try { localStorage.setItem('lojo-theme', next); } catch (err) {}
    sync();
  }, true);
})();
"""

# tokens + overrides for things that use fixed light colours
DARK_BASE = r"""
  :root[data-theme="dark"]{
    /* lojo colour tokens, dark (Figma: Dark.tokens.json); --ink, --panel, --line… follow them */
    --color-bg-canvas:#08090A; --color-bg-surface:#0F1011; --color-bg-subtle:#161718; --color-bg-brand:#C63C54; --color-bg-brand-hover:#D6556B; --color-bg-brand-soft:#3A1018; --color-bg-brand-faint:#3A1018; --color-bg-peach-soft:#2A2420; --color-bg-accent:#7FC7A9; --color-bg-accent-soft:#0A2A21; --color-bg-accent-faint:#0A2A21; --color-bg-action:#C63C54; --color-bg-action-hover:#D6556B; --color-bg-draft:#161718; --pill-bg:#1C1D1F; --pill-bg-hover:#232427; --color-bg-inverse:#F7F8F8;
    --color-text-primary:#F7F8F8; --color-text-secondary:#D0D6E0; --color-text-tertiary:#8A8F98; --color-text-brand:#EE8FA0; --color-text-brand-highlight:#E45A72; --color-text-accent:#7FC7A9; --color-text-on-brand:#FFFFFF; --color-text-inverse:#161718; --color-text-on-accent-soft:#D8F1E7;
    --color-border-default:#23252A; --color-border-strong:#2E3035; --color-border-brand:#862437; --color-border-accent:#135241; --color-border-focus:#E45A72; --color-border-list:#1F2023;
    --color-status-success:#7FC7A9; --color-status-success-soft:#0A2A21; --color-status-warning:#D99A2B; --color-status-warning-soft:#3A2620; --color-status-error:#EE8FA0; --color-status-error-soft:#3A1018; --color-status-info:#3E6FA6; --color-status-info-soft:#161718;
    color-scheme:dark;
  }
  :root[data-theme="dark"] body{background-color:#08090A;background-image:radial-gradient(rgba(255,255,255,.04) 1px,transparent 1.3px)}
  :root[data-theme="dark"] a:where(:not(.nav-item):not(.btn):not(.also):not(.tile):not(.pop__row):not(.logo):not(.stat):not(.btn--go):not([class*=btn])){color:#EE8FA0}
  :root[data-theme="dark"] .btn--go{color:#fff}
  :root[data-theme="dark"] .btn--grad{color:#fff}
  :root[data-theme="dark"] .btn--primary kbd{background:rgba(255,255,255,.14);border-color:rgba(255,255,255,.28);color:#fff}
  :root[data-theme="dark"] .btn--primary{color:#fff}
  :root[data-theme="dark"] .chip[aria-pressed="true"],:root[data-theme="dark"] .ptab[aria-selected="true"],:root[data-theme="dark"] .ptab[aria-selected="true"] .n,:root[data-theme="dark"] .toast{color:#08090A}
  :root[data-theme="dark"] .btn--secondary:hover{background:var(--bg-soft)}
  :root[data-theme="dark"] .btn--danger{background:transparent}
  :root[data-theme="dark"] .text{background:var(--bg-soft);color:var(--ink)}
  :root[data-theme="dark"] .text::placeholder{color:#62666D}
  :root[data-theme="dark"] .badge--rose{background:rgba(198,60,84,.18);color:#EE8FA0}
  :root[data-theme="dark"] .badge--amber{color:#E3C27A}
  :root[data-theme="dark"] .badge--muted{background:rgba(255,255,255,.08)}
"""

DARK_APP = r"""
  :root[data-theme="dark"] .side{box-shadow:0 20px 40px -24px rgba(0,0,0,.7)}
  :root[data-theme="dark"] .nav-item.is-active{background:#1C1D1F;color:#F7F8F8}
  :root[data-theme="dark"] .nav-item.is-active svg{color:#F7F8F8}
  :root[data-theme="dark"] .head{background:var(--panel)}
  :root[data-theme="dark"] .sec__head h2,:root[data-theme="dark"] .hello h1{color:#EE8FA0}
  :root[data-theme="dark"] .sec,:root[data-theme="dark"] .card{box-shadow:0 16px 30px -28px rgba(0,0,0,.7)}
  :root[data-theme="dark"] .tile--soft{background:rgba(30,122,92,.12);border-color:rgba(30,122,92,.3)}
  :root[data-theme="dark"] .tile--ok{background:rgba(30,122,92,.16);border-color:rgba(30,122,92,.35)}
  :root[data-theme="dark"] .tile--ok .tile__val{color:#7FC7A9}
  :root[data-theme="dark"] .tile--warn{background:rgba(198,60,84,.14);border-color:rgba(198,60,84,.32)}
  :root[data-theme="dark"] .tile--warn .tile__val{color:#EE8FA0}
  :root[data-theme="dark"] .tile--bad{background:#2B1618;border-color:#4C2429}
  :root[data-theme="dark"] .tip{background:#EE8FA0;color:#08090A}
  :root[data-theme="dark"] .tip::after,:root[data-theme="dark"] .htip::after{background:#F7F8F8;color:#08090A}
  :root[data-theme="dark"] .next__main{background:var(--panel)}
  :root[data-theme="dark"] .todo li.is-hot{background:#2A2012;border-color:#4A3A1E}
  :root[data-theme="dark"] .vs blockquote{background:var(--bg-soft)}
  :root[data-theme="dark"] .vs blockquote.warn{background:#2A2012}
  :root[data-theme="dark"] .scope{background:#15241A;border-color:#24402E}
  :root[data-theme="dark"] .strip{background:rgba(15,16,17,.7)}
  :root[data-theme="dark"] .bulk.is-on{background:#2A1B1C}
  :root[data-theme="dark"] .item.is-picked{background:rgba(198,60,84,.1)}
  :root[data-theme="dark"] .quote.is-warn,:root[data-theme="dark"] .src--warn{background:#2A2012}
  :root[data-theme="dark"] .done-note.ok{background:rgba(107,192,143,.1)}
  :root[data-theme="dark"] .qrow:hover{background:var(--bg-soft)}
  :root[data-theme="dark"] .msg--me,:root[data-theme="dark"] .am--me{color:#08090A}
  :root[data-theme="dark"] .am--miss,:root[data-theme="dark"] .msg--bot.miss{background:#2A2012}
  :root[data-theme="dark"] .fab{box-shadow:0 18px 36px -14px rgba(198,60,84,.5)}
  :root[data-theme="dark"] .gauge .g-bg{stroke:rgba(255,255,255,.1)}
  :root[data-theme="dark"] .mini .m-track{stroke:rgba(255,255,255,.1)}
  :root[data-theme="dark"] .mini text{fill:var(--ink)}
  :root[data-theme="dark"] .loopdlg{background:var(--panel)}
  :root[data-theme="dark"] .lp__n{background:var(--panel)}
  :root[data-theme="dark"] .lp svg circle[fill="#FFF2EF"]{fill:#2A1B1C}
"""


# Newer screens use fixed light neutrals (#fff, #FAFAFA, #F7F7F7…). Instead of hand-writing a dark rule for each,
# auto_dark() scans the page CSS and emits a dark twin of every rule that uses one of them.
import re as _re

_DARK_BG = {'#fff': '#0F1011', '#ffffff': '#0F1011', '#fafafa': '#161718', '#f7f7f7': '#08090A', '#f5f5f5': '#161718',
            '#f2f2f2': '#1C1D1F', '#ebebeb': '#232427', '#e0e0e0': '#2E3035', '#fbe3e6': 'rgba(228,90,114,.16)',
            '#ffe9d4': 'rgba(217,154,43,.16)', '#fffaf4': '#161718', '#fdfbf9': '#161718'}
_DARK_LINE = {'#fff': '#23252A', '#ffffff': '#23252A', '#ebebeb': '#1F2023', '#e0e0e0': '#23252A', '#d1d1d1': '#2E3035',
              '#f2f2f2': '#1F2023', '#fafafa': '#1F2023', '#f7f7f7': '#1F2023'}
_DARK_TEXT = {'#1a1c1f': '#F7F8F8', '#5e5f61': '#D0D6E0', '#6a6b6d': '#B4BCD0', '#858688': '#8A8F98', '#a3a3a3': '#62666D',
              '#a82e45': '#EE8FA0', '#8a3000': '#E3C27A', '#862437': '#F3A5B4'}
_HEX = _re.compile(r'#[0-9a-fA-F]{3,6}\b')


def _rgb(h):
    h = h.lstrip('#')
    if len(h) == 3:
        h = ''.join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) if len(h) == 6 else None


def _fallback(h, kind):
    # any near-white neutral not in the table: map by lightness so hovers and fills stay soft in dark mode
    c = _rgb(h)
    if not c or max(c) - min(c) > 14:
        return None
    lo = min(c)
    if kind == 'bg' and lo >= 0xE6:
        return '#141516' if lo >= 0xFA else '#1C1D1F' if lo >= 0xF0 else '#232427'
    if kind == 'line' and lo >= 0xC8:
        return '#23252A'
    if kind == 'text' and max(c) <= 0x70:
        return '#D0D6E0'
    return None


_WHITE_A = _re.compile(r'rgba\(\s*255\s*,\s*255\s*,\s*255\s*,\s*(0?\.\d+|1)\s*\)')


def _swap(val, table):
    kind = 'bg' if table is _DARK_BG else 'line' if table is _DARK_LINE else 'text'
    out = _HEX.sub(lambda m: table.get(m.group(0).lower()) or _fallback(m.group(0), kind) or m.group(0), val)
    if kind == 'bg':
        out = _re.sub(r'(?<![\w-])white\b', '#0F1011', out)
        out = _WHITE_A.sub(lambda m: 'rgba(255,255,255,.04)' if float(m.group(1)) >= .4 else m.group(0), out)
    return out if out != val else None


def _decls(body):
    res = []
    for d in body.split(';'):
        if ':' not in d:
            continue
        prop, val = d.split(':', 1)
        prop = prop.strip().lower()
        if prop in ('background', 'background-color'):
            nv = None if 'gradient' in val else _swap(val, _DARK_BG)
        elif prop.startswith('border') or prop in ('outline', 'box-shadow'):
            nv = _swap(val, _DARK_LINE) if prop != 'box-shadow' else None
        elif prop in ('color', 'fill', 'stroke'):
            nv = _swap(val, _DARK_TEXT)
        else:
            nv = None
        # a swapped `border` resets every side, so repeat the sides the rule turns off after it (tick marks)
        if not nv and prop.startswith('border-') and any(r.startswith('border:') for r in res) and val.strip() in ('0', 'none'):
            nv = val
        if nv:
            res.append(prop + ':' + nv.strip())
    return res


def _rules(css, wrap=''):
    out = []
    i = 0
    css = _re.sub(r'/\*.*?\*/', '', css, flags=_re.S)
    while i < len(css):
        j = css.find('{', i)
        if j < 0:
            break
        sel = css[i:j].strip()
        if sel.startswith('@'):
            depth, k = 1, j + 1
            while k < len(css) and depth:
                depth += {'{': 1, '}': -1}.get(css[k], 0)
                k += 1
            if sel.startswith('@media'):
                inner = _rules(css[j + 1:k - 1])
                if inner:
                    out.append(sel + '{' + inner + '}')
            i = k
            continue
        k = css.find('}', j)
        if k < 0:
            break
        body = css[j + 1:k]
        i = k + 1
        if 'data-theme' in sel or not sel:
            continue
        ds = _decls(body)
        if ds:
            sels = [s.strip() for s in sel.split(',') if s.strip()]
            pre = []
            for s in sels:
                if s.startswith(':root'):
                    pre.append(':root[data-theme="dark"]' + s[5:])
                elif s.startswith('html'):
                    pre.append('html[data-theme="dark"]' + s[4:])
                else:
                    pre.append(':root[data-theme="dark"] ' + s)
            out.append(','.join(pre) + '{' + ';'.join(ds) + '}')
    return '\n'.join(out)


def auto_dark(css):
    return '\n' + _rules(css) + '\n'

# Linear-style softening: selected controls and inverted fills read as a raised grey, not a white block;
# coloured avatars become tinted dark chips; tooltips are dark cards with a hairline.
DARK_SOFT = r"""
  :root[data-theme="dark"] .chip[aria-pressed="true"],:root[data-theme="dark"] .ptab[aria-selected="true"],:root[data-theme="dark"] .ptab[aria-selected="true"] .n,
  :root[data-theme="dark"] .segp button[aria-pressed="true"],:root[data-theme="dark"] .mprev button[aria-pressed="true"],:root[data-theme="dark"] .seg button[aria-pressed="true"],:root[data-theme="dark"] .dv__chip[aria-pressed="true"],
  :root[data-theme="dark"] .kchip[aria-pressed="true"],:root[data-theme="dark"] .kqchip[aria-pressed="true"],:root[data-theme="dark"] .lfbtn.is-on,:root[data-theme="dark"] .list .lfbtn.is-on,
  :root[data-theme="dark"] .srcbar__f.is-on,:root[data-theme="dark"] .srcbar__s.is-on,:root[data-theme="dark"] body.is-fs .fsbtn,:root[data-theme="dark"] .lfchip,
  :root[data-theme="dark"] .btn--ink,:root[data-theme="dark"] .btn--ink:hover,:root[data-theme="dark"] .fact__go,:root[data-theme="dark"] .lhead__add{background:#2A2B30!important;border-color:#34363C!important;color:#F7F8F8!important}
  :root[data-theme="dark"] .toast,:root[data-theme="dark"] .am--me{background:#232427;color:#F7F8F8;border:1px solid #2E3035}
  :root[data-theme="dark"] .tip::after,:root[data-theme="dark"] .htip::after,:root[data-theme="dark"] .fab::after,:root[data-theme="dark"] .srcadd::after{background:#1C1D1F!important;color:#D0D6E0!important;box-shadow:0 0 0 1px #2E3035,0 8px 24px rgba(0,0,0,.5)}
  :root[data-theme="dark"] .navtip{background:#1C1D1F;color:#F7F8F8;box-shadow:0 0 0 1px #2E3035,0 8px 24px rgba(0,0,0,.5)}
  :root[data-theme="dark"] .side__org--co{background:#232427;color:#F7F8F8}
  :root[data-theme="dark"] .side__org--co svg{stroke:#F7F8F8}
  :root[data-theme="dark"] .avt1{background:rgba(228,90,114,.16)!important;color:#F3A5B4!important}
  :root[data-theme="dark"] .avt2{background:rgba(124,99,230,.18)!important;color:#B9A8F5!important}
  :root[data-theme="dark"] .avt3{background:rgba(217,154,43,.16)!important;color:#E8C27A!important}
  :root[data-theme="dark"] .avt4{background:rgba(63,160,110,.16)!important;color:#8FD1A8!important}
  :root[data-theme="dark"] .agrp.run{color:#F3A5B4}
  :root[data-theme="dark"] .meav{background:rgba(228,90,114,.16);color:#F3A5B4}
  :root[data-theme="dark"] .send{background:#F7F8F8;color:#08090A}
  /* Inbox: tag pills, approved tint, selection bar, list divider */
  :root[data-theme="dark"] #kItems > .item.item > .rside .badge--tags,:root[data-theme="dark"] #items > .item.item > .rside .badge--tags{--chip:#26272B}
  :root[data-theme="dark"] #kItems > .item.item.is-sel > .rside .badge--tags,:root[data-theme="dark"] #items > .item.item.is-sel > .rside .badge--tags,:root[data-theme="dark"] #kItems > .item.item:hover > .rside .badge--tags,:root[data-theme="dark"] #items > .item.item:hover > .rside .badge--tags{--chip:#3A3B40}
  :root[data-theme="dark"] .detail.is-approved{--kbg:#0F1714}
  :root[data-theme="dark"] .badge--sop{background:rgba(110,160,220,.16);color:#9CC0EC}
  :root[data-theme="dark"] .bkbar{background:#2A2B30;color:#F7F8F8;box-shadow:0 0 0 1px #3A3B40,0 18px 36px -12px rgba(0,0,0,.8)}
  :root[data-theme="dark"] .rvsplit:hover::before,:root[data-theme="dark"] .rvsplit.is-drag::before,:root[data-theme="dark"] .rvsplit:focus-visible::before{background:#5A5C63}
  /* peach and rose chips on Knowledge, Roles and Emails; switches */
  :root[data-theme="dark"] .rocard__ic,:root[data-theme="dark"] .rolec__ic{background:rgba(255,177,153,.14);color:#FFC7B2}
  :root[data-theme="dark"] .kr__st--drf{background:rgba(228,90,114,.16);color:#F3A5B4}
  :root[data-theme="dark"] .elist a[aria-current="true"]{background:rgba(255,177,153,.14)}
  :root[data-theme="dark"] .elist a[aria-current="true"] b{color:#FFC7B2}
  :root[data-theme="dark"] .srsw[aria-checked="false"] i{background:#3A3B40}
  :root[data-theme="dark"] .srsw i::after{background:#F7F8F8}
  :root[data-theme="dark"] .mail2{color:#F7F8F8}
  :root[data-theme="dark"] .mail2 :is(p,ul){color:#D0D6E0}
  :root[data-theme="dark"] .mail2 :is(.small,.chip2 em){color:#8A8F98}
  :root[data-theme="dark"] .mail2 .box{background:#1C1D1F}
  :root[data-theme="dark"] .mail2 .cta{background:#2A2B30;color:#F7F8F8}
  :root[data-theme="dark"] .mail2 .chip2{border-color:#2E3035}
"""
