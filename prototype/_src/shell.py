import re
from theme import HEAD_JS, SEG_CSS, SEG_HTML, SEG_JS, DARK_BASE, DARK_APP, DARK_SOFT, auto_dark

CSS = r"""
  :root{
    /* lojo colour tokens (Figma: Light.tokens.json). Dark values: theme.py. */
    --color-bg-canvas:#F7F7F7; --color-bg-surface:#FFFFFF; --color-bg-subtle:#F2F2F2; --color-bg-brand:#C63C54; --color-bg-brand-hover:#A82E45; --color-bg-brand-soft:#FEE9E6; --color-bg-brand-faint:#FFF2EF; --color-bg-peach-soft:#FFD9D1; --color-bg-accent:#1E7A5C; --color-bg-accent-soft:#E4F5EF; --color-bg-accent-faint:#F2FBF7; --color-bg-action:#A82E45; --color-bg-action-hover:#862437; --color-bg-draft:#FAFAFA; --pill-bg:#F1EEEC; --pill-bg-hover:#E9E4E1; --color-bg-inverse:#1A1C1F;
    --color-text-primary:#1A1C1F; --color-text-secondary:#6A6B6D; --color-text-tertiary:#858688; --color-text-brand:#C63C54; --color-text-brand-highlight:#E45A72; --color-text-accent:#1E7A5C; --color-text-on-brand:#FFFFFF; --color-text-inverse:#FFFFFF; --color-text-on-accent-soft:#3F4A45;
    --color-border-default:#E0E0E0; --color-border-strong:#D1D1D1; --color-border-brand:#F7C3CC; --color-border-accent:#D8F1E7; --color-border-focus:#C63C54; --color-border-list:#EBEBEB;
    --color-status-success:#1E7A5C; --color-status-success-soft:#E4F5EF; --color-status-warning:#D99A2B; --color-status-warning-soft:#FFE9D4; --color-status-error:#C64545; --color-status-error-soft:#FBE9E7; --color-status-info:#3E6FA6; --color-status-info-soft:#E8EFF7;
    /* the prototype's names, now drawn from the tokens */
    --rose:var(--color-bg-brand); --peach:#FFB199; --brand-gradient:linear-gradient(135deg,#C63C54,#FFB199);
    --ink:var(--color-text-primary); --bg:var(--color-bg-canvas); --bg-soft:var(--color-bg-subtle); --panel:var(--color-bg-surface);
    --line:var(--color-border-default); --line-2:var(--color-border-strong); --muted:var(--color-text-secondary); --cream:#F6EEE6;
    --amber:#C9A24A; --amber-soft:var(--color-status-warning-soft);
    --success:var(--color-status-success); --warning:var(--color-status-warning); --error:var(--color-status-error); --info:var(--color-status-info);
    --display:"Outfit",system-ui,sans-serif; --body:"Geist",system-ui,sans-serif; --side:252px;
  }
  *,*::before,*::after{box-sizing:border-box}
  html{font-size:15px}
  body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--body);font-size:13.5px;line-height:1.55;-webkit-font-smoothing:antialiased}
  /* headings always use the display face (Outfit); body text stays Geist */
  h1,h2,h3,h4,h5,h6{font-family:var(--display)!important}
  a{color:var(--color-text-brand);font-weight:600;text-decoration:none}
  a:hover{text-decoration:underline}
  button,input,select,textarea{font:inherit;color:inherit}
  [hidden]{display:none!important}
  /* skeletons: neutral blocks with a soft moving highlight, for anything that is loading */
  .skel{display:block;border-radius:8px;background:linear-gradient(90deg,var(--color-bg-subtle) 0%,var(--color-border-default) 40%,var(--color-bg-subtle) 80%);background-size:300% 100%;animation:skel 1.4s ease-in-out infinite}
  .skel--line{height:12px;border-radius:6px}
  .skel--title{height:18px;border-radius:7px}
  .skel--pill{height:30px;border-radius:999px}
  .skel--circle{border-radius:50%}
  .skel + .skel{margin-top:8px}
  @keyframes skel{0%{background-position:100% 0}100%{background-position:0 0}}
  @media (prefers-reduced-motion:reduce){.skel{animation:none}}
  .lnr{display:flex!important;flex-direction:column;align-items:center;justify-content:center;gap:6px;text-align:center;padding:36px 22px!important;border:0!important;background:none!important}
  .lnr .lnr__img{width:150px;max-width:70%;height:auto;margin-bottom:8px}
  .lnr--doc .lnr__img{width:220px;max-width:70%;margin-bottom:14px}
  .lnr--doc .lnr__t{font-size:1.35rem}
  .lnr--doc .lnr__s{font-size:.92rem;max-width:360px}
  /* right panel: centred in the middle of the panel */
  .detail .lnr--doc{flex:1 0 auto;min-height:100%;margin:0!important;justify-content:center}
  .lemp{display:flex!important;flex-direction:column;align-items:center;justify-content:center;text-align:center}
  .lemp .lemp__img{display:block;width:150px;max-width:70%;height:auto;margin:0 auto 12px}
  .detail .lemp{flex:1 0 auto;min-height:100%;margin:0!important}
  .detail .lemp .lemp__img{width:200px}
  .lnr .lnr__t{display:block;font-family:var(--display);font-size:1.15rem;font-weight:700;color:var(--ink)}
  .lnr .lnr__s{display:block;max-width:300px;font-size:.86rem;line-height:1.5;color:var(--muted)}
  .lnr .lnr__a{display:flex;flex-wrap:wrap;justify-content:center;gap:8px;margin-top:14px}
  .lnr .lnr__f{display:inline-flex;align-items:center;gap:7px}
  .lnr .lnr__f svg{width:15px;height:15px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
  .lnr__clear{height:32px;padding:0 16px;border:0;border-radius:999px;background:var(--color-bg-subtle);font:inherit;font-size:.82rem;font-weight:700;color:var(--ink);cursor:pointer}
  .lnr__clear:hover{background:var(--color-border-default)}
  svg.i{width:18px;height:18px;flex:none;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}

  /* ---------- canvas ---------- */
  body{background-color:#F7F7F7;background-image:radial-gradient(rgba(36,26,20,.07) 1px,transparent 1.3px);background-size:22px 22px}

  /* ---------- sidebar: floating light panel (identical on every POC screen) ---------- */
  .side{position:fixed;top:12px;left:12px;bottom:12px;width:var(--side);z-index:30;background:#F7F7F7;border:0;border-radius:18px;box-shadow:0 20px 40px -32px rgba(36,26,20,.35);display:flex;flex-direction:column;padding:16px 14px;overflow:visible;transition:width .3s cubic-bezier(.2,.8,.2,1)}
  .side__collapse{width:34px;height:34px;border-radius:9px;border:0;background:none;color:var(--muted);display:grid;place-items:center;cursor:pointer;margin:0 0 14px 4px}
  .side__collapse:hover{background:var(--bg-soft);color:var(--ink)}
  .side__top{display:flex;align-items:center;justify-content:space-between;gap:8px;margin:0 4px 14px;padding:0 0 12px;border-bottom:1px solid var(--line)}
  .side__top .side__collapse{margin:0 0 0 auto}
  /* notifications: bell beside the logo, panel opens to the right of the sidebar */
  .nwrap{margin-left:auto}
  .nwrap + .side__collapse,.side__top .nwrap + .side__collapse{margin:0}
  .side__bell{position:relative;width:34px;height:34px;border-radius:9px;border:0;background:none;color:var(--muted);display:grid;place-items:center;cursor:pointer}
  .side__bell:hover,.side__bell[aria-expanded="true"]{background:var(--bg-soft);color:var(--ink)}
  .side__belln{position:absolute;top:1px;right:0;min-width:17px;height:17px;padding:0 4px;border-radius:999px;background:var(--rose);color:#fff;font-style:normal;font-size:.62rem;font-weight:800;line-height:17px;text-align:center;box-shadow:0 0 0 2px var(--panel)}
  .pop.npop{position:fixed;left:calc(var(--side) + 22px);top:12px;width:380px;max-height:calc(100vh - 24px);display:flex;flex-direction:column;padding:0;overflow:hidden;z-index:45}
  .npop__h{display:flex;align-items:center;justify-content:space-between;padding:16px 18px 12px;border-bottom:1px solid var(--line)}
  .npop__h b{font-family:var(--display);font-size:1rem}
  .npop__h button{border:0;background:none;color:#A82E45;font:inherit;font-size:.8rem;font-weight:600;cursor:pointer;padding:0}
  .npop__h button:disabled{color:var(--muted);cursor:default}
  .npop__list{list-style:none;margin:0;padding:6px;overflow:auto}
  .npop__list a{display:grid;grid-template-columns:10px 1fr;gap:2px 12px;padding:10px 12px;border-radius:10px;color:var(--ink);text-decoration:none}
  .npop__list a:hover,.npop__list a:focus-visible{background:var(--bg-soft);outline:none}
  .npop__list a::before{content:"";width:8px;height:8px;margin-top:6px;border-radius:50%;background:var(--rose)}
  .npop__list a.is-read::before{background:transparent}
  .npop__list b{font-size:.88rem;font-weight:600}
  .npop__list a.is-read b{font-weight:500}
  .npop__list a.is-err b{color:#A82E45}
  .npop__list span{grid-column:2;font-size:.76rem;color:var(--muted)}
  .npop__empty{padding:28px 18px;text-align:center;font-size:.84rem;color:var(--muted)}
  .npop__f{display:grid;gap:8px;padding:12px 18px 14px;border-top:1px solid var(--line);font-size:.8rem}
  .npop__f label{display:flex;align-items:center;gap:10px;cursor:pointer}
  .npop__f input{width:16px;height:16px;accent-color:var(--rose);margin:0}
  body.is-collapsed .nwrap{margin:0}
  .side__brand{display:flex;align-items:center;gap:9px;height:52px;padding:0 6px;margin-left:-2px;border-radius:9px;color:var(--ink);text-decoration:none}
  .side__brand b{font-family:var(--display);font-weight:700;font-size:.95rem;letter-spacing:-.01em}
  .side__brand:hover{background:var(--bg-soft)}
  .side__brand:hover{text-decoration:none}
  .side__brand img{width:38px;height:38px;object-fit:contain;flex:none;display:block}
  .side__brand b{font-family:var(--display);font-weight:800;font-size:1.4rem;letter-spacing:-.02em;line-height:1}
  body.is-collapsed .side__top{flex-direction:column;gap:10px;margin:0 0 14px}
  body.is-collapsed .side__brand b{display:none}
  .side__brand b span{color:var(--muted);font-weight:700}
  body.is-collapsed .side__top .side__collapse{margin:0}
  .me{position:relative}
  .side__user{display:flex;align-items:center;gap:12px;width:100%;padding:6px;border:0;background:none;border-radius:12px;cursor:pointer;text-align:left}
  .side__user:hover{background:var(--bg-soft)}
  .side__ava{width:44px;height:44px;border-radius:12px;flex:none;display:grid;place-items:center;background:#FCE4E9;color:#A82E45;font-family:var(--display);font-weight:800;font-size:.95rem}
  .side__who b{display:block;font-size:.92rem;line-height:1.25}
  .side__who{flex:1;min-width:0}
  .side__who b,.side__sub{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
  .side__sub{display:block;color:var(--muted);font-size:.74rem;letter-spacing:.02em}
  .side__org{width:40px;height:40px;border-radius:11px;flex:none}
  .side__org--co{display:grid;place-items:center;background:var(--ink);color:#fff;font-family:var(--display);font-weight:800;font-size:1.05rem}
  /* avatars everywhere: people are circles, companies and workspaces are rounded squares; colour comes from the name */
  .avt1{background:#FCE4E9!important;color:#A82E45!important;text-shadow:none!important}
  .avt2{background:#ECE7FE!important;color:#5B3FCB!important;text-shadow:none!important}
  .avt3{background:#FCEFD6!important;color:#8A5A00!important;text-shadow:none!important}
  .avt4{background:#DFF2E7!important;color:#2F6E48!important;text-shadow:none!important}
  .av--p{border-radius:50%!important}
  .av--org{border-radius:11px!important}
  .side__org--co svg{width:20px;height:20px;fill:none;stroke:#fff;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
  .side__chev{width:16px;height:16px;flex:none;fill:none;stroke:var(--muted);stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
  .side__ava--me{width:34px;height:34px;border-radius:50%;font-size:.76rem}
  .side__user--me{padding:4px 6px}
  .pop.pop--up{top:auto;bottom:calc(100% + 6px)}
  :root:not([data-agents="on"]) [data-feature="agents"]{display:none!important}
  :root:not([data-agents="on"]) .duo{grid-template-columns:1fr!important}
  .not-admin .ws-del{display:none}
  .rs__ic{width:44px;height:44px;border-radius:12px;display:grid;place-items:center;background:var(--bg-soft);font-size:1.2rem;margin-bottom:12px}
  .noacc{max-width:560px;margin:72px auto;padding:32px;border:1px solid var(--line);border-radius:20px;background:var(--panel);box-shadow:0 16px 30px -28px rgba(36,26,20,.3)}
  .noacc h1{font-family:var(--display);font-weight:700;font-size:1.6rem;margin:6px 0 10px}
  .noacc p{color:var(--muted);margin:0 0 18px}
  .noacc__b{display:flex;gap:10px;flex-wrap:wrap}
  .pop .pop__theme{display:flex;align-items:center;justify-content:space-between;padding-top:5px;padding-bottom:5px;cursor:default}
  .pop .pop__theme:hover{background:none}
  .side__foot .pop .pop__theme .theme-toggle{margin:0 0 0 auto}
  .side .pop .theme-toggle{flex-direction:row;width:58px;height:30px;padding:0 7px}
  :root[data-theme="dark"] .side .pop .theme-toggle::before{transform:translateX(28px)}
  body[data-persona="super"] #orgBtn{pointer-events:none}
  body[data-persona="super"] #orgBtn .side__chev{display:none}
  body.is-collapsed .side__chev{display:none}
  .side__who .badge{margin-top:4px}
  .side__rule{height:1px;background:var(--line);margin:14px 4px}
  .side nav{display:grid;gap:4px;overflow-y:auto;flex:1 1 auto;min-height:0;align-content:start}
  .nav-item{display:flex;align-items:center;gap:12px;height:44px;padding:0 12px;border-radius:12px;color:var(--ink);font-weight:500;font-size:.92rem;text-decoration:none;white-space:nowrap;transition:background-color .15s ease,color .15s ease}
  .nav-item svg{color:var(--muted)}
  .nav-item:hover{background:var(--bg-soft);text-decoration:none}
  .nav-item.is-active{background:#FFF0E8;color:#8A4B2F;font-weight:700}
  .nav-item.is-active svg{color:#8A4B2F}
  .nav-item .count{margin-left:auto;min-width:24px;height:22px;padding:0 8px;border-radius:999px;display:grid;place-items:center;font-size:.72rem;font-weight:700;background:var(--bg-soft);color:var(--muted)}
  .nav-item .count--hot{background:var(--rose);color:#fff}
  .nav-item .step{margin-left:auto;font-size:.66rem;font-weight:700;letter-spacing:.06em;color:var(--muted);opacity:.7}
  .side__foot{margin-top:auto}
  .side__foot .theme-toggle{margin:0 0 12px 10px}
  body.is-collapsed .side__foot .theme-toggle{margin:0 auto 12px;display:flex}
  .product{display:flex;align-items:center;gap:12px;padding:4px}
  .product img{width:44px;height:44px;border-radius:22%;flex:none}
  .product b{display:block;font-family:var(--display);font-weight:700;font-size:1.05rem;line-height:1.2}
  .product span{display:block;color:var(--muted);font-size:.74rem;letter-spacing:.02em}
  .poc__weeks{display:grid;grid-template-columns:repeat(4,1fr);gap:4px;margin-top:6px}
  .poc__weeks i{height:4px;border-radius:4px;background:var(--line-2)}
  .poc__weeks i.is-done{background:var(--rose)}
  .poc__weeks i.is-now{background:var(--amber)}
  .pop{position:absolute;left:0;top:calc(100% + 6px);width:230px;background:var(--panel);border:1px solid var(--line);border-radius:14px;box-shadow:0 24px 50px -24px rgba(36,26,20,.45);padding:8px;z-index:40}
  .pop__h{padding:8px 10px;font-size:.78rem;color:var(--muted)}
  .pop__row{display:block;width:100%;padding:9px 10px;border:0;background:none;border-radius:9px;text-align:left;cursor:pointer;font-size:.88rem;font-weight:500;color:var(--ink)}
  .pop__row:hover{background:var(--bg-soft);text-decoration:none}
  /* collapsed */
  body.is-collapsed{--side:76px}
  body.is-collapsed .side__who,body.is-collapsed .nav-item .lbl,body.is-collapsed .nav-item .count,body.is-collapsed .nav-item .step,body.is-collapsed .product div{display:none}
  body.is-collapsed .nav-item{justify-content:center;padding:0}
  .nav-item svg.i{width:20px;height:20px;stroke-width:1.75}
  .nav-item:hover{background:#EBEBEB}
  /* full-height pages (Inbox, Sources, Knowledge, Insights): the window never scrolls, only the list and detail do */
  @media (min-width:1001px){
    html:has(main.wrap > .kr > .rv),html:has(main.wrap > .rv:not([hidden])),html:has(main.wrap > .srcwrap),html:has(main.wrap > .klib),html:has(main.wrap > .utabs){overflow:hidden;height:100%}
    body:has(main.wrap > .kr > .rv),body:has(main.wrap > .rv:not([hidden])),body:has(main.wrap > .srcwrap),body:has(main.wrap > .klib),body:has(main.wrap > .utabs){overflow:hidden;height:100%}
    body:has(main.wrap > .kr > .rv) .main,body:has(main.wrap > .rv:not([hidden])) .main,body:has(main.wrap > .srcwrap) .main,body:has(main.wrap > .klib) .main,body:has(main.wrap > .utabs) .main{min-height:0;height:100vh;overflow:hidden}
  }
  /* Activity agent filters: same dashed chips as the inbox views */
  .agf.chips{gap:8px}
  .agf .chip{display:inline-flex;align-items:center;gap:7px;height:34px;padding:0 13px;border:1px dashed #E0E0E0!important;border-radius:10px!important;background:#fff!important;font:500 .86rem/1 var(--body);color:#6A6B6D!important;box-shadow:none!important}
  .agf .chip:hover{background:#F7F7F7!important;color:var(--ink)!important}
  .agf .chip[aria-pressed="true"]{border-style:solid!important;background:#F2F2F2!important;color:var(--ink)!important}
  .agf .chip em{font-style:normal;font-size:.78rem;font-weight:500;color:#A3A3A3!important;background:none!important}
  /* KPI cards everywhere: squares in a row, content centred (like Home's knowledge tiles) */
  .kpis{grid-template-columns:repeat(auto-fill,180px)!important;justify-content:start}
  .kpis > .kpi{aspect-ratio:1/1;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;border:0;background:#FAFAFA;box-shadow:none}
  .kstats{grid-template-columns:repeat(auto-fill,180px)!important;justify-content:start}
  .kstats > .kt{aspect-ratio:1/1;justify-content:center}
  /* collapsed rail: nav icons sit in the middle of the rail; logo exactly centred */
  body.is-collapsed .side__brand{margin-left:0;justify-content:center}
  /* every page: one thin line under the title bar, like the inbox; no shadow */
  main.wrap > .head,main.wrap > .kr > .head{border-bottom:1px solid var(--color-border-list)!important;box-shadow:none!important}
  /* compact sidebar (open): flush to the window on the page grey, rows close together, grey active state */
  @media (min-width:1001px){
    body:not(.is-collapsed){--side:240px}
    body:not(.is-collapsed) .side{top:0;left:0;bottom:0;padding:12px 10px;border-radius:0;box-shadow:none;background:#F7F7F7}
    body:not(.is-collapsed) .main{margin-left:var(--side)}
    body:not(.is-collapsed) .side__top{margin:0 0 6px}
    body:not(.is-collapsed) .side__brand{height:36px;padding:0 4px}
    body:not(.is-collapsed) .side__brand img{width:26px;height:26px}
    body:not(.is-collapsed) .side__bell,body:not(.is-collapsed) .side__collapse{width:32px;height:32px;border-radius:9px}
    body:not(.is-collapsed) .side__rule{margin:8px 4px}
    body:not(.is-collapsed) .side__user{padding:4px 6px;min-height:0;border-radius:10px}
    body:not(.is-collapsed) .side__org,body:not(.is-collapsed) .side__org--co{width:24px;height:24px;border-radius:7px;font-size:.72rem}
    body:not(.is-collapsed) .side__ava{width:28px;height:28px;border-radius:50%;font-size:.74rem}
    body:not(.is-collapsed) .side nav{gap:2px}
    body:not(.is-collapsed) .nav-item{height:36px;padding:0 10px;gap:10px;border-radius:10px;font-size:13px;font-weight:500;color:#5E5F61}
    body:not(.is-collapsed) .nav-item svg.i{width:19px;height:19px}
    body:not(.is-collapsed) .nav-item.is-active,body:not(.is-collapsed) .nav-item.is-active:hover{background:#EBEBEB;color:#1A1C1F;font-weight:500}
    body:not(.is-collapsed) .nav-item.is-active svg{color:#1A1C1F}
  }
  /* compact rail (collapsed): flush to the window on the page grey, small icons, grey active state */
  @media (min-width:1001px){
    body.is-collapsed{--side:60px}
    body.is-collapsed .side{top:0;left:0;bottom:0;padding:12px 6px;border-radius:0;box-shadow:none;background:#F7F7F7}
    body.is-collapsed .main{margin-left:var(--side)}
    body.is-collapsed .side__top{gap:6px;margin:0 0 8px}
    body.is-collapsed .side__brand{height:36px;padding:0}
    body.is-collapsed .side__brand img{width:28px;height:28px}
    body.is-collapsed .side__bell,body.is-collapsed .side__collapse{width:36px;height:36px;border-radius:10px}
    body.is-collapsed .side__rule{margin:8px 10px}
    body.is-collapsed .side__user{padding:0;min-height:0;height:40px;justify-content:center;background:none}
    body.is-collapsed .side__org,body.is-collapsed .side__org--co{width:28px;height:28px;border-radius:8px;font-size:.8rem}
    body.is-collapsed .side__ava{width:30px;height:30px;border-radius:50%;font-size:.78rem}
    body.is-collapsed .side nav{gap:6px}
    body.is-collapsed .nav-item{width:40px;height:40px;margin:0 auto;border-radius:12px;color:#5E5F61}
    body.is-collapsed .nav-item:hover{background:#EBEBEB}
    body.is-collapsed .nav-item.is-active,body.is-collapsed .nav-item.is-active:hover{background:#EBEBEB;color:#1A1C1F}
    body.is-collapsed .nav-item.is-active svg{color:#1A1C1F}
    body.is-collapsed .nav-item svg.i{width:19px;height:19px}
  }
  :root[data-theme="dark"] .side{background:#08090A}
  .navtip{position:fixed;z-index:200;transform:translateY(-50%);display:flex;align-items:center;gap:8px;padding:7px 11px;border-radius:9px;background:var(--color-bg-inverse,#1A1C1F);color:var(--color-text-inverse,#fff);font:600 .8rem/1.2 var(--body);white-space:nowrap;box-shadow:0 10px 24px -12px rgba(0,0,0,.45);pointer-events:none;animation:navtipIn .12s ease}
  .navtip[hidden]{display:none}
  .navtip span{font-weight:500;opacity:.65}
  .navtip::before{content:"";position:absolute;left:-4px;top:50%;width:8px;height:8px;background:inherit;transform:translateY(-50%) rotate(45deg);border-radius:1px}
  @keyframes navtipIn{from{opacity:0;margin-left:-4px}to{opacity:1;margin-left:0}}
  body.is-collapsed .side__user{justify-content:center}
  body.is-collapsed .side__collapse svg{transform:scaleX(-1)}
  .main{margin-left:calc(var(--side) + 12px);min-height:100vh;transition:margin .3s cubic-bezier(.2,.8,.2,1)}

  /* ---------- page ---------- */
  .wrap{max-width:1240px;margin:0 auto;padding:28px 36px 72px}
  .label{font-size:.7rem;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--rose);margin:0}
  /* every page: one white panel next to the sidebar, using the full width and height */
  @media (min-width:1001px){
    .main > main.wrap{max-width:none;min-height:calc(100vh - 24px);margin:12px 12px 12px 0;background:#fff;border:1px solid var(--line);border-radius:18px;box-shadow:0 20px 40px -34px rgba(36,26,20,.3)}
    .main > main.wrap > .head:first-child{border-radius:17px 17px 0 0}
    body.is-fs .main > main.wrap{margin-left:12px}
    .main > main.wrap .head{border-top-left-radius:17px;border-top-right-radius:17px}
    :root[data-theme="dark"] .main > main.wrap{background:var(--panel)}
  }
  .head{position:sticky;top:0;z-index:25;display:flex;align-items:center;gap:14px;flex-wrap:wrap;margin:-28px -36px 22px;padding:11px 36px 11px;background:rgba(255,255,255,.88);backdrop-filter:blur(12px) saturate(1.2);-webkit-backdrop-filter:blur(12px) saturate(1.2);border-bottom:1px solid var(--line);box-shadow:0 12px 14px -16px rgba(36,26,20,.25)}
  .head h1{font-family:var(--display);font-weight:700;font-size:1.5rem;letter-spacing:-.02em;line-height:1.15;margin:3px 0 0}
  .head p{margin:0;color:var(--muted);max-width:64ch}
  .htip{position:relative;display:inline-grid;place-items:center;width:20px;height:20px;margin-left:6px;vertical-align:middle;border-radius:50%;border:1.5px solid var(--line-2);color:var(--muted);font:700 .7rem/1 var(--body);font-style:normal;letter-spacing:0;cursor:help;transition:border-color .15s ease,color .15s ease}
  .htip:hover,.htip:focus-visible{border-color:#FFB199;color:#8A4B2F;outline:none}
  /* the page tip is a light bulb, not an "i" */
  .htip{font-size:0!important;border:0!important;color:var(--muted)}
  .htip::before{content:"";width:18px;height:18px;background:currentColor;-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M15 14c.2-1 .7-1.7 1.5-2.5 1-.9 1.5-2.2 1.5-3.5A6 6 0 0 0 6 8c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5'/%3E%3Cpath d='M9 18h6M10 22h4'/%3E%3C/svg%3E") center/contain no-repeat;mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M15 14c.2-1 .7-1.7 1.5-2.5 1-.9 1.5-2.2 1.5-3.5A6 6 0 0 0 6 8c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5'/%3E%3Cpath d='M9 18h6M10 22h4'/%3E%3C/svg%3E") center/contain no-repeat}
  .htip:hover,.htip:focus-visible{color:#C9A24A}
  .htip::after{font-size:.82rem}
  .htip::after{content:attr(data-tip);position:absolute;top:calc(100% + 10px);left:-8px;width:max-content;max-width:340px;padding:10px 12px;border-radius:12px;background:var(--ink);color:#fff;font:500 .82rem/1.45 var(--body);letter-spacing:0;white-space:normal;box-shadow:0 14px 30px -18px rgba(36,26,20,.6);opacity:0;transform:translateY(-4px);pointer-events:none;transition:opacity .15s ease,transform .15s ease;z-index:40}
  .htip:hover::after,.htip:focus-visible::after{opacity:1;transform:none}
  .head .spacer{flex:1}
  .card{border:1px solid var(--line);border-radius:16px;background:var(--panel)}
  .sec{background:var(--panel);border:1px solid var(--line);border-radius:20px;padding:20px 22px 22px;margin-bottom:22px;box-shadow:0 16px 30px -28px rgba(36,26,20,.3)}
  .sec__head{display:flex;align-items:baseline;gap:8px;margin-bottom:16px;flex-wrap:wrap}
  .sec__head h2{margin:0;font-size:.8rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:#862437}
  .sec__head span{color:var(--muted);font-size:.86rem}
  .sec__head a{margin-left:auto;font-size:.82rem;color:var(--ink)}
  .card__head{display:flex;align-items:center;gap:12px;padding:16px 20px;border-bottom:1px solid var(--line);flex-wrap:wrap}
  .card__head h2{font-family:var(--display);font-weight:700;font-size:1.05rem;margin:0}
  .card__head .spacer{flex:1}
  .card__body{padding:18px 20px}
  .sub{color:var(--muted);font-size:.84rem;margin:0}
  .btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;height:40px;padding:0 18px;border-radius:999px;font-weight:600;font-size:.86rem;cursor:pointer;white-space:nowrap;text-decoration:none;border:1px solid transparent;transition:box-shadow .15s ease,background-color .15s ease,border-color .15s ease}
  .btn:hover{text-decoration:none}
  /* primary actions use the action token everywhere (dark rose; rose 400 in dark mode) */
  .btn--primary{background:var(--color-bg-action);color:var(--color-text-on-brand);border-color:var(--color-bg-action)}
  .btn--primary:hover{background:var(--color-bg-action-hover);border-color:var(--color-bg-action-hover);box-shadow:0 10px 22px -14px rgba(134,36,55,.8)}
  .btn--primary kbd{background:rgba(255,255,255,.18);border-color:rgba(255,255,255,.35);color:inherit}
  .btn--grad{background:linear-gradient(135deg,#C63C54,#E45A72);color:#fff;font-weight:700}
  .btn--grad:hover{box-shadow:0 12px 26px -12px rgba(198,60,84,.7)}
  .btn--secondary{background:var(--panel);color:var(--ink);border-color:var(--line-2)}
  .btn--secondary:hover{border-color:rgba(36,26,20,.3);background:var(--bg-soft)}
  .btn--ghost{background:none;color:var(--muted);padding:0 12px}
  .btn--ghost:hover{background:var(--bg-soft);color:var(--ink)}
  .btn--danger{background:var(--panel);color:var(--error);border-color:rgba(198,69,69,.35)}
  /* danger is never colour alone: destructive buttons carry an icon (trash, or archive for retire) */
  .btn--danger::before{content:"";width:15px;height:15px;flex:none;background:currentColor;-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M3 6h18'/%3E%3Cpath d='M19 6v14c0 1-1 2-2 2H7c-1 0-2-1-2-2V6'/%3E%3Cpath d='M8 6V4c0-1 1-2 2-2h4c1 0 2 1 2 2v2'/%3E%3Cpath d='M10 11v6M14 11v6'/%3E%3C/svg%3E") center/contain no-repeat;mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M3 6h18'/%3E%3Cpath d='M19 6v14c0 1-1 2-2 2H7c-1 0-2-1-2-2V6'/%3E%3Cpath d='M8 6V4c0-1 1-2 2-2h4c1 0 2 1 2 2v2'/%3E%3Cpath d='M10 11v6M14 11v6'/%3E%3C/svg%3E") center/contain no-repeat}
  #retGo::before,[data-a="retireold"]::before{-webkit-mask-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Crect width='20' height='5' x='2' y='3' rx='1'/%3E%3Cpath d='M4 8v11a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8'/%3E%3Cpath d='M10 12h4'/%3E%3C/svg%3E");mask-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Crect width='20' height='5' x='2' y='3' rx='1'/%3E%3Cpath d='M4 8v11a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8'/%3E%3Cpath d='M10 12h4'/%3E%3C/svg%3E")}
  /* error text always starts with an alert icon */
  .ferr:not(:empty)::before,.why::before,.kterr::before,.tfail::before,.fstate::before,.hist li span::before,.done-note.no::before,.vdlg__hint.is-err::before{content:"";display:inline-block;width:1.05em;height:1.05em;margin-right:.35em;vertical-align:-.17em;background:currentColor;-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2.2' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='12' cy='12' r='10'/%3E%3Cpath d='M12 8v4M12 16h.01'/%3E%3C/svg%3E") center/contain no-repeat;mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2.2' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='12' cy='12' r='10'/%3E%3Cpath d='M12 8v4M12 16h.01'/%3E%3C/svg%3E") center/contain no-repeat}
  .btn--danger:hover{background:rgba(198,69,69,.06)}
  .btn--sm{height:32px;padding:0 13px;font-size:.8rem}
  .btn[disabled]{opacity:.45;cursor:not-allowed;box-shadow:none}
  .badge{display:inline-flex;align-items:center;gap:5px;height:21px;padding:0 8px;border-radius:999px;font-size:.64rem;font-weight:700;letter-spacing:.05em;text-transform:uppercase;white-space:nowrap}
  .badge--rose{background:rgba(198,60,84,.1);color:#A82E45}
  .badge--amber{background:var(--amber-soft);color:#8A3000}
  .badge--ok{background:rgba(63,143,95,.12);color:var(--success)}
  .badge--err{background:rgba(198,69,69,.1);color:var(--error)}
  .badge--info{background:rgba(62,111,166,.1);color:var(--info)}
  .badge--muted{background:rgba(36,26,20,.06);color:var(--muted)}
  .badge--ico{position:relative;display:inline-flex;align-items:center;gap:3px;background:rgba(36,26,20,.06);color:var(--muted);font-variant-numeric:tabular-nums;cursor:default}
  .badge--ico svg{width:14px;height:14px;flex:none;stroke:currentColor;stroke-width:1.5;stroke-linecap:round;stroke-linejoin:round}
  .badge--nosrc{width:26px;padding:0!important;justify-content:center;background:var(--color-status-error-soft)!important;color:var(--color-status-error)!important}
  .badge--nosrc svg{width:15px;height:15px}
  .badge--nosrc svg .xg{stroke:var(--color-status-error-soft);stroke-width:4.5}
  .badge--nosrc svg .x{stroke-width:1.9}
  .badge--asked{padding:0 8px 0 6px}
  .btip{position:fixed;z-index:9999;padding:6px 9px;border-radius:8px;background:var(--color-bg-inverse);color:var(--color-text-inverse);font:600 .76rem/1.2 var(--body);white-space:nowrap;pointer-events:none;box-shadow:0 8px 20px -10px rgba(0,0,0,.4)}
  .btip[hidden]{display:none}
  .src{display:inline-flex;align-items:center;gap:6px;border:1px solid var(--line-2);border-radius:8px;padding:3px 8px;font-size:.74rem;font-weight:600;background:var(--panel);white-space:nowrap}
  .src em{font-style:normal;color:var(--muted);font-weight:500}
  .src--warn{border-color:rgba(217,154,43,.5);background:rgba(217,154,43,.07)}
  .text{width:100%;height:40px;padding:0 13px;border-radius:11px;border:1px solid var(--line-2);background:var(--panel);font-size:.9rem;transition:border-color .15s ease,box-shadow .15s ease}
  textarea.text{height:auto;min-height:90px;padding:10px 13px;line-height:1.5;resize:vertical}
  select.text{padding:0 38px 0 13px}
  select{-webkit-appearance:none;-moz-appearance:none;appearance:none;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%237A6C66' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='m6 9 6 6 6-6'/%3E%3C/svg%3E")!important;background-repeat:no-repeat!important;background-position:right 12px center!important;background-size:16px 16px!important;padding-right:38px!important;cursor:pointer;text-overflow:ellipsis}
  select::-ms-expand{display:none}

  .text:focus{outline:none;border-color:var(--rose);box-shadow:0 0 0 3px rgba(198,60,84,.16)}
  .tabs{display:flex;gap:4px;border-bottom:1px solid var(--line);margin-bottom:18px}
  .tab{border:0;background:none;padding:10px 12px;margin-bottom:-1px;border-bottom:2px solid transparent;font-weight:600;font-size:.88rem;color:var(--muted);cursor:pointer;display:inline-flex;align-items:center;gap:8px}
  .tab:hover{color:var(--ink)}
  .tab[aria-selected="true"]{color:var(--ink);border-bottom-color:var(--rose)}
  .tab .n{min-width:22px;height:20px;padding:0 7px;border-radius:999px;display:grid;place-items:center;font-size:.7rem;font-weight:700;background:var(--bg-soft)}
  .tab[aria-selected="true"] .n{background:var(--rose);color:#fff}
  .chips{display:flex;flex-wrap:wrap;gap:8px}
  .chip{border:1px solid var(--line-2);background:var(--panel);border-radius:999px;padding:5px 12px;font-size:.8rem;cursor:pointer}
  .chip:hover{border-color:var(--rose);color:#A82E45}
  .chip[aria-pressed="true"]{background:var(--ink);border-color:var(--ink);color:#fff}
  .empty{text-align:center;padding:36px 20px;color:var(--muted)}
  .empty b{display:block;font-family:var(--display);font-size:1.05rem;color:var(--ink);margin-bottom:4px}
  /* loader: the lojo cloud bouncing (replaces the ring spinner everywhere) */
  /* left out: the question is struck through, like a closed item */
  .is-leftout > b{color:var(--muted);text-decoration:line-through;text-decoration-color:currentColor;text-decoration-thickness:1px}
  .tagtip{position:fixed;z-index:200;display:grid;gap:6px;min-width:160px;max-width:260px;padding:10px 12px;border:1px solid var(--line,#e6e6e6);border-radius:12px;background:var(--panel,#fff);color:var(--ink,#1a1a1a);box-shadow:0 18px 40px -18px rgba(36,26,20,.45);font-size:.8rem;pointer-events:none}
  .tagtip[hidden]{display:none}
  .tagtip p{margin:0 0 2px;font-size:.68rem;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--muted,#888)}
  .tagtip span{display:flex;align-items:center;gap:8px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  .aimark{display:inline-flex;align-items:center;gap:3px;margin-left:6px;padding:1px 6px 1px 4px;border-radius:999px;background:var(--color-bg-brand-subtle,rgba(198,60,84,.08));color:var(--color-text-brand,#A82E45);font-size:.66rem;font-style:normal;font-weight:700;letter-spacing:.02em;vertical-align:1px;line-height:1.5}
  .aimark svg{width:11px;height:11px;fill:currentColor;stroke:none}
  .aimark:not(:has(span)){padding:2px}
  .tdot{display:inline-block;flex:none;width:8px;height:8px;border-radius:50%;background:var(--tc,#A0A2A5);vertical-align:1px}
  .tstack{display:inline-flex;align-items:center;flex:none}
  .tstack .tdot{width:10px;height:10px;box-shadow:0 0 0 2px var(--panel,#fff)}
  .tstack .tdot + .tdot{margin-left:-4px}
  /* one checkbox everywhere: the same 16px box as the Inbox list (black when ticked, not the brand red) */
  input[type=checkbox]{-webkit-appearance:none;appearance:none;display:inline-grid;place-items:center;flex:none;width:16px;height:16px;margin:0;border:0;border-radius:5px;background:var(--panel);box-shadow:inset 0 0 0 1.5px var(--line-2);cursor:pointer;vertical-align:-3px;transition:background-color .12s ease,box-shadow .12s ease}
  input[type=checkbox]:hover{box-shadow:inset 0 0 0 1.5px var(--ink)}
  input[type=checkbox]:checked,input[type=checkbox]:indeterminate{background:var(--color-bg-inverse);box-shadow:none}
  input[type=checkbox]:checked::after{content:"";width:8px;height:4px;border:2px solid var(--color-text-inverse);border-top:0;border-right:0;transform:translateY(-1px) rotate(-45deg)}
  input[type=checkbox]:indeterminate::after{content:"";width:8px;height:2px;border-radius:1px;background:var(--color-text-inverse)}
  input[type=checkbox]:focus-visible{outline:2px solid var(--color-border-focus,var(--ink));outline-offset:2px}
  input[type=checkbox]:disabled{opacity:.45;cursor:not-allowed}
  /* list | detail divider you can drag (Inbox, Review); double-click puts it back */
  @media (min-width:1001px){
    .rv.has-split{position:relative}
    .rv.has-split[style*="--lw"],body.is-fs .rv.has-split[style*="--lw"]{grid-template-columns:var(--lw) minmax(0,1fr)!important}
    .rvsplit{position:absolute;top:0;bottom:0;width:11px;margin-left:-5px;z-index:5;cursor:col-resize;touch-action:none;outline:0}
    .rvsplit::before{content:"";position:absolute;top:0;bottom:0;left:5px;width:1px;background:transparent;transition:background-color .12s ease,width .12s ease,left .12s ease}
    .rvsplit:hover::before,.rvsplit.is-drag::before,.rvsplit:focus-visible::before{background:var(--ink)}
    .rvsplit__tip{position:absolute;top:var(--tipy,50%);left:14px;transform:translateY(-50%);white-space:nowrap;padding:8px 12px;border-radius:10px;background:var(--panel);border:1px solid var(--line);box-shadow:0 10px 28px -12px rgba(20,20,20,.35);color:var(--muted);font-size:.78rem;line-height:1.55;opacity:0;pointer-events:none;transition:opacity .12s ease}
    .rvsplit__tip b{color:var(--ink);font-weight:600}
    .rvsplit:hover .rvsplit__tip{opacity:1;transition-delay:.35s}
    .rvsplit.is-drag .rvsplit__tip{opacity:0;transition:none}
    body.is-splitting,body.is-splitting *{cursor:col-resize!important;user-select:none!important}
  }
  @media (max-width:1000px){.rvsplit{display:none}}
  /* phones: Inbox is list → draft → back, like Mail */
  .mback{display:none}
  @media (max-width:760px){
    /* hidden tooltips and menus poking past the right edge must not widen the page */
    html,body{overflow-x:clip}
    .rv > .detail,.wrap2 > #qDetail,.kb > .kdet{display:none!important}
    body.m-det{overflow:hidden}
    body.m-det .wrap2 > #qDetail,body.m-det .kb > .kdet{display:block!important;position:fixed!important;inset:60px 0 0 0!important;z-index:70;width:auto!important;height:auto!important;max-height:none!important;margin:0!important;padding:18px 16px 40px!important;border:0!important;border-radius:0!important;box-shadow:none!important;background:var(--panel);overflow:auto;overscroll-behavior:contain}
    body.m-det main .wrap2 > #qDetail{padding:0 0 40px!important}
    [data-fs],.kfs,.kfs--head,[aria-label="Full screen"],[title="Full screen"],.fsbtn,#fsBtn{display:none!important}
    /* Knowledge: the list is the page, not a little scroll box; one column (the answer opens full screen) */
    body .kb{grid-template-columns:minmax(0,1fr)!important}
    body .kb > .klist{max-height:none!important;height:auto!important;overflow:visible!important;border-right:0!important}
    body .kb > .klist ul,body .kb > .klist .items{overflow:visible!important;max-height:none!important;height:auto!important}
    #sopTable,table.ctab{overflow-x:auto}
    /* number tiles: two across, as tall as their content */
    /* Home greeting: one row, like other pages; the loop button shrinks to its ring and the approved count */
    main.wrap > .head:has(> .hello){flex-wrap:nowrap!important;align-items:center;gap:10px}
    .head > .hello{flex:1 1 auto;min-width:0}
    .head > .hello h1{font-size:1.15rem!important;line-height:1.25;white-space:normal}
    .head > .hello p{font-size:.68rem!important;letter-spacing:.08em}
    .head > .mini{flex:none;margin:0!important;padding:4px 12px 4px 4px!important;gap:8px!important;width:auto!important}
    .head > .mini > span:not(.k),.head > .mini > .sep{display:none!important}
    .head > .mini svg{width:40px!important;height:40px!important}
    .head > .mini .k{display:flex!important;flex-direction:column-reverse;align-items:flex-start;padding:0!important;border:0!important}
    .head > .mini .k b{font-size:1rem!important;line-height:1}
    .head > .mini .k small{font-size:.6rem!important}
    body .kpis,body .bobody--pad .kpis{grid-template-columns:1fr 1fr!important;gap:10px!important}
    .kpi{aspect-ratio:auto!important;min-height:0!important;padding:16px!important}
    table.ctab{display:block;max-width:100%;-webkit-overflow-scrolling:touch}
    .snav{justify-content:flex-start!important}
    body.m-det .rv > .detail{display:flex!important;flex-direction:column;position:fixed!important;inset:60px 0 0 0!important;z-index:70;width:auto!important;height:auto!important;max-height:none!important;margin:0!important;border:0!important;border-radius:0!important;box-shadow:none!important;background:var(--panel);overflow:auto;overscroll-behavior:contain;top:60px!important}
    body.m-det .rv > .detail > .kbody{flex:1 1 auto;min-height:0;overflow:auto;-webkit-overflow-scrolling:touch}
    body.m-det .rv > .detail > .kfoot{flex:none;position:sticky;bottom:0;padding-bottom:calc(12px + env(safe-area-inset-bottom))}
    body.m-det .mback{display:flex;align-items:center;gap:6px;position:fixed;top:0;left:0;right:0;z-index:71;height:60px;padding:0 10px;border:0;border-bottom:1px solid var(--line);background:var(--panel);color:var(--ink);font:inherit;font-size:.95rem;font-weight:600;text-align:left;cursor:pointer}
    .rv > .detail .khead{flex-wrap:wrap;justify-content:flex-start!important;row-gap:8px;height:auto!important;min-height:0;padding:10px 16px!important}
    .rv > .detail .khead > *{margin-left:0!important}
    /* no keyboard on a phone: drop the shortcut hints, give the Polish box room */
    .rv > .detail kbd,.rv > .detail .khw__ur{display:none!important}
    .rv > .detail .kfoot{padding-left:16px!important;padding-right:16px!important}
    .rv > .detail .khead .meta{display:none}
    /* list screen: one header row, tabs you swipe sideways */
    .head .kfs--head{display:none!important}
    /* ☰ sits at top 14, 40 tall: the title row centres on it; the meter takes a full row underneath */
    main.wrap > .kr > .head,main.wrap > .head{flex-wrap:wrap;row-gap:10px;min-height:0;padding:14px 16px 12px!important;margin-bottom:0!important}
    .fab::after{display:none!important}
    body.m-det .fab{display:none!important}
    main.wrap > .kr > .head > .kmeter,main.wrap > .head > .kmeter{order:5;flex:1 1 100%;width:auto!important;max-width:none!important;margin:0!important;height:36px;justify-content:flex-start}
    .rvbar{padding:12px 0!important;margin:0 -14px!important;border-bottom:0!important}
    .rvq.rvq--tabs{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;padding:0 16px;scroll-padding:0 16px;-webkit-overflow-scrolling:touch}
    .rvq.rvq--tabs::-webkit-scrollbar{display:none}
    .rvq.rvq--tabs > *{flex:none}
    .mback svg{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
    .mback em{margin-left:auto;font-style:normal;font-weight:500;font-size:.8rem;color:var(--muted);font-variant-numeric:tabular-nums}
  }
  .spin{display:inline-block;flex:none;width:14px;height:14px;border:0!important;border-radius:0;background:var(--color-bg-brand,#C63C54);vertical-align:-2px;-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 -8.57 90.71 90.71'%3E%3Cpath fill-rule='evenodd' d='M82.71,23.68c.68-6.95-5.04-13.63-11.72-12.94-1.36,0-1.49-.96-2.31-3-4.36-9.54-16.35-9.81-23.3-3.27-.95.95-1.5,1.09-2.73.13-8.58-6.54-19.89-2.45-22.07,7.63-.27,1.23-1.09,1.64-2.72,1.5-7.36-.27-13.63,6.68-11.31,14.17.81,2.59.41,3.14-1.77,4.77-7.77,6.54-5.73,16.22,3.67,21.12,2.05.95,2.32.82,2.87,3.41,1.49,7.63,9.4,16.08,15.53,16.35,3.27.27,5.31-2.05,7.36-5.32,3.54-5.58,8.58-7.35,13.62-4.49,8.04,4.77,14.58,1.63,16.49-5.45.27-1.37.54-1.5,1.63-.82,7.22,5.18,15.67.41,16.76-7.77.27-2.59-.68-3.95,1.5-5.31,8.31-4.91,8.72-12.94.82-18.39C83.26,24.77,82.58,24.5,82.71,23.68ZM65.47,37.78c-.06-1.26,1-2.28,1.81-2.52s2.36.26,2.75,1.66c1.08,5.03-2.17,10.03-7.13,11.79-4.56,1.62-9.58-.32-12.37-4.18-.41-.56-.5-.76-.7-1.62-.29-1.92,1.06-2.75,1.44-2.94s1.57-.79,2.84,1.18c1.53,2.74,4.44,3.88,7.24,2.92C63.94,43.19,65.56,40.62,65.47,37.78Z'/%3E%3C/svg%3E") center/contain no-repeat;mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 -8.57 90.71 90.71'%3E%3Cpath fill-rule='evenodd' d='M82.71,23.68c.68-6.95-5.04-13.63-11.72-12.94-1.36,0-1.49-.96-2.31-3-4.36-9.54-16.35-9.81-23.3-3.27-.95.95-1.5,1.09-2.73.13-8.58-6.54-19.89-2.45-22.07,7.63-.27,1.23-1.09,1.64-2.72,1.5-7.36-.27-13.63,6.68-11.31,14.17.81,2.59.41,3.14-1.77,4.77-7.77,6.54-5.73,16.22,3.67,21.12,2.05.95,2.32.82,2.87,3.41,1.49,7.63,9.4,16.08,15.53,16.35,3.27.27,5.31-2.05,7.36-5.32,3.54-5.58,8.58-7.35,13.62-4.49,8.04,4.77,14.58,1.63,16.49-5.45.27-1.37.54-1.5,1.63-.82,7.22,5.18,15.67.41,16.76-7.77.27-2.59-.68-3.95,1.5-5.31,8.31-4.91,8.72-12.94.82-18.39C83.26,24.77,82.58,24.5,82.71,23.68ZM65.47,37.78c-.06-1.26,1-2.28,1.81-2.52s2.36.26,2.75,1.66c1.08,5.03-2.17,10.03-7.13,11.79-4.56,1.62-9.58-.32-12.37-4.18-.41-.56-.5-.76-.7-1.62-.29-1.92,1.06-2.75,1.44-2.94s1.57-.79,2.84,1.18c1.53,2.74,4.44,3.88,7.24,2.92C63.94,43.19,65.56,40.62,65.47,37.78Z'/%3E%3C/svg%3E") center/contain no-repeat;transform-origin:50% 100%;animation:lojoBounce .9s cubic-bezier(.4,0,.6,1) infinite}
  @keyframes lojoBounce{0%,100%{transform:translateY(0) scale(1.08,.9)}12%{transform:translateY(0) scale(1)}50%{transform:translateY(-38%) scale(.96,1.04)}88%{transform:translateY(0) scale(1)}}
  @keyframes cheer{0%{transform:scale(1)}30%{transform:scale(1.12);box-shadow:0 0 0 6px rgba(142,123,224,.18)}100%{transform:scale(1);box-shadow:0 0 0 0 rgba(142,123,224,0)}}
  .is-cheer{animation:cheer .8s cubic-bezier(.3,1.6,.5,1);position:relative;z-index:2}
  @keyframes spin{to{transform:rotate(360deg)}}
  /* page loader: on every load (refresh) and while switching workspace */
  .pgload{position:fixed;inset:0;z-index:9999;display:grid;place-items:center;background:rgba(255,255,255,.55);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px);transition:opacity .3s ease}
  :root[data-theme="dark"] .pgload{background:rgba(8,9,10,.6)}
  .pgload.is-out{opacity:0;pointer-events:none}
  .pgload .lojo-load{font-size:.86rem}
  .pgload .lojo-load__c{width:88px;height:82px}
  .pgload__logo{display:block;width:88px;height:82px;object-fit:contain;transform-origin:50% 100%;animation:lojoBounce .9s cubic-bezier(.4,0,.6,1) infinite}
  @media (prefers-reduced-motion:reduce){.pgload__logo{animation:none}}
  .pgload .lojo-load__c::after{width:56px;margin-left:-28px;bottom:-12px}
  /* a bigger one for longer waits, with a shadow that breathes under it */
  .lojo-load{display:inline-grid;justify-items:center;gap:10px;color:var(--muted);font-size:.82rem;font-weight:600}
  .lojo-load__c{position:relative;width:44px;height:44px}
  .lojo-load__c .spin{width:44px;height:44px;vertical-align:0}
  .lojo-load__c::after{content:"";position:absolute;left:50%;bottom:-6px;width:30px;height:5px;margin-left:-15px;border-radius:50%;background:rgba(36,26,20,.14);animation:lojoShadow .9s cubic-bezier(.4,0,.6,1) infinite}
  @keyframes lojoShadow{0%,12%,88%,100%{transform:scale(1);opacity:1}50%{transform:scale(.55);opacity:.45}}
  @media (prefers-reduced-motion:reduce){.spin,.lojo-load__c::after{animation:none}}
  .toast{position:fixed;left:calc(50% + var(--side) / 2 + 6px);bottom:28px;transform:translate(-50%,20px);opacity:0;pointer-events:none;background:var(--ink);color:#fff;padding:11px 18px;border-radius:12px;font-size:.88rem;font-weight:600;transition:opacity .25s ease,transform .25s ease;box-shadow:0 16px 40px -20px rgba(36,26,20,.7);z-index:60}
  .toast.show{opacity:1;transform:translate(-50%,0)}

  /* ---------- onboarding components, shared by Sources, Insights and Build ---------- */
  .panel{background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:22px 24px}
  .panel + .panel{margin-top:16px}
  .panel h3{font-family:var(--display);font-weight:700;font-size:1rem;margin:0 0 4px}
  .ptabs{display:flex;gap:8px;flex-wrap:wrap;margin:0 0 18px}
  .ptab{display:inline-flex;align-items:center;gap:8px;height:38px;padding:0 16px;border-radius:999px;border:1px solid var(--line-2);background:var(--panel);font-weight:600;font-size:.86rem;color:var(--muted);cursor:pointer;transition:background-color .15s ease,border-color .15s ease,color .15s ease}
  .ptab:hover{color:var(--ink);border-color:rgba(36,26,20,.3)}
  .ptab svg{width:16px;height:16px;stroke:currentColor;fill:none;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
  .ptab .n{min-width:22px;height:20px;padding:0 7px;border-radius:999px;display:grid;place-items:center;font-size:.7rem;font-weight:700;background:var(--bg-soft);color:var(--ink)}
  .ptab[aria-selected="true"]{background:var(--ink);border-color:var(--ink);color:#fff}
  .ptab[aria-selected="true"] .n{background:rgba(255,255,255,.18);color:#fff}
  .drop{display:grid;justify-items:center;gap:8px;text-align:center;padding:34px 20px;border:1.5px dashed var(--line-2);border-radius:14px;background:var(--panel);transition:border-color .15s ease,background-color .15s ease}
  .drop.is-over{border-color:var(--rose);background:rgba(198,60,84,.04)}
  .drop .ico{width:44px;height:44px;border-radius:12px;background:var(--bg-soft);display:grid;place-items:center}
  .drop .ico svg{width:22px;height:22px;stroke:var(--ink);fill:none;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}
  .drop strong{font-size:1rem}
  .drop .hint{margin:0;color:var(--muted);font-size:.84rem}
  .drop .row{display:flex;gap:10px;flex-wrap:wrap;justify-content:center;margin-top:6px}
  .files{list-style:none;margin:16px 0 0;padding:0;display:grid;gap:8px}
  .file{display:grid;grid-template-columns:36px minmax(0,1fr) auto auto;gap:4px 14px;align-items:center;padding:10px 12px;border:1px solid var(--line);border-radius:12px;background:var(--panel)}
  .file .ext{width:36px;height:36px;border-radius:9px;background:var(--bg-soft);display:grid;place-items:center;font-size:.6rem;font-weight:700;color:var(--muted);text-transform:uppercase}
  .file .name{font-weight:600;font-size:.9rem;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;display:flex;gap:8px;align-items:center}
  .file .meta{color:var(--muted);font-size:.8rem}
  .apps{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:10px}
  .app{position:relative;display:flex;align-items:center;gap:12px;padding:14px;text-align:left;cursor:pointer;border:1px solid var(--line-2);border-radius:12px;background:var(--panel);color:var(--ink);font:inherit;transition:border-color .15s ease,box-shadow .15s ease}
  .app:hover{border-color:rgba(36,26,20,.3);box-shadow:0 8px 20px -16px rgba(36,26,20,.5)}
  .app[disabled]{cursor:progress;opacity:.6}
  .app b{display:block;font-size:.9rem;line-height:1.3}
  .app .k{color:var(--muted);font-size:.78rem}
  .app.is-busy{opacity:1;border-color:var(--rose)}
  .app.is-on{border-color:var(--rose);box-shadow:0 0 0 3px rgba(198,60,84,.14)}
  .app.is-on::after{content:"✓";position:absolute;top:10px;right:10px;width:20px;height:20px;border-radius:50%;background:var(--rose);color:#fff;font-size:.7rem;font-weight:700;display:grid;place-items:center}
  .mono{width:36px;height:36px;border-radius:10px;flex:none;display:grid;place-items:center;color:#fff;font-family:var(--display);font-weight:700;font-size:.78rem;letter-spacing:.02em}
  .mono.logo{background:var(--panel);border:1px solid var(--line)}
  .mono.logo svg{width:20px;height:20px;fill:currentColor}
  /* agent filter chips */
  .agf{display:flex;gap:8px;flex-wrap:wrap;margin:-4px 0 14px}
  .agf{gap:6px;flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none}
  .agf::-webkit-scrollbar{display:none}
  .agf .chip{display:inline-flex;align-items:center;gap:6px;height:30px;padding:0 10px;font-size:.76rem;flex:none;font-weight:600;color:var(--ink)}
  .agf .chip[aria-pressed="true"]{color:#fff}
  .agf .chip em{font-style:normal;font-size:.7rem;font-weight:700;color:var(--muted)}
  .agf .chip[aria-pressed="true"] em{color:inherit;opacity:.7}
  .agf .chip .w{width:7px;height:7px;border-radius:50%;background:var(--amber)}
  .agf .live{width:7px;height:7px;border-radius:50%;background:var(--success);animation:livePulse 1.4s ease-in-out infinite}
  @keyframes livePulse{50%{opacity:.3}}
  /* agent avatars */
  .ava3d{position:relative;width:44px;height:44px;display:block;border-radius:24%;box-shadow:0 8px 14px -8px rgba(36,26,20,.45),inset 0 -3px 6px rgba(0,0,0,.12)}
  .ava3d > svg{width:44px;height:44px;display:block;border-radius:24%}
  .ava3d::after{content:none}
  .ava3d__job{position:absolute;right:-5px;bottom:-5px;width:20px;height:20px;border-radius:50%;background:var(--panel);display:grid;place-items:center;box-shadow:0 2px 6px rgba(36,26,20,.22);z-index:1}
  .ava3d__job svg{width:12px;height:12px;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}
  .ava3d.is-run{animation:breathe 2.4s ease-in-out infinite}
  .ava3d.is-run::before{content:"";position:absolute;inset:-4px;border-radius:30%;border:2px solid rgba(63,143,95,.55);animation:ring 2.4s ease-out infinite}
  .ava3d.is-off{filter:grayscale(1);opacity:.5}
  @keyframes breathe{50%{transform:translateY(-1.5px)}}
  @keyframes ring{0%{opacity:.9;transform:scale(.96)}100%{opacity:0;transform:scale(1.18)}}
  @media (prefers-reduced-motion:reduce){.ava3d.is-run,.ava3d.is-run::before{animation:none}}
  .lbl-sub{font-style:normal;color:var(--muted);font-weight:500}
  .dlbtn{width:30px;height:30px;padding:0!important;border-radius:9px;display:inline-grid;place-items:center}
  .dlbtn svg{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}
  .stats{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-bottom:16px}
  .stat{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:18px 20px}
  .stat b{display:block;font-family:var(--display);font-weight:800;font-size:1.6rem;letter-spacing:-.02em;line-height:1.1}
  .stat span{color:var(--muted);font-size:.85rem}
  .stat.is-key b{color:var(--rose)}
  .ix{list-style:none;margin:0;padding:0;display:grid}
  .ix li{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:8px 16px;align-items:center;padding:14px 0;border-top:1px solid var(--line)}
  .ix li:first-child{border-top:0;padding-top:4px}
  .ix .name{font-weight:600;font-size:.92rem}
  .ix .stages{display:flex;gap:6px;flex-wrap:wrap}
  .pstage{height:24px;padding:0 10px;border-radius:999px;font-size:.74rem;font-weight:600;display:inline-flex;align-items:center;gap:6px;background:rgba(36,26,20,.05);color:var(--muted);white-space:nowrap}
  .pstage.is-run{background:rgba(62,111,166,.1);color:var(--info)}
  .pstage.is-run::before{content:"";width:6px;height:6px;border-radius:50%;background:currentColor;animation:pulse 1s ease-in-out infinite}
  .pstage.is-done{background:rgba(63,143,95,.12);color:var(--success)}
  .pstage.is-done::before{content:"✓"}
  .pstage.is-fail{background:rgba(198,69,69,.1);color:var(--error)}
  .pstage.is-wait{background:rgba(36,26,20,.05);color:var(--muted)}
  .pbar{grid-column:1/-1;height:4px;border-radius:4px;background:rgba(36,26,20,.06);overflow:hidden}
  .pbar i{display:block;height:100%;width:0;background:var(--brand-gradient);transition:width .4s ease}
  .agent{display:flex;align-items:center;gap:12px;margin-bottom:16px}
  .ava-agent{width:40px;height:40px;border-radius:22%;background:url(assets/lojo-icon.svg) center/104% no-repeat;flex:none}
  .agico{display:block;flex:none;width:30px;height:30px}
  .agico svg{width:100%;height:100%;display:block;border-radius:24%;box-shadow:0 4px 10px -6px rgba(36,26,20,.5)}
  .agent b{display:block;font-size:.95rem}
  .agent span{color:var(--muted);font-size:.86rem}
  .own{display:flex;gap:10px;margin-top:6px}
  .own .text{flex:1}
  .q{border:1px solid var(--line);border-radius:14px;background:var(--panel);padding:18px 20px;transition:border-color .15s ease,box-shadow .15s ease}
  .q + .q{margin-top:12px}
  .q__head{display:flex;align-items:flex-start;gap:10px;flex-wrap:wrap}
  .q__head h4{flex:1 1 320px;margin:0;font-family:var(--display);font-weight:700;font-size:.98rem;line-height:1.35}
  .q__badges{display:flex;gap:6px;flex-wrap:wrap}
  .q__body{margin-top:10px;font-size:.94rem}
  .q__body p{margin:0}
  .q__drafting{display:flex;align-items:center;gap:10px;color:var(--muted);font-size:.9rem;margin-top:10px}
  .q__actions{display:flex;gap:8px;flex-wrap:wrap;margin-top:14px}
  .q.is-picked{border-color:rgba(198,60,84,.45);box-shadow:0 0 0 3px rgba(198,60,84,.08)}
  .q.is-approved{border-color:rgba(63,143,95,.35)}
  .q.is-final{border-color:rgba(198,69,69,.3)}
  .q.is-flash{animation:qflash 1.8s ease}
  @keyframes qflash{0%,40%{box-shadow:0 0 0 4px rgba(198,60,84,.25)}100%{box-shadow:none}}
  .srcs{display:flex;flex-wrap:wrap;gap:6px;margin-top:12px}
  .toolbar{display:flex;align-items:center;gap:12px;flex-wrap:wrap;margin-bottom:16px}
  .meter{flex:1;min-width:200px}
  .meter b{font-family:var(--display);font-size:1.05rem}
  .meter span{color:var(--muted);font-size:.86rem;margin-left:6px}
  .meter .pbar{margin-top:8px;height:6px}
  .selbar{display:flex;align-items:center;gap:8px;padding:10px 14px;margin-bottom:12px;border:1px solid var(--line);border-radius:12px;background:var(--panel)}
  .selbar.is-on{border-color:rgba(198,60,84,.35);background:rgba(198,60,84,.04)}
  .selbar label{display:flex;align-items:center;gap:8px;font-size:.84rem;font-weight:600;cursor:pointer}
  .selbar .spacer{flex:1}
  .pick{width:18px;height:18px;margin:0;accent-color:var(--rose);cursor:pointer;flex:none}
  .q__head .pick{margin-top:2px}
  .selrej{display:grid;gap:8px;padding:12px 14px;margin:-4px 0 12px;border-radius:12px;background:var(--bg-soft)}
  .selrej .row{display:flex;gap:8px;flex-wrap:wrap}
  .selrej select{max-width:280px}
  .reject{margin-top:14px;padding:16px;border-radius:12px;background:var(--bg-soft);display:grid;gap:10px}
  @media (max-width:760px){.stats{grid-template-columns:1fr 1fr}.file{grid-template-columns:36px minmax(0,1fr)}.file > :nth-child(n+3){grid-column:2}.own{flex-direction:column}}

  /* ---------- Ask lojo FAB ---------- */
  .fab{position:fixed;right:24px;bottom:24px;z-index:50;width:58px;height:58px;border-radius:50%;border:0;padding:0;cursor:pointer;background:var(--rose);box-shadow:0 18px 36px -14px rgba(198,60,84,.8);display:grid;place-items:center;transition:transform .2s ease,box-shadow .2s ease}
  .fab:hover{transform:translateY(-2px) scale(1.04);box-shadow:0 22px 40px -14px rgba(198,60,84,.9)}
  .fab img{width:38px;height:38px;filter:drop-shadow(0 2px 3px rgba(150,40,60,.25))}
  .fab::after{content:"Ask lojo";position:absolute;right:calc(100% + 12px);top:50%;transform:translate(6px,-50%);white-space:nowrap;padding:8px 12px;border-radius:10px;background:var(--ink);color:#fff;font-size:.82rem;font-weight:600;opacity:0;pointer-events:none;transition:opacity .15s ease,transform .15s ease}
  .fab:hover::after,.fab:focus-visible::after{opacity:1;transform:translate(0,-50%)}
  .fab.is-open::after{display:none}
  .askp{position:fixed;right:24px;bottom:94px;z-index:50;width:min(420px,calc(100vw - 32px));height:calc(100vh - 118px);top:16px;display:flex;flex-direction:column;background:var(--panel);border:1px solid var(--line);border-radius:18px;box-shadow:0 30px 70px -30px rgba(36,26,20,.55);overflow:hidden;transform-origin:bottom right;animation:askIn .22s cubic-bezier(.2,.8,.2,1)}
  @keyframes askIn{from{opacity:0;transform:translateY(10px) scale(.97)}}
  .askp__head{display:flex;align-items:center;gap:10px;padding:14px 16px;border-bottom:1px solid var(--line)}
  .askp__head img{width:30px;height:30px;border-radius:22%}
  .askp__head b{display:block;font-size:.92rem}
  .askp__head span{display:block;font-size:.74rem;color:var(--muted)}
  /* the title and its line take what's left; the buttons never sit on top of them */
  .askp__head > .askp__id{flex:1 1 auto;min-width:0}
  .askp__head > .askp__id > b,.askp__head > .askp__id > span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  .askp__head > .askp__id > span > span{display:inline}
  .askp__head > .spacer{display:none}
  .askp__head > .hbtn,.askp__head > lojo-mascot{flex:none}
  .askp__body{flex:1;display:flex;min-height:0}
  .askp__main{flex:1;display:flex;flex-direction:column;min-width:0}
  .askp__hist{display:none}
  .askp.is-full .askp__hist{display:flex;flex-direction:column;gap:10px;width:250px;flex:none;padding:16px 12px;border-right:1px solid var(--line);background:var(--bg-soft);overflow:auto}
  .cl__new{display:flex;align-items:center;gap:10px;height:44px;padding:0 14px;font-size:.9rem!important;border-radius:10px;border:1px solid var(--line-2);background:var(--panel);font:inherit;font-size:.84rem;font-weight:600;color:var(--ink);cursor:pointer}
  .cl__new:hover{border-color:rgba(36,26,20,.3)}
  .cl__new svg{width:20px;height:20px;}
  .cl__new svg,.askp__newic svg{fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}
  .cl{display:grid;gap:2px}
  .cl__g{margin:10px 8px 4px;font-size:.64rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--muted)}
  .cl__i{display:flex;align-items:center;border-radius:9px}
  .cl__i:hover{background:var(--panel)}
  .cl__i.is-on{background:var(--panel);box-shadow:inset 3px 0 0 var(--rose)}
  .cl__t{flex:1;min-width:0;text-align:left;border:0;background:none;padding:8px 10px;font:inherit;font-size:.82rem;color:var(--ink);cursor:pointer;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  .cl__x{border:0;background:none;width:24px;height:24px;margin-right:4px;border-radius:6px;color:var(--muted);cursor:pointer;opacity:0;font-size:.95rem}
  .cl__i:hover .cl__x{opacity:1}
  .cl__x:hover{background:var(--bg-soft);color:var(--error)}
  .cl__empty{margin:8px;font-size:.8rem;color:var(--muted)}
  .askp__ic{margin-left:auto;width:30px;height:30px;border-radius:50%;border:0;background:none;color:var(--muted);cursor:pointer;display:grid;place-items:center}
  .askp__ic:hover{background:var(--bg-soft);color:var(--ink)}
  .askp__ic svg{width:15px;height:15px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
  .askp-bg{position:fixed;inset:0;z-index:49;background:rgba(36,26,20,.32);backdrop-filter:blur(3px);animation:fadeIn .2s ease}
  @keyframes fadeIn{from{opacity:0}}
  .askp__intro{justify-self:center;width:100%;max-width:640px;padding:18px 20px;border:1px solid rgba(198,60,84,.28);border-radius:16px;background:linear-gradient(180deg,rgba(198,60,84,.06),transparent);font-size:.84rem}
  .awb{justify-self:start;max-width:85%;padding:12px 15px;border-radius:14px;background:var(--bg-soft);font-size:.92rem;line-height:1.5}
  .askp__foot .chips{gap:6px}
  .askp__foot .chip{height:auto;min-height:32px;padding:6px 12px;border-radius:999px;border:1px solid var(--line-2);background:var(--panel);font-size:.82rem;text-align:left;line-height:1.35}
  .sugg__lbl{align-self:center;font-size:.62rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);margin-right:2px}
  .askp__foot .chip:hover{border-color:rgba(36,26,20,.3)}
  .cl__find{position:relative;display:block}
  .cl__find svg{position:absolute;left:10px;top:50%;width:15px;height:15px;transform:translateY(-50%);fill:none;stroke:var(--muted);stroke-width:2;stroke-linecap:round}
  .cl__find input{width:100%;height:36px;padding:0 10px 0 32px;border-radius:10px;border:1px solid var(--line-2);background:var(--panel);font:inherit;font-size:.84rem}
  .cl__find input:focus{outline:none;border-color:var(--rose)}
  .askp__intro small{display:flex;align-items:center;gap:6px;font-size:.66rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--rose)}
  .askp__intro small svg{width:14px;height:14px;fill:none;stroke:currentColor;stroke-width:2}
  .askp__intro b{display:block;font-family:var(--display);font-size:1rem;margin:8px 0 6px}
  .askp__intro p{margin:0;color:var(--muted)}
  .askp__links{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px}
  .askp__links a{display:inline-flex;align-items:center;gap:8px;height:32px;padding:0 12px;border-radius:10px;border:1px solid var(--line-2);font-size:.76rem;font-weight:700;color:var(--ink);text-decoration:none}
  .askp__links a:first-child{background:linear-gradient(135deg,#C63C54,#E45A72);border-color:transparent;color:#fff}
  .askp__links a:hover{box-shadow:0 8px 18px -12px rgba(198,60,84,.8)}
  .arow2{display:flex;gap:8px;align-items:flex-end;justify-self:start;max-width:92%}
  .arow2 .am{max-width:none}
  .arow2 .agico{width:24px;height:24px}
  /* full screen */
  .askp.is-full{inset:0!important;top:0!important;right:0!important;bottom:0!important;width:auto!important;height:auto!important;border-radius:0!important;border:0!important;z-index:80!important;width:auto;height:auto;border-radius:24px;transform-origin:center;animation:askFull .25s cubic-bezier(.2,.8,.2,1)}
  @keyframes askFull{from{opacity:0;transform:scale(.97)}}
  .askp.is-full .askp__head{padding:22px 28px;gap:14px}
  .askp.is-full .askp__head .agico{width:46px;height:46px}
  .askp.is-full .askp__head b{font-family:var(--display);font-size:1.6rem;letter-spacing:-.02em}
  .askp.is-full .askp__head span{font-size:.88rem}
  .askp.is-full .askp__new{display:inline-flex}
  .askp.is-full .askp__ic{margin-left:0}
  .askp.is-full .askp__x{width:40px;height:40px;border:1px solid var(--line-2);font-size:1.3rem}
  .askp.is-full .askp__log{padding:28px max(28px,calc(50% - 420px));gap:14px}
  .askp.is-full .am{font-size:.94rem;padding:12px 15px}
  .askp.is-full .arow2 .agico{width:32px;height:32px}
  .askp.is-full .askp__intro{padding:24px 28px;font-size:.92rem}
  .askp.is-full .askp__intro b{font-size:1.2rem}
  .askp.is-full .askp__foot{padding:16px max(28px,calc(50% - 420px)) 22px}
  .askp.is-full .composer textarea{font-size:1rem}
  .askp.is-full .askp__foot .chips .chip{font-size:.8rem;padding:6px 12px}

  .fab.is-hint::after{opacity:1;transform:translate(0,-50%)}
  .askp__x{width:30px;height:30px;border-radius:50%;border:0;background:none;color:var(--muted);font-size:1.1rem;cursor:pointer}
  .askp__x:hover{background:var(--bg-soft);color:var(--ink)}
  .askp__log{flex:1;overflow:auto;padding:14px 16px;display:grid;gap:10px;align-content:start}
  .am{max-width:86%;padding:10px 12px;border-radius:12px;font-size:.84rem}
  .am--me{justify-self:end;background:var(--ink);color:#fff;border-bottom-right-radius:4px}
  .am--bot{justify-self:start;background:var(--bg-soft);border-bottom-left-radius:4px}
  .am--miss{background:rgba(217,154,43,.1);border:1px solid rgba(217,154,43,.3)}
  .am .from{display:block;margin-top:6px;font-size:.68rem;font-weight:700;letter-spacing:.05em;text-transform:uppercase;color:var(--muted)}
  .askp__foot{padding:10px 12px;border-top:1px solid var(--line);display:grid;gap:8px}
  /* answers: the asked-for fact first, then the rest */
  .fact{display:grid;gap:6px;margin:2px 0 8px;max-width:440px}
  .fact__row{display:flex;align-items:center;gap:10px;padding:10px 10px 10px 12px;border-radius:12px;background:var(--panel);border:1px solid var(--line)}
  .fact__ic{width:34px;height:34px;border-radius:10px;display:grid;place-items:center;background:rgba(198,60,84,.1);color:#C63C54;flex:none}
  .fact__ic svg,.srcbox__ic svg,.fact__cp svg,.aacts svg{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}
  .fact__v{flex:1;min-width:0}
  .fact__v small{display:block;font-size:.62rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--muted)}
  .fact__v b{display:block;font-family:var(--display);font-size:1.12rem;font-weight:700;letter-spacing:-.01em;overflow-wrap:anywhere}
  .fact__go{height:30px;padding:0 12px;border-radius:999px;background:var(--ink);color:#fff!important;font-size:.76rem;font-weight:700;display:inline-flex;align-items:center;text-decoration:none}
  .fact__go:hover{text-decoration:none;box-shadow:0 8px 16px -10px rgba(36,26,20,.8)}
  .fact__cp{width:30px;height:30px;border-radius:9px;border:1px solid var(--line-2);background:var(--panel);color:var(--muted);display:grid;place-items:center;cursor:pointer}
  .fact__cp:hover{color:var(--ink)}
  .more{margin-top:4px;font-size:.92em}
  .more summary{cursor:pointer;color:var(--muted);font-size:.78rem;font-weight:700;list-style-position:inside}
  .more .md{margin-top:6px}
  .md a,.am a,.msg a{color:#A82E45;font-weight:600}
  .srcbox{display:flex;align-items:center;gap:10px;margin-top:10px;padding:8px 10px;border-radius:10px;background:rgba(63,143,95,.07);border:1px solid rgba(63,143,95,.18)}
  .srcbox__ic{width:26px;height:26px;border-radius:8px;display:grid;place-items:center;background:rgba(63,143,95,.14);color:var(--success);flex:none}
  .srcbox small{display:block;font-size:.6rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--success)}
  .srcbox b{display:block;font-size:.8rem;font-weight:600}
  .srcbox .srcs{display:flex;flex-wrap:wrap;gap:5px;margin-top:5px}
  .srcbox .src{font-size:.7rem;height:auto;padding:2px 7px}
  .aacts{display:flex;gap:4px;margin-top:8px}
  .aacts button{display:inline-flex;align-items:center;gap:5px;height:26px;padding:0 8px;border-radius:8px;border:0;background:none;color:var(--muted);font:inherit;font-size:.72rem;font-weight:600;cursor:pointer}
  .aacts button:hover{background:var(--panel);color:var(--ink)}
  .aacts button.is-on{color:#C63C54;background:rgba(198,60,84,.1)}
  .aacts .down svg{transform:rotate(180deg)}
  .composer{display:block;border:1px solid var(--line-2);border-radius:18px;background:var(--panel);padding:12px 12px 10px 16px;box-shadow:0 8px 24px -20px rgba(36,26,20,.5);transition:border-color .15s ease,box-shadow .15s ease}
  .composer:focus-within{border-color:rgba(198,60,84,.55);box-shadow:0 0 0 3px rgba(198,60,84,.12)}
  .composer textarea{display:block;width:100%;border:0;outline:0;resize:none;background:none;font:inherit;font-size:.95rem;line-height:1.45;color:var(--ink);min-height:24px;max-height:160px;padding:2px 0}
  .composer textarea::placeholder{color:var(--muted);opacity:.8}
  .composer__bar{display:flex;align-items:center;gap:6px;margin-top:8px}
  .composer__bar .spacer{flex:1}
  .composer__tools{display:flex;gap:4px}
  .composer .clip{width:34px;height:34px;border:0;border-radius:10px;background:none}
  .composer .clip svg{width:19px;height:19px;stroke-width:1.9}
  .send{width:36px;height:36px;border-radius:50%;border:0;background:var(--ink);color:#fff;display:grid;place-items:center;cursor:pointer;transition:background-color .15s ease,transform .15s ease}
  .send svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}
  .send:hover:not([disabled]){transform:translateY(-1px)}
  .send[disabled]{background:#B9B3AF;cursor:default}
  :root[data-theme="dark"] .send{background:#F7F8F8;color:#08090A}
  :root[data-theme="dark"] .send[disabled]{background:#3A3C42;color:#1C1D1F}
  .cdoc__f img{width:28px;height:28px;border-radius:6px;object-fit:cover;flex:none}
  .clip{flex:none;width:40px;height:40px;border-radius:11px;border:1px solid var(--line-2);background:var(--panel);display:grid;place-items:center;cursor:pointer;color:var(--muted)}
  .clip:hover{color:var(--ink);border-color:rgba(36,26,20,.3);background:var(--bg-soft)}
  .clip svg{width:17px;height:17px;fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}
  .cdoc{display:flex;align-items:center;gap:8px;padding:8px 8px 8px 12px;border-radius:12px;border:1px solid rgba(198,60,84,.3);background:rgba(198,60,84,.05)}
  .cdoc[hidden]{display:none}
  .cdoc__f{display:flex;align-items:center;gap:8px;flex:1;min-width:0;font-size:.82rem}
  .cdoc__f svg{width:15px;height:15px;fill:none;stroke:#C63C54;stroke-width:1.9;flex:none}
  .cdoc__f b{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
  .cdoc__f em{font-style:normal;color:var(--muted);white-space:nowrap}
  .cdoc button{border:0;background:none;width:26px;height:26px;border-radius:8px;color:var(--muted);cursor:pointer;font-size:1rem}
  .cdoc button:hover{background:var(--panel);color:var(--ink)}
  .is-drop:not(.askp){position:relative}
  .is-drop::before{content:"";position:absolute;inset:0;z-index:6;border-radius:inherit;background:rgba(255,241,236,.82);-webkit-backdrop-filter:blur(3px);backdrop-filter:blur(3px);pointer-events:none;animation:fadeIn .15s ease}
  .is-drop::after{content:"Drop to ask about it";white-space:pre;position:absolute;inset:14px;z-index:7;border:2px dashed rgba(198,60,84,.7);border-radius:18px;display:flex;flex-direction:column;align-items:center;justify-content:center;padding-top:70px;text-align:center;font-family:var(--display);font-weight:700;font-size:1.05rem;line-height:1.8;color:#A82E45;pointer-events:none;
    background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23E85D75' stroke-width='1.7' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M12 16V4M7 9l5-5 5 5'/%3E%3Cpath d='M4 16v3a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-3'/%3E%3C/svg%3E") center calc(50% - 34px)/44px 44px no-repeat;animation:dropPulse 1.4s ease-in-out infinite}
  @keyframes dropPulse{50%{border-color:rgba(198,60,84,.35)}}
  .is-drop::before{background:rgba(255,241,236,.9)}
  .is-drop .askp__foot::after{content:"Images, PDF, DOCX, Markdown or TXT";position:absolute;left:0;right:0;top:calc(50% + 12px);z-index:8;text-align:center;font-size:.8rem;font-weight:500;color:var(--muted);pointer-events:none}
  :root[data-theme="dark"] .is-drop::before{background:rgba(15,16,17,.85)}
  /* attachment card above the box */
  .cdoc--img{align-items:center;gap:12px;padding:8px 12px 8px 8px}
  .cdoc__shot{position:relative;flex:none;width:64px;height:64px;border-radius:10px;overflow:visible;background:var(--bg-soft);border:1px solid var(--line)}
  .cdoc__shot img{width:100%;height:100%;object-fit:cover;border-radius:10px;display:block}
  .cdoc__ph{display:grid;place-items:center;width:100%;height:100%}
  .cdoc__ph svg{width:20px;height:20px;fill:none;stroke:var(--muted);stroke-width:1.8}
  .cdoc--img .cdoc__x{position:absolute;top:-8px;right:-8px;width:22px!important;height:22px!important;border-radius:50%!important;background:var(--ink)!important;color:#fff!important;font-size:.85rem!important;line-height:1;display:grid;place-items:center;box-shadow:0 4px 10px -4px rgba(36,26,20,.6)}
  .cdoc--img .cdoc__x:hover{background:#A82E45!important}
  .cdoc__meta{display:flex;flex-direction:column;min-width:0;font-size:.82rem}
  .cdoc__meta b{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
  .cdoc__meta em{font-style:normal;color:var(--muted);font-size:.74rem}
  .cdoc:not(.cdoc--img) .cdoc__x{width:26px;height:26px;border-radius:8px}
  /* what you shared, in the conversation */
  .shot{margin:0;display:grid;gap:6px}
  .shot img{display:block;max-width:220px;max-height:160px;border-radius:10px;object-fit:cover;border:1px solid rgba(255,255,255,.2)}
  .shot figcaption{font-size:.74rem;opacity:.75}
  .am--me:has(.shot),.msg--me:has(.shot){padding:6px}
  .am--me:has(.shot) figcaption,.msg--me:has(.shot) figcaption{padding:0 6px 4px}
  .filemsg{display:inline-flex;align-items:center;gap:8px}
  .filemsg svg{width:14px;height:14px;fill:none;stroke:currentColor;stroke-width:1.9}
  .askp__foot form:not(.composer){display:flex;gap:8px}
  .askp__foot .chips .chip{font-size:.74rem;padding:4px 10px}

  /* ---------- Ask lojo, refined ---------- */
  .fab::after{content:"Ask lojo  ⌘K"!important;white-space:pre}
  .askp__head{gap:12px;padding:14px 14px 14px 16px}
  .askp__head .agico{width:36px;height:36px}
  .askp__mascot{--size:40px;flex:none;margin:-4px 0}
  .askp.is-full .askp__mascot{--size:52px}
  .arow2__m{--size:30px;flex:none}
  .askp.is-full .arow2__m,.askp.is-page .arow2__m{--size:34px}
  .askp__id{min-width:0}
  .askp__id b{display:block;font-family:var(--display);font-size:1rem;font-weight:700;letter-spacing:-.01em}
  .askp__id > span{display:flex!important;align-items:center;gap:6px;font-size:.74rem;color:var(--muted);white-space:nowrap}
  .askp__id .live{width:7px;height:7px;border-radius:50%;background:var(--success);box-shadow:0 0 0 3px rgba(63,143,95,.16)}
  .askp__head .spacer{flex:1}
  .hbtn{width:34px;height:34px;border-radius:10px;border:1px solid transparent;background:none;color:var(--muted);display:grid;place-items:center;cursor:pointer;flex:none;transition:background-color .15s ease,color .15s ease,border-color .15s ease}
  .hbtn:hover{background:var(--bg-soft);color:var(--ink)}
  .hbtn svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
  .askp.show-hist #askHistBtn{background:var(--bg-soft);color:var(--ink)}
  .askp.is-full #askHistBtn{display:none}
  .askp__body{position:relative}
  .askp.show-hist:not(.is-full):not(.is-page) .askp__hist{display:flex;flex-direction:column;gap:10px;position:absolute;inset:0;z-index:4;padding:14px 12px;background:var(--panel);overflow:auto;animation:fadeIn .15s ease}
  .askp__log{padding:18px 16px 8px;gap:18px}
  /* messages: you in a bubble, lojo as plain text beside its avatar */
  .am{font-size:.88rem;line-height:1.55}
  .am--me{padding:10px 14px;border-radius:16px 16px 4px 16px;max-width:82%}
  .arow2{align-items:flex-start;max-width:100%;gap:10px;width:100%}
  .arow2 .agico{width:28px;height:28px;margin-top:1px}
  .am--bot{background:none!important;padding:3px 0 0;border-radius:0;flex:1;min-width:0;max-width:100%}
  .am--bot.am--miss{border:0}
  .am--bot > .md:first-child p:first-child{margin-top:0}
  .is-typing .am{display:flex;align-items:center;gap:10px;color:var(--muted);font-size:.82rem;padding-top:6px}
  .dots{display:inline-flex;gap:4px}
  .dots i{width:6px;height:6px;border-radius:50%;background:var(--rose);opacity:.35;animation:dot 1s ease-in-out infinite}
  .dots i:nth-child(2){animation-delay:.15s}.dots i:nth-child(3){animation-delay:.3s}
  @keyframes dot{40%{opacity:1;transform:translateY(-3px)}}
  .miss{padding:14px 16px;border-radius:14px;border:1px solid rgba(217,154,43,.35);background:rgba(217,154,43,.07)}
  .miss b{display:block;font-size:.9rem}
  .miss p{margin:4px 0 0;color:var(--muted);font-size:.84rem}
  .miss__acts{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px}
  .miss__acts .btn[disabled]{opacity:1;color:var(--success);border-color:rgba(63,143,95,.35)}
  /* welcome */
  .aw{display:grid;justify-items:center;text-align:center;gap:10px;padding:18px 6px 6px;max-width:520px;margin:0 auto;width:100%}
  .aw__ava{width:52px;height:52px;display:block}
  .aw__ava svg{width:100%;height:100%;border-radius:24%;box-shadow:0 12px 24px -14px rgba(198,60,84,.8)}
  .aw h3{margin:6px 0 0;font-family:var(--display);font-weight:700;font-size:1.3rem;letter-spacing:-.01em}
  .aw p{margin:0;color:var(--muted);font-size:.86rem;line-height:1.55}
  .aw__list{display:grid;gap:8px;width:100%;margin-top:10px}
  .aw__q{display:grid;grid-template-columns:28px 1fr auto;gap:10px;align-items:center;width:100%;text-align:left;padding:11px 12px;border-radius:12px;border:1px solid var(--line);background:var(--panel);font:inherit;font-size:.86rem;color:var(--ink);cursor:pointer;transition:border-color .15s ease,box-shadow .15s ease,transform .15s ease}
  .aw__q:hover{border-color:rgba(198,60,84,.4);box-shadow:0 10px 20px -16px rgba(198,60,84,.8);transform:translateY(-1px)}
  .aw__qi{width:28px;height:28px;border-radius:8px;display:grid;place-items:center;background:rgba(198,60,84,.08);color:#C63C54;font-weight:800;font-size:.8rem}
  .aw__q em{font-style:normal;color:var(--muted);transition:transform .15s ease}
  .aw__q:hover em{transform:translateX(3px);color:#C63C54}
  .aw__tip{display:flex;align-items:center;gap:8px;margin-top:6px;font-size:.76rem;color:var(--muted)}
  .aw__tip svg{width:14px;height:14px;fill:none;stroke:currentColor;stroke-width:1.9}
  .aw__link{font-size:.76rem;font-weight:600;color:#A82E45}
  /* answers */
  .aacts{align-items:center;flex-wrap:wrap;margin-top:6px}
  .aacts button.is-done{color:var(--success)}
  .aacts .fb{font-size:.74rem;color:var(--muted);display:inline-flex;align-items:center;gap:6px;flex-wrap:wrap;margin-left:4px}
  .aacts .fb .why{font-weight:600}
  .aacts .whyb{height:24px!important;padding:0 9px!important;border-radius:999px!important;border:1px solid var(--line-2)!important;font-size:.72rem!important}
  .aacts .whyb:hover{border-color:var(--rose)!important;color:#A82E45!important}
  .related{display:grid;gap:6px;margin-top:12px;padding-top:12px;border-top:1px dashed var(--line-2)}
  .related small{font-size:.62rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--muted)}
  .rel{display:flex;align-items:center;justify-content:space-between;gap:10px;text-align:left;padding:8px 10px;border-radius:10px;border:1px solid var(--line);background:var(--panel);font:inherit;font-size:.8rem;color:var(--ink);cursor:pointer}
  .rel span{color:var(--muted)}
  .rel:hover{border-color:rgba(198,60,84,.4)}
  .rel:hover span{color:#C63C54}
  /* answers, quieter: compact fact rows, one-line source, actions on hover */
  .fact__row{gap:10px;padding:8px 8px 8px 10px;border-radius:10px}
  .fact__ic{width:28px;height:28px;border-radius:8px}
  .fact__ic svg{width:14px;height:14px}
  .fact__v small{font-size:.6rem;letter-spacing:.1em}
  .fact__v b{font-family:var(--body);font-size:.95rem;font-weight:700;letter-spacing:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  .fact__go,.fact__cp{width:30px;height:30px;padding:0;border-radius:8px;border:1px solid var(--line-2);background:var(--panel)!important;color:var(--muted)!important;display:grid;place-items:center;box-shadow:none!important}
  .fact__go svg,.fact__cp svg{width:15px;height:15px;fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}
  .fact__go:hover,.fact__cp:hover{color:var(--ink)!important;border-color:rgba(36,26,20,.3)}
  .more summary{font-size:.74rem}
  .srcbox{display:flex;align-items:center;flex-wrap:wrap;gap:6px 8px;margin-top:10px;padding:0;border:0;background:none}
  .srcbox__ic{width:18px;height:18px;border-radius:50%;background:rgba(63,143,95,.14)}
  .srcbox__ic svg{width:11px;height:11px}
  .srcbox__t{font-size:.74rem;font-weight:600;color:var(--success)}
  .srcbox.is-doc .srcbox__ic{background:rgba(62,111,166,.12);color:var(--info)}
  .srcbox.is-doc .srcbox__t{color:var(--info)}
  .srcbox__t em{font-style:normal;font-weight:500;color:var(--muted)}
  .srcbox .srcs{display:flex;gap:5px;margin:0}
  .srcbox .src{font-size:.7rem;padding:2px 7px;border-radius:6px}
  .aacts{opacity:0;transition:opacity .15s ease;min-height:26px}
  .arow2:hover .aacts,.aacts:focus-within,.aacts:has(.is-on),.aacts:has(.is-done),.fact__go:focus-visible{opacity:1}
  .fact__go,.fact__cp{opacity:0;transition:opacity .15s ease}
  .fact__row:hover .fact__go,.fact__row:hover .fact__cp,.fact__row:focus-within .fact__go,.fact__row:focus-within .fact__cp{opacity:1}
  @media (hover:none){.aacts,.fact__go,.fact__cp{opacity:1}}
  .related{display:flex;flex-wrap:wrap;align-items:center;gap:6px;border-top:0;padding-top:0;margin-top:10px}
  .related small{margin-right:4px}
  .rel{display:inline-flex;width:auto;padding:5px 10px;border-radius:999px;font-size:.76rem;color:var(--muted)}
  .rel:hover{color:var(--ink)}
  .askp.is-full #askX{width:40px;height:40px;border:1px solid var(--line-2);border-radius:12px;color:var(--ink)}
  .askp.is-full #askX svg{width:20px;height:20px}
  .askp.is-full #askFull{display:none}
  .askp.is-full .askp__head{padding:14px 24px}
  /* composer note */
  .askp__foot{padding:10px 14px 12px}
  .askp__foot .chips:empty{display:none}
  .askp__note{display:flex;align-items:center;justify-content:center;gap:6px;margin:0;font-size:.7rem;color:var(--muted)}
  .askp__note svg{width:12px;height:12px;fill:none;stroke:currentColor;stroke-width:2}
  /* full screen and the Ask lojo page share the roomy layout */
  .askp.is-full .aw,.askp.is-page .aw{padding-top:3vh}
  .askp.is-full .am,.askp.is-page .am{font-size:.95rem}
  .askp.is-full .am--me,.askp.is-page .am--me{padding:12px 16px}
  .askp.is-full .arow2 .agico,.askp.is-page .arow2 .agico{width:32px;height:32px}
  .askhost{height:calc(100vh - 196px);min-height:480px}
  .wrap:has(.askhost){max-width:none;padding-bottom:24px}
  .askp.is-page{position:relative;inset:auto;top:auto;right:auto;bottom:auto;width:100%;height:100%;z-index:1;animation:none;border-radius:20px;box-shadow:0 16px 30px -28px rgba(36,26,20,.3)}
  .askp.is-page .askp__head{display:none}
  .askp.is-page .askp__hist{display:flex;flex-direction:column;gap:10px;width:260px;flex:none;padding:16px 12px;border-right:1px solid var(--line);background:var(--bg-soft);overflow:auto}
  .askp.is-page .askp__log{padding:28px max(28px,calc(50% - 400px));gap:20px}
  .askp.is-page .askp__foot{padding:14px max(28px,calc(50% - 410px)) 16px}
  @media (max-width:900px){.askp.is-page .askp__hist{display:none}}

  /* Ask lojo as a push drawer: docks on the right and the page makes room */
  .askp:not(.is-full):not(.is-page){top:0;bottom:0;right:0;height:auto;width:432px;border-radius:0;border-top:0;border-bottom:0;border-right:0;box-shadow:-16px 0 40px -30px rgba(36,26,20,.45);transform-origin:right center;animation:drawerIn .25s cubic-bezier(.2,.8,.2,1)}
  @keyframes drawerIn{from{opacity:0;transform:translateX(24px)}}
  .main{transition:margin .3s cubic-bezier(.2,.8,.2,1)}
  body.ask-open .main{margin-right:432px}
  body.ask-open .fab{opacity:0;pointer-events:none;transform:scale(.8)}
  @media (max-width:1100px){body.ask-open .main{margin-right:0}.askp:not(.is-full):not(.is-page){width:min(420px,calc(100vw - 24px))}}

  /* guided tour */
  .tour-veil{position:fixed;inset:0;z-index:90}
  body.touring .fab::after{display:none!important}
  .tour-veil.is-dim{background:rgba(36,26,20,.45)}
  .tour-spot{position:fixed;z-index:91;pointer-events:none;box-shadow:0 0 0 9999px rgba(36,26,20,.45),0 0 0 3px rgba(255,255,255,.9),0 0 0 7px rgba(198,60,84,.55);transition:left .3s ease,top .3s ease,width .3s ease,height .3s ease,opacity .2s ease}
  .tour-card{position:fixed;z-index:92;width:min(340px,calc(100vw - 24px));padding:18px 18px 14px;border-radius:16px;background:var(--panel);box-shadow:0 30px 70px -24px rgba(36,26,20,.55);color:var(--ink);transition:left .3s ease,top .3s ease;animation:fadeIn .2s ease}
  .tour-card.is-center{left:50%!important;top:50%!important;transform:translate(-50%,-50%);width:min(440px,calc(100vw - 24px));padding:24px 24px 16px}
  .tour-card__top{display:flex;align-items:center;gap:8px;margin-bottom:8px}
  .tour-k{font-size:.62rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--rose)}
  .tour-n{margin-left:auto;font-size:.7rem;color:var(--muted)}
  .tour-card h3{margin:0 0 6px;font-family:var(--display);font-weight:700;font-size:1.1rem;letter-spacing:-.01em}
  .tour-card.is-center h3{font-size:1.35rem}
  .tour-card p{margin:0;font-size:.86rem;line-height:1.55;color:var(--muted)}
  .tour-card p b{color:var(--ink)}
  .tour-loop{display:flex;align-items:center;flex-wrap:wrap;gap:6px;margin-top:12px}
  .tour-loop span{display:inline-flex;align-items:center;height:26px;padding:0 10px;border-radius:999px;background:var(--bg-soft);font-size:.74rem;font-weight:600;color:var(--ink)}
  .tour-loop span.you{background:rgba(198,60,84,.1);color:#A82E45}
  .tour-loop em{font-style:normal;color:var(--muted);font-size:.8rem}
  .tour-dots{display:flex;gap:5px;margin:14px 0 12px}
  .tour-dots i{width:6px;height:6px;border-radius:50%;background:var(--line-2)}
  .tour-dots i.on{width:18px;border-radius:4px;background:var(--rose)}
  .tour-acts{display:flex;align-items:center;gap:6px}
  .tour-acts .spacer{flex:1}
  @media (prefers-reduced-motion:reduce){.tour-spot,.tour-card{transition:none}}

  /* ---------- phone: sidebar becomes a drawer ---------- */
  .mnav{display:none;position:fixed;top:14px;left:12px;z-index:35;width:40px;height:40px;border-radius:12px;border:1px solid var(--line-2);background:var(--panel);color:var(--ink);place-items:center;cursor:pointer;box-shadow:0 8px 20px -14px rgba(36,26,20,.5)}
  .mnav svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round}
  .mscrim{display:none}
  .mbrand{display:none}
  @media (max-width:760px){
    body,body.is-collapsed{--side:0px}
    .mnav{display:grid}
    .side,body.is-collapsed .side{width:272px;transform:translateX(-120%);transition:transform .3s cubic-bezier(.2,.8,.2,1)}
    body.is-collapsed .side__who,body.is-collapsed .nav-item .lbl,body.is-collapsed .nav-item .count{display:revert}
    body.is-collapsed .side__chev{display:block}
    body.is-collapsed .nav-item{justify-content:flex-start;padding:0 12px}
    body.nav-open .side{transform:none}
    body.nav-open .mnav{left:296px;transition:left .3s cubic-bezier(.2,.8,.2,1)}
    body::before{content:"";position:fixed;top:0;left:0;right:0;height:60px;z-index:34;background:var(--panel);border-bottom:1px solid var(--line)}
    body.nav-open::before{z-index:28}
    .mnav{top:10px;left:12px;box-shadow:none}
    .mbrand{display:flex;align-items:center;gap:7px;position:fixed;top:0;left:62px;height:60px;z-index:35;color:var(--ink);text-decoration:none}
    .mbrand img{width:26px;height:26px}
    .mbrand b{font-family:var(--display);font-weight:800;font-size:1.15rem;letter-spacing:-.02em}
    .mbrand i{color:#E45A72;font-style:normal}
    body.nav-open .mbrand{z-index:28}
    .main{padding-top:60px}
    body.nav-open .mscrim{display:block;position:fixed;inset:0;z-index:29;background:rgba(20,14,10,.35)}
    .side__collapse{display:none}
    .main{margin-left:0}
    .wrap{padding:16px 14px 80px}
    .head{margin:-16px -14px 18px;padding:14px 14px 14px;min-height:0}
    .wrap > .head,.wrap > * > .head{position:relative!important;top:auto!important}
    /* full-bleed sections bleed by the phone gutter (14px), not the desktop one (36px) */
    .utabs,.wrap2,.kb,.klib__h,.flow,#sopTable,.snav{margin-left:-14px!important;margin-right:-14px!important;max-width:none}
    .utabs,.snav{padding-left:14px!important;padding-right:14px!important}
    .head h1,.hello h1{font-size:1.3rem}
    .hello img{display:none}
    .head p{font-size:.84rem}
    .mini{width:100%;justify-content:flex-start}
    .sec{padding:16px 14px;border-radius:16px}
    .tiles,.stats,.kpis,.adds{grid-template-columns:1fr 1fr!important}
    .tile{min-height:140px;padding:16px 12px}
    .tile__val{font-size:1.7rem}
    .vs{grid-template-columns:1fr}
    .vs .x{justify-self:center}
    .next__main{padding:18px 16px}
    .next__main h2{font-size:1.25rem}
    .checks a{margin-left:0}
    .card > table{display:block;overflow-x:auto;white-space:nowrap}
    .doc > *,.cols > *,.card,.sec,.tiles > *{min-width:0}
    .doc table td:last-child{white-space:nowrap}
    .draft{flex-wrap:wrap}
    .meter{min-width:0;width:100%}
    .rv{grid-template-columns:1fr}
    .list{position:static;max-height:none}
    .detail{padding:18px 16px}
    .acts .spacer,.acts .sub{display:none}
    .chat{height:calc(100vh - 210px)}
    .msg{max-width:92%}
    .bar .text,.add{max-width:none}
    .card__head,.card__body{padding-inline:14px}
    .fab{right:14px;bottom:14px}
    /* phones: Ask lojo takes the whole screen, so there's nothing to expand */
    .askp,.askp.is-full{inset:0!important;width:auto!important;height:auto!important;border-radius:0!important;border:0!important}
    .askp__head{gap:6px;padding:10px 10px 10px 14px}
    .askp__head .hbtn{width:38px;height:38px}
    #askFull{display:none!important}
    body.ask-open .fab{display:none!important}
    .toast{left:50%}
  }
  @media (max-width:520px){.pop.npop{width:calc(100vw - 24px)}}
  @media (max-width:440px){.tiles,.stats,.kpis,.adds{grid-template-columns:1fr!important}}

  /* ---------- account menu: workspaces (G21, G23) ---------- */
  .pop{width:270px}
  .ws-h{display:flex;align-items:center;justify-content:space-between;padding:8px 10px 4px;font-size:.66rem;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--muted)}
  .ws-add{width:24px;height:24px;border-radius:7px;border:1px solid var(--line-2);background:var(--panel);color:var(--ink);font-size:1rem;line-height:1;cursor:pointer;display:grid;place-items:center}
  .ws-add:hover{border-color:var(--rose);color:#A82E45}
  .ws-h em{font-style:normal;margin-left:6px;padding:1px 7px;border-radius:999px;background:var(--bg-soft);color:var(--muted);letter-spacing:0}
  /* long lists: capped height, fades top and bottom, and a hint, so it's clear the list scrolls */
  .ws-find{padding:2px 8px 6px}
  .ws-find input{width:100%;height:30px;border-radius:9px;border:1px solid var(--line-2);background:var(--panel);padding:0 10px;font-size:.8rem;color:var(--ink)}
  .ws-find input:focus{outline:none;border-color:var(--rose)}
  .ws-wrap{position:relative}
  .ws-wrap::before,.ws-wrap::after{content:"";position:absolute;left:0;right:6px;height:22px;pointer-events:none;opacity:0;transition:opacity .15s ease;z-index:1}
  .ws-wrap::before{top:0;background:linear-gradient(var(--panel),transparent)}
  .ws-wrap::after{bottom:0;background:linear-gradient(transparent,var(--panel))}
  .ws-wrap.can-up::before,.ws-wrap.can-down::after{opacity:1}
  .ws-list{list-style:none;margin:0;padding:0;max-height:222px;overflow-y:auto;overscroll-behavior:contain;scrollbar-width:thin;scrollbar-color:var(--line-2) transparent}
  .ws-list::-webkit-scrollbar{width:6px}
  .ws-list::-webkit-scrollbar-thumb{background:var(--line-2);border-radius:6px}
  .ws-more{display:flex;align-items:center;justify-content:center;gap:6px;width:100%;margin:2px 0 0;padding:5px 8px;border:0;border-radius:8px;background:none;font:inherit;font-size:.74rem;font-weight:600;color:var(--muted);cursor:pointer}
  .ws-more:hover{background:var(--bg-soft);color:var(--ink)}
  .ws-more svg{width:12px;height:12px;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}
  .ws-none{padding:10px;font-size:.8rem;color:var(--muted)}
  .ws-item{display:flex;align-items:center;gap:10px;padding:7px 8px 7px 10px;border-radius:9px;font-size:.86rem}
  .ws-item:hover{background:var(--bg-soft)}
  .ws-item .ws-dot{width:26px;height:26px;border-radius:8px;flex:none;display:grid;place-items:center;font-size:.66rem;font-weight:800;color:#A82E45;background:#FCE4E9}
  .ws-item .ws-n{flex:1;min-width:0;padding:0;border:0;background:none;font:inherit;color:inherit;text-align:left;cursor:pointer}
  .ws-item .ws-n[aria-current]{cursor:default}
  .ws-item .ws-n:focus-visible{outline:2px solid var(--ink);outline-offset:2px;border-radius:4px}
  .ws-item .ws-n b{display:block;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  .ws-item .ws-n span{display:block;font-size:.72rem;color:var(--muted)}
  .ws-item .ws-cur{font-size:.72rem;color:var(--success);font-weight:700}
  .ws-del{width:28px;height:28px;border:0;border-radius:8px;background:none;color:var(--muted);cursor:pointer;display:grid;place-items:center;opacity:0;transition:opacity .15s ease}
  .ws-item:hover .ws-del,.ws-del:focus-visible{opacity:1}
  .ws-del:hover{background:rgba(198,69,69,.1);color:var(--error)}
  .ws-del svg{width:15px;height:15px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
  .ws-new{display:flex;flex-wrap:wrap;gap:6px;padding:4px 8px 8px}
  .ws-new.is-dup input{border-color:var(--warning);box-shadow:0 0 0 3px rgba(217,154,43,.14)}
  .ws-warn{flex-basis:100%;margin:2px 0 0;padding:8px 10px;border-radius:9px;background:rgba(217,154,43,.1);color:#8A6212;font-size:.76rem;line-height:1.4}
  .ws-warn b{font-weight:700}
  .ws-warn button{display:inline;margin:4px 0 0;padding:0;border:0;background:none;font:inherit;font-weight:700;color:#8A6212;text-decoration:underline;cursor:pointer}
  :root[data-theme="dark"] .ws-warn,:root[data-theme="dark"] .ws-warn button{color:#E3C27A}
  .ws-new input{flex:1;min-width:0;height:32px;border-radius:9px;border:1px solid var(--line-2);background:var(--panel);padding:0 10px;font-size:.84rem;color:var(--ink)}
  .ws-new input:focus{outline:none;border-color:var(--rose)}
  .ws-new .btn{height:32px;padding:0 12px;font-size:.78rem}
  .pop__sep{height:1px;background:var(--line);margin:6px 4px}
  /* profile menu: compact, 13px rows */
  #mePop{width:216px;padding:4px;border-radius:12px}
  #mePop .pop__h{padding:7px 10px 5px;font-size:12px;line-height:1.3;color:var(--muted);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
  #mePop .pop__row{display:flex;align-items:center;height:30px;padding:0 10px;border-radius:7px;font-size:13px;font-weight:400;line-height:1}
  #mePop .pop__sep{margin:4px 6px}
  #mePop .ws-h{padding:7px 10px 3px;font-size:10.5px;letter-spacing:.08em}
  #mePop .pop__theme{padding-top:0;padding-bottom:0}
  .side #mePop .pop__theme .theme-toggle{width:44px;height:22px;padding:0 5px;margin:0 0 0 auto}
  .side #mePop .theme-toggle::before{top:2px;left:2px;width:16px;height:16px}
  .side #mePop .theme-toggle svg{width:11px;height:11px}
  :root[data-theme="dark"] .side #mePop .theme-toggle::before{transform:translateX(22px)}
  .dlg{border:0;padding:0;border-radius:18px;width:min(460px,calc(100vw - 32px));box-shadow:0 40px 90px -30px rgba(36,26,20,.5);background:var(--panel);color:var(--ink)}
  .dlg::backdrop{background:rgba(36,26,20,.35)}
  .dlg__b{padding:24px}
  .dlg h3{font-family:var(--display);font-weight:700;font-size:1.2rem;margin:0 0 8px}
  .dlg p{margin:0 0 14px;color:var(--muted);font-size:.88rem}
  .dlg label{display:block;font-size:.82rem;font-weight:600;margin-bottom:6px}
  .dlg label code{font-family:ui-monospace,Menlo,monospace;background:var(--bg-soft);padding:1px 6px;border-radius:6px;font-size:.8rem}
  .dlg__f{display:flex;gap:10px;justify-content:flex-end;padding:14px 24px;border-top:1px solid var(--line);background:var(--bg-soft);border-radius:0 0 18px 18px}
  .dlg .warn{display:flex;gap:10px;padding:10px 12px;border-radius:10px;background:rgba(198,69,69,.07);color:var(--error);font-size:.82rem;margin-bottom:14px}
  /* ---------- error toast (G13) ---------- */
  .toast{display:flex;align-items:center;gap:12px}
  .toast.is-err{background:#FFF1F1;color:#8E1F1F;border:1px solid rgba(198,69,69,.35);pointer-events:auto}
  .toast.is-err::before{content:"!";width:20px;height:20px;border-radius:50%;background:var(--error);color:#fff;font-size:.72rem;font-weight:800;display:grid;place-items:center;flex:none}
  .toast button{border:0;background:none;color:inherit;font-weight:700;text-decoration:underline;cursor:pointer;padding:0;font-size:.86rem}
  .toast.show:has(.toast__undo){pointer-events:auto}
  .toast .toast__undo{padding:4px 10px;border-radius:999px;background:rgba(255,255,255,.14);text-decoration:none}
  .toast .toast__undo:hover{background:rgba(255,255,255,.24)}
  :root[data-theme="dark"] .toast.is-err{background:#3A1A1A;color:#FFB4B4}
  /* ---------- connection badge (G18) ---------- */
  /* support mode: a super admin inside a company workspace */
  .imp{position:sticky;top:0;z-index:30;display:flex;align-items:center;gap:12px;flex-wrap:wrap;padding:10px 16px 10px 18px;margin:12px 12px 0 0;border:1px solid rgba(201,162,74,.45);border-radius:14px;background:var(--amber-soft);color:#5E4310;font-size:.85rem}
  .imp svg{width:18px;height:18px;flex:none;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
  .imp > span{flex:1;min-width:220px}
  .imp b{font-weight:700}
  .imp em{font-style:normal;opacity:.8}
  .imp button{height:32px;padding:0 14px;border:0;border-radius:999px;background:#5E4310;color:#fff;font:700 .8rem var(--body);cursor:pointer;white-space:nowrap}
  .imp button:hover{background:#463209}
  body.is-support .head{top:66px}
  :root[data-theme="dark"] .imp{background:rgba(201,162,74,.14);border-color:rgba(201,162,74,.4);color:#EBD39A}
  :root[data-theme="dark"] .imp button{background:#EBD39A;color:#2A1F08}
  .conn{position:fixed;top:12px;left:50%;transform:translate(-50%,-140%);z-index:70;display:flex;align-items:center;gap:8px;height:30px;padding:0 14px;border-radius:999px;font-size:.78rem;font-weight:600;background:var(--panel);border:1px solid var(--line-2);box-shadow:0 10px 24px -14px rgba(36,26,20,.5);transition:transform .3s cubic-bezier(.2,.8,.2,1)}
  .conn.show{transform:translate(-50%,0)}
  .conn i{width:8px;height:8px;border-radius:50%;background:var(--amber);animation:pulse 1s ease-in-out infinite}
  .conn.is-catch i{background:var(--info)}
  .conn.is-ok i{background:var(--success);animation:none}
  @keyframes pulse{50%{opacity:.35}}
  /* ---------- formatted answers (G30) ---------- */
  .md h3,.md h4{font-family:var(--display);font-weight:700;font-size:1rem;line-height:1.3;margin:0 0 6px}
  .md h4{font-size:.92rem}
  .md p{margin:0 0 8px}
  .md p:last-child,.md ul:last-child,.md ol:last-child{margin-bottom:0}
  .md ul,.md ol{margin:0 0 8px;padding-left:20px;display:grid;gap:3px}
  .md strong{font-weight:700}
  :focus-visible{outline:2px solid var(--rose);outline-offset:2px}
  @media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}

  /* switches: the lojo switch from the design system (design-system/.../forms.css .lojo-toggle).
     Off: outlined grey track, small grey dot. On: plum to rose track, white cloud knob with a smile. Halo on hover and focus. */
  button.sw[role="switch"],button.tgl[role="switch"]{position:relative;isolation:isolate;box-sizing:border-box;width:42px;height:24px;flex:none;padding:0;border-radius:999px;background:var(--color-bg-surface,#fff);border:2px solid #A9A4A1;overflow:visible;cursor:pointer;transition:background .25s,border-color .25s}
  button.sw[role="switch"]::before,button.tgl[role="switch"]::before{content:"";position:absolute;top:50%;left:10px;width:34px;height:34px;margin:-17px 0 0 -17px;border-radius:50%;background:rgba(0,0,0,.09);opacity:0;transform:scale(.6);transition:opacity .2s,transform .25s cubic-bezier(.3,1.3,.5,1),left .25s cubic-bezier(.3,1.3,.5,1);z-index:-1;pointer-events:none}
  button.sw[role="switch"]:hover:not(:disabled)::before,button.tgl[role="switch"]:hover:not(:disabled)::before,button.sw[role="switch"]:focus-visible::before,button.tgl[role="switch"]:focus-visible::before{opacity:1;transform:scale(1)}
  button.sw[role="switch"]::after,button.tgl[role="switch"]::after{content:"";position:absolute;top:4px;left:4px;width:12px;height:12px;border-radius:50%;background:#8F8A87 center/contain no-repeat;box-shadow:none;transform:none;transition:transform .25s cubic-bezier(.3,1.3,.5,1),width .2s,height .2s,top .2s,left .2s,background-color .2s}
  button.sw[role="switch"][aria-checked="true"],button.tgl[role="switch"][aria-checked="true"]{border-color:transparent;background:linear-gradient(90deg,#8E3570,var(--color-bg-brand,#C63C54)) border-box}
  button.sw[role="switch"][aria-checked="true"]::before,button.tgl[role="switch"][aria-checked="true"]::before{left:29px;background:var(--color-bg-brand-soft,#FEE9E6)}
  button.sw[role="switch"][aria-checked="true"]::after,button.tgl[role="switch"][aria-checked="true"]::after{top:1.5px;left:1px;width:20px;height:17px;border-radius:0;background-color:transparent;transform:translateX(18px);background-image:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%27%20viewBox%3D%270%200%2090.71%2073.57%27%3E%3Cpath%20fill%3D%27%23fff%27%20d%3D%27M82.71%2C23.68c.68-6.95-5.04-13.63-11.72-12.94-1.36%2C0-1.49-.96-2.31-3-4.36-9.54-16.35-9.81-23.3-3.27-.95.95-1.5%2C1.09-2.73.13-8.58-6.54-19.89-2.45-22.07%2C7.63-.27%2C1.23-1.09%2C1.64-2.72%2C1.5-7.36-.27-13.63%2C6.68-11.31%2C14.17.81%2C2.59.41%2C3.14-1.77%2C4.77-7.77%2C6.54-5.73%2C16.22%2C3.67%2C21.12%2C2.05.95%2C2.32.82%2C2.87%2C3.41%2C1.49%2C7.63%2C9.4%2C16.08%2C15.53%2C16.35%2C3.27.27%2C5.31-2.05%2C7.36-5.32%2C3.54-5.58%2C8.58-7.35%2C13.62-4.49%2C8.04%2C4.77%2C14.58%2C1.63%2C16.49-5.45.27-1.37.54-1.5%2C1.63-.82%2C7.22%2C5.18%2C15.67.41%2C16.76-7.77.27-2.59-.68-3.95%2C1.5-5.31%2C8.31-4.91%2C8.72-12.94.82-18.39C83.26%2C24.77%2C82.58%2C24.5%2C82.71%2C23.68Z%27%2F%3E%3Cpath%20fill%3D%27%23A8385F%27%20d%3D%27M65.47%2C37.78c-.06-1.26%2C1-2.28%2C1.81-2.52s2.36.26%2C2.75%2C1.66c1.08%2C5.03-2.17%2C10.03-7.13%2C11.79-4.56%2C1.62-9.58-.32-12.37-4.18-.41-.56-.5-.76-.7-1.62-.29-1.92%2C1.06-2.75%2C1.44-2.94s1.57-.79%2C2.84%2C1.18c1.53%2C2.74%2C4.44%2C3.88%2C7.24%2C2.92C63.94%2C43.19%2C65.56%2C40.62%2C65.47%2C37.78Z%27%2F%3E%3C%2Fsvg%3E");filter:drop-shadow(0 1px 1.5px rgba(80,10,30,.35))}
  [dir=rtl] button.sw[role="switch"][aria-checked="true"]::after{transform:translateX(-18px)}
  button.sw[role="switch"]:focus-visible,button.tgl[role="switch"]:focus-visible{outline:none;box-shadow:0 0 0 2px var(--color-bg-surface,#fff),0 0 0 3.5px var(--color-bg-brand,#C63C54)}
  button.sw[role="switch"]:disabled,button.tgl[role="switch"]:disabled{opacity:.45;cursor:default}
"""

ICONS = {
  'activity': '<svg class="i" viewBox="0 0 20 20" fill="none"><path d="M8 5.3335V14.6668M4.00293 9.3335L4 14.6668M16 7.3335V14.6668M11.9985 11.3335V14.6668" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"></path></svg>',
  'loop': '<svg class="i" viewBox="0 0 20 20" fill="none"><path d="M8.31768 3.72148C9.69979 3.35115 11.1655 3.44721 12.4874 3.99478C13.8094 4.54235 14.9137 5.51083 15.6292 6.75C16.3446 7.98917 16.6312 9.42979 16.4444 10.8484C16.2576 12.2671 15.608 13.5844 14.5962 14.5962C13.5844 15.608 12.2671 16.2576 10.8484 16.4444C9.42979 16.6312 7.98917 16.3446 6.75 15.6292C5.51083 14.9137 4.54236 13.8094 3.99478 12.4874C3.44721 11.1655 3.35114 9.6998 3.72148 8.31768" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"></path><path d="M13 10C13 10.394 12.9224 10.7841 12.7716 11.1481C12.6209 11.512 12.3999 11.8427 12.1213 12.1213C11.8427 12.3999 11.512 12.6209 11.1481 12.7716C10.7841 12.9224 10.394 13 10 13C9.60603 13 9.21593 12.9224 8.85195 12.7716C8.48797 12.6209 8.15726 12.3999 7.87868 12.1213C7.6001 11.8427 7.37913 11.512 7.22836 11.1481C7.0776 10.7841 7 10.394 7 10C7 9.60603 7.0776 9.21593 7.22836 8.85195C7.37913 8.48797 7.6001 8.15726 7.87868 7.87868C8.15726 7.6001 8.48797 7.37913 8.85195 7.22836C9.21593 7.0776 9.60603 7 10 7C10.394 7 10.7841 7.0776 11.1481 7.22836C11.512 7.37913 11.8427 7.6001 12.1213 7.87868C12.3999 8.15726 12.6209 8.48797 12.7716 8.85195C12.9224 9.21593 13 9.60603 13 10L13 10Z" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"></path><path d="M7.5 7.5L5 5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"></path></svg>',
  'overview': '<svg class="i" viewBox="0 0 20 20" fill="none"><path d="M3.75 8.94187C3.75 8.03052 4.16427 7.16858 4.87591 6.59927L8.12591 3.99927C9.22157 3.12274 10.7784 3.12274 11.8741 3.99927L15.1241 6.59927C15.8357 7.16858 16.25 8.03052 16.25 8.94187V13C16.25 14.933 14.683 16.5 12.75 16.5H7.25C5.317 16.5 3.75 14.933 3.75 13V8.94187Z" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"></path><path d="M7 12.75H13" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"></path></svg>',
  'documents': '<svg class="i" viewBox="0 0 20 20" fill="none"><path d="M3.25 7.37927C3.25 5.34699 5.03294 3.77564 7.04911 4.03103C8.73562 4.24465 10 5.67929 10 7.37927V14.1248C10 14.6269 10 14.878 9.94767 15.0846C9.79356 15.6932 9.31836 16.1684 8.70978 16.3225C8.50315 16.3748 8.2521 16.3748 7.75 16.3748C6.7458 16.3748 6.2437 16.3748 5.83044 16.2702C4.61328 15.9619 3.66288 15.0115 3.35465 13.7944C3.25 13.3811 3.25 12.879 3.25 11.8748V7.37927Z" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"></path><path d="M10 7.37927C10 5.67929 11.2644 4.24465 12.9509 4.03103C14.9671 3.77564 16.75 5.34699 16.75 7.37927V11.8748C16.75 12.879 16.75 13.3811 16.6453 13.7944C16.3371 15.0115 15.3867 15.9619 14.1696 16.2702C13.7563 16.3748 13.2542 16.3748 12.25 16.3748C11.7479 16.3748 11.4968 16.3748 11.2902 16.3225C10.6816 16.1684 10.2064 15.6932 10.0523 15.0846C10 14.878 10 14.6269 10 14.1248V7.37927Z" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"></path></svg>',
  'questions': '<svg class="i" viewBox="0 0 20 20" fill="none"><path d="M11.1287 3.59875C12.8264 3.8981 14.3357 4.85961 15.3245 6.27175C16.3133 7.68389 16.7006 9.431 16.4013 11.1287C16.1019 12.8264 15.1404 14.3357 13.7282 15.3245C12.3161 16.3133 10.569 16.7006 8.87129 16.4013C7.17357 16.1019 5.66431 15.1404 4.67551 13.7282C3.68672 12.3161 3.2994 10.569 3.59875 8.87129C3.8981 7.17357 4.85961 5.66431 6.27175 4.67551C7.68389 3.68672 9.43099 3.2994 11.1287 3.59875L11.1287 3.59875Z" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"></path><path d="M13 10C13 10.394 12.9224 10.7841 12.7716 11.1481C12.6209 11.512 12.3999 11.8427 12.1213 12.1213C11.8427 12.3999 11.512 12.6209 11.1481 12.7716C10.7841 12.9224 10.394 13 10 13C9.60603 13 9.21593 12.9224 8.85195 12.7716C8.48797 12.6209 8.15726 12.3999 7.87868 12.1213C7.6001 11.8427 7.37913 11.512 7.22836 11.1481C7.0776 10.7841 7 10.394 7 10C7 9.60603 7.0776 9.21593 7.22836 8.85195C7.37913 8.48797 7.6001 8.15726 7.87868 7.87868C8.15726 7.6001 8.48797 7.37913 8.85195 7.22836C9.21593 7.0776 9.60603 7 10 7C10.394 7 10.7841 7.0776 11.1481 7.22836C11.512 7.37913 11.8427 7.6001 12.1213 7.87868C12.3999 8.15726 12.6209 8.48797 12.7716 8.85195C12.9224 9.21593 13 9.60603 13 10L13 10Z" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"></path></svg>',
  'review': '<svg class="i" viewBox="0 0 20 20" fill="none"><path d="M12.1843 3.5H7.8157C6.6995 3.5 5.67559 4.1197 5.15789 5.10858L4.44274 6.4746C3.246 8.76054 2.99764 11.4258 3.75141 13.8935C4.1927 15.3382 5.52597 16.325 7.03652 16.325H12.9635C14.4741 16.325 15.8073 15.3382 16.2486 13.8935C17.0024 11.4258 16.754 8.76054 15.5573 6.47461L14.8421 5.10858C14.3244 4.1197 13.3005 3.5 12.1843 3.5Z" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"></path><path d="M16.48 10H13.4448C12.9962 10 12.6331 10.374 12.463 10.7891C12.1484 11.557 11.3835 12.3512 10.0675 12.3512C8.75152 12.3512 7.98669 11.557 7.67205 10.7891C7.50196 10.374 7.13887 10 6.69028 10H3.65503" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"></path></svg>',
  'approved': '<svg class="i" viewBox="0 0 20 20" fill="none"><path d="M10 3.25C11.2426 3.25 12.25 4.25736 12.25 5.5C12.25 6.74264 11.2426 7.75 10 7.75C8.75736 7.75 7.75 6.74264 7.75 5.5C7.75 4.25736 8.75736 3.25 10 3.25Z" stroke="currentColor" stroke-width="1.5"></path><path d="M5.5 12.25C6.74264 12.25 7.75 13.2574 7.75 14.5C7.75 15.7426 6.74264 16.75 5.5 16.75C4.25736 16.75 3.25 15.7426 3.25 14.5C3.25 13.2574 4.25736 12.25 5.5 12.25Z" stroke="currentColor" stroke-width="1.5"></path><path d="M14.5 12.25C15.7426 12.25 16.75 13.2574 16.75 14.5C16.75 15.7426 15.7426 16.75 14.5 16.75C13.2574 16.75 12.25 15.7426 12.25 14.5C12.25 13.2574 13.2574 12.25 14.5 12.25Z" stroke="currentColor" stroke-width="1.5"></path><path d="M4.75 12.25C4.75 12.6642 5.08579 13 5.5 13C5.91421 13 6.25 12.6642 6.25 12.25H5.5H4.75ZM13.75 12.25C13.75 12.6642 14.0858 13 14.5 13C14.9142 13 15.25 12.6642 15.25 12.25H14.5H13.75ZM10 7.375H9.25V10H10H10.75V7.375H10ZM10 10V9.25H7.75V10V10.75H10V10ZM7.75 10V9.25C6.09316 9.25 4.75 10.5931 4.75 12.25H5.5H6.25C6.25 11.4215 6.92157 10.75 7.75 10.75V10ZM10 10V10.75H12.25V10V9.25H10V10ZM12.25 10V10.75C13.0785 10.75 13.75 11.4215 13.75 12.25H14.5H15.25C15.25 10.5931 13.9069 9.25 12.25 9.25V10Z" fill="currentColor"></path></svg>',
  'chat': '<svg class="i" viewBox="0 0 20 20" fill="none"><path d="M16.0938 9C16.6582 9.65781 17 10.5551 17 11.7111C17 12.7548 16.7213 13.5876 16.2518 14.2237C16.0814 14.4545 16.1173 14.9923 16.2534 15.2448C16.5792 15.8489 15.9637 16.511 15.2947 16.3576C14.7939 16.2428 14.2686 16.0875 13.8089 15.8791C13.6406 15.8028 13.4548 15.772 13.2711 15.7928C13.043 15.8186 12.8102 15.8314 12.5745 15.8314C11.4438 15.8314 10.3806 15.5378 9.57982 14.9194M8.02311 12.3534C10.7016 12.3534 13.0462 10.902 13.0462 7.6767C13.0462 4.45139 10.7016 3 8.02311 3C5.34459 3 3 4.45139 3 7.6767C3 8.86136 3.3163 9.80666 3.84927 10.5287C4.04261 10.7906 4.00187 11.401 3.84737 11.6876C3.4776 12.3734 4.17624 13.1248 4.93561 12.9507C5.50403 12.8204 6.10025 12.6441 6.62202 12.4076C6.81305 12.3209 7.02398 12.2861 7.23239 12.3096C7.4913 12.3389 7.75554 12.3534 8.02311 12.3534Z" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"></path></svg>',
  'readout': '<svg class="i" viewBox="0 0 20 20" fill="none"><path d="M6.5 16.25H13.5C15.433 16.25 17 14.683 17 12.75V7.25C17 5.317 15.433 3.75 13.5 3.75H6.5C4.567 3.75 3 5.317 3 7.25V12.75C3 14.683 4.567 16.25 6.5 16.25Z" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"></path><path d="M7.25 12.75V11.25M10.03 12.75V9.75M12.81 12.75V7.75" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"></path></svg>',
  'sops': '<svg class="i" viewBox="-0.9 -0.9 18 18" fill="none"><path d="M12.15 14.175C12.8956 14.175 13.5 13.5706 13.5 12.825C13.5 12.0794 12.8956 11.475 12.15 11.475C11.4044 11.475 10.8 12.0794 10.8 12.825C10.8 13.5706 11.4044 14.175 12.15 14.175Z" stroke="currentColor" stroke-width="1.35"></path><path d="M4.05 4.725C4.79558 4.725 5.4 4.12058 5.4 3.375C5.4 2.62942 4.79558 2.025 4.05 2.025C3.30442 2.025 2.7 2.62942 2.7 3.375C2.7 4.12058 3.30442 4.725 4.05 4.725Z" stroke="currentColor" stroke-width="1.35"></path><path d="M7.02939 7.14874L7.14522 7.03291C7.67239 6.5057 8.52721 6.5057 9.05439 7.03291L9.17021 7.14874C9.69739 7.67591 9.69739 8.53073 9.17021 9.05791L9.05439 9.17374C8.52721 9.70091 7.67239 9.70091 7.14522 9.17374L7.02939 9.05791C6.50218 8.53073 6.50218 7.67591 7.02939 7.14874Z" stroke="currentColor" stroke-width="1.35" stroke-linejoin="round"></path><path d="M5.4 3.375H11.1375C12.4423 3.375 13.5 4.43273 13.5 5.7375C13.5 7.04228 12.4423 8.1 11.1375 8.1H10.125" stroke="currentColor" stroke-width="1.35" stroke-linejoin="round"></path><path d="M6.075 8.1H5.0625C3.75772 8.1 2.7 9.15772 2.7 10.4625C2.7 11.7673 3.75772 12.825 5.0625 12.825H10.8" stroke="currentColor" stroke-width="1.35" stroke-linejoin="round"></path></svg>',
  'people': '<svg class="i" viewBox="0 0 24 24"><circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0M16 4.6a3.5 3.5 0 0 1 0 6.8M18 14.2a6.5 6.5 0 0 1 3.5 5.8"/></svg>',
  'pdash': '<svg class="i" viewBox="0 0 20 20" fill="none"><path d="M3.75 8.94187C3.75 8.03052 4.16427 7.16858 4.87591 6.59927L8.12591 3.99927C9.22157 3.12274 10.7784 3.12274 11.8741 3.99927L15.1241 6.59927C15.8357 7.16858 16.25 8.03052 16.25 8.94187V13C16.25 14.933 14.683 16.5 12.75 16.5H7.25C5.317 16.5 3.75 14.933 3.75 13V8.94187Z" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"></path><path d="M7 12.75H13" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"></path></svg>',
  'team': '<svg class="i" viewBox="0 0 24 24"><path d="M12 3 4 6v6c0 4.5 3.4 8.3 8 9 4.6-.7 8-4.5 8-9V6z"/><circle cx="12" cy="10" r="2.5"/><path d="M8 16a4 4 0 0 1 8 0"/></svg>',
  'auditlog': '<svg class="i" viewBox="0 0 24 24"><path d="M8 4h11a1 1 0 0 1 1 1v14a1 1 0 0 1-1 1H8M8 4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2M8 4v16M11 9h6M11 13h6M11 17h3"/></svg>',
  'psettings': '<svg class="i" viewBox="0 0 20 20" fill="none"><path d="M10 3C10.6411 3 11.24 3.32022 11.5957 3.85352L11.8574 4.24609C12.0706 4.5658 12.4596 4.72019 12.834 4.63379L13.0918 4.57422C13.7455 4.42341 14.4309 4.62031 14.9053 5.09473C15.3797 5.56913 15.5766 6.25445 15.4258 6.9082L15.3662 7.16602C15.2798 7.54047 15.4342 7.92946 15.7539 8.14258L16.1465 8.4043C16.6798 8.76 17 9.35885 17 10C17 10.6412 16.6798 11.24 16.1465 11.5957L15.7539 11.8574C15.4342 12.0705 15.2798 12.4595 15.3662 12.834L15.4258 13.0918C15.5766 13.7456 15.3797 14.4309 14.9053 14.9053C14.4309 15.3797 13.7456 15.5766 13.0918 15.4258L12.834 15.3662C12.4595 15.2798 12.0705 15.4342 11.8574 15.7539L11.5957 16.1465C11.24 16.6798 10.6412 17 10 17C9.35885 17 8.76 16.6798 8.4043 16.1465L8.14258 15.7539C7.92946 15.4342 7.54047 15.2798 7.16602 15.3662L6.9082 15.4258C6.25444 15.5766 5.56913 15.3797 5.09473 14.9053C4.62031 14.4309 4.42341 13.7455 4.57422 13.0918L4.63379 12.834C4.72019 12.4596 4.5658 12.0706 4.24609 11.8574L3.85352 11.5957C3.32021 11.24 3 10.6411 3 10C3 9.35885 3.32021 8.76 3.85352 8.4043L4.24609 8.14258C4.5658 7.92945 4.72019 7.54044 4.63379 7.16602L4.57422 6.9082C4.42342 6.25446 4.62031 5.56914 5.09473 5.09473C5.56914 4.62031 6.25447 4.42342 6.9082 4.57422L7.16602 4.63379C7.54044 4.72019 7.92945 4.5658 8.14258 4.24609L8.4043 3.85352C8.76 3.32021 9.35885 3 10 3Z" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"></path><path d="M12.5 10C12.5 11.3807 11.3807 12.5 10 12.5C8.61925 12.5 7.5 11.3807 7.5 10C7.5 8.61925 8.61925 7.5 10 7.5C11.3807 7.5 12.5 8.61925 12.5 10Z" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"></path></svg>',
  'companies': '<svg class="i" viewBox="0 0 24 24"><rect x="4" y="3" width="16" height="18" rx="2"/><path d="M9 7h1M14 7h1M9 11h1M14 11h1M9 15h1M14 15h1M10 21v-3h4v3"/></svg>',
}

NAV = [
  (None, [('overview', 'dashboard.html', 'Dashboard', None)]),
  ('<b>01</b> Source', [('documents', 'sources.html', 'Sources', None)]),
  ('<b>02</b> Build', [('review', 'build.html', 'Inbox · Review', 'navReview')]),
  ('<b>03</b> Insights', [('questions', 'insights.html', 'Insights', 'navQuestions')]),
  ('<b>04</b> Distribute', [('approved', 'distribute.html', 'Distribute', 'navApproved'), ('chat', 'chat.html', 'Chat', None)]),
  ('Decide', [('readout', 'knowledge.html', 'Knowledge', None)]),
]

NAV_FLAT = [
  ('overview', 'dashboard.html', 'Dashboard', None, ''),
  ('loop', 'onboarding.html?loop=1', 'My loop', None, ''),
  ('documents', 'sources.html', 'Sources', None, '01'),
  ('review', 'build.html', 'Inbox · Review', 'navReview', ''),
  ('questions', 'insights.html', 'Insights', None, ''),
  ('approved', 'distribute.html', 'Distribute', None, ''),
  ('readout', 'knowledge.html', 'Knowledge', None, ''),
  ('sops', 'sops.html', 'SOPs', None, ''),
  ('activity', 'activity.html', 'Activity', None, ''),
  ('chat', 'chat.html', 'Ask lojo', None, 'viewer'),
]
ICONS['cusers'] = ICONS['people']
ICONS['croles'] = ICONS['psettings']
# lojo staff see every company, never a company's sources or answers
NAV_SUPER = [
  ('pdash', 'platform.html', 'Dashboard', None, ''),
  ('companies', 'superadmin.html', 'Companies', 'navCompanies', ''),
  ('cusers', 'users.html', 'Users', None, ''),
  ('croles', 'roles.html', 'Roles', None, ''),
  ('auditlog', 'auditlog.html', 'Audit log', None, ''),
]
# who the prototype can be viewed as; picked on the first screen (auth.html?s=persona)
PERSONAS = {
  'super': dict(name='Sadaf Farman', ini='S', role='Super admin', email='sadaf@lojo.ai', home='platform.html', note='lojo staff · all companies',
                org_name='Platform', org_sub='lojo back office', org_note='lojo back office · every company on lojo'),
  'admin': dict(name='Eric Ouisse', ini='E', role='Admin', email='eric@oslo.com', home='emails.html?journey=admin#admin-invite', note='Invite email → password → new workspace',
                org_name='Oslo', org_sub='Oslo · 2 workspaces', org_note='Oslo · oslo.com'),
}
# Editor and Viewer use the Admin's pages; the role is picked at runtime from View as
PERSONAS_RUNTIME = {
  'editor': dict(ini='L', role='Editor', home='emails.html?journey=editor#team-invite', note='Invite email → password → Dashboard'),
  'viewer': dict(ini='J', role='Viewer', home='login.html?journey=viewer', note='Sign in → Knowledge'),
}
CHEV = '<svg class="side__chev" viewBox="0 0 24 24"><path d="m7 10 5 5 5-5"/></svg>'
LOOP_STAGE = {'documents': '01 Source', 'questions': '03 Insights', 'review': '02 Build · Review', 'approved': '04 Distribute', 'chat': '04 Distribute', 'readout': 'Decide', 'sops': 'Decide'}

def sidebar(active, persona='admin'):
    me = PERSONAS[persona]
    org_tile = ('<span class="side__org side__org--co">' + ICONS['companies'] + '</span>' if persona == 'super'
                else '<span class="side__org side__org--co av--org" id="orgTile">' + me['org_name'][:1] + '</span>')
    out = ['<aside class="side" aria-label="Main navigation">',
           # lojo's own mark, beside the collapse button (super admin already shows it in the top-left)
           '  <div class="side__top"><a class="side__brand" href="' + ('platform.html' if persona == 'super' else 'dashboard.html') + '" aria-label="lojo home"><img src="assets/lojo-icon.svg" alt="" width="34" height="34"><b>lojo<i style="color:#E45A72;font-style:normal">.</i></b></a>',
           ('' if persona == 'super' else '  <div class="me nwrap"><button class="side__bell" id="bellBtn" type="button" aria-label="Notifications" aria-expanded="false" aria-haspopup="true"><svg class="i" viewBox="0 0 24 24"><path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"/></svg><em class="side__belln" id="bellN" hidden></em></button>' +
            '<div class="pop npop" id="notifPop" role="dialog" aria-label="Notifications" hidden><div class="npop__h"><b>Notifications</b><button type="button" id="notifAll">Mark all read</button></div><ul class="npop__list" id="notifList"></ul>' +
            '<div class="npop__f"><label><input type="checkbox" id="notifMail" checked> Email me a daily summary</label><label><input type="checkbox" id="notifPush"> Browser notifications while lojo is open</label></div></div></div>'),
           '  <button class="side__collapse" id="collapse" type="button" aria-label="Collapse sidebar" aria-expanded="true"><svg class="i" viewBox="0 0 20 20" fill="none"><rect x="3" y="4" width="14" height="12" rx="4" stroke="currentColor" stroke-width="1.5"></rect><path d="M6 12.375C6 12.8582 6.39175 13.25 6.875 13.25C7.35825 13.25 7.75 12.8582 7.75 12.375L7.75 7.625C7.75 7.14175 7.35825 6.75 6.875 6.75C6.39175 6.75 6 7.14175 6 7.625L6 12.375Z" fill="currentColor"></path></svg></button>',
           '  </div>',
           # where you are: company and current workspace (Linear, Notion, Slack)
           '  <div class="me">',
           '    <button class="side__user" id="orgBtn" type="button" aria-expanded="false" aria-haspopup="true">' + org_tile + '<span class="side__who"><b id="orgName">' + me['org_name'] + '</b><span class="side__sub" id="orgSub">' + me['org_sub'] + '</span></span>' + CHEV + '</button>',
           '    <div class="pop" id="orgPop" hidden>',
           '      <div class="pop__h">' + me['org_note'] + '</div>',
           '      <div' + (' hidden' if persona == 'super' else '') + '>',
           '      <div class="pop__sep"></div>',
           '      <div class="ws-h"><span>Workspaces<em id="wsCount"></em></span><button class="ws-add" id="wsAdd" type="button" aria-label="New workspace" title="New workspace">+</button></div>',
           '      <form class="ws-new" id="wsNew" hidden><input id="wsNewName" placeholder="Workspace name" aria-label="New workspace name" aria-describedby="wsWarn" autocomplete="off"><button class="btn btn--primary" id="wsCreate" type="submit">Create</button><p class="ws-warn" id="wsWarn" role="status" hidden></p></form>',
           '      <div class="ws-find" id="wsFindWrap" hidden><input id="wsFind" type="search" placeholder="Find a workspace" aria-label="Find a workspace" autocomplete="off"></div>',
           '      <div class="ws-wrap" id="wsWrap"><ul class="ws-list" id="wsList" aria-label="Workspaces"></ul></div>',
           '      <button class="ws-more" id="wsMore" type="button" hidden></button>',
           '      <div class="pop__sep"></div>',
           '      <a class="pop__row" id="orgInvite" href="people.html">Invite and manage people</a>',
           '      </div>',
           '    </div>',
           '  </div>',
           '  <div class="side__rule"></div>',
           '  <nav>']
    for key, href, name, count, only in (NAV_SUPER if persona == 'super' else NAV_FLAT):
        cls = ' is-active' if key == active else ''
        cur = ' aria-current="page"' if key == active else ''
        tip = f' data-navtip="{name}"' + (f' data-navsub="{LOOP_STAGE[key]}"' if key in LOOP_STAGE else '')
        cnt = f'<span class="count" id="{count}" hidden></span>' if count else ''
        flag = f' data-only="{only}" hidden' if only == 'viewer' else (' data-feature="agents"' if key == 'activity' else '')
        out.append(f'    <a class="nav-item{cls}" href="{href}"{cur}{tip}{flag}>{ICONS[key]}<span class="lbl">{name}</span>{cnt}</a>')
    out += ['  </nav>',
            '  <div class="side__foot">',
            '    <div class="side__rule"></div>',
            # who you are: profile, theme and sign out live here
            '    <div class="me">',
            '      <button class="side__user side__user--me" id="meBtn" type="button" aria-expanded="false" aria-haspopup="true"><span class="side__ava side__ava--me" id="topAva">' + me['ini'] + '</span><span class="side__who"><b id="meName">' + me['name'] + '</b><span class="side__sub" id="meRole">' + me['role'] + '</span></span>' + CHEV + '</button>',
            '      <div class="pop pop--up" id="mePop" hidden>',
            '        <div class="pop__h" id="meEmail">' + me['email'] + '</div>',
            ('' if persona == 'super' else '        <a class="pop__row" href="settings.html#profile" id="meProfile">Your profile</a>'),
            ('' if persona == 'super' else '        <a class="pop__row" href="settings.html" id="meSettings">Settings</a>'),
            '        <div class="pop__row pop__theme"><span>Dark mode</span>' + SEG_HTML + '</div>',
            '        <a class="pop__row" href="login.html" id="signOut">Sign out</a>',
            '        <div class="pop__sep"></div>',
            '        <div class="ws-h">Prototype only</div>',
            '        <a class="pop__row" href="auth.html?s=persona" id="switchPersona">Switch persona</a>',
            '        <a class="pop__row" href="dashboard.html?tour=1" id="tourAgain">Take the tour</a>',
            '        <a class="pop__row" href="states.html">Design use cases</a>',
            '        <button class="pop__row" id="resetDemo" type="button">Reset demo data</button>',
            '      </div>',
            '    </div>',
            '  </div>',
            '</aside>']
    return '\n'.join(out)

TOP = ''

# shared data + state. Decisions persist in sessionStorage so screens stay in step.
DATA_JS = r"""
const POC_WEEK = 3;
const DOCS = [
  { id: 'd1', name: 'Pricing & plans 2026.pdf', pages: 14, size: '1.2 MB', added: '9 Sep' },
  { id: 'd2', name: 'Help Center export.md', pages: 62, size: '840 KB', added: '9 Sep', faq: true },
  { id: 'd3', name: 'SSO setup guide.pdf', pages: 6, size: '410 KB', added: '9 Sep' },
  { id: 'd4', name: 'Returns & refunds policy.docx', pages: 4, size: '96 KB', added: '9 Sep' },
  { id: 'd5', name: 'Sales call notes — Q3.docx', pages: 22, size: '300 KB', added: '9 Sep' },
  { id: 'd6', name: 'Onboarding checklist.pdf', pages: 9, size: '220 KB', added: '9 Sep' },
  { id: 'd7', name: 'Security overview.pdf', pages: 11, size: '640 KB', added: '10 Sep' },
  { id: 'd8', name: 'API reference — limits.md', pages: 8, size: '120 KB', added: '10 Sep' },
  { id: 'd9', name: 'Billing FAQ.docx', pages: 5, size: '88 KB', added: '10 Sep' },
  { id: 'd10', name: 'Chargebacks process.docx', pages: 7, size: '140 KB', added: '10 Sep' },
];
const docById = (id) => DOCS.find(d => d.id === id);
const docShort = (id) => docById(id).name.replace(/\.[a-z]+$/, '');

// questions: found in documents, from the customer, or from their current FAQ
const QUESTIONS = [
  { id: 'q1', q: 'Is SSO included on the Growth plan?', origin: 'found', docs: ['d1', 'd5', 'd2'] },
  { id: 'q2', q: 'How long do customers have to request a refund?', origin: 'found', docs: ['d4'] },
  { id: 'q3', q: 'What are the limits on the Starter plan?', origin: 'found', docs: ['d1'] },
  { id: 'q4', q: 'How do I set up SAML with Okta?', origin: 'faq', docs: ['d3'] },
  { id: 'q5', q: 'Can a customer upgrade from Growth to Scale mid-cycle?', origin: 'found', docs: ['d1'] },
  { id: 'q6', q: 'What onboarding do Scale customers get?', origin: 'found', docs: ['d6'] },
  { id: 'q7', q: 'Which payment methods can customers use?', origin: 'faq', docs: ['d9'] },
  { id: 'q8', q: 'Can Starter customers pay by invoice?', origin: 'found', docs: ['d9', 'd1'] },
  { id: 'q9', q: 'What are the API rate limits?', origin: 'found', docs: ['d8'] },
  { id: 'q10', q: 'What happens when a customer hits the rate limit?', origin: 'found', docs: ['d8'] },
  { id: 'q11', q: 'How do we handle a chargeback dispute?', origin: 'found', docs: ['d10'] },
  { id: 'q12', q: 'How long does a chargeback investigation take?', origin: 'found', docs: ['d10'] },
  { id: 'q13', q: 'Is customer data encrypted at rest?', origin: 'found', docs: ['d7'] },
  { id: 'q14', q: 'Where is customer data stored?', origin: 'found', docs: ['d7'] },
  { id: 'q15', q: 'Can a customer export their data?', origin: 'faq', docs: ['d7', 'd2'] },
  { id: 'q16', q: 'How do refunds work on annual plans?', origin: 'found', docs: ['d4', 'd9'] },
  { id: 'q17', q: 'Do we offer discounts for nonprofits?', origin: 'found', docs: ['d5'] },
  { id: 'q18', q: 'What uptime do we commit to?', origin: 'found', docs: ['d7'] },
  { id: 'q19', q: 'How does a user reset two-factor authentication?', origin: 'faq', docs: ['d2'] },
  { id: 'q20', q: 'Can a customer change their billing email?', origin: 'found', docs: ['d9'] },
  { id: 'q21', q: 'Do we support Apple Pay in Germany?', origin: 'you', docs: [] },
  { id: 'q22', q: 'What is the chargeback fee on Scale?', origin: 'you', docs: [], gap: 'g2' },
  { id: 'q23', q: 'How long do we keep call recordings?', origin: 'you', docs: [], gap: 'g3' },
  { id: 'q24', q: 'How do customers contact support?', origin: 'faq', docs: ['d2'] },
  { id: 'q25', q: 'Où puis-je effectuer mes remboursements si je me rends dans une clinique vétérinaire ailleurs qu’à Dubaï ? (Par exemple à Abu Dhabi.)', origin: 'found', docs: ['d5'] },
  // time-limited samples: a promotion, a season, stock, and an approved offer about to end
  { id: 'q26', q: 'Is there a discount for new customers right now?', origin: 'found', docs: ['d1'] },
  { id: 'q27', q: 'Do you have a Valentine’s offer?', origin: 'found', docs: ['d1'] },
  { id: 'q28', q: 'Do new customers get a welcome kit?', origin: 'found', docs: ['d6'] },
  { id: 'q29', q: 'Is the migration session free?', origin: 'found', docs: ['d6'] },
];

// things the documents refer to but never explain
const GAPS = [
  { id: 'g1', term: 'The Enterprise plan', where: [['d2', 'Security & login', 'SSO is an Enterprise-only feature.'], ['d5', '3 sales calls', 'We can talk about Enterprise terms.']], why: 'Mentioned, but no document says what Enterprise includes or costs.' },
  { id: 'g2', term: 'Chargeback fee', where: [['d9', '§5', 'A chargeback fee applies to each dispute.'], ['d10', '§1', 'The fee is charged to the merchant.']], why: 'Both documents say a fee applies. Neither gives the amount.' },
  { id: 'g3', term: 'Data retention period', where: [['d7', 'p. 6', 'Data is deleted in line with our retention policy.']], why: 'The retention policy is referred to but is not in the documents.' },
  { id: 'g4', term: 'Onboarding manager response time', where: [['d6', 'p. 2', 'Your onboarding manager replies within the agreed SLA.']], why: 'The SLA is never stated.' },
  { id: 'g5', term: 'API burst limit', where: [['d8', 'Rate limits', 'Short bursts above the limit are allowed up to the burst limit.']], why: 'The burst limit itself is never given.' },
];

// first review batch: drafts with their sources
const DRAFTS = [
  { id: 'r18', qid: 'q25', src: [
      ['d5', 'ZIWO call, 25 Sep', 'You can go to any vet clinic in the UAE. You pay the bill and upload it in your Oslo account.'],
      ['d5', 'ZIWO call, 19 Aug', 'You can go to Sharjah, Abu Dhabi, Al Ain, Dubai, everywhere.']],
    draft: 'Vous pouvez vous rendre dans n’importe quelle clinique vétérinaire aux Émirats arabes unis, y compris à Abu Dhabi.\n- **Zone couverte :** toute clinique vétérinaire aux EAU (Dubaï, Abu Dhabi, Al Ain, Sharjah…).\n- **Procédure :** payez la facture sur place, puis téléchargez-la dans votre espace Oslo.\n- **Documents requis :** aucun formulaire, licence ni rapport médical. La facture suffit.',
    redraft: 'Partout aux EAU, y compris à Abu Dhabi : payez la facture sur place, puis téléchargez-la dans votre espace Oslo. Aucun autre document n’est demandé.' },
  { id: 'r1', qid: 'q1', risk: 'high', conflict: 'd2', alt: 'No. SAML single sign-on is only on the Enterprise plan.',
    src: [['d1', 'p. 4', 'SAML single sign-on is available to Growth and Scale workspaces.'], ['d5', 'Brightline call, 12 Aug', 'Told Brightline their Growth plan covers SSO.'], ['d2', 'Security & login · 9 months old', 'SSO is an Enterprise-only feature.']],
    draft: 'Yes. SAML SSO is included on Growth and Scale. The Help Center still says Enterprise-only; that page is 9 months old and conflicts with the 2026 pricing.',
    redraft: 'Yes. SAML single sign-on is included on the Growth and Scale plans. Starter workspaces sign in with email or Google.' },
  { id: 'r2', qid: 'q2', src: [['d4', '§2', 'Customers can cancel within 30 days for a full refund. After 30 days, refunds are prorated to the unused months.']],
    draft: '30 days for a full refund. After that, refunds are prorated to the unused months.',
    redraft: 'Customers can cancel within 30 days of purchase for a full refund. After 30 days they get back the unused months only.' },
  { id: 'r3', qid: 'q3', src: [['d1', 'p. 2', 'Starter includes 3 seats and up to 1,000 transactions a month.']],
    draft: 'Starter includes 3 seats and up to 1,000 transactions a month.',
    redraft: 'Starter includes 3 seats and up to 1,000 transactions a month. Growth raises that to 15 seats and 25,000 transactions.' },
  { id: 'r4', qid: 'q4', src: [['d3', 'pp. 2–4', 'In Okta, create a SAML 2.0 app, paste the ACS URL from Settings → Security, then upload the metadata XML.']],
    draft: 'Create a SAML 2.0 app in Okta and upload the metadata to lojo.',
    redraft: '1. In Okta, create a SAML 2.0 app. 2. Copy the ACS URL from Settings → Security into Okta. 3. Upload Okta’s metadata XML. SSO needs a Growth or Scale plan.' },
  { id: 'r5', qid: 'q5', src: [['d1', 'p. 6', 'Upgrades take effect immediately and are prorated from the day you switch. Downgrades apply at the next renewal.']],
    draft: 'Yes. Upgrades take effect immediately and are prorated from the day you switch. Downgrades apply at the next renewal.',
    redraft: 'Yes. The upgrade applies straight away and the customer pays the prorated difference from that day. Downgrades wait for the next renewal.' },
  { id: 'r6', qid: 'q6', src: [['d6', 'p. 1', 'Scale customers get a 60-minute kickoff, a named onboarding manager and two admin training sessions.']],
    draft: 'Scale customers get a 60-minute kickoff, a named onboarding manager and two admin training sessions.',
    redraft: 'Every Scale customer gets a named onboarding manager, a 60-minute kickoff call and two admin training sessions.' },
  { id: 'r7', qid: 'q7', src: [['d9', '§1', 'We accept Visa, Mastercard, American Express and SEPA Direct Debit.']],
    draft: 'Visa, Mastercard, American Express and SEPA Direct Debit.',
    redraft: 'Customers can pay by Visa, Mastercard or American Express, or by SEPA Direct Debit.' },
  { id: 'r8', qid: 'q8', src: [['d9', '§4', 'Invoicing is available on Scale and on annual Growth plans.'], ['d1', 'p. 5', 'Starter is billed monthly by card.']],
    draft: 'No. Starter is billed monthly by card. Invoicing is available on Scale and on annual Growth plans.',
    redraft: 'Not on Starter, which is billed monthly by card. Customers who need invoices can move to an annual Growth plan or to Scale.' },
  { id: 'r9', qid: 'q9', src: [['d8', 'Rate limits', 'The API allows 100 requests per second per workspace on Growth and 500 on Scale.']],
    draft: '100 requests per second per workspace on Growth, and 500 on Scale.',
    redraft: 'Growth workspaces can make 100 API requests per second; Scale workspaces can make 500.' },
  { id: 'r10', qid: 'q10', src: [['d8', '429 responses', 'Requests over the limit get a 429 response with a Retry-After header.']],
    draft: 'They get a 429 Too Many Requests response with a Retry-After header saying when to try again.',
    redraft: 'The API answers with 429 Too Many Requests. The Retry-After header says how many seconds to wait.' },
  { id: 'r11', qid: 'q11', src: [['d10', '§2', 'Upload the order record, delivery proof and customer messages within 7 days of the dispute notice.']],
    draft: 'Upload the order record, proof of delivery and any customer messages within 7 days of the dispute notice.',
    redraft: 'Within 7 days of the dispute notice, upload three things: the order record, proof of delivery, and the messages with the customer.' },
  { id: 'r12', qid: 'q12', src: [['d10', '§4', 'Card networks usually decide within 30 to 75 days.']],
    draft: 'Usually 30 to 75 days. The card network decides, not Oslo.',
    redraft: 'The card network decides, usually within 30 to 75 days of the dispute being opened.' },
  { id: 'r13', qid: 'q13', src: [['d7', 'p. 3', 'All customer data is encrypted at rest with AES-256.']],
    draft: 'Yes. All customer data is encrypted at rest with AES-256.',
    redraft: 'Yes, with AES-256, for all customer data at rest.' },
  { id: 'r14', qid: 'q14', src: [['d7', 'p. 2', 'Customer data is stored in AWS eu-central-1 (Frankfurt).']],
    draft: 'In AWS eu-central-1, in Frankfurt.',
    redraft: 'All customer data is stored in the EU, in AWS eu-central-1 (Frankfurt).' },
  { id: 'r15', qid: 'q15', src: [['d7', 'p. 8', 'Admins can export all workspace data as JSON from Settings → Data.'], ['d2', 'Exporting your data', 'Go to Settings → Data → Export.']],
    draft: 'Yes. Admins can export all workspace data as JSON from Settings → Data → Export.',
    redraft: 'Yes. An admin goes to Settings → Data → Export and gets all workspace data as a JSON file.' },
  { id: 'r16', qid: 'q16', src: [['d4', '§3', 'Annual plans cancelled after 30 days are refunded for whole unused months.'], ['d9', '§2', 'Annual plans renew automatically unless cancelled 14 days before renewal.']],
    draft: 'Within 30 days: a full refund. After that, the customer gets back whole unused months. Annual plans renew unless cancelled 14 days before renewal.',
    redraft: 'Cancel within 30 days for a full refund. Later cancellations are refunded for whole unused months. Remember annual plans renew unless cancelled 14 days before.' },
  { id: 'r17', qid: 'q24', src: [['d2', 'Contact us', 'Call +33 1 84 88 42 10, Monday to Friday 9:00–18:00 CET, or email support@oslo.com.']],
    draft: 'Customers can call support on +33 1 84 88 42 10 (Monday to Friday, 9:00–18:00 CET) or email support@oslo.com. Answers to common questions are at help.oslo.com.',
    redraft: 'Call +33 1 84 88 42 10, weekdays 9:00–18:00 CET, or email support@oslo.com. The help centre is at help.oslo.com.' },
  { id: 'r19', qid: 'q26', src: [['d1', 'p. 12', 'Launch offer: 20% off the first year of Growth for new customers, until 31 January.']],
    draft: 'Yes. New customers get **20% off** their first year on Growth. The offer runs until 31 January.',
    redraft: 'Yes: 20% off the first year on Growth for new customers, until 31 January.' },
  { id: 'r20', qid: 'q27', src: [['d1', 'p. 13', 'Valentine’s: from 1 to 14 February, refer a friend and both get one month free.']],
    draft: 'Yes, every year. From 1 to 14 February, customers who refer a friend get one month free, and so does the friend.',
    redraft: 'Yes. Every year from 1 to 14 February, refer a friend and you both get one month free.' },
  { id: 'r21', qid: 'q28', src: [['d6', 'p. 8', 'Send the printed welcome kit to new customers while stock lasts.']],
    draft: 'Yes. New customers get a printed welcome kit, while stock lasts.',
    redraft: 'Yes, while stock lasts: every new customer is sent a printed welcome kit.' },
  { id: 'r22', qid: 'q29', src: [['d6', 'p. 9', 'The 60-minute migration session is free during the current offer.']],
    draft: 'Yes. New customers get a free 60-minute migration session during the current offer.',
    redraft: 'Yes, the 60-minute migration session is free during the current offer.' },
];
const draftByQ = (qid) => DRAFTS.find(d => d.qid === qid);

const CONCEPTS = {
  sso: ['sso', 'single sign', 'sign-on', 'saml', 'okta', 'login', 'log in', 'identity'],
  refund: ['refund', 'money back', 'cancel', 'return'],
  plan: ['plan', 'pricing', 'price', 'tier', 'starter', 'growth', 'scale', 'cheapest', 'seat'],
  upgrade: ['upgrade', 'downgrade', 'switch', 'move to', 'mid-cycle', 'mid-month', 'prorat'],
  pay: ['pay', 'payment', 'card', 'invoice', 'sepa', 'visa', 'debit', 'billing'],
  api: ['api', ' rate ', 'rate limit', 'requests', '429', 'throttl', 'how fast', 'per second'],
  chargeback: ['chargeback', 'dispute'],
  security: ['encrypt', 'secure', 'security', 'aes'],
  storage: ['stored', 'kept', 'hosted', 'located', 'region', 'frankfurt', 'where is', 'where do'],
  export: ['export', 'download', 'get our data', 'take our data'],
  onboarding: ['onboarding', 'kickoff', 'training', 'onboard'],
  annual: ['annual', 'yearly', 'renew'],
  contact: ['contact', 'support', 'phone', 'call us', 'call support', 'email', 'e-mail', 'reach', 'help centre', 'help center'],
};
const conceptsOf = (s) => { const t = ' ' + s.toLowerCase() + ' '; return Object.keys(CONCEPTS).filter(k => CONCEPTS[k].some(w => t.includes(w))); };
const words = (s) => s.toLowerCase().match(/[a-z0-9]{4,}/g) || [];
function score(query, text) {
  const qc = conceptsOf(query), tc = conceptsOf(text), qw = new Set(words(query));
  const c = qc.filter(x => tc.includes(x)).length;
  return { c, s: c * 2 + words(text).filter(w => qw.has(w)).length * 0.5 };
}


const SEED = () => ({
  v: 2,
  workspaces: [{ id: 'w8', name: 'Drapewell', slug: 'drapewell', region: 'Europe · Frankfurt', current: true }, { id: 'w1', name: 'Oslo', slug: 'oslo', region: 'Europe · Frankfurt' }],
  chat: { asked: 48, answered: 37, declined: 8, smalltalk: 3 },
  decisions: {
    r2: { status: 'approved', at: 'Mon 28 Sep' }, r3: { status: 'approved', at: 'Mon 28 Sep' }, r5: { status: 'approved', at: 'Mon 28 Sep' },
    r7: { status: 'approved', at: 'Tue 29 Sep', edited: true, answer: 'Customers can pay by Visa, Mastercard, American Express or SEPA Direct Debit.' },
    r9: { status: 'approved', at: 'Tue 29 Sep', edited: true, answer: '### API rate limits\n- **Growth:** 100 requests per second per workspace\n- **Scale:** 500 requests per second per workspace\n\nOver the limit, the API answers **429 Too Many Requests**.' },
    r13: { status: 'approved', at: 'Tue 29 Sep' }, r17: { status: 'approved', at: 'Tue 29 Sep' },
    r8: { status: 'pending', redrafted: 2, reason: 'Missing detail: say which plans can pay by invoice',
      history: [
        { text: 'No. Starter is billed monthly by card. Invoicing is available on Scale and on annual Growth plans.', reason: 'Wrong answer: it reads as a flat no' },
        { text: 'Starter customers pay by card each month. Invoices are only for bigger plans.', reason: 'Missing detail: say which plans can pay by invoice' } ] },
    r4: { status: 'pending', redrafted: true, reason: 'Missing detail: list the steps', prev: 'Create a SAML 2.0 app in Okta and upload the metadata to lojo.' },
  },
  matters: { q17: true, q18: false, q19: null, q20: null },
  notes: { q18: 'We don’t publish an uptime figure in this phase.' },
  asks: { q21: 3, q22: 5, q9: 3 },
  draftFailed: { q17: 'The model timed out while drafting. Nothing was lost.' },
  others: { r12: { by: 'Lena Okafor', action: 'approved', when: '2 minutes ago' } },
  docx: [
    { id: 'x1', name: 'Holiday policy 2025.pdf', ext: 'pdf', status: 'failed', reason: 'This PDF is password-protected. Remove the password and upload it again.', added: '30 Sep' },
    { id: 'x2', name: 'Partner terms.docx', ext: 'docx', status: 'waiting', added: 'Just now' },
    { id: 'x3', name: 'Pricing & plans 2025.pdf', ext: 'pdf', status: 'retired', pages: 12, added: '9 Sep', retiredNote: 'Replaced by Pricing & plans 2026 · retired 12 Sep by Eric Ouisse' },
  ],
  extra: [],
  gaps: {},
  apps: { notion: true, website: true, gmail: true, ziwo: true },
  scope: { signed: true, by: 'Eric Ouisse', at: '9 Sep' },
  decision: null,
});
// People (admin) and Companies (super admin). ws: workspace id -> role
const PEOPLE_SEED = () => [
  { id: 'p1', name: 'Eric Ouisse', email: 'eric@oslo.com', title: 'Head of Support Operations', about: 'Owns the lojo rollout and approves answers.', ws: { w1: 'admin', w8: 'admin' }, status: 'member' },
  { id: 'p2', name: 'Lena Okafor', email: 'lena@oslo.com', title: 'Support Team Lead', about: 'Reviews drafts in Build every week.', ws: { w1: 'editor' }, status: 'member' },
  { id: 'p3', name: 'Maria Eide', email: 'maria@oslo.com', title: 'Product Manager', about: 'Keeps product and pricing documents current.', ws: { w1: 'editor', w8: 'editor' }, status: 'member' },
  { id: 'p4', name: 'Jonas Lie', email: 'jonas@oslo.com', title: 'Account Executive', about: 'Uses Ask lojo before customer calls.', ws: { w1: 'viewer' }, status: 'member' },
  { id: 'p6', name: 'Aisha Rahman', email: 'aisha@drapewell.co', title: 'Customer Care Lead', about: 'Handles complaints, refunds, cancellations and warranty claims.', ws: { w8: 'editor' }, status: 'member' },
  { id: 'p7', name: 'Omar Haddad', email: 'omar@drapewell.co', title: 'Installation Manager', about: 'Runs the fitting teams: scheduling, installation, repairs, motors and remotes.', ws: { w8: 'editor' }, status: 'member' },
  { id: 'p8', name: 'Nadia Karim', email: 'nadia@drapewell.co', title: 'Sales Consultant', about: 'Prices, quotes, fabrics, offers and home measuring visits.', ws: { w8: 'editor' }, status: 'member' },
  { id: 'p9', name: 'Sofie Berg', email: 'sofie@oslo.com', title: 'Billing Specialist', about: 'Invoices, refunds, chargebacks and payment questions.', ws: { w1: 'editor' }, status: 'member' },
  { id: 'p10', name: 'Henrik Dahl', email: 'henrik@oslo.com', title: 'Solutions Engineer', about: 'SSO, SAML, security, data storage, exports and rate limits.', ws: { w1: 'editor' }, status: 'member' },
  { id: 'p5', name: 'Erik Nilsen', email: 'erik@oslo.com', ws: { w1: 'viewer' }, status: 'invited', sent: '5 hours ago' },
];
const COMPANIES_SEED = () => [
  { id: 'c1', name: 'Oslo', domain: 'oslo.com', site: 'osloinsurance.pet', admin: 'Eric Ouisse', email: 'eric@oslo.com', ws: ['Oslo', 'Oslo — Sandbox'], users: 5, status: 'active', since: '9 Sep' },
  { id: 'c2', name: 'Fjord Health', domain: 'fjordhealth.no', admin: 'Ingrid Solberg', email: 'ingrid@fjordhealth.no', ws: ['Clinics', 'Patient services'], users: 4, status: 'active', since: '21 Aug' },
  { id: 'c3', name: 'Aurora Energy', domain: 'auroraenergy.no', admin: 'Lena Berg', email: 'lena.berg@auroraenergy.no', ws: ['Customer care', 'Field', 'Billing', 'Trading', 'HR'], users: 5, status: 'active', since: '2 Jul' },
  { id: 'c4', name: 'Halvorsen Legal', domain: 'halvorsen.law', admin: 'Martin Halvorsen', email: 'martin@halvorsen.law', ws: [], users: 0, status: 'invited', sent: '20 hours ago' },
];
// the super admin's own account and what happened on the platform
// console users: lojo staff. state is active, pending (not signed in yet) or disabled
const STAFF_SEED = () => [
  { id: 's1', name: 'Sadaf Farman', email: 'sadaf@lojo.ai', role: 'super', title: 'Head of Customer Success', status: 'member', state: 'active', by: 'Named at deploy', at: '1 Jul' },
  { id: 's2', name: 'Jakob Strand', email: 'jakob@lojo.ai', role: 'super', status: 'member', state: 'active', by: 'Sadaf Farman', at: '14 Aug' },
  { id: 's3', name: 'Mina Aas', email: 'mina@lojo.ai', role: 'super', status: 'member', state: 'pending', by: 'Sadaf Farman', at: '28 Nov' },
  { id: 's4', name: 'Bob Builder', email: 'bob@lojo.ai', role: 'super', status: 'member', state: 'disabled', by: 'Jakob Strand', at: '3 Sep' },
];
// support access: which console users work inside which workspace ('company id|workspace')
const SUPPORT_SEED = () => ({ 'c1|Oslo': ['s1'], 'c3|Customer care': ['s2'], 'c3|Billing': ['s1', 's2'] });
// each company's people, as lojo reports them: [name, email, company role, [[workspace, role]…]]. Read only here
const CO_PEOPLE = {
  c1: [['Eric Ouisse', 'eric@oslo.com', 'Admin', [['Oslo', 'Admin'], ['Oslo — Sandbox', 'Admin']]], ['Lena Okafor', 'lena@oslo.com', 'member', [['Oslo', 'Editor']]], ['Maria Eide', 'maria@oslo.com', 'member', [['Oslo', 'Editor'], ['Oslo — Sandbox', 'Editor']]], ['Sofie Berg', 'sofie@oslo.com', 'member', [['Oslo', 'Editor']]], ['Jonas Lie', 'jonas@oslo.com', 'member', [['Oslo', 'Viewer']]]],
  c2: [['Ingrid Solberg', 'ingrid@fjordhealth.no', 'Admin', [['Clinics', 'Admin'], ['Patient services', 'Admin']]], ['Ola Moen', 'ola@fjordhealth.no', 'member', [['Clinics', 'Editor']]], ['Kari Lund', 'kari@fjordhealth.no', 'member', [['Patient services', 'Editor']]], ['Per Vik', 'per@fjordhealth.no', 'member', [['Clinics', 'Viewer'], ['Patient services', 'Viewer']]]],
  c3: [['Lena Berg', 'lena.berg@auroraenergy.no', 'Admin', [['Customer care', 'Admin'], ['Billing', 'Admin'], ['HR', 'Admin']]], ['Tor Hansen', 'tor@auroraenergy.no', 'member', [['Field', 'Admin'], ['Trading', 'Editor']]], ['Siri Nes', 'siri@auroraenergy.no', 'member', [['Customer care', 'Editor']]], ['Emil Ruud', 'emil@auroraenergy.no', 'member', [['Billing', 'Editor']]], ['Anja Holm', 'anja@auroraenergy.no', 'member', [['Customer care', 'Viewer'], ['Field', 'Viewer']]]],
};
const STAFF_ROLES = { super: ['Super admin', 'Every company on lojo, counts only'] };
const PLOG_SEED = () => [
  { msg: 'Invited Martin Halvorsen as admin of Halvorsen Legal', by: 'Sadaf Farman', at: '20 Oct, 10:12', kind: 'invite' },
  { msg: 'Gave Sadaf Farman support access to Billing (Aurora Energy)', by: 'Jakob Strand', at: '2 Oct, 16:40', kind: 'access' },
  { msg: 'Disabled Bob Builder', by: 'Jakob Strand', at: '30 Sep, 09:15', kind: 'user' },
  { msg: 'Gave Sadaf Farman support access to Oslo (Oslo)', by: 'Sadaf Farman', at: '10 Sep, 11:02', kind: 'access' },
  { msg: 'Eric Ouisse accepted, Oslo is active', by: 'System', at: '9 Sep, 09:03', kind: 'accept' },
  { msg: 'Ingrid Solberg accepted, Fjord Health is active', by: 'System', at: '21 Aug, 14:22', kind: 'accept' },
  { msg: 'Invited Ingrid Solberg as admin of Fjord Health', by: 'Sadaf Farman', at: '19 Aug, 11:05', kind: 'invite' },
  { msg: 'Added Jakob Strand', by: 'Sadaf Farman', at: '14 Aug, 10:30', kind: 'user' },
  { msg: 'Lena Berg accepted, Aurora Energy is active', by: 'System', at: '2 Jul, 13:48', kind: 'accept' },
  { msg: 'Invited Lena Berg as admin of Aurora Energy', by: 'Sadaf Farman', at: '1 Jul, 15:20', kind: 'invite' },
];
function plog(msg, kind) { ST.platformLog.unshift({ msg, by: 'Sadaf Farman', at: new Date().toLocaleString('en-GB', { day: 'numeric', month: 'short', hour: '2-digit', minute: '2-digit' }), kind: kind || 'change' }); }
// usage this month: [items read, questions from their documents, approved answers, Ask lojo questions, questions from their team]
const CO_USAGE = { c1: [10, 24, 7, 48, 3], c2: [6, 15, 11, 120, 5], c3: [42, 88, 61, 930, 14] };
const CO_COST = (c) => ((CO_USAGE[c] || [0])[0] * 1.84);
const ROLES = { admin: ['Admin', 'Everything, plus settings and people'], editor: ['Editor', 'Adds sources and approves answers'], viewer: ['Viewer', 'Asks lojo and reads Knowledge'] };
// SOPs: approved, owned, versioned procedures. A step links to the approved answer that holds its rule instead of copying it
const SOP_SECTIONS = [['purpose', 'Purpose'], ['scope', 'Scope'], ['resp', 'Responsibilities'], ['defs', 'Definitions'], ['prereq', 'Prerequisites'], ['steps', 'Procedure'], ['cautions', 'Cautions and exceptions'], ['records', 'Records and QC'], ['refs', 'References'], ['history', 'Revision history']];
const SOP_STATUS = { draft: ['Draft', 'muted'], review: ['In review', 'info'], approved: ['Approved', 'ok'], due: ['Due for review', 'amber'], retired: ['Retired', 'muted'] };
const SOP_FORMATS = { steps: 'Step-by-step', check: 'Checklist', tree: 'Hierarchical' };
const SOP_RISK = { High: 3, Medium: 6, Low: 12, Minimal: 24 };
// step: t text, who, src [kind, label], ans approved answer it links to, sub sub-steps, br decision branches
const SOP_SEED = () => [
  { id: 'SOP-BIL-001', title: 'Refund a cancelled plan', status: 'approved', ver: '1.2', eff: '12 Oct 2026', next: '12 Apr 2027', owner: 'p2', approver: 'p1', risk: 'Medium', fmt: 'steps', from: 'answers',
    sec: { purpose: 'Refund customers who cancel the same way every time, within the refund policy.', scope: 'Monthly and annual plans cancelled by the customer. Chargebacks follow SOP-PAY-004.', resp: 'Support agent runs the steps. The Support Team Lead approves refunds over €500.', defs: 'Full refund: the whole last payment. Prorated: only whole months not yet used.', prereq: 'Access to Billing in the admin console, and the customer’s purchase date.', cautions: 'A renewal already charged counts as a new purchase: its own 30 days start on the renewal date.', records: 'Log the amount and the step that applied on the ticket. The team lead checks five refunds a week.', refs: 'Returns & refunds policy.docx §2–3 · Billing FAQ.docx §2' },
    steps: [
      { t: 'Find the purchase date in Billing.', who: 'Agent', src: ['doc', 'Returns & refunds policy §2'] },
      { t: 'Check whether the customer is within 30 days of purchase.', who: 'Agent', src: ['answer', 'Refund window'], ans: 'r2', br: [['Within 30 days', 'Refund the whole last payment.'], ['After 30 days', 'Refund whole unused months only.']] },
      { t: 'For annual plans, check the renewal date.', who: 'Agent', src: ['answer', 'Annual plan refunds'], ans: 'r16', sub: ['Cancelled 14 days or more before renewal: no renewal charge.', 'Already renewed: treat the renewal as a new purchase.'] },
      { t: 'Issue the refund and confirm it to the customer by email, using the refund template.', who: 'Agent', src: ['mail', 'Refund confirmation, Gmail'] } ],
    hist: [['1.0', '28 Sep 2026', 'Eric Ouisse', 'First version, drafted from 2 approved answers'], ['1.1', '5 Oct 2026', 'Lena Okafor', 'Added the annual-plan step'], ['1.2', '12 Oct 2026', 'Lena Okafor', 'Confirmation by email template']],
    diff: [[4, 'Issue the refund and tell the customer.', 'Issue the refund and confirm it to the customer by email, using the refund template.']] },
  { id: 'SOP-CLM-002', title: 'Reimburse a vet bill', status: 'approved', ver: '1.0', eff: '29 Sep 2026', next: '29 Dec 2026', owner: 'p2', approver: 'p1', risk: 'High', fmt: 'check', from: 'answers',
    sec: { purpose: 'Explain reimbursement the same way on every call, so customers upload the bill and nothing else.', scope: 'Vet visits anywhere in the UAE on an active Oslo policy.', resp: 'Support and sales agents explain the steps. Claims handles the payout.', defs: 'Reimbursement: the customer pays first and Oslo pays them back. Oslo has no direct billing with clinics.', prereq: 'An active policy and an Oslo account.', cautions: 'Never promise direct billing: clinics will refuse it.', records: 'Tag the call “claims-howto”.', refs: 'ZIWO calls, 19 Aug and 25 Sep · Policy wording, Coverage' },
    steps: [
      { t: 'Tell the customer they can use any vet clinic in the UAE.', who: 'Agent', src: ['call', 'ZIWO call, 19 Aug'], ans: 'r18' },
      { t: 'The customer pays the bill at the clinic.', who: 'Customer', src: ['call', 'ZIWO call, 25 Sep'] },
      { t: 'The customer uploads the bill in their Oslo account.', who: 'Customer', src: ['call', 'ZIWO call, 25 Sep'] },
      { t: 'Confirm no form, licence or medical report is needed. The bill is enough.', who: 'Agent', src: ['call', 'ZIWO call, 25 Sep'] } ],
    hist: [['1.0', '29 Sep 2026', 'Eric Ouisse', 'First version, drafted from 1 approved answer and 2 calls']] },
  { id: 'SOP-SEC-003', title: 'Set up SSO with Okta', status: 'review', ver: '0.1', eff: '', next: '', owner: 'p3', approver: 'p1', risk: 'Low', fmt: 'steps', from: 'answers', by: 'Maria Eide', sent: '2 hours ago',
    sec: { purpose: 'Get a customer’s SSO working on the first call.', scope: 'Growth and Scale workspaces using Okta.', resp: 'Support agent guides the customer’s IT admin.', defs: 'ACS URL: the address Okta sends people back to after they sign in.', prereq: 'A Growth or Scale plan, and an Okta admin on the call.', cautions: 'The Help Center still says SSO is Enterprise-only. Follow the linked answer, not that page.', records: null, refs: 'SSO setup guide.pdf pp. 2–4' },
    steps: [
      { t: 'Check the customer is on Growth or Scale.', who: 'Agent', src: ['answer', 'SSO on Growth'], ans: 'r1' },
      { t: 'In Okta, create a SAML 2.0 app.', who: 'Customer IT', src: ['doc', 'SSO setup guide p. 2'], ans: 'r4' },
      { t: 'Copy the ACS URL from Settings → Security into Okta.', who: 'Customer IT', src: ['doc', 'SSO setup guide p. 3'] },
      { t: 'Upload Okta’s metadata XML in Settings → Security.', who: 'Customer IT', src: ['doc', 'SSO setup guide p. 4'] } ],
    hist: [['0.1', 'Today', 'lojo', 'Drafted from 2 answers, sent for review by Maria Eide']] },
  { id: 'SOP-PAY-004', title: 'Respond to a chargeback', status: 'due', ver: '1.0', eff: '14 Apr 2026', next: '14 Oct 2026', owner: 'p3', approver: 'p1', risk: 'High', fmt: 'steps', from: 'import',
    sec: { purpose: 'Win disputes by sending the right evidence on time.', scope: 'Card chargebacks on any plan.', resp: 'Billing agent collects evidence. Finance submits it.', defs: 'Dispute notice: the card network’s message that a payment is disputed.', prereq: 'Access to the payment provider dashboard.', cautions: 'Seven days is a hard limit. Late evidence loses the dispute.', records: 'Keep the evidence pack on the ticket for 18 months.', refs: 'Chargebacks process.docx §1–4' },
    steps: [
      { t: 'Open the dispute notice and note the deadline: 7 days.', who: 'Billing agent', src: ['doc', 'Chargebacks process §2'], ans: 'r11' },
      { t: 'Collect the order record, proof of delivery and the messages with the customer.', who: 'Billing agent', src: ['doc', 'Chargebacks process §2'], ans: 'r11' },
      { t: 'Upload the evidence and tell the customer the network usually decides within 30 to 75 days.', who: 'Finance', src: ['answer', 'Chargeback timing'], ans: 'r12' } ],
    hist: [['1.0', '14 Apr 2026', 'Maria Eide', 'Imported from Chargebacks process.docx']] },
  { id: 'SOP-OPS-005', title: 'Escalate a service incident', status: 'approved', ver: '—', eff: '1 Aug 2026', next: '1 Feb 2027', owner: 'p1', approver: 'p1', risk: 'High', from: 'external', ext: { app: 'Notion', url: 'notion.so/oslo/incident-escalation' }, sec: {}, steps: [], hist: [] },
  { id: 'SOP-BIL-000', title: 'Refund requests (2025)', status: 'retired', ver: '2.1', eff: '3 Feb 2025', next: '', owner: 'p1', approver: 'p1', risk: 'Medium', fmt: 'steps', from: 'import',
    sec: { purpose: 'Handle refund requests.' }, steps: [{ t: 'Refund within 14 days of purchase.', who: 'Agent', src: ['doc', 'Refund policy 2025'] }], hist: [['2.1', '3 Feb 2025', 'Eric Ouisse', 'Last version before retirement']] },
];
const sopById = (id) => ST.sops.find(s => s.id === id);
const SOP_AREA = { refund: ['BIL', 'Refund a cancelled plan'], annual: ['BIL', 'Cancel an annual plan'], upgrade: ['BIL', 'Change a customer’s plan'], plan: ['BIL', 'Change a customer’s plan'], pay: ['BIL', 'Set up how a customer pays'],
  sso: ['SEC', 'Set up SSO for a customer'], security: ['SEC', 'Answer a security question'], storage: ['SEC', 'Answer a data location question'], export: ['SEC', 'Export a workspace’s data'],
  chargeback: ['PAY', 'Respond to a chargeback'], api: ['API', 'Handle an API rate-limit complaint'], onboarding: ['ONB', 'Onboard a Scale customer'], contact: ['SUP', 'Route a customer to support'] };
const sopArea = (text) => SOP_AREA[conceptsOf(text)[0]] || ['GEN', ''];
const sopToday = () => new Date().toLocaleDateString('en-GB', { day: 'numeric', month: 'short', year: 'numeric' });
function sopPlus(months) { const d = new Date(); d.setMonth(d.getMonth() + months); return d.toLocaleDateString('en-GB', { day: 'numeric', month: 'short', year: 'numeric' }); }
// the SOP builder agent: one step per sentence of each answer, every step citing the answer it came from
function draftSop({ title, rids, fmt, from, by, missing, area: pre, sec: given, steps: mapped }) {
  const rs = rids.map(id => DRAFTS.find(r => r.id === id)).filter(Boolean);
  const qs = rs.map(r => allQuestions().find(q => q.id === r.qid).q);
  const area = pre ? [pre] : sopArea(title).concat()[0] !== 'GEN' ? sopArea(title) : sopArea(title + ' ' + qs.join(' '));
  const n = Math.max(0, ...ST.sops.map(x => +x.id.split('-').pop() || 0)) + 1;
  const id = 'SOP-' + area[0] + '-' + String(n).padStart(3, '0');
  const steps = [];
  rs.forEach((r, i) => {
    const plain = answerOf(r).replace(/^#+ .*$/gm, '').replace(/\*\*/g, '').replace(/^\s*(\d+\.|-)\s*/gm, '').replace(/\s\d\.\s/g, '. ');
    plain.split(/(?<=\.)\s+|\n+/).map(x => x.trim()).filter(x => x.length > 12).slice(0, 2).forEach(t => steps.push({ t, who: 'Agent', src: ['answer', qs[i].replace(/\?$/, '')], ans: r.id }));
  });
  const docs = [...new Set(rs.flatMap(r => r.src.map(x => docShort(x[0]))))];
  const sec = { purpose: 'Answer “' + (qs[0] || title) + '” the same way every time.', scope: 'Oslo customers who ask about this. Anything else goes to a person.', resp: 'Support agent runs the steps. ' + (by || 'The owner') + ' owns this SOP.',
    defs: 'None needed yet.', prereq: 'Access to the Oslo admin console.', cautions: 'If a document disagrees with a linked answer, follow the answer and flag the document.', records: 'Note on the ticket which step applied.', refs: docs.join(' · ') || 'Approved answers only' };
  Object.assign(sec, given || {});
  (missing || []).forEach(k => { sec[k] = null; });
  const sop = { id, title: title || area[1] || qs[0], status: 'draft', ver: '0.1', eff: '', next: '', owner: ROLE_PERSON[window.LOJO_ROLE] || 'p1', approver: 'p1', risk: 'Medium', fmt: fmt || 'steps', from: from || 'answers', by: by, sent: 'just now', sec, steps: mapped || steps.slice(0, 6),
    hist: [['0.1', 'Today', 'lojo', (from === 'ask' ? 'Drafted from your request and ' : 'Drafted from ') + rs.length + ' approved answer' + (rs.length === 1 ? '' : 's')]] };
  ST.sops.unshift(sop);
  rs.forEach((r, i) => { ST.sopLinks[r.id] = { sop: id, step: Math.max(0, sop.steps.findIndex(x => x.ans === r.id)) }; });
  return sop;
}
// Tag colours. Tags lojo made (no colour) are grey; a tag someone creates gets one of these
const TAG_COLORS = [['rose', '#C63C54', 'Rose'], ['amber', '#D08A1C', 'Amber'], ['green', '#2E9E6A', 'Green'], ['teal', '#1F95A3', 'Teal'], ['blue', '#2F74E8', 'Blue'], ['violet', '#7A5AE0', 'Violet']];
const TAG_GRAY = '#A0A2A5';
// tags lojo generated from the data (the defaults) carry the AI sparkle
const AI_TAG_IDS = ['t-post', 't-pre', 't-pay'];
const isAiTag = (t) => !!t && AI_TAG_IDS.includes(t.id);
const aiMark = (label) => '<span class="aimark" title="Generated by lojo AI from your conversations" aria-label="AI generated"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l1.8 4.7L18.5 9.5l-4.7 1.8L12 16l-1.8-4.7L5.5 9.5l4.7-1.8z"/><path d="M19 15l.8 2.2L22 18l-2.2.8L19 21l-.8-2.2L16 18l2.2-.8z"/></svg>' + (label ? '<span>' + label + '</span>' : '') + '</span>';
// a tag with no colour picked gets a steady one from its name, so the dots tell tags apart
const tagColor = (t) => (t && t.color && (TAG_COLORS.find(c => c[0] === t.color) || [])[1]) || (t && t.name ? TAG_COLORS[[...t.name].reduce((h, c) => (h * 31 + c.charCodeAt(0)) >>> 0, 7) % TAG_COLORS.length][1] : TAG_GRAY);
const tagDot = (t) => '<i class="tdot" style="--tc:' + tagColor(t) + '" aria-hidden="true"></i>';
// overlapping circles, one per tag (up to 3), like stacked avatars
const tagStack = (ts) => '<span class="tstack" aria-hidden="true">' + ts.slice(0, 3).map(t => '<i class="tdot" style="--tc:' + tagColor(t) + '"></i>').join('') + '</span>';
// hover or focus a tags badge ([data-tagtip]): a small card listing every tag with its colour
(function () {
  let tip = null, on = null;
  const hide = () => { if (tip) tip.hidden = true; on = null; };
  const show = (el) => {
    if (on === el) return; on = el;
    let L = []; try { L = JSON.parse(el.dataset.tagtip); } catch (e) { return; }
    if (!tip) { tip = document.createElement('div'); tip.className = 'tagtip'; tip.setAttribute('role', 'tooltip'); document.body.appendChild(tip); }
    tip.innerHTML = '<p>' + L.length + ' tag' + (L.length === 1 ? '' : 's') + '</p>' + L.map(([n, c]) => '<span><i class="tdot" style="--tc:' + c + '"></i>' + n.replace(/[&<>]/g, x => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' })[x]) + '</span>').join('');
    tip.hidden = false;
    const r = el.getBoundingClientRect(), w = tip.offsetWidth, h = tip.offsetHeight;
    const below = r.bottom + 8 + h < innerHeight;
    tip.style.left = Math.max(8, Math.min(innerWidth - w - 8, r.left)) + 'px';
    tip.style.top = (below ? r.bottom + 8 : r.top - h - 8) + 'px';
  };
  document.addEventListener('mouseover', (e) => { const el = e.target.closest && e.target.closest('[data-tagtip]'); el ? show(el) : on && hide(); });
  document.addEventListener('focusin', (e) => { const el = e.target.closest && e.target.closest('[data-tagtip]'); el ? show(el) : on && hide(); });
  addEventListener('scroll', hide, true); document.addEventListener('keydown', (e) => { if (e.key === 'Escape') hide(); });
})();
// hover or focus a small icon badge ([data-btip]): a one-line tooltip on the page, so rows can't clip it
(function () {
  let tip = null, on = null;
  const hide = () => { if (tip) tip.hidden = true; on = null; };
  const show = (el) => {
    if (on === el) return; on = el;
    if (!tip) { tip = document.createElement('div'); tip.className = 'btip'; tip.setAttribute('role', 'tooltip'); document.body.appendChild(tip); }
    tip.textContent = el.dataset.btip; tip.hidden = false;
    const r = el.getBoundingClientRect(), w = tip.offsetWidth, h = tip.offsetHeight;
    tip.style.left = Math.max(8, Math.min(innerWidth - w - 8, r.left + r.width / 2 - w / 2)) + 'px';
    tip.style.top = (r.top - h - 8 > 8 ? r.top - h - 8 : r.bottom + 8) + 'px';
  };
  document.addEventListener('mouseover', (e) => { const el = e.target.closest && e.target.closest('[data-btip]'); el ? show(el) : on && hide(); });
  document.addEventListener('focusin', (e) => { const el = e.target.closest && e.target.closest('[data-btip]'); el ? show(el) : on && hide(); });
  addEventListener('scroll', hide, true); document.addEventListener('keydown', (e) => { if (e.key === 'Escape') hide(); });
})();
// list | detail divider: drag to make the list wider or narrower; remembered in this browser
(function rvSplit() {
  const LS = 'lojo-listw', MIN = 300;
  const maxW = (rv) => Math.max(MIN, Math.round(rv.clientWidth * 0.6));
  const saved = () => { try { return +localStorage.getItem(LS) || 0; } catch (e) { return 0; } };
  const save = (w) => { try { w ? localStorage.setItem(LS, w) : localStorage.removeItem(LS); } catch (e) {} };
  const nudge = () => window.dispatchEvent(new Event('resize'));   // bulk bar, ⋯ overflow and the like refit
  function place(rv) {
    const h = rv.querySelector(':scope > .rvsplit'), l = rv.querySelector(':scope > .list');
    if (!h || !l) return;
    h.style.left = (l.offsetLeft + l.offsetWidth) + 'px';
    h.setAttribute('aria-valuenow', Math.round(l.offsetWidth));
  }
  function setW(rv, w) {
    if (w) rv.style.setProperty('--lw', Math.min(maxW(rv), Math.max(MIN, Math.round(w))) + 'px'); else rv.style.removeProperty('--lw');
    place(rv);
  }
  function wire(rv) {
    if (!rv.querySelector(':scope > .list') || !rv.querySelector(':scope > .detail')) return;
    rv.dataset.split = '1'; rv.classList.add('has-split');
    const h = document.createElement('div');
    h.className = 'rvsplit'; h.tabIndex = 0;
    h.setAttribute('role', 'separator'); h.setAttribute('aria-orientation', 'vertical'); h.setAttribute('aria-label', 'Resize the list');
    h.setAttribute('aria-valuemin', MIN);
    h.innerHTML = '<span class="rvsplit__tip" aria-hidden="true"><b>Drag</b> to resize<br><b>Double-click</b> to reset</span>';
    // the hint sits next to the pointer, like the line you're holding
    h.addEventListener('pointermove', (e) => { if (!h.classList.contains('is-drag')) h.style.setProperty('--tipy', (e.clientY - h.getBoundingClientRect().top) + 'px'); });
    rv.appendChild(h);
    if (saved()) setW(rv, saved());
    new ResizeObserver(() => place(rv)).observe(rv);
    h.addEventListener('pointerdown', (e) => {
      if (e.button !== 0) return; e.preventDefault();
      const l = rv.querySelector(':scope > .list'), x0 = e.clientX, w0 = l.offsetWidth;
      h.setPointerCapture(e.pointerId); h.classList.add('is-drag'); document.body.classList.add('is-splitting');
      let raf = 0;
      const move = (ev) => { cancelAnimationFrame(raf); raf = requestAnimationFrame(() => setW(rv, w0 + ev.clientX - x0)); };
      const up = () => {
        h.removeEventListener('pointermove', move); h.classList.remove('is-drag'); document.body.classList.remove('is-splitting');
        save(Math.round(l.offsetWidth)); nudge();
      };
      h.addEventListener('pointermove', move);
      h.addEventListener('pointerup', up, { once: true }); h.addEventListener('pointercancel', up, { once: true });
    });
    h.addEventListener('dblclick', () => { setW(rv, 0); save(0); nudge(); });
    h.addEventListener('keydown', (e) => {
      const l = rv.querySelector(':scope > .list'), d = e.shiftKey ? 64 : 16;
      if (e.key === 'ArrowLeft' || e.key === 'ArrowRight') { e.preventDefault(); setW(rv, l.offsetWidth + (e.key === 'ArrowRight' ? d : -d)); save(Math.round(l.offsetWidth)); nudge(); }
      else if (e.key === 'Home' || e.key === 'Enter') { e.preventDefault(); setW(rv, 0); save(0); nudge(); }
    });
    place(rv);
  }
  const scan = () => document.querySelectorAll('.rv:not([data-split])').forEach(wire);
  const go = () => { scan(); new MutationObserver(() => { clearTimeout(go._t); go._t = setTimeout(scan, 60); }).observe(document.body, { childList: true, subtree: true }); };
  document.readyState === 'loading' ? document.addEventListener('DOMContentLoaded', go) : go();
})();
// phones: tapping a row opens its detail full screen (Inbox, Insights, Questions, Knowledge);
// ← (or the phone's back) returns to the list
(function mDetail() {
  const mq = matchMedia('(max-width:760px)');
  // [list, detail, row]
  const PAIRS = [['.rv > .list', '.rv > .detail', '.items > .item'], ['.wrap2 > .tlist', '.wrap2 > #qDetail', '.titem'], ['.kb > .klist', '.kb > .kdet', '[data-id]']];
  let bar = null, cur = null;
  const shown = (e) => e && (e.offsetParent || getComputedStyle(e).position === 'fixed');
  const listOf = (pr) => [...document.querySelectorAll(pr[0])].find(shown);
  function label() {
    if (cur && cur[0].startsWith('.rv')) {
      const l = listOf(cur), tab = l && l.parentElement.parentElement.querySelector('.rvq--tabs .rvq__c[aria-selected="true"] span, #kTabs .tab[aria-selected="true"], #rtabs .tab[aria-selected="true"]');
      if (tab) return tab.childNodes[0].textContent.trim();
    }
    const h = document.querySelector('main .head h1'); return h ? h.childNodes[0].textContent.trim() : 'Back';
  }
  function count() {
    if (!cur || !cur[0].startsWith('.rv')) return '';
    const l = listOf(cur); if (!l) return '';
    const rows = [...l.querySelectorAll(':scope .items > .item')], at = rows.findIndex(x => x.classList.contains('is-sel'));
    const n = l.querySelector('#kInboxT .lhead__n, #oInboxT .lhead__n');
    return at < 0 ? '' : (at + 1) + ' of ' + (n ? n.title || n.textContent : rows.length);
  }
  function paint() { if (bar) { bar.querySelector('b').textContent = label(); bar.querySelector('em').textContent = count(); } }
  function open(pr) {
    if (!mq.matches) return;
    cur = pr;
    if (!bar) {
      bar = document.createElement('button'); bar.type = 'button'; bar.className = 'mback';
      bar.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m15 18-6-6 6-6"/></svg><b></b><em></em>';
      bar.setAttribute('aria-label', 'Back to the list');
      bar.addEventListener('click', () => { history.state && history.state.mdet ? history.back() : close(); });
      document.body.appendChild(bar);
    }
    if (!document.body.classList.contains('m-det')) { document.body.classList.add('m-det'); try { history.pushState({ mdet: 1 }, ''); } catch (e) {} }
    paint(); window.dispatchEvent(new Event('resize'));
    const d = [...document.querySelectorAll(pr[1])][0]; if (d) { d.scrollTop = 0; const kb = d.querySelector('.kbody'); if (kb) kb.scrollTop = 0; }
  }
  function close() {
    document.body.classList.remove('m-det');
    const l = cur && listOf(cur), s = l && l.querySelector('.is-sel, [aria-selected="true"], [aria-current="true"]'); if (s) s.scrollIntoView({ block: 'center' });
  }
  // capture: decide before the page redraws the row
  document.addEventListener('click', (e) => {
    if (!mq.matches || document.body.classList.contains('m-det')) return;
    const path = e.composedPath().filter(x => x.matches);
    for (const pr of PAIRS) {
      const li = path.findIndex(x => x.matches(pr[0])); if (li < 0) continue;
      const row = path.findIndex(x => x.matches(pr[2])); if (row < 0 || row > li) return;
      // a control inside the row (checkbox, source link, Try now…) does its own thing
      const ctl = path.findIndex(x => x.matches('.bk, button, a, input, label, select, [role="button"]'));
      if (ctl >= 0 && ctl < row) return;
      setTimeout(() => open(pr), 0); return;
    }
  }, true);
  document.addEventListener('keydown', (e) => { if (!mq.matches || e.key !== 'Enter' || !e.target.closest) return; const pr = PAIRS.find(p => e.target.closest(p[0] + ' ' + p[2]) || (e.target.matches(p[2]) && e.target.closest(p[0]))); if (pr) setTimeout(() => open(pr), 0); });
  // approving moves on to the next draft: keep the bar's "3 of 965" right
  new MutationObserver(() => { if (document.body.classList.contains('m-det')) requestAnimationFrame(paint); }).observe(document.body, { subtree: true, attributes: true, attributeFilter: ['class'] });
  window.addEventListener('popstate', () => { if (document.body.classList.contains('m-det')) close(); });
  mq.addEventListener('change', () => { if (!mq.matches) document.body.classList.remove('m-det'); });
})();
const KEY = 'lojo-poc-v2';
function load() {
  try { const s = JSON.parse(sessionStorage.getItem(KEY)); if (s && s.v === 2) return s; } catch (e) {}
  return SEED();
}
let ST = load();
// the Oslo workspace is a pet insurer in the UAE: same ids, its own documents, questions and answers
if ((ST.workspaces || []).some(w => w.current && w.slug === 'oslo')) {
  const OD = { d1: ['Plans and prices 2026.pdf', 14], d2: ['Help Center export.md', 62], d3: ['Claims guide.pdf', 6], d4: ['Cancellation and refunds policy.docx', 4], d5: ['Sales call notes — Q3.docx', 22],
    d6: ['Welcome pack.pdf', 9], d7: ['Policy wording 2026.pdf', 11], d8: ['Vet network list.md', 8], d9: ['Payments FAQ.docx', 5], d10: ['Pre-existing conditions guide.docx', 7] };
  DOCS.forEach(d => { if (OD[d.id]) { d.name = OD[d.id][0]; d.pages = OD[d.id][1]; } });
  const OQ = { q1: 'Is dental cleaning covered on the Plus plan?', q2: 'How long do I have to cancel for a full refund?', q3: 'What does the Basic plan cover?', q4: 'How do I make a claim?',
    q5: 'Can I move from Basic to Plus in the middle of the year?', q6: 'What does a new member get in the welcome pack?', q7: 'Which payment methods can I use?', q8: 'Can I pay monthly?',
    q9: 'Which vets can I visit?', q10: 'What if my vet is not in the network?', q11: 'Are pre-existing conditions covered?', q12: 'How long is the waiting period?',
    q13: 'Is my pet covered when we travel outside the UAE?', q14: 'Up to what age can I insure my pet?', q15: 'Can I see my policy documents online?', q16: 'Do I get money back if I cancel an annual plan?',
    q17: 'Is there a discount for a second pet?', q18: 'How fast are claims paid?', q19: 'How do I reset my password in the Oslo app?', q20: 'Can I change the email on my policy?',
    q21: 'Do you cover exotic pets like rabbits?', q22: 'What is the excess on the Premium plan?', q23: 'How long do you keep my pet’s medical records?', q24: 'How do I contact Oslo?',
    q26: 'Is there a discount for new members right now?', q27: 'Do you have a Ramadan offer?', q28: 'Do new members get a free pet ID tag?', q29: 'Is the first vet check-up free?' };
  QUESTIONS.forEach(q => { if (OQ[q.id]) q.q = OQ[q.id]; });
  const OG = { g1: ['The Premium plus add-on', 'Mentioned, but no document says what it adds or what it costs.'], g2: ['Premium excess', 'Both documents say an excess applies. Neither gives the amount.'],
    g3: ['Medical records retention', 'The retention period is referred to but is not in the documents.'], g4: ['Claims team response time', 'The response time is never stated.'], g5: ['Out-of-network limit', 'The limit for vets outside the network is never given.'] };
  GAPS.forEach(g => { if (OG[g.id]) { g.term = OG[g.id][0]; g.why = OG[g.id][1]; g.where = g.where.map(w => [w[0], w[1], g.term + ' is mentioned here without details.']); } });
  const OR = {
    r1: [[['d1', 'p. 4', 'Plus and Premium cover one dental cleaning a year, up to AED 500.'], ['d5', 'Call, 12 Aug', 'Told the customer Plus covers dental cleaning.'], ['d2', 'Dental · 9 months old', 'Dental cleaning is only on Premium.']],
      'Yes. Plus and Premium cover one dental cleaning a year, up to AED 500. The Help Center still says Premium only; that page is 9 months old and conflicts with the 2026 plans.', 'Yes. Plus and Premium cover one dental cleaning a year, up to AED 500. Basic does not cover dental care.', 'No. Dental cleaning is only on the Premium plan.'],
    r2: [[['d4', '§2', 'Members can cancel within 14 days for a full refund. After that, refunds cover the unused months.']], '14 days for a full refund. After that, you get back the unused months.', 'Cancel within 14 days of buying for a full refund. After 14 days you get back the unused months only.'],
    r3: [[['d1', 'p. 2', 'Basic covers accidents and illness up to AED 10,000 a year. No dental or routine care.']], 'Accidents and illness, up to AED 10,000 a year.', 'Basic covers accidents and illness up to AED 10,000 a year. Routine care and dental are on Plus and Premium.'],
    r4: [[['d3', 'pp. 2–4', 'Pay the vet, then upload a photo of the paid invoice in the Oslo app with your pet’s name and the reason for the visit.']], 'Pay the vet, then upload the paid invoice in the Oslo app.', '1. Pay the vet. 2. Open the Oslo app and tap Claim. 3. Upload a photo of the paid invoice and add your pet’s name and the reason for the visit.'],
    r5: [[['d1', 'p. 6', 'Upgrades start straight away and are charged from that day. Downgrades apply at renewal.']], 'Yes. The upgrade starts straight away and you pay the difference from that day.', 'Yes. Moving up to Plus starts straight away and you pay the difference from that day. Moving down waits for your renewal.'],
    r6: [[['d6', 'p. 1', 'New members get a welcome call, a pet ID tag and the Oslo app with their policy inside.']], 'A welcome call, a pet ID tag and your policy in the Oslo app.', 'Every new member gets a short welcome call, a pet ID tag and their policy in the Oslo app.'],
    r7: [[['d9', '§1', 'We accept Visa, Mastercard, Apple Pay and bank transfer.']], 'Visa, Mastercard, Apple Pay and bank transfer.', 'You can pay by Visa, Mastercard or Apple Pay, or by bank transfer.'],
    r8: [[['d9', '§4', 'Monthly payments are available on all plans at no extra cost.'], ['d1', 'p. 5', 'Annual payment saves 10%.']], 'Yes, on every plan. Paying for the year saves 10%.', 'Yes, every plan can be paid monthly at no extra cost. Paying for the whole year saves 10%.'],
    r9: [[['d8', 'Network', 'Any licensed vet clinic in the UAE. 140 clinics bill Oslo directly.']], 'Any licensed vet in the UAE. 140 clinics bill Oslo directly.', 'You can visit any licensed vet in the UAE. At 140 network clinics you don’t pay at all: they bill Oslo directly.'],
    r10: [[['d8', 'Outside the network', 'Pay the clinic yourself and claim in the app. You are paid back within 3 working days.']], 'Pay the clinic, then claim in the app. You are paid back within 3 working days.', 'You pay the clinic yourself, then claim in the Oslo app. The money is back in your account within 3 working days.'],
    r11: [[['d10', '§2', 'Conditions that showed signs before the policy started are not covered.']], 'No. Conditions that showed signs before your policy started are not covered.', 'No. Anything that showed signs before your policy started isn’t covered. New conditions after that are.'],
    r12: [[['d10', '§4', 'Illness cover starts after 14 days. Accidents are covered from day one.']], '14 days for illness. Accidents are covered from day one.', 'Accidents are covered from the first day. Illness is covered after a 14-day waiting period.'],
    r13: [[['d7', 'p. 3', 'Cover applies in the GCC for trips of up to 30 days.']], 'Yes, in the GCC, for trips of up to 30 days.', 'Yes, anywhere in the GCC for trips of up to 30 days.'],
    r14: [[['d7', 'p. 2', 'Dogs and cats can join from 8 weeks up to 8 years old, and stay covered for life.']], 'From 8 weeks to 8 years old to join. Cover then continues for life.', 'Your dog or cat can join from 8 weeks up to 8 years old. Once in, they stay covered for life.'],
    r15: [[['d7', 'p. 8', 'Members can see and download their policy in the Oslo app under Documents.'], ['d2', 'Your policy', 'All documents are in the app.']], 'Yes. Open the Oslo app and go to Documents.', 'Yes. In the Oslo app, go to Documents to see or download your policy.'],
    r16: [[['d4', '§3', 'Annual plans cancelled after 14 days are refunded for whole unused months.'], ['d9', '§2', 'Annual plans renew unless cancelled 14 days before.']], 'Within 14 days: a full refund. After that, whole unused months.', 'Cancel within 14 days for a full refund. Later, you get back whole unused months. Annual plans renew unless you cancel 14 days before.'],
    r17: [[['d2', 'Contact us', 'Call 800 OSLO (800 6756), Sunday to Thursday 9:00–18:00, or email care@oslo.ae.']], 'Call 800 OSLO (800 6756), Sunday to Thursday 9:00–18:00, or email care@oslo.ae.', 'Call 800 OSLO (800 6756), Sunday to Thursday 9:00–18:00, or email care@oslo.ae. The Help Center is open all the time.'],
    r19: [[['d1', 'p. 12', 'New members: 15% off the first year, until 31 January.']], 'Yes. New members get **15% off** the first year, until 31 January.', 'Yes: 15% off the first year for new members, until 31 January.'],
    r20: [[['d1', 'p. 13', 'Ramadan: one month free for new annual plans bought during Ramadan.']], 'Yes. Buy an annual plan during Ramadan and get one month free.', 'Yes. Every annual plan bought during Ramadan gets one month free.'],
    r21: [[['d6', 'p. 8', 'Send a free pet ID tag to new members while stock lasts.']], 'Yes, while stock lasts.', 'Yes, while stock lasts: every new member is sent a free pet ID tag.'],
    r22: [[['d6', 'p. 9', 'The first check-up at a network vet is free during the current offer.']], 'Yes, at a network vet, during the current offer.', 'Yes, the first check-up at a network vet is free during the current offer.'],
  };
  DRAFTS.forEach(d => { const o = OR[d.id]; if (!o) return; d.src = o[0]; d.draft = o[1]; d.redraft = o[2]; if (o[3]) d.alt = o[3]; });
  Object.assign(CONCEPTS, { claim: ['claim', 'invoice', 'paid back', 'reimburs'], vet: ['vet', 'clinic', 'network'], dental: ['dental', 'teeth', 'cleaning'], cover: ['cover', 'covered', 'policy', 'pre-existing', 'waiting'] });
}
// the two sample workspaces are always there; the ones you create (made) join them
if (ST.workspaces) {
  if (!ST.workspaces.some(w => w.slug === 'drapewell')) ST.workspaces.push({ id: 'w8', name: 'Drapewell', slug: 'drapewell', region: 'Europe · Frankfurt' });
  if (!ST.workspaces.some(w => w.slug === 'oslo')) ST.workspaces.push({ id: 'w1', name: 'Oslo', slug: 'oslo', region: 'Europe · Frankfurt' });
  ST.workspaces = ST.workspaces.filter(w => w.slug === 'oslo' || w.slug === 'drapewell' || w.made);
  if (!ST.workspaces.some(w => w.current)) ST.workspaces.find(w => w.slug === 'drapewell').current = true;
  // ?ws=oslo opens that workspace, so a link can point at one draft (build.html?ws=oslo&sel=r19)
  { const to = new URLSearchParams(location.search).get('ws'); if (ST.workspaces.some(w => w.slug === to)) { ST.workspaces.forEach(w => { w.current = w.slug === to; }); try { sessionStorage.setItem(KEY, JSON.stringify(ST)); } catch (e) {} } }
  // people added to the seed later (Drapewell' team) join sessions from before
  if (ST.people) PEOPLE_SEED().filter(x => /^p([6-9]|10)$/.test(x.id) && !ST.people.some(p => p.id === x.id)).forEach(x => ST.people.push(x));
  // roles in removed workspaces go too; the old second workspace's roles move to Drapewell
  (ST.people || []).forEach(p => { const ws = p.ws || {};
    if (ws.w2 && !ws.w8) ws.w8 = ws.w2;
    Object.keys(ws).forEach(k => { if (!ST.workspaces.some(w => w.id === k)) delete ws[k]; }); });
}
// documents and drafts lojo made during the demo (a question added from a gap, drafted from the document sent for it)
(ST.xdocs || []).forEach(d => { if (!DOCS.some(x => x.id === d.id)) DOCS.push(d); });
(ST.xdrafts || []).forEach(d => { if (!DRAFTS.some(x => x.id === d.id)) DRAFTS.push(d); });
ST.people = ST.people || PEOPLE_SEED();
// a new workspace: it opens with WS_TEMPLATE (same Inbox, starter tags, default rules) and you as its Admin
function wsMake(name) {
  const base = name.toLowerCase().replace(/[^\p{L}\p{N}]+/gu, '-').replace(/^-|-$/g, '') || 'workspace'; let slug = base, n = 2;
  while (ST.workspaces.some(w => w.slug === slug)) slug = base + '-' + n++;
  const w = { id: 'w' + Date.now().toString(36), name, slug, region: 'Europe · Frankfurt', made: true };
  ST.workspaces.push(w); if (ST.people[0]) (ST.people[0].ws = ST.people[0].ws || {})[w.id] = 'admin';
  return w;
}
const wsOpen = (w) => ST.workspaces.forEach(x => { x.current = x.id === w.id; });
// setup (onboarding.html) hands over the workspace's name and the drafts made there
try { const h = JSON.parse(sessionStorage.getItem('lojo-onboarding'));
  if (h && h.workspace) { sessionStorage.removeItem('lojo-onboarding');
    const w = ST.workspaces.find(x => x.id === h.wsId) || ST.workspaces.find(x => x.name.toLowerCase() === h.workspace.toLowerCase()) || wsMake(h.workspace); wsOpen(w);
    if (w.made && (h.queue || []).length) { ST.wsData = ST.wsData || {}; ST.wsData[w.id] = h.queue; }
    sessionStorage.setItem(KEY, JSON.stringify(ST)); } } catch (e) {}
ST.companies = ST.companies || COMPANIES_SEED();
ST.staff = ST.staff && ST.staff.every(x => x.state) ? ST.staff : STAFF_SEED();
ST.support = ST.support || SUPPORT_SEED();
ST.platformLog = ST.platformLog || PLOG_SEED();
ST.sops = ST.sops || SOP_SEED();
// ZIWO joined the connected sources: add it once to sessions saved before it
if (!ST.__apps2) { ST.apps = Object.assign({ notion: true, website: true, gmail: true }, ST.apps || {}, { ziwo: true }); ST.__apps2 = true; ST.__appsSeeded = true; }
ST.sopLinks = ST.sopLinks || { r2: { sop: 'SOP-BIL-001', step: 1 }, r18: { sop: 'SOP-CLM-002', step: 0 } };
// the position and description someone gave when they joined (auth.html?s=profile)
try { const pf = JSON.parse(sessionStorage.getItem('lojo-profile')); const me = pf && ST.people.find(p => p.email === pf.email); if (me) { me.title = pf.title; me.about = pf.about; } } catch (e) {}
function save() { try { sessionStorage.setItem(KEY, JSON.stringify(ST)); } catch (e) {} refreshNav(); }
// ---------- Priority rules: one structure for every workspace ----------
// Each workspace has its own copy (ST.prioRules[workspace id]); a new workspace starts from these defaults.
// An area's keywords put a question in it and set where its priority starts; signals move it one level.
const PRIO_NAMES = ['No priority', 'Low', 'Medium', 'High', 'Urgent'];
const PRIO_DEFAULT = () => ({
  areas: [
    { id: 'a1', name: 'Safety', level: 4, words: 'injur, hurt, fell on, fell down, fell off, fallen, caught fire, burned, burnt, electric shock, electrical shock, accident, unsafe, danger, choke, choking' },
    { id: 'a2', name: 'Legal & complaints', level: 4, words: 'complain, lawyer, legal action, court, lawsuit, consumer protection, scam, fraud' },
    { id: 'a3', name: 'Refunds & payments', level: 3, words: 'refund, rembours, money back, chargeback, charged twice, cancel, deposit, invoice, instalment, installment, payment, pay by, pay with, pay in, tabby, tamara' },
    { id: 'a4', name: 'Security & data', level: 3, words: 'sso, saml, okta, security, gdpr, stored, export their data, export my data, export our data, password, 2fa, breach, encrypt' },
    { id: 'a5', name: 'Warranty & repairs', level: 3, words: 'warrant, guarantee, repair, broken, damag, defect, not working, stopped working, faulty, replace, fix' },
    { id: 'a6', name: 'Pricing & quotes', level: 2, words: 'price, pricing, cost, plan, subscription, tier, rate limit, quote, estimate, discount, special offer, promo, how much, expensive, cheap, fee' },
    { id: 'a7', name: 'Delivery & installation', level: 2, words: 'deliver, install, fitting, schedul, resched, appointment, visit, measur, how long, timeline, lead time, when will' },
    { id: 'a8', name: 'Product info', level: 1, words: 'fabric, blackout, sheer, curtain, blind, shade, colour, color, material, clean, wash, care, motoris, motoriz, remote, track, rod, thermal, energy, light, privacy, smart, style' },
  ],
  // priority comes from how often customers asked: High from `high` asks, Medium from `medium`, otherwise Low
  high: 10, medium: 3,
  fallback: 2,   // a question that fits no area
  signals: { hot: true, conflict: true, gap: true, rare: true },
});
const curWsId = () => ((ST.workspaces || []).find(w => w.current) || {}).id || 'w1';
function prioRules(ws) { ST.prioRules = ST.prioRules || {}; const id = ws || curWsId(); if (!ST.prioRules[id]) ST.prioRules[id] = PRIO_DEFAULT(); return ST.prioRules[id]; }
// High from `high` asks, Medium from `medium` (always below High)
const prioCuts = () => { const R = prioRules(), H = Math.max(2, +R.high || 10); return { H, M: Math.max(1, Math.min(+R.medium || 3, H - 1)) }; };
// ---------- Validity: when an approved answer may be used ----------
// ST.valid[id]: nothing = always. until {from?, to} · yearly {from, to as MM-DD} · while {cond, owner, check}. Two rules per workspace (Settings › Time-limited answers).
const VMON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
const vPad = (n) => String(n).padStart(2, '0');
const vIso = (d) => d.getFullYear() + '-' + vPad(d.getMonth() + 1) + '-' + vPad(d.getDate());
const vDay = (iso) => { const [y, m, d] = iso.split('-').map(Number); return new Date(y, m - 1, d); };
const vAdd = (iso, n) => { const d = vDay(iso); d.setDate(d.getDate() + n); return vIso(d); };
const vDiff = (a, b) => Math.round((vDay(b) - vDay(a)) / 864e5);
const vToday = () => vIso(new Date());
// 02-29 falls back to 28 Feb in a short year
const vOn = (y, md) => { const [m, d] = md.split('-').map(Number); return y + '-' + vPad(m) + '-' + vPad(Math.min(d, new Date(y, m, 0).getDate())); };
const vShort = (iso) => { const [y, m, d] = iso.split('-').map(Number); return d + ' ' + VMON[m - 1] + (y !== new Date().getFullYear() && Math.abs(vDiff(vToday(), iso)) > 180 ? ' ' + y : ''); };
const vMd = (md) => { const [m, d] = md.split('-').map(Number); return d + ' ' + VMON[m - 1]; };
const validRules = () => Object.assign({ remind: 7, end: 'stop' }, (ST.validRules || {})[curWsId()]);
function saveValidRules(r) { ST.validRules = ST.validRules || {}; ST.validRules[curWsId()] = r; save(); }
// ---------- Seasons: a named, yearly time limit with an icon. ST.valid[id] = {k:'season', s}. Kept per workspace: own seasons and changed dates ----------
// fixed: MM-DD to MM-DD. hijri: found in the Umm al-Qura calendar, so the dates move by themselves each year. bf: the Friday after the 4th Thursday of November, to Monday
const SEASONS = [
  { id: 'ramadan', icon: '🌙', name: 'Ramadan', re: /\bramadh?an\b|\biftar\b|رمضان/i, hijri: (m) => m === 9 },
  { id: 'eidf', icon: '🎉', name: 'Eid al-Fitr', re: /\beid\b(?! al-?\s?adha)|عيد الفطر/i, hijri: (m, d) => m === 10 && d <= 3 },
  { id: 'eida', icon: '🐑', name: 'Eid al-Adha', re: /\beid al-?\s?adha\b|عيد الأضحى/i, hijri: (m, d) => m === 12 && d >= 10 && d <= 13 },
  { id: 'valentine', icon: '💝', name: 'Valentine’s', re: /\bvalentine/i, from: '02-01', to: '02-14' },
  { id: 'summer', icon: '☀️', name: 'Summer', re: /\bsummer (sale|offer|deal|discount|promo)/i, from: '06-01', to: '08-31' },
  { id: 'blackfriday', icon: '🛍️', name: 'Black Friday', re: /\bblack friday\b|\bcyber monday\b/i, bf: 1 },
  { id: 'christmas', icon: '🎄', name: 'Christmas', re: /\bchristmas\b|\bxmas\b/i, from: '12-01', to: '12-25' },
];
const seasBox = () => { const all = ST.seasons || {}, x = all[curWsId()] || {}; return { own: x.own || [], fix: x.fix || {} }; };
function seasSave(x) { ST.seasons = ST.seasons || {}; ST.seasons[curWsId()] = x; save(); }
const seasAll = () => SEASONS.concat(seasBox().own);
const seasGet = (id) => seasAll().find(s => s.id === id);
const seasMoves = (s) => !!(s.hijri || s.bf);
const seasMemo = {};
function seasHijri(s, t) {
  const key = s.id + t; if (seasMemo[key]) return seasMemo[key];
  const f = new Intl.DateTimeFormat('en-u-ca-islamic-umalqura-nu-latn', { month: 'numeric', day: 'numeric' }); let from = null;
  for (let i = -40; i < 420; i++) { const iso = vAdd(t, i), d = vDay(iso); d.setHours(12); const p = f.formatToParts(d), n = (k) => +p.find(x => x.type === k).value, on = s.hijri(n('month'), n('day'));
    if (on && !from) from = iso;
    if (!on && from) { const to = vAdd(iso, -1); if (to >= t) return (seasMemo[key] = { from, to }); from = null; } }
  return null;
}
// the season's current run, or the next one: { from, to } as dates. usual: skip the workspace's own dates
function seasRun(id, usual) {
  const s = seasGet(id); if (!s) return null; const t = vToday(), y = +t.slice(0, 4), fx = usual ? null : seasBox().fix[id];
  if (seasMoves(s)) {
    const bf = (yy) => { const th = 1 + (11 - new Date(yy, 10, 1).getDay()) % 7 + 21, fr = vOn(yy, '11-' + vPad(th + 1)); return { from: fr, to: vAdd(fr, 3) }; };
    const r = s.bf ? (bf(y).to >= t ? bf(y) : bf(y + 1)) : seasHijri(s, t);
    // changed dates hold for that year's run only; once it is over, or for the next one, the calendar decides again
    if (fx && Math.abs(vDiff(fx.from, fx.for)) < 60) { if (fx.to >= t) return { from: fx.from, to: fx.to }; if (r && r.from === fx.for) { const n = s.bf ? bf(y + 1) : seasHijri(s, vAdd(r.to, 1)); return n; } }
    return r;
  }
  const a = (fx || s).from, z = (fx || s).to;
  for (const yy of [y - 1, y, y + 1]) { const to = vOn(z < a ? yy + 1 : yy, z); if (to >= t) return { from: vOn(yy, a), to }; }
}
const seasDates = (id) => { const r = seasRun(id); return r ? vShort(r.from) + ' – ' + vShort(r.to) : ''; };
// st: always · before (not started) · on · soon (the owner is asked) · ended · off (out of season) · due (check missed) · paused; live: may lojo use it today?
function validInfo(id) {
  const v = (ST.valid || {})[id]; if (!v) return { st: 'always', live: true };
  const t = vToday(), R = validRules(), keep = R.end === 'keep';
  const run = (end) => { const left = vDiff(t, end), ok = v.let === end; return { st: left <= R.remind && !ok ? 'soon' : 'on', live: true, left, end, ok }; };
  if (v.k === 'until') {
    if (v.from && t < v.from) return { st: 'before', live: false, next: v.from };
    return t > v.to ? { st: 'ended', live: keep && v.let !== v.to, end: v.to } : run(v.to);
  }
  if (v.k === 'season') { const r = seasRun(v.s); return !r ? { st: 'always', live: true } : t >= r.from ? run(r.to) : { st: 'off', live: false, next: r.from }; }
  if (v.k === 'yearly') {
    const md = t.slice(5), y = +t.slice(0, 4), wrap = v.to < v.from;
    if (wrap ? md >= v.from || md <= v.to : md >= v.from && md <= v.to) return run(vOn(wrap && md >= v.from ? y + 1 : y, v.to));
    return { st: 'off', live: false, next: vOn(md < v.from ? y : y + 1, v.from) };
  }
  if (v.off) return { st: 'paused', live: false };
  const left = vDiff(t, v.check);
  return { st: left < 0 ? 'due' : left <= R.remind ? 'soon' : 'on', live: left >= 0 || keep, left, end: v.check };
}
// sample internal note on an Oslo draft
if (!ST.inotes) ST.inotes = { r8: [{ text: 'Finance is reviewing invoicing for Starter. Check with them before approving.', by: 'Sofie Berg', at: Date.now() - 3 * 36e5 }] };
// sample: one approved Oslo offer that is about to end
if (!ST.valid) { ST.valid = { r22: { k: 'until', to: vAdd(vToday(), 5) } }; if (!ST.decisions.r22) ST.decisions.r22 = { status: 'approved', at: 'Tue 29 Sep' }; }
// Source priority (spec B6): 'together' (default) searches every source at once; 'order' drafts from the first ranked source that answers.
// Sources left unranked are searched after, together. Set in Settings › Source priority; Sources and Review show it read-only.
const SRC_META = { upload: ['Uploaded files', 'Documents you upload', 'U', '#6B6B6B'], agents: ['Agents’ replies', 'Replies your team already sent customers', 'A', '#7A5AF8'], notion: ['Notion', 'Pages & wikis', 'N', '#1A1A1A'], website: ['Website', 'Public web pages', 'W', '#3E6FA6'], gmail: ['Gmail', 'Email threads', 'G', '#C5221F'], ziwo: ['ZIWO', 'Call recordings', 'Z', '#0E9F6E'], slack: ['Slack', 'Channels & threads', 'S', '#4A154B'], respondio: ['respond.io', 'Customer chats', 'r', '#448AFF'], maqsam: ['Maqsam', 'Call recordings', 'M', '#0B7A75'], aircall: ['Aircall', 'Call recordings', 'A', '#00A67E'] };
function srcPrioPool() {
  const kurt = ((ST.workspaces || []).find(w => w.current) || {}).slug === 'drapewell';
  const apps = kurt ? ['notion', 'website', 'respondio'].concat(Object.keys(ST.kapps || {})) : Object.keys(ST.apps || { notion: 1, website: 1, gmail: 1 }).filter(k => (ST.apps || {})[k] !== false);
  return [...new Set(['upload', 'agents'].concat(apps))].filter(id => SRC_META[id]).map(id => ({ id, name: SRC_META[id][0], sub: SRC_META[id][1], mono: SRC_META[id][2], color: SRC_META[id][3] }));
}
function srcPrio() {
  const pool = srcPrioPool(), ids = pool.map(x => x.id), order = (ST.srcOrder || []).filter(id => ids.includes(id));
  const on = ST.srcPrioMode === 'order' && order.length > 0, nm = (id) => (pool.find(x => x.id === id) || { name: id }).name;
  return { on, order, pool, nm, rest: ids.filter(id => !order.includes(id)) };
}
const GAP_WORDS = { g1: /enterprise/i, g2: /chargeback fee/i, g3: /retention/i, g4: /onboarding manager/i, g5: /over the limit|requests per second|burst/i };
const DRAFT_GAP_RE = /\b(no (documents?|sources?|information)\b|(the )?(documents?|sources?|records?|materials?) (do(es)? not|don.t|did not|never) (confirm|mention|specify|say|state|provide|cover|include|explain|list|define|detail)|not (specified|mentioned|stated|confirmed|provided|covered|defined|detailed) in the (provided )?(documents?|sources?)|no (specific|explicit) (information|mention|details?))/i;
// Trusted sources: an answer is approved without a person only when every source it cites is trusted,
// it doesn't rely on a gap, its sources agree, and nobody has rejected it. Kept per workspace.
const TRUST_IC = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l7 3v5c0 4.5-3 8.3-7 10-4-1.7-7-5.5-7-10V6z"/><path d="m9 12 2 2 4-4"/></svg>';
const trustBox = () => { const all = ST.trust = ST.trust || {}, w = curWsId(); return all[w] = all[w] || { on: {}, fill: {} }; };
const trustOn = (id) => !!trustBox().on[id];
const trustAll = (origins, map) => origins.length > 0 && origins.every(o => map[o]);
function trustSet(id, on) { const T = trustBox(); if (on) T.on[id] = { by: ST.me || '', at: Date.now() }; else delete T.on[id]; save(); }
const trustDw = () => ((ST.workspaces || []).find(w => w.current) || {}).slug === 'drapewell';
const trustNames = (origins) => origins.map(o => (SRC_META[o] || [o])[0]).join(' and ');
// Oslo drafts cite uploaded files only
const trustOsloOk = (r) => !!(r && !r.own && r.draft && (r.src || []).length && !r.conflict && !GAPS.some(g => !ST.gaps[g.id] && r.src.some(x => GAP_WORDS[g.id].test(x[2]))));
function savePrioRules(r, ws) { ST.prioRules = ST.prioRules || {}; ST.prioRules[ws || curWsId()] = r; save(); }
// keywords match the start of a word: "refund" finds refunds and refunded
const prioRe = (words) => { const w = String(words || '').split(',').map(x => x.trim().toLowerCase()).filter(Boolean).map(x => x.replace(/[.*+?^${}()|[\]\\]/g, '\\$&').replace(/\s+/g, '\\s+'));
  return w.length ? new RegExp('\\b(' + w.join('|') + ')', 'i') : null; };

function decision(r) {
  if (ST.decisions[r.id]) return ST.decisions[r.id];
  const f = !trustDw() && trustBox().fill.upload;
  return f && trustOsloOk(r) ? { status: 'approved', auto: true, by: 'lojo', ts: f, at: 'today' } : { status: 'pending' };
}
function answerOf(r) { const d = decision(r); return d.answer || (d.pick && d.pick === r.conflict && r.alt) || (d.redrafted ? r.redraft : r.draft); }
function allQuestions() { return QUESTIONS.concat(ST.extra); }
// every time a question came in: channel (c chat, e email, k call, d documents), day in October, hour
const ASKED = {
  q22: 'k2.10 e6.14 c9.11 c13.15 k15.10 c17.9 e18.16 c19.11', q9: 'd4.9 c4.15 c8.10 e12.14 c16.11 c18.15 c19.9',
  q1: 'd4.10 e6.11 c11.9 k14.13 c16.10 e19.10', q21: 'e5.15 c10.12 c15.14 c18.10 e19.13', q10: 'c4.11 d4.12 c13.16 c18.14',
  q5: 'k4.11 c9.10 c17.15', q8: 'e6.10 c12.11 e17.9', q2: 'c3.14 c16.9 c19.15', q23: 'k8.10 c14.11 k18.12',
  q17: 'k5.9 c15.10', q16: 'e3.11 c13.14', q4: 'c7.10 d4.13', q7: 'c9.9 c17.10', q12: 'c11.15 k18.11',
  q19: 'c12.9 c16.16', q20: 'e14.10 c18.9', q3: 'd4.14 c19.12', q11: 'k3.15 e9.10', q14: 'e7.11',
};
const ASKS = Object.fromEntries(Object.entries(ASKED).map(([id, v]) => [id, v.split(' ').map(t => { const [d, h] = t.slice(1).split('.'); return { ch: t[0], at: new Date(2026, 9, +d, +h) }; })]));
const asksFor = (id) => (ASKS[id] || []).concat(...Object.keys(ST.merged || {}).filter(k => ST.merged[k] === id).map(k => ASKS[k] || []));
// ---------- One Inbox for every workspace ----------
// WS_TEMPLATE is what a new workspace starts with. The Inbox itself (build.py, "The Inbox") is the same code everywhere:
// inboxLoad() gives it a workspace's data, always in the same shape. Change the Inbox once and every workspace has it.
const WS_TEMPLATE = {
  tags: [   // a question goes under the first one that fits
    { id: 'tp-bill', name: 'Orders & billing', color: 'green', description: 'Orders, invoices, payments, cancellations and refunds.', re: /invoice|refund|pay(ment)?\b|billing|cancel|order|chargeback/i },
    { id: 'tp-acc', name: 'Account & security', color: 'violet', description: 'Signing in, users, data and security.', re: /\bsso|saml|okta|sign|login|password|security|\bdata\b|export|encrypt/i },
    { id: 'tp-buy', name: 'Before buying', color: 'blue', description: 'Products, plans, prices, quotes and offers.', re: /price|pricing|cost|\bplan|discount|offer|quote|trial|product/i },
    { id: 'tp-use', name: 'Getting started', color: 'amber', description: 'Setting up and using what they bought.', re: /set ?up|start|onboard|install|how do|how to|use\b/i },
  ],
};
const OSLO_TAGS = [   // claims before billing: a vet bill is a claim
  { id: 'ot4', name: 'Claims', description: 'Vet bills and claims.', re: /vet|clinic|claim|bill\b/i },
  { id: 'ot1', name: 'Billing', description: 'Invoices, refunds, chargebacks and payments.', re: /invoice|refund|rembours|chargeback|pay(ment)?\b|billing/i },
  { id: 'ot2', name: 'Plans & access', description: 'Plans, tiers, SSO, onboarding and limits.', re: /\bplan|sso|saml|okta|onboard|rate limit|enterprise|growth|scale|starter/i },
  { id: 'ot3', name: 'Data & security', description: 'Where data lives, exports and security.', re: /\bdata\b|security|export|stored|gdpr/i },
];
const DW_TAG_IDS = { 'Post-installation': 't-post', 'Pre-installation': 't-pre', 'Pre-payment': 't-pay' };
const curWs = () => (ST.workspaces || []).find(w => w.current) || {};
const inboxKey = (w) => w.slug === 'drapewell' ? 'lojo-drapewell-v4' : 'lojo-inbox-' + w.id;
const tagFor = (tags, q) => (tags.find(t => t.re.test(q)) || {}).name || null;
// tag name -> id in a workspace's data
const inboxTagIds = (DATA) => Object.fromEntries(DATA.tags.map(t => [t.name, t.id || DW_TAG_IDS[t.name]]));
const inboxSeed = (DATA) => ({ v: 4, tags: DATA.tags.map(t => ({ id: t.id || DW_TAG_IDS[t.name], name: t.name, color: t.color, description: t.description, created_at: '2026-10-01T09:00:00Z' })), ov: {}, gov: {}, qov: {}, added: [], n: 1 });
function inboxLoad(done, fail) {
  const w = curWs();
  if (w.slug !== 'drapewell') { setTimeout(() => { const d = w.slug === 'oslo' ? osloInbox() : madeInbox(w); done(d.review, d.questions); }, 0); return; }
  let left = 2;
  ['drapewell-review.js', 'drapewell-questions.js'].forEach(f => {
    const s = document.createElement('script'); s.src = 'assets/' + f + '?v=__DWV__';   // a new build of the data gets a new URL, so no stale copy is used
    s.onload = () => { if (!--left) done(window.DRAPEWELL_REVIEW, window.DRAPEWELL_QUESTIONS); }; s.onerror = fail; document.head.appendChild(s);
  });
}
// Oslo: its drafts, questions and gaps live in the shared state, which the Dashboard, Knowledge and Distribute read too.
// x: fields the Inbox takes as they are · now: what the shared state says today, which wins over the Inbox's own copy
function osloInbox() {
  const qs = allQuestions(), F = ST.draftFailed || {}, A = ST.answered || {}, name = (id) => (docById(id) || { name: id }).name, textOf = (id) => (qs.find(q => q.id === id) || { q: '' }).q;
  const asked = (id) => Math.max((ST.asks || {})[id] || 0, asksFor(id).length, 1);
  const iso = (d) => { if (d.ts) return new Date(d.ts).toISOString(); const t = new Date(String(d.at || '').replace(/^[A-Za-z]{3} /, '') + ' 2026'); return isNaN(t) ? undefined : t.toISOString(); };
  const ST_OF = { pending: 'open', redrafting: 'open', approved: 'approved', final: 'human', out: 'out' };
  const review = DRAFTS.map(r => {
    const own = ST.decisions[r.id], d = own || { status: 'pending' }, q = textOf(r.qid), status = ST_OF[d.status] || 'open';
    const gaps = GAPS.filter(g => !ST.gaps[g.id] && r.src.some(s => GAP_WORDS[g.id].test(s[2]))), sop = ST.sopLinks[r.id] && sopById(ST.sopLinks[r.id].sop);
    const old = r.conflict && r.src.find(s => s[0] === r.conflict), nw = r.conflict && r.src.find(s => s[0] !== r.conflict), quote = (s) => ({ doc: s[0], title: docShort(s[0]), loc: s[1], text: s[2] });
    const whys = (d.history || []).length ? d.history.map(h => h.reason) : d.redrafted && d.reason ? [d.reason] : [];
    const x = { qid: r.qid, dec: !!own, gap: gaps.length > 0, gapNames: gaps.map(g => g.term), gapIds: gaps.map(g => g.id), again: r.redraft, redrafted: !!d.redrafted, edited: !!d.edited,
      rejects: d.redrafted === true ? 1 : d.redrafted || 0, whys, whyAt: whys.map((y, n) => new Date(Date.now() - (whys.length - n) * 5 * 36e5).toISOString()), vers: (d.history || []).length ? d.history.map(h => h.text) : d.prev ? [d.prev] : [], at: status === 'approved' ? iso(d) : undefined, by: d.by };
    if (old && nw && !d.pick) Object.assign(x, { conflict: true, cf: { nw: quote(nw), old: quote(old), alt: r.alt } });
    if (sop) Object.assign(x, { sop: sop.title, sopStep: (ST.sopLinks[r.id].step || 0) + 1 });
    if ((ST.prio || {})[r.id] != null) x.prio = ST.prio[r.id];
    if ((ST.assigned || {})[r.id]) x.assigned = ST.assigned[r.id];
    if ((ST.otags || {})[r.id]) x.tag_ids = ST.otags[r.id];
    return { id: r.id, question: q, sources: r.src.length, tag: tagFor(OSLO_TAGS, q), answerMd: d.pick && d.pick === r.conflict && r.alt ? r.alt : d.redrafted ? r.redraft : r.draft, x,
      now: Object.assign({ status }, status === 'approved' ? { answer: answerOf(r) } : {}),
      citations: r.src.map(([doc, loc, text], n) => ({ n: n + 1, title: name(doc), origin: 'upload', heading: loc, quote: text })) };
  });
  // nothing in the documents answers these: a person writes the answer
  const human = qs.filter(q => !(q.docs || []).length && !q.drafting).map(q => ({ id: 'h-' + q.id, question: q.q, asked: asked(q.id), tag: tagFor(OSLO_TAGS, q.q),
    x: { qid: q.id }, now: A[q.id] ? { status: 'approved', answer: A[q.id] } : { status: matters(q) === false ? 'out' : 'human' } }));
  const stateOf = (q) => { const r = DRAFTS.find(x => x.qid === q.id), s = r && decision(r).status;
    return r ? ({ approved: 'Answered', final: 'Nothing answers it yet', out: 'Left out' })[s] || 'Draft in review' : F[q.id] && matters(q) !== false ? 'Failed' : matters(q) === false ? 'Left out' : matters(q) === null ? 'Needs your call'
      : (q.docs || []).length || q.drafting ? 'Drafting' : A[q.id] ? 'Answered' : 'Nothing answers it yet'; };
  return {
    review: { tags: OSLO_TAGS, review, approved: [], human, sync: osloSync, sops: ST.sops.filter(s => s.from !== 'external' && s.status !== 'retired').map(s => [s.title, s.steps.length]) },
    questions: { questions: qs.map(q => ({ id: 'q-' + q.id, text: q.q, state: stateOf(q), live: true, asked: asked(q.id), tag: tagFor(OSLO_TAGS, q.q), origin: q.origin === 'you' ? 'you' : 'found', sources: (q.docs || []).map(d => ({ origin: 'Uploaded', name: name(d) })) })),
      gaps: GAPS.map(g => ({ id: 'g-' + g.id, topic: g.term, why: g.why, mentions: g.where.length, live: true, doc: (ST.gapDocs || {})[g.id], state: ST.gaps[g.id] ? 'dismissed' : (ST.gapDocs || {})[g.id] ? 'reading' : (ST.gapAsked || {})[g.id] ? 'asked' : 'open' })) },
  };
}
// a change in Oslo's Inbox goes back to the shared state, so the other pages stay in step
function osloSync(kind, x, patch) {
  const has = (...k) => k.some(n => n in patch), id = x.id.replace(/^[hqg]-/, '');
  if (kind === 'gap') { if (!has('state')) return; if (patch.state === 'dismissed') ST.gaps[id] = true; if (patch.state === 'asked') (ST.gapAsked = ST.gapAsked || {})[id] = true; if (patch.state === 'reading') (ST.gapDocs = ST.gapDocs || {})[id] = patch.doc; }
  else if (kind === 'question') { if (!/^q-q/.test(x.id) || !has('state')) return; if (x.orig === 'Failed' && patch.state === 'Draft in review') delete ST.draftFailed[id];
    if (x.orig === 'Needs your call') ST.matters[id] = patch.state !== 'Left out'; }
  else if (x.kind === 'human') { if (!/^h-/.test(x.id) || !has('status', 'answer')) return; ST.answered = ST.answered || {};
    if (x.status === 'approved') ST.answered[id] = x.answer; else delete ST.answered[id];
    if (x.status === 'out') ST.matters[id] = false; else if (ST.matters[id] === false) delete ST.matters[id]; }
  else { if (!x.qid) return;
    if (has('sop')) { const s = ST.sops.find(z => z.title === x.sop); if (s) ST.sopLinks[x.id] = { sop: s.id, step: Math.max(0, (x.sopStep || 1) - 1) }; }
    if (has('status', 'answer', 'rejects', 'redrafted', 'picked')) { const d = ST.decisions[x.id] = Object.assign({}, ST.decisions[x.id]);
      d.status = ({ approved: 'approved', human: 'final', out: 'out' })[x.status] || 'pending';
      if (x.status === 'approved') { d.answer = x.answer; d.edited = !!x.edited; if (has('status')) { d.ts = Date.now(); d.at = new Date().toLocaleDateString('en-GB', { weekday: 'short', day: 'numeric', month: 'short' }).replace(',', ''); d.by = ME_NAME(); } } else { delete d.answer; delete d.ts; }
      if (x.redrafted) d.redrafted = x.rejects || 1; if ((x.whys || []).length) { d.reason = x.whys[x.whys.length - 1]; d.history = x.whys.map((reason, n) => ({ text: (x.vers || [])[n] || '', reason })); }
      if (x.picked) d.pick = x.picked; } }
  save();
}
// a workspace you created: the drafts from its setup, or an empty Inbox
function madeInbox(w) {
  const rows = ((ST.wsData || {})[w.id] || []).map((r, n) => Object.assign({ id: w.id + '-' + (n + 1), question: r.q, tag: tagFor(WS_TEMPLATE.tags, r.q) }, { r })), U = (s) => ({ origin: 'Uploaded', name: s.title });
  const at = new Date().toISOString(), hum = (r) => r.status !== 'approved' && (r.noSource || r.status === 'final');
  return {
    review: { tags: WS_TEMPLATE.tags, approved: [], sops: [], empty: !rows.length, human: rows.filter(x => hum(x.r)).map(x => ({ id: x.id, question: x.question, asked: 1, tag: x.tag })),
      review: rows.filter(x => !hum(x.r)).map(x => ({ id: x.id, question: x.question, tag: x.tag, sources: (x.r.src || []).length, answerMd: x.r.draft || x.r.answer, citations: (x.r.src || []).map((s, n) => ({ n: n + 1, title: s.title, origin: 'upload', heading: s.loc, quote: s.text })),
        x: Object.assign({ again: x.r.redraft }, x.r.status === 'approved' ? { status: 'approved', answer: x.r.answer || x.r.draft, at } : {}) })) },
    questions: { gaps: [], questions: rows.map(x => ({ id: 'q-' + x.id, text: x.question, asked: 1, tag: x.tag, sources: (x.r.src || []).map(U), state: x.r.status === 'approved' ? 'Answered' : hum(x.r) ? 'Nothing answers it yet' : 'Draft in review' })) },
  };
}
function matters(q) { return q.id in ST.matters ? ST.matters[q.id] : true; }
function counts() {
  const qs = allQuestions();
  const st = DRAFTS.map(r => decision(r).status);
  // a wiped document is gone for good, so it no longer counts anywhere
  const kept = DOCS.filter(d => !(ST.wiped || {})[d.id]);
  return {
    docs: kept.length, pages: kept.reduce((a, d) => a + d.pages, 0),
    passages: kept.reduce((a, d) => a + Math.round(d.pages * 4.6), 0),
    questions: qs.length, needCall: qs.filter(q => matters(q) === null).length,
    gaps: GAPS.filter(g => !ST.gaps[g.id]).length,
    drafts: DRAFTS.length, approved: st.filter(s => s === 'approved').length,
    pending: st.filter(s => s === 'pending').length, final: st.filter(s => s === 'final').length,
  };
}
// one count of what needs a person, read by the nav badge, the Dashboard and Build
function tasks() {
  const c = counts(), qs = allQuestions(), F = ST.draftFailed || {}, A = ST.answered || {};
  const triage = qs.filter(q => matters(q) === null);
  const gaps = GAPS.filter(g => !ST.gaps[g.id]);
  const failed = qs.filter(q => F[q.id] && matters(q) !== false);
  // no source answers it: a person has to write the answer
  const noSource = qs.filter(q => !(q.docs || []).length && !q.drafting && matters(q) !== false && !A[q.id]);
  const needs = triage.length + gaps.length + failed.length, human = c.final + noSource.length;
  return { pending: c.pending, approved: c.approved, final: c.final, drafts: c.drafts, decided: c.approved + c.final,
    triage, gaps, failed, noSource, needs, human, total: c.pending + needs + human };
}
// connected sources and their health, read by Sources, the Dashboard and Activity
const APP_IDS = ['website', 'notion', 'gmail', 'ziwo', 'slack'];
const APP_WARN = { website: 1, gmail: 1 };
const appWarn = (id) => !!APP_WARN[id] && !(ST.synced || {})[id];
function sourceSummary() {
  const on = APP_IDS.filter(id => (ST.apps || {})[id]);
  const upWarn = (ST.docx || []).some(d => d.status === 'failed');
  return { sources: on.length + 1, apps: on.length, warn: (upWarn ? 1 : 0) + on.filter(appWarn).length, passages: counts().passages };
}
"""

POP_JS = r"""
// Popovers grow out of the button that opened them, and fade away on close.
// Every popover here opens by dropping the hidden attribute, so one watcher covers them all.
(() => {
  if (matchMedia('(prefers-reduced-motion: reduce)').matches || !Element.prototype.animate) return;
  let lastHit = null;
  document.addEventListener('pointerdown', (e) => { lastHit = e.target.closest('button, [role="button"], a, .chip, .tab') || e.target; }, true);
  document.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') lastHit = document.activeElement; }, true);
  const isPop = (el) => {
    if (!(el instanceof HTMLElement) || el.matches('dialog, .toast, .mscrim, script, template, [data-noanim]')) return false;
    if (/drw|drawer|scrim|tour/i.test(el.className)) return false;
    const cs = getComputedStyle(el);
    if (cs.position !== 'absolute' && cs.position !== 'fixed') return false;
    const r = el.getBoundingClientRect();
    return r.width > 0 && r.height > 0 && r.width < innerWidth * .7 && r.height < innerHeight * .9;
  };
  const originFor = (el) => {
    const r = el.getBoundingClientRect(), t = lastHit && lastHit.isConnected && !el.contains(lastHit) ? lastHit.getBoundingClientRect() : null;
    if (!t) return { o: '50% 0', dy: -6 };
    const x = Math.min(r.width, Math.max(0, t.left + t.width / 2 - r.left));
    const above = t.top + t.height / 2 > r.top + r.height / 2;
    return { o: x + 'px ' + (above ? r.height + 'px' : '0'), dy: above ? 6 : -6 };
  };
  const EASE = 'cubic-bezier(.2,.9,.25,1)';
  const opened = (el) => {
    if (!isPop(el)) return;
    const { o, dy } = originFor(el);
    el.__popO = o; el.__popDy = dy;
    el.animate([{ opacity: 0, transform: `translateY(${dy}px) scale(.94)`, transformOrigin: o }, { opacity: 1, transform: 'none', transformOrigin: o }],
      { duration: 200, easing: EASE });
  };
  const closed = (el, ghost) => {
    if (!ghost) return;
    ghost.animate([{ opacity: 1, transform: 'none', transformOrigin: el.__popO || '50% 0' },
      { opacity: 0, transform: `translateY(${(el.__popDy || -6) / 2}px) scale(.97)`, transformOrigin: el.__popO || '50% 0' }],
      { duration: 130, easing: 'ease-in', fill: 'forwards' }).onfinish = () => ghost.remove();
  };
  // A snapshot of each open popover, so a close can fade a copy while the real one is already hidden
  const shown = new Set();
  // ids stay (styles hang off them); the real one comes first, so getElementById still finds it
  const snap = (el) => { const g = el.cloneNode(true);
    g.setAttribute('aria-hidden', 'true'); g.inert = true; g.style.pointerEvents = 'none'; return g; };
  const mo = new MutationObserver((list) => {
    for (const m of list) {
      const el = m.target;
      if (m.oldValue !== null && !el.hidden) { opened(el); if (isPop(el)) shown.add(el); }
      else if (m.oldValue === null && el.hidden && shown.has(el)) {
        shown.delete(el);
        if (!el.isConnected || !el.parentNode) continue;
        el.hidden = false; const g = snap(el); el.hidden = true;   // copy it as it looked, then let it go
        mo.takeRecords(); g.hidden = false; el.after(g); mo.takeRecords(); closed(el, g);
      }
    }
  });
  mo.observe(document.body, { attributes: true, attributeFilter: ['hidden'], attributeOldValue: true, subtree: true });
})();
"""

HELPERS_JS = r"""
// agents, shared by the dashboard widget and the Activity page
const AG_STAGES = [['src', '01 Source', 'sources.html'], ['bld', '02 Build', 'build.html'], ['ins', '03 Insights', 'insights.html'], ['dis', '04 Distribute', 'distribute.html']];
// [stage, name, minutes since last activity (0 = running, null = not yet), last action, what it does]
const AGENTS = [
  ['src', 'Sync agent', 0, 'Reading Partner terms.docx', 'Keeps your uploads and connected apps current'],
  ['src', 'Indexer', 6, 'Indexed Security overview · 51 passages', 'Splits documents into passages and indexes them by meaning'],
  ['bld', 'Drafting agent', 75, 'Drafted 3 answers with sources', 'Drafts each answer with its sources for review'],
  ['bld', 'Rewrite agent', 600, 'Rewrote 2 rejected drafts using your reasons', 'Writes a rejected draft again using your reason'],
  ['bld', 'SOP builder', 120, 'Drafted “Set up SSO with Okta” for review', 'Writes SOPs from approved answers, with a source for every step'],
  ['bld', 'Question finder', 42, 'Found 4 new questions', 'Finds the questions your sources answer'],
  ['bld', 'Gap finder', 180, 'Flagged a gap: referred to, never explained', 'Detects gaps and contradictions between sources'],
  ['ins', 'Topic grouper', 45, 'Grouped this week’s questions by topic and channel', 'Groups questions into topics and shows which ones are rising'],
  ['ins', 'Opportunity finder', 240, 'Found 10 opportunities in 4 themes', 'Spots questions that point to something to build or sell'],
  ['dis', 'Translator', null, 'Translates approved answers once languages are set', 'Translates approved answers into the workspace’s languages'],
  ['dis', 'Chat agent', 11, 'Answered “How fast can we call the API?”', 'Answers questions from approved answers only'],
  ['dis', 'Publisher', null, 'Publishing to your help centre comes with the full build', 'Publishes approved answers to your help centre and Slack'],
];
const agAgo = (m) => m === null ? '—' : m < 1 ? 'Now' : m < 60 ? m + ' min ago' : m < 1440 ? Math.round(m / 60) + ' h ago' : Math.round(m / 1440) + ' d ago';
// agent avatars: the lojo cloud, tinted by stage, with a badge for each agent's job; people keep faces and initials
// one colour per agent: [deep, light]
const AVA_COL = {
  'Sync agent': ['#F2683C', '#FFC08F'], 'Indexer': ['#E39A12', '#FFD978'], 'Question finder': ['#7B5CF0', '#C4AEFF'], 'Gap finder': ['#2F74E8', '#9CC8FF'],
  'Drafting agent': ['#2E9E5B', '#9BE3B4'], 'Rewrite agent': ['#B8357A', '#F6A3CB'], 'Chat agent': ['#C63C54', '#C63C54'], 'Publisher': ['#5B6B82', '#BAC5D4'],
  'SOP builder': ['#0E8F99', '#8FE0E6'], 'Topic grouper': ['#5E8C2A', '#C3E39A'], 'Opportunity finder': ['#9A5B34', '#E9B892'], 'Translator': ['#3E5BD8', '#A9B8FF'],
};
// the white cloud cut from the lojo logo
const CLOUD_BIG = '<image href="assets/lojo-cloud.svg" x="6" y="6" width="32" height="32"/>';
const CLOUD = '<image href="assets/lojo-cloud.svg" x="9.5" y="9.5" width="25" height="25"/>';
const AVA_JOB = {
  'Sync agent': '<path d="M3 12a9 9 0 0 1 15.5-6.2L21 8M21 3v5h-5M21 12a9 9 0 0 1-15.5 6.2L3 16M3 21v-5h5"/>',
  'Indexer': '<path d="M12 3 2 8l10 5 10-5z"/><path d="m2 13 10 5 10-5M2 18l10 5 10-5"/>',
  'Question finder': '<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .8-1 1.5V14M12 17h.01"/>',
  'Gap finder': '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
  'Drafting agent': '<path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/>',
  'Rewrite agent': '<path d="M3 12a9 9 0 1 0 3-6.7L3 8"/><path d="M3 3v5h5"/>',
  'Chat agent': '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/>',
  'Publisher': '<path d="M21 3 10 14M21 3l-7 18-4-7-7-4z"/>',
  'SOP builder': '<path d="M9 6h11M9 12h11M9 18h11"/><path d="m3 6 1 1 2-2M3 12l1 1 2-2M3 18l1 1 2-2"/>',
  'Topic grouper': '<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/>',
  'Opportunity finder': '<path d="M9 18h6M10 22h4"/><path d="M12 2a7 7 0 0 0-4 12.7V16h8v-1.3A7 7 0 0 0 12 2z"/>',
  'Translator': '<path d="M4 5h8M8 3v2M6 5c0 4 3 7 6 8M10 5c0 4-3 7-6 8"/><path d="m13 21 4-9 4 9M14.5 18h5"/>',
};
function ava3d(k, name, min) {
  const [deep, light] = AVA_COL[name] || ['#E0486A', '#FFB199'], id = 'ag' + name.replace(/\W/g, '');
  const st = min === 0 ? ' is-run' : min === null ? ' is-off' : '';
  return '<span class="ava3d' + st + '" aria-hidden="true"><svg viewBox="0 0 44 44"><defs><linearGradient id="' + id + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="' + deep + '"/><stop offset="1" stop-color="' + light + '"/></linearGradient></defs>' +
    '<rect width="44" height="44" rx="11" fill="url(#' + id + ')"/>' + CLOUD + '</svg>' +
    '<i class="ava3d__job" style="color:' + deep + '"><svg viewBox="0 0 24 24">' + (AVA_JOB[name] || '') + '</svg></i></span>';
}
// chats take documents: drop one or use the paperclip, then ask about it against the approved answers
const CLIP = '<svg viewBox="0 0 24 24"><path d="m21 12-8.6 8.6a6 6 0 0 1-8.5-8.5l8.6-8.6a4 4 0 0 1 5.7 5.7l-8.6 8.6a2 2 0 0 1-2.8-2.8l7.9-7.9"/></svg>';
// answers lead with exactly what was asked (a phone number, an email, a price…), then the rest folds away
const FACTS = [
  { ask: /\b(phone|telephone|call (?:you|support|us)|number for)\b/i, find: /\+?\d[\d\s().-]{6,}\d/g, kind: 'phone', label: 'Phone' },
  { ask: /\be-?mail\b/i, find: /[\w.+-]+@[\w-]+\.[\w.-]+\w/g, kind: 'email', label: 'Email' },
  { ask: /\b(website|link|url|faq|page)\b/i, find: /\b(?:https?:\/\/|www\.)[^\s,)]+[^\s.,)]/g, kind: 'url', label: 'Link' },
  { ask: /\b(how much|price|cost|fee)\b/i, find: /(?:[€$£]\s?\d[\d,.]*|\d[\d,.]*\s?(?:€|EUR|USD|AED|per month|a month))/g, kind: 'text', label: 'Price' },
  { ask: /\b(how long|how many days|how soon|when)\b/i, find: /\d+\s*(?:to\s*\d+\s*)?(?:working\s+)?(?:days?|weeks?|months?|hours?|minutes?)/gi, kind: 'text', label: 'Time' },
  { ask: /\b(how fast|rate limits?|how many)\b/i, find: /\d[\d,]*\s+(?:requests|seats|transactions)[^.,;\n*]*[^.,;\n*\s-]/gi, kind: 'text', label: 'Limit' },
];
const ICO = {
  phone: '<svg viewBox="0 0 24 24"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>',
  email: '<svg viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
  url: '<svg viewBox="0 0 24 24"><path d="M10 13a5 5 0 0 0 7.5.5l3-3a5 5 0 0 0-7-7l-1.7 1.7"/><path d="M14 11a5 5 0 0 0-7.5-.5l-3 3a5 5 0 0 0 7 7l1.7-1.7"/></svg>',
  text: '<svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>',
  check: '<svg viewBox="0 0 24 24"><path d="M12 3 4 6v6c0 4.5 3.4 8.3 8 9 4.6-.7 8-4.5 8-9V6z"/><path d="m9 12 2 2 4-4"/></svg>',
  copy: '<svg viewBox="0 0 24 24"><rect x="9" y="9" width="12" height="12" rx="2"/><path d="M5 15H4a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v1"/></svg>',
  up: '<svg viewBox="0 0 24 24"><path d="M7 10v11H4V10zM7 10l4-7a2 2 0 0 1 2 2v4h5.5a2 2 0 0 1 2 2.3l-1.2 7A2 2 0 0 1 17.3 20H7"/></svg>',
};
function linkify(html) { return html
  .replace(/([\w.+-]+@[\w-]+\.[\w.-]+\w)/g, '<a href="mailto:$1">$1</a>')
  .replace(/(^|[\s(])(\+\d[\d\s().-]{6,}\d)/g, (m, a, n) => a + '<a href="tel:' + n.replace(/[^\d+]/g, '') + '">' + n + '</a>')
  .replace(/(^|[\s(])((?:https?:\/\/|www\.)[^\s<,)]+[^\s<.,)])/g, (m, a, u) => a + '<a href="' + (u.startsWith('http') ? u : 'https://' + u) + '" target="_blank" rel="noopener">' + u + '</a>')
  .replace(/(^|[\s(])((?:[a-z0-9-]+\.)+(?:com|io|ai|org|net|pet|co|eu|fr|de|uk)(?:\/[^\s<,)]*[^\s<.,)])?)(?=[\s.,)<]|$)/gi, (m, a, u) => a + '<a href="https://' + u + '" target="_blank" rel="noopener">' + u + '</a>'); }
function answerHTML(q, a, fromQ, srcs) {
  let f = null, hits = [];
  for (const x of FACTS) { if (!x.ask.test(q)) continue; const m = [...new Set((a.match(x.find) || []).map(s => s.trim()))]; if (m.length) { f = x; hits = m.slice(0, 3); break; } }
  const href = (k, v) => k === 'phone' ? 'tel:' + v.replace(/[^\d+]/g, '') : k === 'email' ? 'mailto:' + v : k === 'url' ? (v.startsWith('http') ? v : 'https://' + v) : '';
  let h = '';
  if (hits.length) {
    h += '<div class="fact">' + hits.map(v => '<div class="fact__row"><span class="fact__ic">' + ICO[f.kind] + '</span><span class="fact__v"><small>' + f.label + '</small><b>' + esc(v) + '</b></span>' +
      (href(f.kind, v) ? '<a class="fact__go" href="' + href(f.kind, v) + '"' + (f.kind === 'url' ? ' target="_blank" rel="noopener"' : '') + ' title="' + { phone: 'Call', email: 'Write an email', url: 'Open link' }[f.kind] + '" aria-label="' + { phone: 'Call', email: 'Write an email', url: 'Open link' }[f.kind] + '">' + { phone: ICO.phone, email: ICO.email, url: '<svg viewBox="0 0 24 24"><path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/></svg>' }[f.kind] + '</a>' : '') +
      '<button class="fact__cp" type="button" data-copy="' + esc(v) + '" aria-label="Copy" title="Copy">' + ICO.copy + '</button></div>').join('') + '</div>' +
      '<details class="more"><summary>Full answer</summary><div class="md">' + md(a) + '</div></details>';
  } else h += '<div class="md">' + md(a) + '</div>';
  // name the approved question only when it reads differently from what was asked
  const wq = (s) => new Set(s.toLowerCase().replace(/[^a-z0-9 ]/g, ' ').split(/\s+/).filter(w => w.length > 3));
  const A = wq(q), B = wq(fromQ), same = [...A].filter(w => B.has(w)).length / Math.max(1, Math.min(A.size, B.size)) >= 0.6;
  const fromDoc = /^From /.test(fromQ);
  h += '<div class="srcbox' + (fromDoc ? ' is-doc' : '') + '"><span class="srcbox__ic">' + ICO.check + '</span><span class="srcbox__t">' + (fromDoc ? 'From the attached document · <em>not yet approved</em>' : 'Approved answer' + (same ? '' : ' · <em>' + esc(fromQ) + '</em>')) + '</span>' + (srcs ? '<span class="srcs">' + srcs + '</span>' : '') + '</div>';
  h += '<div class="aacts"><button type="button" data-copy="' + esc(a) + '" title="Copy answer">' + ICO.copy + '<span>Copy</span></button><button type="button" data-rate="up" aria-label="Helpful" title="Helpful">' + ICO.up + '</button><button type="button" data-rate="down" aria-label="Not helpful" title="Not helpful" class="down">' + ICO.up + '</button><span class="fb" role="status"></span></div>';
  // two related approved questions to keep going
  const ok = DRAFTS.filter(r => decision(r).status === 'approved').map(r => allQuestions().find(x => x.id === r.qid).q).filter(x => x !== fromQ);
  const cq = conceptsOf(q + ' ' + fromQ), rel = ok.filter(x => conceptsOf(x).some(c => cq.includes(c))).concat(ok).filter((x, i, arr) => arr.indexOf(x) === i).slice(0, 2);
  if (rel.length && !fromDoc) h += '<div class="related"><small>Related</small>' + rel.map(x => '<button type="button" class="rel" data-ask="' + esc(x) + '">' + esc(x) + '<span>→</span></button>').join('') + '</div>';
  return h;
}
// copy, rate, follow-ups and "not approved yet" actions work in every chat
const FLAG_WHY = ['Wrong', 'Out of date', 'Incomplete', 'Unclear'];
document.addEventListener('click', (e) => {
  const c = e.target.closest('[data-copy]');
  if (c) {
    try { navigator.clipboard.writeText(c.dataset.copy); } catch (err) {}
    const keep = c.innerHTML; c.classList.add('is-done'); c.innerHTML = ICO.check.replace('<svg', '<svg style="width:15px;height:15px"') + (c.querySelector('span') ? '<span>Copied</span>' : '');
    setTimeout(() => { c.innerHTML = keep; c.classList.remove('is-done'); }, 1400); return;
  }
  const r = e.target.closest('[data-rate]');
  if (r) {
    const row = r.closest('.aacts'), fb = row.querySelector('.fb');
    row.querySelectorAll('[data-rate]').forEach(x => x.classList.toggle('is-on', x === r));
    if (r.dataset.rate === 'up') { fb.textContent = 'Thanks for the feedback'; return; }
    fb.innerHTML = '<span class="why">What was off?</span>' + FLAG_WHY.map(w => '<button type="button" class="whyb" data-why="' + w + '">' + w + '</button>').join('');
    return;
  }
  const w = e.target.closest('[data-why]');
  if (w) {
    const row = w.closest('.aacts'), cp = row && row.querySelector('[data-copy]'), key = cp ? cp.dataset.copy.slice(0, 120) : '';
    if (key && (ST.flags || []).some(f => f.key === key)) { w.closest('.fb').textContent = 'This answer was already marked.'; return; }
    ST.flags = (ST.flags || []).concat([{ why: w.dataset.why, key, at: Date.now() }]); save(); w.closest('.fb').textContent = 'Thanks. Marked “' + w.dataset.why.toLowerCase() + '”: it shows in Insights as a knowledge gap, linked to its approved answer.'; return;
  }
  const f = e.target.closest('[data-ask]');
  if (f && window.__askQ) { window.__askQ(f.dataset.ask); return; }
  const s = e.target.closest('[data-sendq]');
  if (s) {
    let v = s.dataset.sendq.trim(); if (!v.endsWith('?')) v += '?';
    if (!allQuestions().some(x => x.q.toLowerCase() === v.toLowerCase())) { const id = 'x' + Date.now(); ST.extra.push({ id, q: v, origin: 'chat', docs: [] }); ST.matters[id] = true; save(); }
    s.disabled = true; s.innerHTML = ICO.check.replace('<svg', '<svg style="width:14px;height:14px"') + ' Sent to Insights'; return;
  }
  const rp = e.target.closest('[data-rephrase]');
  if (rp) { const box = rp.closest('.askp').querySelector('textarea'); box.value = rp.dataset.rephrase; box.dispatchEvent(new Event('input')); box.focus(); }
});
// download a source document (the prototype hands back a stand-in copy with its passages)
const DL_ICON = '<svg viewBox="0 0 24 24"><path d="M12 4v11M7 10l5 5 5-5"/><path d="M4 18v1a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-1"/></svg>';
function downloadDoc(name, text) {
  const blob = new Blob(['Demo copy of ' + name + '\n\n' + (text || 'This prototype does not keep the original file.') + '\n'], { type: 'text/plain' });
  const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = name.replace(/\.(pdf|docx?)$/i, '') + (/\.(md|txt)$/i.test(name) ? '' : '.txt');
  document.body.appendChild(a); a.click(); setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 500);
  toast('Downloading ' + name);
}
// Ask lojo conversations: every chat is kept, titled by its first question, newest first
// guided tour: a spotlight on one part of the page at a time, with a short explanation
function runTour(steps, onDone) {
  steps = steps.filter(s => { if (!s.el) return true; const el = document.querySelector(s.el); return el && el.getClientRects().length > 0; });
  let i = 0;
  const veil = document.createElement('div'); veil.className = 'tour-veil';
  const spot = document.createElement('div'); spot.className = 'tour-spot';
  const card = document.createElement('div'); card.className = 'tour-card'; card.setAttribute('role', 'dialog'); card.setAttribute('aria-live', 'polite');
  document.body.append(veil, spot, card); document.body.classList.add('touring');
  const end = (done) => { [veil, spot, card].forEach(x => x.remove()); document.body.classList.remove('touring'); window.removeEventListener('resize', place); document.removeEventListener('keydown', key); onDone && onDone(done); };
  function place() {
    const s = steps[i], el = s.el && document.querySelector(s.el);
    if (!el) { spot.style.opacity = 0; veil.classList.add('is-dim'); card.className = 'tour-card is-center'; card.style.left = card.style.top = ''; return; }
    veil.classList.remove('is-dim'); spot.style.opacity = 1; card.className = 'tour-card';
    const r = el.getBoundingClientRect(), pad = s.pad ?? 8;
    Object.assign(spot.style, { left: (r.left - pad) + 'px', top: (r.top - pad) + 'px', width: (r.width + pad * 2) + 'px', height: (r.height + pad * 2) + 'px', borderRadius: (s.radius || 16) + 'px' });
    const cw = card.offsetWidth, ch = card.offsetHeight, vw = innerWidth, vh = innerHeight, gap = 16;
    let x, y;
    if (s.side === 'right' || (r.right + gap + cw < vw && r.width < vw * .4)) { x = r.right + pad + gap; y = r.top; }
    else if (r.bottom + gap + ch < vh) { x = r.left; y = r.bottom + pad + gap; }
    else { x = r.left; y = r.top - pad - gap - ch; }
    if (s.side === 'left') { x = r.left - pad - gap - cw; y = r.top; }
    card.style.left = Math.max(12, Math.min(x, vw - cw - 12)) + 'px'; card.style.top = Math.max(12, Math.min(y, vh - ch - 12)) + 'px';
  }
  function show() {
    const s = steps[i], el = s.el && document.querySelector(s.el);
    card.innerHTML = '<div class="tour-card__top">' + (s.kicker ? '<span class="tour-k">' + s.kicker + '</span>' : '') + '<span class="tour-n">' + (i + 1) + ' of ' + steps.length + '</span></div>' +
      '<h3>' + s.title + '</h3><p>' + s.body + '</p><div class="tour-dots">' + steps.map((_, k) => '<i' + (k === i ? ' class="on"' : '') + '></i>').join('') + '</div>' +
      '<div class="tour-acts"><button type="button" class="btn btn--ghost btn--sm" data-t="skip">' + (i === steps.length - 1 ? 'Close' : 'Skip tour') + '</button><span class="spacer"></span>' +
      (i ? '<button type="button" class="btn btn--secondary btn--sm" data-t="back">Back</button>' : '') +
      '<button type="button" class="btn btn--primary btn--sm" data-t="next">' + (s.cta || (i === steps.length - 1 ? 'Finish' : 'Next')) + '</button></div>';
    if (el) { el.scrollIntoView({ block: 'center', behavior: 'smooth' }); setTimeout(place, 320); } else place();
    card.querySelector('[data-t="next"]').focus({ preventScroll: true });
  }
  card.addEventListener('click', (e) => {
    const b = e.target.closest('[data-t]'); if (!b) return;
    if (b.dataset.t === 'skip') return end(false);
    if (b.dataset.t === 'back') { i--; return show(); }
    if (i === steps.length - 1) return end(true);
    i++; show();
  });
  veil.addEventListener('click', () => end(false));
  const key = (e) => { if (e.key === 'Escape') end(false); if (e.key === 'ArrowRight') card.querySelector('[data-t="next"]').click(); if (e.key === 'ArrowLeft' && i) { i--; show(); } };
  window.addEventListener('resize', place); document.addEventListener('keydown', key);
  show();
}
const askHistory = {
  subs: [],
  convs() {
    if (!ST.convs) { ST.convs = []; if (ST.askLog && ST.askLog.length) { ST.convs.push({ id: 'c0', title: '', at: Date.now(), msgs: ST.askLog }); ST.convId = 'c0'; } delete ST.askLog; }
    return ST.convs;
  },
  cur() { return this.convs().find(c => c.id === ST.convId) || null; },
  all() { const c = this.cur(); return c ? c.msgs : []; },
  push(kind, html) {
    if (/class="spin"/.test(html)) return;
    let c = this.cur();
    if (!c) { c = { id: 'c' + Date.now(), title: '', at: Date.now(), msgs: [] }; this.convs().unshift(c); ST.convId = c.id; }
    c.msgs.push({ kind, html }); c.msgs = c.msgs.slice(-80); c.at = Date.now();
    if (!c.title) { const plain = html.replace(/<[^>]+>/g, '').trim(); if (kind === 'me') c.title = plain.slice(0, 70); else if (/I’ve read/.test(plain)) c.title = 'About ' + plain.replace(/^I’ve read (the text in )?/, '').split('.')[0]; }
    ST.convs = [c].concat(ST.convs.filter(x => x !== c)).slice(0, 40);
    save(); this.emit();
  },
  newChat() { ST.convId = null; save(); this.emit(); },
  open(id) { ST.convId = id; save(); this.emit(); },
  remove(id) { ST.convs = this.convs().filter(c => c.id !== id); if (ST.convId === id) ST.convId = null; save(); this.emit(); },
  clear() { this.newChat(); },
  on(fn) { this.subs.push(fn); },
  emit() { this.subs.forEach(fn => fn()); },
};
// the history list, shared by the Ask lojo page and full screen
function convList(el, onPick) {
  let term = '';
  const find = document.createElement('label'); find.className = 'cl__find';
  find.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg><input type="search" placeholder="Search chats" aria-label="Search chats">';
  el.parentNode.insertBefore(find, el);
  const draw = () => {
    const all = askHistory.convs().filter(c => c.msgs.some(m => m.kind === 'me') || c.title);
    const cs = term ? all.filter(c => ((c.title || '') + ' ' + c.msgs.map(m => m.html.replace(/<[^>]+>/g, ' ')).join(' ')).toLowerCase().includes(term)) : all;
    const day = (ts) => { const d = new Date(ts), n = new Date(); const y = new Date(n); y.setDate(n.getDate() - 1);
      return d.toDateString() === n.toDateString() ? 'Today' : d.toDateString() === y.toDateString() ? 'Yesterday' : 'Earlier'; };
    let last = '', h = '';
    cs.forEach(c => { const g = day(c.at); if (g !== last) { h += '<p class="cl__g">' + g + '</p>'; last = g; }
      h += '<div class="cl__i' + (c.id === ST.convId ? ' is-on' : '') + '"><button type="button" class="cl__t" data-conv="' + c.id + '">' + esc(c.title || 'New chat') + '</button><button type="button" class="cl__x" data-delconv="' + c.id + '" aria-label="Delete chat" title="Delete">×</button></div>'; });
    el.innerHTML = h || '<p class="cl__empty">' + (term ? 'No chats match “' + esc(term) + '”.' : 'Your chats will show up here.') + '</p>';
  };
  find.querySelector('input').addEventListener('input', (e) => { term = e.target.value.trim().toLowerCase(); draw(); });
  el.addEventListener('click', (e) => {
    const x = e.target.closest('[data-delconv]'); if (x) { askHistory.remove(x.dataset.delconv); onPick(); return; }
    const b = e.target.closest('[data-conv]'); if (b) { askHistory.open(b.dataset.conv); onPick(); }
  });
  askHistory.on(draw); draw();
}
const NEWCHAT_ICON = '<svg viewBox="0 0 24 24"><path d="M21 11.5a8.5 8.5 0 0 1-12.4 7.6L3 21l1.9-5.6A8.5 8.5 0 1 1 21 11.5z"/><path d="M12 8v7M8.5 11.5h7"/></svg>';
function chatDocs(zone, form, say, setSugg) {
  let doc = null;
  const clip = document.createElement('label'); clip.className = 'clip'; clip.title = 'Attach a document or image'; clip.setAttribute('aria-label', 'Attach a document or image');
  clip.innerHTML = '<input type="file" hidden accept=".pdf,.docx,.doc,.md,.txt,image/*"><svg viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/></svg>';
  (form.querySelector('.composer__tools') || form).prepend(clip);
  // the send arrow wakes up once there's something to ask; Enter sends, Shift+Enter adds a line
  const box = form.querySelector('textarea'), send = form.querySelector('.send');
  if (box) {
    const grow = () => { box.style.height = 'auto'; box.style.height = Math.min(box.scrollHeight, 160) + 'px'; if (send) send.disabled = !box.value.trim(); };
    box.addEventListener('input', grow);
    box.addEventListener('keydown', (e) => { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); if (box.value.trim()) form.requestSubmit(); } });
    form.addEventListener('submit', () => setTimeout(grow, 0));
  }
  const bar = document.createElement('div'); bar.className = 'cdoc'; bar.hidden = true; form.parentNode.insertBefore(bar, form);
  function take(f) {
    const ext = (f.name.split('.').pop() || '').toLowerCase(), img = /^image\//.test(f.type) || ['png', 'jpg', 'jpeg', 'gif', 'webp', 'heic'].includes(ext);
    if (!img && !['pdf', 'docx', 'doc', 'md', 'txt'].includes(ext)) { toast('Use an image, PDF, DOCX, Markdown or TXT file'); return; }
    doc = { name: f.name, img, pages: Math.max(1, Math.round((f.size || 120000) / 40000)) };
    const url = img && f instanceof Blob ? URL.createObjectURL(f) : '';
    // the attachment sits above the box as a card with a close button; images show their preview
    bar.className = 'cdoc' + (img ? ' cdoc--img' : '');
    bar.innerHTML = (img
      ? '<span class="cdoc__shot">' + (url ? '<img src="' + url + '" alt="">' : '<span class="cdoc__ph">' + CLIP + '</span>') + '<button type="button" class="cdoc__x" aria-label="Remove ' + esc(doc.name) + '" title="Remove">×</button></span><span class="cdoc__meta"><b>' + esc(doc.name) + '</b><em>Image · only for this chat</em></span>'
      : '<span class="cdoc__f">' + CLIP + '<b>' + esc(doc.name) + '</b><em>' + doc.pages + ' page' + (doc.pages === 1 ? '' : 's') + ' · only for this chat</em></span><button type="button" class="cdoc__x" aria-label="Remove ' + esc(doc.name) + '" title="Remove">×</button>');
    bar.hidden = false; bar.querySelector('.cdoc__x').onclick = () => { doc = null; bar.hidden = true; bar.innerHTML = ''; setSugg(null); };
    // what you shared also appears in the conversation
    say('me', img ? '<figure class="shot">' + (url ? '<img src="' + url + '" alt="' + esc(doc.name) + '">' : '') + '<figcaption>' + esc(doc.name) + '</figcaption></figure>' : '<span class="filemsg">' + CLIP + esc(doc.name) + '</span>');
    if (window.OSLO_PACK && OSLO_PACK.match(doc.name)) {
      doc.pages = OSLO_PACK.doc.pages;
      const em = bar.querySelector('em'); if (em) em.textContent = OSLO_PACK.doc.pages + ' pages · only for this chat';
      say('bot', 'I’ve read <b>' + esc(doc.name) + '</b>: Oslo Pet Insurance’s policy summary, 4 pages in English and Arabic. It covers the three plans, what they pay for, waiting periods, exclusions, cancelling, claims and how to get in touch. Ask me anything about it.');
      setSugg(['What plans does Oslo offer?', 'Are pre-existing conditions covered?', 'How do I make a claim?', 'What is the phone number for support?']);
      return;
    }
    say('bot', (doc.img ? 'I’ve read the text in <b>' + esc(doc.name) + '</b>.' : 'I’ve read <b>' + esc(doc.name) + '</b>.') + ' Ask me about it: I answer from the approved answers and point out anything it says that isn’t approved yet. It isn’t added to your sources.');
    setSugg(['Which of its questions do we already answer?', 'What does it say that isn’t approved?']);
  }
  clip.querySelector('input').addEventListener('change', (e) => { [...e.target.files].slice(0, 1).forEach(take); e.target.value = ''; });
  // the page-wide drop handler (below) routes files here
  zone.__take = take; zone.classList.add('askdrop');
  // questions about the attached document get their own answer; anything else falls through
  return (q, store) => {
    if (!doc) return null;
    // the Oslo policy summary is read for real: answer from its passages, with the page
    if (window.OSLO_PACK && OSLO_PACK.match(doc.name)) {
      const ps = OSLO_PACK.answer(q);
      if (!ps.length) return '<div class="miss"><b>Not in ' + esc(doc.name) + '</b><p>I couldn’t find this in the document. Try asking about plans, cover, waiting periods, exclusions, cancelling, claims or contact details.</p></div>';
      return answerHTML(q, ps.map(p => p.text).join('\n\n'), 'From ' + doc.name, [...new Set(ps.map(p => p.loc))].map(l => '<span class="src">' + esc(doc.name.replace(/\.[a-z]+$/i, '')) + ' <em>' + esc(l) + '</em></span>').join(''));
    }
    const s = store();
    if (/already answer|which of its/i.test(q)) {
      const hit = s.slice(0, 3);
      return hit.length ? 'In <b>' + esc(doc.name) + '</b> I found ' + (hit.length + 1) + ' questions. ' + hit.length + ' are already answered:<ul>' + hit.map(x => '<li>' + esc(x.q) + '</li>').join('') + '</ul>One isn’t covered yet: <b>How long do refunds take to arrive?</b> I’ve added it to Insights so it can be answered.'
        : 'Nothing is approved yet, so I can’t check it against anything.';
    }
    if (/isn.t approved|not approved|differ/i.test(q)) return '<b>' + esc(doc.name) + '</b> says refunds arrive within 5 working days. Nothing approved says how long they take, so I can’t confirm it. I’ve added the question to Insights.';
    return null;
  };
}
// drop a file anywhere on an app page and it goes to Ask lojo (the Sources upload box keeps its own drops)
(function dropAnywhere() {
  const isFileDrag = (e) => { const t = [...((e.dataTransfer && e.dataTransfer.types) || [])]; return t.includes('Files') || t.includes('text/uri-list'); };
  const target = () => document.querySelector('.chat.askdrop') || document.querySelector('.askp.askdrop');
  const ownZone = (e) => e.target.closest && e.target.closest('.drop');
  let depth = 0;
  const on = (z) => { if (!z) return; if (z.hidden && window.__openAsk) window.__openAsk(); z.classList.add('is-drop'); };
  const off = () => { depth = 0; document.querySelectorAll('.askdrop.is-drop').forEach(z => z.classList.remove('is-drop')); };
  document.addEventListener('dragenter', (e) => { if (!isFileDrag(e) || ownZone(e)) return; e.preventDefault(); depth++; on(target()); });
  document.addEventListener('dragover', (e) => { if (!isFileDrag(e) || ownZone(e)) return; e.preventDefault(); e.dataTransfer.dropEffect = 'copy'; });
  document.addEventListener('dragleave', (e) => { if (!isFileDrag(e) || ownZone(e)) return; if (--depth <= 0 || !e.relatedTarget) off(); });
  document.addEventListener('drop', (e) => {
    if (!isFileDrag(e) || ownZone(e)) return;
    e.preventDefault(); off();
    const z = target(); if (!z || !z.__take) return;
    const f = e.dataTransfer.files && e.dataTransfer.files[0];
    if (f) { z.__take(f); return; }
    // an image or link dragged from another web page arrives as a URL
    const url = (e.dataTransfer.getData('text/uri-list') || e.dataTransfer.getData('text/plain') || '').split('\n')[0].trim();
    if (url) { const name = decodeURIComponent(url.split(/[?#]/)[0].split('/').pop() || 'image.png'); z.__take({ name: /\.[a-z0-9]{2,5}$/i.test(name) ? name : name + '.png', type: 'image/png', size: 120000 }); }
  });
})();
function agentIcon(name) {
  const [deep, light] = AVA_COL[name] || ['#E0486A', '#FFB199'], id = 'ai' + name.replace(/\W/g, '') + Math.random().toString(36).slice(2, 6);
  return '<svg viewBox="0 0 44 44" aria-hidden="true"><defs><linearGradient id="' + id + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="' + deep + '"/><stop offset="1" stop-color="' + light + '"/></linearGradient></defs>' +
    '<rect width="44" height="44" rx="11" fill="url(#' + id + ')"/>' + (name === 'Chat agent' ? CLOUD_BIG : CLOUD) + '</svg>';
}
document.addEventListener('DOMContentLoaded', () => document.querySelectorAll('[data-agent]').forEach(el => { el.innerHTML = agentIcon(el.dataset.agent); }));
const $ = (id) => document.getElementById(id);
// same name, same colour, on every page
const tone = (n) => 'avt' + ([...String(n || '')].reduce((a, c) => a + c.charCodeAt(0), 0) % 4 + 1);
const esc = (s) => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
// a small celebration when an answer is approved: confetti from the Approve button (or the bottom of the screen)
let CELEB_AT = null;
document.addEventListener('pointerdown', (e) => { const b = e.target.closest && e.target.closest('[data-a="approve"],[data-a="save"],[data-bulk="approve"],.btn--approve'); if (b) { const r = b.getBoundingClientRect(); CELEB_AT = [r.left + r.width / 2, r.top + r.height / 2, Date.now(), celebBox()]; } }, true);
// the answer being approved: the particles rise out of it
function celebBox() { const a = [...document.querySelectorAll('.kstick .answer, .detail .answer, #editBox, .kedit__box')].find(e => e.offsetParent && e.getBoundingClientRect().height > 20);
  if (!a) return null; const r = a.getBoundingClientRect(), kids = (() => { const out = [], w = document.createTreeWalker(a, NodeFilter.SHOW_TEXT); let n; while ((n = w.nextNode())) { if (!n.textContent.trim()) continue; const rg = document.createRange(); rg.selectNodeContents(n); out.push(...[...rg.getClientRects()].filter(k => k.height && k.width)); } return out; })();
  const l = kids.length ? Math.min(...kids.map(k => k.left)) : r.left, rt = kids.length ? Math.max(...kids.map(k => k.right)) : r.right, b = kids.length ? Math.max(...kids.map(k => k.bottom)) : r.bottom;
  return { l, t: r.top, w: rt - l, h: Math.max(20, Math.min(b, innerHeight - 20) - r.top) }; }
// the burst leaves the Approve button and lands on the Approved tab, which then pulses
function celebTarget() {
  const els = [...document.querySelectorAll('[role="tab"], .tab, .ktab, .srctab')].filter(e => e.offsetParent && !e.closest('.toast, [role="status"], [role="alert"]') && /^\s*Approved(?![a-z])/.test(e.textContent) && e.getBoundingClientRect().top < innerHeight / 2)
    .sort((x, y) => x.getBoundingClientRect().top - y.getBoundingClientRect().top);
  const t = els[0]; if (!t) return null; const r = t.getBoundingClientRect(); return { el: t, x: r.left + r.width / 2, y: r.top + r.height / 2 };
}
function celebrate(n) {
  try { if (matchMedia('(prefers-reduced-motion: reduce)').matches) { const T = celebTarget(); if (T) { T.el.classList.add('is-cheer'); setTimeout(() => T.el.classList.remove('is-cheer'), 900); } return; } } catch (e) {}
  const fresh = CELEB_AT && Date.now() - CELEB_AT[2] < 4000, x0 = fresh ? CELEB_AT[0] : innerWidth / 2, y0 = fresh ? CELEB_AT[1] : innerHeight - 80;
  const B = (fresh && CELEB_AT[3]) || celebBox(); CELEB_AT = null;
  const T = celebTarget() || { x: x0, y: y0 - 300 };
  const c = document.createElement('canvas'); c.className = 'celebrate'; c.setAttribute('aria-hidden', 'true');
  const dpr = devicePixelRatio || 1; c.width = innerWidth * dpr; c.height = innerHeight * dpr;
  c.style.cssText = 'position:fixed;inset:0;width:100vw;height:100vh;pointer-events:none;z-index:9999';
  document.body.appendChild(c); const g = c.getContext('2d'); g.scale(dpr, dpr);
  const COL = ['#8E7BE0', '#5B9BF0', '#6CCB7A', '#F5C451', '#F08DB8', '#B49BEA'], N = Math.min(140, 70 + (n || 1) * 6);
  const ps = Array.from({ length: N }, (_, k) => { const a = Math.random() * 6.283, v = 3 + Math.random() * 9;
    // from the top of the answer, the dots rise straight up to the Approved tab
    const sx = B ? B.l + Math.random() * Math.min(B.w, 700) : x0, sy = B ? B.t - 70 + Math.random() * Math.min(90, B.h) : y0;
    const ta = Math.atan2(T.y - sy, T.x - sx) + (Math.random() - .5) * .9, tv = 5 + Math.random() * 7;
    return { x: sx, y: sy, px: sx, py: sy, vx: B ? Math.cos(ta) * tv : Math.cos(a) * v, vy: B ? Math.sin(ta) * tv : Math.sin(a) * v - 2, s: 1.5 + Math.random() * 3.2, c: COL[k % COL.length], d: 18 + Math.random() * 26, done: false, a: 1 }; });
  const t0 = performance.now(); let landed = false;
  (function f(t) {
    const el = t - t0; g.clearRect(0, 0, innerWidth, innerHeight); let live = 0;
    ps.forEach((p) => { if (p.a <= 0) return; live++;
      p.px = p.x; p.py = p.y;
      if (el > (B ? 40 : 260)) { const dx = T.x - p.x, dy = T.y - p.y, dist = Math.hypot(dx, dy) || 1, pull = Math.min(1.6, .12 + (el - (B ? 40 : 260)) / 420);
        p.vx += dx / dist * pull; p.vy += dy / dist * pull; p.vx *= .9; p.vy *= .9; if (dist < p.d) p.done = true; }
      else { p.vx *= .94; p.vy *= .94; }
      p.x += p.vx; p.y += p.vy; if (p.done) p.a -= .12;
      g.globalAlpha = Math.max(0, p.a) * .9; g.strokeStyle = p.c; g.lineCap = 'round'; g.lineWidth = p.s * 2;
      g.beginPath(); g.moveTo(p.px - p.vx * .8, p.py - p.vy * .8); g.lineTo(p.x, p.y); g.stroke(); });
    if (!landed && ps.filter(p => p.done).length > N * .5 && T.el) { landed = true; T.el.classList.add('is-cheer'); setTimeout(() => T.el.classList.remove('is-cheer'), 900); }
    if (live && el < 2600) requestAnimationFrame(f); else { c.remove(); if (!landed && T.el) { T.el.classList.add('is-cheer'); setTimeout(() => T.el.classList.remove('is-cheer'), 900); } } })(t0);
}
function toast(msg) {
  const t = $('toast');
  t.classList.remove('is-err');
  t.textContent = msg; t.classList.add('show');
  clearTimeout(toast.t); toast.t = setTimeout(() => t.classList.remove('show'), 2400);
}
// G13: an action failed. Says what failed, keeps the user's work, offers a retry.
// search found nothing: illustrated empty states.
// Left list: drawer illustration + "No … found" + Clear search / Adjust filters.
// Right panel (and other pages): document illustration + "Nothing matches" + Clear search.
(function lojoNoResults() {
  const SEL = '.empty, .kempty, #dvEmpty, .card.empty';
  const esc = (t) => String(t).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
  const searchBox = () => [...document.querySelectorAll('input[type=search], #kq, #lq')].find(x => x.offsetParent);
  const tabWord = () => { const t = document.querySelector('.list .tabs .tab[aria-selected="true"]'); const k = t ? (t.dataset.k || t.dataset.f || '') : '';
    return /approved/.test(k) ? 'approved answers' : /human|final/.test(k) ? 'questions' : 'drafts'; };
  const deco = () => {
    const q = searchBox(), qv = q ? q.value.trim() : '';
    document.querySelectorAll(SEL).forEach(el => {
      if (el.hidden || el.classList.contains('lnr')) return;
      const inList = !!el.closest('.list'), inDetail = !!el.closest('.detail');
      const nothing = /^\s*Nothing matches/.test(el.textContent);
      if (!nothing && !(inDetail && qv && document.querySelector('.list .lnr'))) return;
      el.classList.add('lnr');
      if (inList) {
        el.classList.add('lnr--list');
        el.innerHTML = '<img class="lnr__img" src="assets/empty/nothing-matches.svg?v=3" alt="" width="180" height="140">' +
          '<b class="lnr__t">No ' + tabWord() + ' found</b>' +
          '<span class="lnr__s">' + (qv ? 'We couldn’t find any results for “' + esc(qv) + '”.<br>' : '') + 'Try a different keyword or filter.</span>' +
          '<span class="lnr__a">' + (qv ? '<button type="button" class="btn btn--primary btn--sm" data-lnr-clear>Clear search</button>' : '') +
          '<button type="button" class="btn btn--secondary btn--sm lnr__f" data-lnr-filter><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10 20a1 1 0 0 0 .553.895l2 1A1 1 0 0 0 14 21v-7a2 2 0 0 1 .517-1.341L21.74 4.67A1 1 0 0 0 21 3H3a1 1 0 0 0-.742 1.67l7.225 7.989A2 2 0 0 1 10 14z"/></svg>Adjust filters</button></span>';
      } else {
        el.classList.add('lnr--doc');
        el.innerHTML = '<img class="lnr__img" src="assets/empty/nothing-matches.svg?v=3" alt="" width="180" height="140">' +
          '<b class="lnr__t">Nothing matches</b><span class="lnr__s">No items fit your current search and filters.</span>' +
          (qv ? '<span class="lnr__a"><button type="button" class="lnr__clear" data-lnr-clear>Clear search</button></span>' : '');
      }
    });
  };
  new MutationObserver(deco).observe(document.documentElement, { childList: true, subtree: true, attributes: true, attributeFilter: ['hidden'] });
  document.addEventListener('click', (e) => {
    if (e.target.closest('[data-lnr-clear]')) { const q = searchBox(); if (q) { q.value = ''; q.dispatchEvent(new Event('input', { bubbles: true })); q.focus(); } }
    if (e.target.closest('[data-lnr-filter]')) { const f = [...document.querySelectorAll('.lfdrop .kpill__b, #kfBtn, #lfBtn')].find(x => x.offsetParent); if (f) setTimeout(() => f.click(), 0); }
  });
  deco();
})();
// other empty states: a lojo illustration that fits what is missing
(function lojoEmptyArt() {
  const SEL = '.empty, .kempty, .empty2, .pv__empty';
  const ART = [
    [/no open gaps|no gaps|every gap is/i, 'no-gaps'],
    [/no questions/i, 'no-questions'],
    [/no answers|nothing approved|no public answers|answers under this tag/i, 'no-answers'],
    [/nothing to review|nothing needs you|nothing assigned to you|^\s*no (urgent|high|medium|low|no priority|unprioritized)\b|nothing here\.|nothing here$/i, 'no-items-to-review'],
    [/nothing here yet|nothing left to import|no sops? at this stage/i, 'no-saved-items'],
    [/nothing matches/i, 'nothing-matches'],
  ];
  const deco = () => document.querySelectorAll(SEL).forEach(el => {
    if (el.hidden || el.classList.contains('lnr') || el.querySelector('.lemp__img') || el.querySelector('button, .btn')) return;
    const t = el.textContent.trim(), hit = ART.find(([re]) => re.test(t));
    if (!hit) return;
    el.classList.add('lemp');
    el.insertAdjacentHTML('afterbegin', '<img class="lemp__img" src="assets/empty/' + hit[1] + '.svg?v=3" alt="" width="180" height="140">');
  });
  new MutationObserver(deco).observe(document.documentElement, { childList: true, subtree: true });
  deco();
})();
// a list title cut short with … shows the full text on hover (Knowledge, Insights)
document.addEventListener('mouseover', (e) => { const b = e.target.closest && e.target.closest('.kitem b, .titem b'); if (b && !b.title && b.scrollWidth > b.clientWidth) b.title = b.textContent.trim(); });
// nav links: a tooltip to the right with the page name (the label is hidden when the sidebar is collapsed)
(function navTips() {
  let tip = null;
  const hide = () => { if (tip) tip.hidden = true; };
  const show = (a) => {
    if (!document.body.classList.contains('is-collapsed') && !a.dataset.navsub) return hide();
    if (!tip) { tip = document.createElement('div'); tip.className = 'navtip'; tip.setAttribute('role', 'tooltip'); document.body.appendChild(tip); }
    const col = document.body.classList.contains('is-collapsed');
    const sub = a.dataset.navsub && a.dataset.navsub.indexOf(a.dataset.navtip) < 0 ? a.dataset.navsub : '';
    if (!col && !sub) return hide();
    tip.innerHTML = (col ? '<b>' + esc(a.dataset.navtip) + '</b>' : '') + (sub ? '<span>' + esc(sub) + '</span>' : '');
    const r = a.getBoundingClientRect(); tip.hidden = false;
    tip.style.left = (document.querySelector('.side').getBoundingClientRect().right + 10) + 'px';
    tip.style.top = (r.top + r.height / 2) + 'px';
  };
  document.addEventListener('mouseover', (e) => { const a = e.target.closest && e.target.closest('.side .nav-item[data-navtip]'); if (a) show(a); else if (!e.target.closest || !e.target.closest('.navtip')) hide(); });
  document.addEventListener('focusin', (e) => { const a = e.target.closest && e.target.closest('.side .nav-item[data-navtip]'); if (a) show(a); else hide(); });
  document.addEventListener('focusout', hide); window.addEventListener('scroll', hide, true); document.addEventListener('click', hide);
})();
// "/" jumps to the page's search on every page; the hint sits in the placeholder
(function slashSearch() {
  const SEL = 'input[type=search], input[placeholder^="Search"]';
  const mark = () => document.querySelectorAll(SEL).forEach(i => { if (!/\(\s*\/\s*\)/.test(i.placeholder || '') && !i.closest('.pop, dialog, .lfmenu, .ktagmenu, .kasgmenu')) i.placeholder = (i.placeholder || 'Search') + '  ( / )'; });
  new MutationObserver(mark).observe(document.documentElement, { childList: true, subtree: true }); mark();
  document.addEventListener('keydown', (e) => {
    if (e.key !== '/' || e.metaKey || e.ctrlKey || e.altKey || e.defaultPrevented) return;
    if (e.target.closest && e.target.closest('input,textarea,select,[contenteditable]')) return;
    if (document.querySelector('dialog[open]')) return;
    const q = [...document.querySelectorAll(SEL)].find(x => x.offsetParent && !x.disabled && !x.closest('.pop, .lfmenu'));
    if (q) { e.preventDefault(); q.focus(); q.select(); }
  });
})();
// a done action that can be taken back for a few seconds (bulk approve, bulk priority, …)
function toastUndo(msg, undo) {
  const t = $('toast');
  t.classList.remove('is-err');
  t.innerHTML = '<span>' + esc(msg) + '</span><button type="button" class="toast__undo">Undo</button>';
  t.classList.add('show');
  t.querySelector('button').onclick = () => { t.classList.remove('show'); undo(); };
  clearTimeout(toast.t); toast.t = setTimeout(() => t.classList.remove('show'), 7000);
}
// lojo finished a change while you were elsewhere
function jobToast(j, open) {
  const t = $('toast'); t.classList.remove('is-err');
  t.innerHTML = '<span>Ready to check: ' + esc(j.q.length > 46 ? j.q.slice(0, 45).trim() + '…' : j.q) + '</span><button type="button" class="toast__undo">Open</button>';
  t.classList.add('show'); t.querySelector('button').onclick = () => { t.classList.remove('show'); open(); };
  clearTimeout(toast.t); toast.t = setTimeout(() => t.classList.remove('show'), 7000);
}
// on every other page: the Inbox carries on by itself
window.addEventListener('load', () => { if (/build\.html$/.test(location.pathname)) return;
  Object.values(ST.jobs || {}).forEach(j => { if (j.st !== 'busy') return; setTimeout(() => { j.st = 'ready'; save(); jobToast(j, () => { location.href = 'build.html?ws=' + j.ws + '&job=' + encodeURIComponent(j.id); }); }, Math.max(400, 3200 - (Date.now() - j.t0))); }); });
function toastError(msg, retry) {
  const t = $('toast');
  t.innerHTML = '<span>' + esc(msg) + '</span>' + (retry ? '<button type="button">Try again</button>' : '');
  t.classList.add('show', 'is-err');
  if (retry) t.querySelector('button').onclick = () => { t.classList.remove('show'); retry(); };
  clearTimeout(toast.t); toast.t = setTimeout(() => t.classList.remove('show'), 6000);
}
// G30: small markdown for answers — headings, lists, bold, paragraphs
function md(src) {
  const lines = esc(src).split(/\n/), out = []; let list = null;
  const inline = (s) => s.replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>');
  const close = () => { if (list) { out.push('</' + list + '>'); list = null; } };
  lines.forEach(l => {
    let m;
    if ((m = l.match(/^#{1,3}\s+(.*)/))) { close(); out.push('<h3>' + inline(m[1]) + '</h3>'); }
    else if ((m = l.match(/^\s*[-*]\s+(.*)/))) { if (list !== 'ul') { close(); out.push('<ul>'); list = 'ul'; } out.push('<li>' + inline(m[1]) + '</li>'); }
    else if ((m = l.match(/^\s*\d+[.)]\s+(.*)/))) { if (list !== 'ol') { close(); out.push('<ol>'); list = 'ol'; } out.push('<li>' + inline(m[1]) + '</li>'); }
    else if (l.trim()) { close(); out.push('<p>' + inline(l) + '</p>'); }
    else close();
  });
  close();
  return '<div class="md">' + linkify(out.join('')) + '</div>';
}
// G29: greetings and thanks get a short reply with no sources
const SMALLTALK = /^\s*(hi|hello|hey|hiya|good (morning|afternoon|evening)|thanks|thank you|thx|cheers|ok|okay|great|cool|bye|goodbye)\b[\s!.?]*$/i;
function smalltalkReply(q) {
  return /thank|thx|cheers/i.test(q) ? 'You’re welcome. Ask me anything else about Oslo.'
    : /bye/i.test(q) ? 'Bye for now.'
    : /^(ok|okay|great|cool)/i.test(q) ? 'Anything else you’d like to know?'
    : 'Hi! Ask me a question about Oslo and I’ll answer from the approved answers.';
}
function countChat(kind) { ST.chat = ST.chat || { asked: 0, answered: 0, declined: 0, smalltalk: 0 }; if (kind !== 'smalltalk') ST.chat.asked++; ST.chat[kind]++; save(); }
function refreshNav() {
  const c = counts();
  const set = (id, n, hot) => { const el = $(id); if (!el) return; el.textContent = n; el.hidden = !n; el.classList.toggle('count--hot', !!hot); };
  // drafts waiting for review, the same number as the Drafts tab in Build
  set('navReview', c.pending, true);
  set('navPeople', ST.people.filter(x => x.status === 'invited').length);
  set('navCompanies', ST.companies.length);
  // My loop opens the loop where it stands, with today's numbers
  const loopUrl = 'onboarding.html?loop=1&c=' + [c.docs, c.questions, c.gaps, c.drafts, c.pending, c.approved].join('.');
  document.querySelectorAll('a[href^="onboarding.html?inside"]').forEach(a => { a.href = loopUrl; });
  window.LOOP_URL = loopUrl;
}
// what an Editor or Viewer can't see: hidden, or a "you can't open this" page
function roleView(role) {
  const ROLE_NAME = { admin: 'Admin', editor: 'Editor', viewer: 'Viewer' };
  $('meRole').textContent = ROLE_NAME[role];
  const hide = (sel) => document.querySelectorAll(sel).forEach(el => { el.hidden = true; });
  const here = location.pathname.split('/').pop() || 'dashboard.html';
  // everyone sees who's in the workspace; only Admins invite and change access
  // the bell, Agents at work and Activity are for Admins
  if (role !== 'admin') { hide('[data-admin-only]'); hide('#wsAdd'); hide('.nwrap'); hide('[data-feature="agents"]'); document.body.classList.add('not-admin'); const oi = $('orgInvite'); if (oi) oi.textContent = 'People'; }
  if (role === 'viewer') {
    document.querySelectorAll('.side nav a.nav-item').forEach(a => { const f = a.getAttribute('href').split('?')[0]; a.hidden = !['chat.html', 'knowledge.html', 'sops.html'].includes(f); a.classList.toggle('is-active', f === here); });
    const br = document.querySelector('.side__brand'); if (br) br.href = 'knowledge.html';
    const nav = document.querySelector('.side nav'), ask = nav.querySelector('[data-only="viewer"]'), kn = nav.querySelector('a[href="knowledge.html"]'); if (ask) nav.prepend(ask); if (kn) nav.prepend(kn);
  }
  const OPEN = { editor: (f) => !['readout.html', 'activity.html'].includes(f), viewer: (f) => ['chat.html', 'knowledge.html', 'sops.html', 'people.html', 'settings.html', 'states.html', 'emails.html'].includes(f) };
  // Admin-only pages leave an Editor's menu too
  if (role === 'editor') document.querySelectorAll('.side nav a.nav-item').forEach(a => { const f = a.getAttribute('href').split('?')[0]; if (!OPEN.editor(f)) a.hidden = true; });
  if (OPEN[role] && !OPEN[role](here)) setTimeout(() => noAccess(role, here), 0);
  // a link to somewhere this role can't go opens a small pop-up instead of leaving the page
  if (OPEN[role]) document.addEventListener('click', (e) => {
    const a = e.target.closest('a[href]'); if (!a || a.closest('.side')) return;
    const f = a.getAttribute('href').split(/[?#]/)[0]; if (!f.endsWith('.html') || OPEN[role](f)) return;
    e.preventDefault(); e.stopPropagation(); restrict(role, f, a.textContent.trim());
  }, true);
}
function restrict(role, f, what) {
  const NAMES = { 'build.html': 'Inbox · Review', 'sources.html': 'Sources', 'insights.html': 'Insights', 'distribute.html': 'Distribute', 'people.html': 'Invite and manage people', 'readout.html': 'the Readout', 'dashboard.html': 'the Dashboard', 'activity.html': 'Activity' };
  const admin = ST.people.find(p => p.id === 'p1') || { name: 'an Admin', email: '' };
  const why = role === 'viewer' ? 'Viewers ask lojo and read approved answers. Changing answers needs Editor access.' : 'Only Admins can do this.';
  let d = $('rsDlg'); if (!d) { d = document.createElement('dialog'); d.id = 'rsDlg'; d.className = 'dlg'; document.body.appendChild(d); }
  d.innerHTML = '<div class="dlg__b"><div class="rs__ic">🔒</div><h3>' + esc(what && what.length < 40 ? what : 'Open ' + (NAMES[f] || 'this')) + ' isn’t available to you</h3>' +
    '<p>' + why + ' You’re a <b>' + (role === 'viewer' ? 'Viewer' : 'Editor') + '</b> in Oslo.</p></div>' +
    '<div class="dlg__f"><button class="btn btn--secondary" type="button" data-rs="0">OK</button><a class="btn btn--primary" href="mailto:' + esc(admin.email) + '?subject=' + encodeURIComponent('Access to ' + (NAMES[f] || 'lojo')) + '" data-rs="1">Ask ' + esc(admin.name.split(' ')[0]) + ' for access</a></div>';
  d.onclick = (e) => { if (e.target === d || e.target.closest('[data-rs="0"]')) d.close(); if (e.target.closest('[data-rs="1"]')) d.close(); };
  d.showModal();
}
function noAccess(role, here) {
  const NAMES = { 'build.html': 'Inbox · Review', 'sources.html': 'Sources', 'insights.html': 'Insights', 'distribute.html': 'Distribute', 'activity.html': 'Activity', 'people.html': 'People', 'dashboard.html': 'the Dashboard' };
  const admin = (ST.people.find(p => p.id === 'p1') || { name: 'an Admin', email: '' });
  const viewer = role === 'viewer';
  document.querySelector('main.wrap').innerHTML = '<section class="noacc"><p class="label">Oslo</p><h1>You can’t open ' + esc(NAMES[here] || 'this page') + '</h1>' +
    '<p>' + (viewer ? 'Viewers ask lojo and read approved answers in Knowledge. Reviewing drafts and adding sources needs Editor access.' : 'Only Admins can open this.') + ' Ask ' + esc(admin.name) + ', an Admin of Oslo, if you need more.</p>' +
    '<div class="noacc__b"><a class="btn btn--primary" href="' + (viewer ? 'knowledge.html' : 'dashboard.html') + '">Go to ' + (viewer ? 'Knowledge' : 'Dashboard') + '</a><a class="btn btn--secondary" href="mailto:' + esc(admin.email) + '">Ask ' + esc(admin.name.split(' ')[0]) + ' for access</a></div></section>';
}
function srcChip(docId, loc, warn) {
  return '<span class="src' + (warn ? ' src--warn' : '') + '">' + esc(docShort(docId)) + ' <em>' + esc(loc) + '</em>' + (warn ? ' <em>· conflicts</em>' : '') + '</span>';
}
// prototype only: who the Admin's pages are viewed as (Admin, Editor or Viewer), from View as
const ROLE_PERSON = { admin: 'p1', editor: 'p2', viewer: 'p4' };
window.LOJO_ROLE = 'admin';
if (document.body.dataset.persona !== 'super') {
  try {
    const as = new URLSearchParams(location.search).get('as');
    if (as && ROLE_PERSON[as]) { const p = ST.people.find(x => x.id === ROLE_PERSON[as]); sessionStorage.setItem('lojo-persona', as); sessionStorage.setItem('lojo-user', JSON.stringify({ name: p.name, email: p.email })); }
    const r = sessionStorage.getItem('lojo-persona'); if (ROLE_PERSON[r]) window.LOJO_ROLE = r;
  } catch (e) {}
}
(function shell() {
  let user = { name: 'Eric', email: 'eric@oslo.com' };
  try { const u = JSON.parse(sessionStorage.getItem('lojo-user')); if (u && u.name) user = u; } catch (e) {}
  if (document.body.dataset.persona === 'super') user = { name: 'Sadaf Farman', email: 'sadaf@lojo.ai' };
  const full = user.name === 'Eric' ? 'Eric Ouisse' : user.name;
  $('meName').textContent = full;
  $('topAva').textContent = full.split(/\s+/).map(w => w[0]).join('').slice(0, 1).toUpperCase();
  $('topAva').classList.add('av--p', tone(full));
  const ot = $('orgTile'); if (ot) ot.classList.add(tone('Oslo'));
  $('meEmail').textContent = user.email;
  if (document.body.dataset.persona !== 'super') roleView(window.LOJO_ROLE);

  let sideOpen = false; try { sideOpen = localStorage.getItem('lojo-side') === 'open'; } catch (e) {}
  if (!sideOpen) document.body.classList.add('is-collapsed');
  const col = $('collapse');
  const syncCol = () => { const c = document.body.classList.contains('is-collapsed'); col.setAttribute('aria-expanded', !c); col.setAttribute('aria-label', c ? 'Expand sidebar' : 'Collapse sidebar'); };
  syncCol();
  col.addEventListener('click', () => {
    document.body.classList.toggle('is-collapsed'); syncCol();
    try { localStorage.setItem('lojo-side', document.body.classList.contains('is-collapsed') ? 'collapsed' : 'open'); } catch (e) {}
  });

  // two menus: the company/workspace at the top, you at the bottom
  const MENUS = [['orgBtn', 'orgPop'], ['meBtn', 'mePop'], ['bellBtn', 'notifPop']].filter(([b]) => $(b)).map(([b, p]) => [$(b), $(p)]);
  const shut = (keep) => MENUS.forEach(([b, p]) => { if (p !== keep) { p.hidden = true; b.setAttribute('aria-expanded', 'false'); } });
  MENUS.forEach(([b, p]) => b.addEventListener('click', (e) => { e.stopPropagation(); shut(p); p.hidden = !p.hidden; b.setAttribute('aria-expanded', !p.hidden); }));
  document.addEventListener('click', (e) => { const m = e.target.closest('.me'); shut(m && m.querySelector('.pop')); });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') shut(); });

  // notifications: what lojo did and what needs you, newest first. Read state is kept per browser
  if ($('bellBtn')) {
    const NK = 'lojo-notif-read', PK = 'lojo-notif-prefs';
    const ls = (k, d) => { try { return JSON.parse(localStorage.getItem(k)) || d; } catch (e) { return d; } };
    const ago = (m) => m < 1 ? 'Just now' : m < 60 ? m + ' min ago' : m < 1440 ? Math.round(m / 60) + ' h ago' : Math.round(m / 1440) + ' d ago';
    function notes() {
      const c = counts(), role = window.LOJO_ROLE || 'admin';
      // [id, text, minutes ago, link, error?, who sees it]
      const all = [
        ['sync-fail', 'Confluence failed to sync', 25, 'sources.html', 1, 'admin'],
        ['review', c.pending + ' drafts waiting in Review', 40, 'build.html', 0, 'admin editor'],
        ['build-done', 'Build stage finished', 95, 'activity.html', 0, 'admin editor'],
        ['questions', c.questions + ' new questions found', 180, 'insights.html', 0, 'admin editor'],
        ['opps', 'Opportunity finder found 10 opportunities in 4 themes', 240, 'insights.html', 0, 'admin editor'],
        ['indexed', c.docs + ' documents read and indexed', 360, 'sources.html', 0, 'admin editor'],
        ['approved', c.approved + ' answers approved and ready to ask', 720, 'chat.html', 0, 'admin editor viewer'],
        ['source-done', 'Source stage finished', 1500, 'activity.html', 0, 'admin editor'],
      ];
      return all.filter(n => n[5].split(' ').includes(role) && !/^0 /.test(n[1]));
    }
    function drawNotes() {
      const read = ls(NK, []), list = notes(), unread = list.filter(n => !read.includes(n[0])).length;
      $('bellN').textContent = unread > 9 ? '9+' : unread; $('bellN').hidden = !unread;
      $('bellBtn').setAttribute('aria-label', 'Notifications' + (unread ? ', ' + unread + ' unread' : ''));
      $('notifAll').disabled = !unread;
      $('notifList').innerHTML = list.length ? list.map(n => '<li><a href="' + n[3] + '" data-nid="' + n[0] + '" class="' + (read.includes(n[0]) ? 'is-read' : '') + (n[4] ? ' is-err' : '') + '"><b>' + esc(n[1]) + '</b><span>' + ago(n[2]) + '</span></a></li>').join('')
        : '<li class="npop__empty">You’re all caught up.</li>';
    }
    const markRead = (ids) => { const r = ls(NK, []); ids.forEach(i => { if (!r.includes(i)) r.push(i); }); try { localStorage.setItem(NK, JSON.stringify(r)); } catch (e) {} drawNotes(); };
    $('notifPop').addEventListener('click', (e) => { e.stopPropagation(); const a = e.target.closest('[data-nid]'); if (a) markRead([a.dataset.nid]); });
    $('notifAll').addEventListener('click', () => markRead(notes().map(n => n[0])));
    const prefs = ls(PK, { mail: true, push: false });
    $('notifMail').checked = prefs.mail; $('notifPush').checked = prefs.push && !!window.Notification && Notification.permission === 'granted';
    const savePrefs = () => { try { localStorage.setItem(PK, JSON.stringify({ mail: $('notifMail').checked, push: $('notifPush').checked })); } catch (e) {} };
    $('notifMail').addEventListener('change', () => { savePrefs(); toast($('notifMail').checked ? 'You’ll get a daily summary by email.' : 'Daily summary email turned off.'); });
    $('notifPush').addEventListener('change', async () => {
      if ($('notifPush').checked) {
        if (!window.Notification) { $('notifPush').checked = false; toast('This browser doesn’t support notifications.'); }
        else if ((await Notification.requestPermission()) !== 'granted') { $('notifPush').checked = false; toast('Notifications are blocked. Allow them in your browser settings.'); }
      }
      savePrefs();
    });
    drawNotes();
  }

  // every workspace's demo data (Oslo and Drapewell), not who is signed in or view preferences
  $('resetDemo').addEventListener('click', () => {
    try { [KEY, 'lojo-drapewell-v4', 'lojo-ai-areas'].concat(Object.keys(sessionStorage).filter(k => k.startsWith('lojo-inbox-'))).forEach(k => sessionStorage.removeItem(k)); } catch (e) {}
    location.reload();
  });
  // G21 / G23: workspaces in the account menu
  const TRASH = '<svg viewBox="0 0 24 24"><path d="M4 7h16M10 11v6M14 11v6M5 7l1 12a2 2 0 0 0 2 2h8a2 2 0 0 0 2-2l1-12M9 7V4h6v3"/></svg>';
  const DOWN = '<svg viewBox="0 0 24 24"><path d="m6 9 6 6 6-6"/></svg>';
  const norm = (v) => String(v || '').trim().replace(/\s+/g, ' ').toLowerCase();
  function wsScroll() {
    const l = $('wsList'), w = $('wsWrap'), more = $('wsMore');
    const up = l.scrollTop > 2, down = l.scrollTop + l.clientHeight < l.scrollHeight - 2;
    w.classList.toggle('can-up', up); w.classList.toggle('can-down', down);
    // how many rows are still below the fold
    const rows = [...l.children], bottom = l.scrollTop + l.clientHeight;
    const hidden = rows.filter(r => r.offsetTop + r.offsetHeight / 2 > bottom).length;
    more.hidden = !down || !hidden;
    if (!more.hidden) more.innerHTML = 'Scroll for ' + hidden + ' more ' + DOWN;
  }
  function renderWs() {
    const wss = ST.workspaces || [];
    // the one you're in goes first, so it's never lost at the bottom of a long list
    const sorted = [...wss].sort((a, b) => (b.current ? 1 : 0) - (a.current ? 1 : 0));
    const q = norm($('wsFind').value);
    const shown = q ? sorted.filter(w => norm(w.name).includes(q)) : sorted;
    $('wsCount').textContent = wss.length;
    $('wsFindWrap').hidden = wss.length <= 5;
    $('wsList').innerHTML = shown.length ? shown.map((w) => '<li class="ws-item"><span class="ws-dot">' + esc(w.name.split(/\s+/).filter(x => /[\p{L}\p{N}]/u.test(x)).map(x => x[0]).join('').slice(0, 1).toUpperCase()) + '</span>' +
      '<button type="button" class="ws-n" data-go="' + w.id + '"' + (w.current ? ' aria-current="true"' : '') + ' title="' + (w.current ? 'You’re in this workspace' : 'Switch to ' + esc(w.name)) + '"><b>' + esc(w.name) + '</b><span>' + esc(w.region) + '</span></button>' + (w.current ? '<span class="ws-cur">Current</span>' : '') +
      '<button class="ws-del" type="button" data-del="' + w.id + '" aria-label="Delete ' + esc(w.name) + '" title="Delete workspace">' + TRASH + '</button></li>').join('')
      : '<li class="ws-none">No workspace matches “' + esc($('wsFind').value.trim()) + '”.</li>';
    $('wsList').scrollTop = 0;
    requestAnimationFrame(wsScroll);
    // the top-left shows the workspace you're in, with its company underneath
    const cur = wss.find(w => w.current);
    if (cur && document.body.dataset.persona !== 'super') { $('orgName').textContent = cur.name; $('orgSub').textContent = 'Oslo · ' + wss.length + ' workspace' + (wss.length === 1 ? '' : 's'); }
  }
  renderWs();
  $('wsList').addEventListener('scroll', wsScroll, { passive: true });
  $('wsMore').addEventListener('click', () => $('wsList').scrollBy({ top: 132, behavior: 'smooth' }));
  $('wsFind').addEventListener('input', renderWs);
  $('orgBtn').addEventListener('click', () => requestAnimationFrame(wsScroll));
  // a second workspace with the same name is hard to tell apart, so warn and suggest a free name
  const freeName = (v) => { let n = 2; while ((ST.workspaces || []).some(w => norm(w.name) === norm(v + ' ' + n))) n++; return v + ' ' + n; };
  let wsAnyway = null;
  const slugOf = (n) => n.toLowerCase().trim().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
  function wsDupCheck() {
    const v = $('wsNewName').value.trim();
    const dup = v && (ST.workspaces || []).find(w => norm(w.name) === norm(v));
    $('wsNew').classList.toggle('is-dup', !!dup);
    // a name the company already has is allowed after asking; the two are told apart by their URL names
    const ok = dup && wsAnyway === norm(v);
    $('wsCreate').disabled = !!dup && !ok;
    $('wsWarn').hidden = !dup;
    if (dup) {
      const alt = freeName(dup.name);
      $('wsWarn').innerHTML = '“' + esc(dup.name) + '” already exists in Oslo. Create another one with the same name? Its URL name becomes <b>/' + esc(slugOf(alt)) + '</b>.<br><button type="button" id="wsAnyway">' + (ok ? '✓ Creating anyway' : 'Create anyway') + '</button> <button type="button" id="wsUseAlt">Use “' + esc(alt) + '”</button>';
      $('wsUseAlt').addEventListener('click', () => { $('wsNewName').value = alt; wsDupCheck(); $('wsNewName').focus(); });
      $('wsAnyway').addEventListener('click', () => { wsAnyway = norm(v); wsDupCheck(); $('wsCreate').focus(); });
    }
    return !!dup && !ok;
  }
  $('wsNewName').addEventListener('input', wsDupCheck);
  $('wsAdd').addEventListener('click', (e) => { e.stopPropagation(); $('wsNew').hidden = !$('wsNew').hidden; if (!$('wsNew').hidden) { $('wsNewName').focus(); wsDupCheck(); } });
  $('wsNew').addEventListener('submit', (e) => {
    e.preventDefault(); const v = $('wsNewName').value.trim(); if (!v) { $('wsNewName').focus(); return; }
    if (wsDupCheck()) { $('wsNewName').focus(); return; }
    const w = wsMake(v); wsOpen(w); save();
    toast('Creating ' + v + '…'); setTimeout(() => location.href = 'onboarding.html?new=' + encodeURIComponent(v) + '&id=' + w.id, 700);
  });
  $('mePop').addEventListener('click', (e) => e.stopPropagation());
  $('orgPop').addEventListener('click', (e) => e.stopPropagation());
  $('wsList').addEventListener('click', (e) => {
    const go = e.target.closest('[data-go]');
    if (go) {
      const w = ST.workspaces.find(x => x.id === go.dataset.go);
      if (!w || w.current) return;
      ST.workspaces.forEach(x => { x.current = x.id === w.id; }); save(); renderWs();
      // a full-page loader while the other workspace opens
      try { sessionStorage.setItem('lojo-switching', w.name); } catch (err) {}
      let pl = $('pgLoad'); if (!pl) { pl = document.createElement('div'); pl.className = 'pgload'; pl.id = 'pgLoad'; pl.setAttribute('role', 'status');
        pl.innerHTML = '<span class="lojo-load"><span class="lojo-load__c"><img class="pgload__logo" src="assets/lojo-cloud-mark.svg" alt=""></span><span>Opening ' + esc(w.name) + '…</span></span>'; document.body.appendChild(pl); }
      // the address may point at a draft (or a workspace) that isn't in the one you're opening
      setTimeout(() => { history.replaceState(null, '', location.pathname + location.hash); location.reload(); }, 350);
      return;
    }
    const b = e.target.closest('[data-del]'); if (!b) return;
    const w = ST.workspaces.find(x => x.id === b.dataset.del);
    let dlg = $('wsDlg');
    if (!dlg) { dlg = document.createElement('dialog'); dlg.id = 'wsDlg'; dlg.className = 'dlg'; document.body.appendChild(dlg); }
    dlg.innerHTML = '<form method="dialog" id="wsDelF"><div class="dlg__b"><h3>Delete ' + esc(w.name) + '?</h3>' +
      '<p>The workspace leaves the switcher and nobody can open it. Its data is kept: documents, questions, drafts and approved answers are not deleted.</p>' +
      (w.current ? '<div class="warn">You’re in this workspace now. After deleting it you’ll set up a new one.</div>' : '') +
      '<label for="wsConfirm">Type <code>' + esc(w.slug) + '</code> to confirm. It’s the name in the web address.</label>' +
      '<input class="text" id="wsConfirm" autocomplete="off" spellcheck="false" placeholder="' + esc(w.slug) + '"></div>' +
      '<div class="dlg__f"><button class="btn btn--secondary" value="cancel" type="submit">Cancel</button><button class="btn btn--danger" id="wsDelGo" type="button" disabled>Delete workspace</button></div></form>';
    dlg.showModal(); $('wsConfirm').focus();
    $('wsConfirm').addEventListener('input', () => { $('wsDelGo').disabled = $('wsConfirm').value.trim() !== w.slug; });
    $('wsDelGo').addEventListener('click', () => {
      ST.workspaces = ST.workspaces.filter(x => x.id !== w.id); save(); dlg.close(); renderWs();
      toast(w.name + ' deleted');
      if (w.current) setTimeout(() => location.href = 'onboarding.html', 800);
    });
  });
  // super admin logged in to a company workspace from Companies
  let imp = null; try { imp = JSON.parse(sessionStorage.getItem('lojo-imp')); } catch (e) {}
  if (imp && document.body.dataset.persona !== 'super') {
    const bar = document.createElement('div'); bar.className = 'imp'; bar.setAttribute('role', 'status');
    bar.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3 4 6v6c0 4.5 3.4 8.3 8 9 4.6-.7 8-4.5 8-9V6z"/><path d="M12 9v4M12 16h.01"/></svg>' +
      '<span><b>Support mode</b> · You’re in <b>' + esc(imp.ws) + '</b> at ' + esc(imp.company) + ' as Sadaf Farman, lojo support. <em>Everything you do here is logged and visible to the company’s Admins.</em></span>' +
      '<button type="button">Exit support mode</button>';
    bar.querySelector('button').addEventListener('click', () => {
      plog('Left support mode in ' + imp.ws + ' (' + imp.company + ')', 'login'); save();
      try { sessionStorage.removeItem('lojo-imp'); } catch (e) {} location.href = 'superadmin.html';
    });
    document.querySelector('.main').prepend(bar); document.body.classList.add('is-support');
    // the account menu shows who is really signed in
    if ($('meName')) { $('meName').textContent = 'Sadaf Farman'; $('meRole').textContent = 'lojo support'; $('topAva').textContent = 'SF'; }
    $('orgName').textContent = imp.ws; $('orgSub').textContent = imp.company; if ($('orgTile')) $('orgTile').textContent = imp.company[0];
  } else if (imp) { try { sessionStorage.removeItem('lojo-imp'); } catch (e) {} }
  // G18: connection badge
  let conn = document.createElement('div'); conn.className = 'conn'; conn.setAttribute('role', 'status'); document.body.appendChild(conn);
  window.lojoConn = (state) => {
    clearTimeout(conn.t);
    const M = { reconnecting: ['Reconnecting…', ''], catching: ['Catching up…', 'is-catch'], online: ['Back online', 'is-ok'] };
    if (!M[state]) { conn.classList.remove('show'); return; }
    conn.className = 'conn show ' + M[state][1]; conn.innerHTML = '<i></i>' + M[state][0];
    if (state === 'online') conn.t = setTimeout(() => conn.classList.remove('show'), 1800);
  };
  window.addEventListener('offline', () => lojoConn('reconnecting'));
  window.addEventListener('online', () => { lojoConn('catching'); setTimeout(() => lojoConn('online'), 1500); });
  const cp = new URLSearchParams(location.search).get('conn');
  if (cp) { lojoConn(cp); if (cp === 'catching') setTimeout(() => lojoConn('online'), 2500); }
  const mnav = $('mnav');
  const setNav = (open) => { document.body.classList.toggle('nav-open', open); mnav.setAttribute('aria-expanded', open); mnav.setAttribute('aria-label', open ? 'Close menu' : 'Open menu'); };
  mnav.addEventListener('click', () => setNav(!document.body.classList.contains('nav-open')));
  $('mscrim').addEventListener('click', () => setNav(false));
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') setNav(false); });
  refreshNav();
})();

(function askLojo() {
  const fab = $('fab'); if (!fab) return;
  const panel = $('askp'), log = $('askLog'), host = $('askHost'), isPage = !!host;
  const store = () => DRAFTS.filter(r => decision(r).status === 'approved' && validInfo(r.id).live).map(r => ({ r, q: allQuestions().find(q => q.id === r.qid).q, a: answerOf(r) }));
  // on the Ask lojo page the same assistant sits in the page instead of floating
  if (isPage) { host.appendChild(panel); panel.classList.add('is-page'); panel.hidden = false; fab.hidden = true; }
  const scroll = () => { log.scrollTop = log.scrollHeight; };
  const say = (cls, html, replay) => {
    if (!replay) askHistory.push(cls.startsWith('me') ? 'me' : /miss/.test(cls) ? 'miss' : 'bot', html);
    $('askWelcome') && $('askWelcome').remove();
    const d = document.createElement('div'); d.className = 'am am--' + cls; d.innerHTML = html;
    let row = d;
    if (cls.startsWith('bot')) { row = document.createElement('div'); row.className = 'arow2'; row.innerHTML = '<lojo-mascot class="arow2__m" shape="cloud" expression="' + (/miss/.test(cls) ? 'calm' : 'smile') + '" aria-hidden="true"></lojo-mascot>'; row.appendChild(d); }
    log.appendChild(row); scroll(); return d;
  };
  // the mascot in the header reacts to the conversation (mouth only, lojo smile)
  let moodT = null;
  const mood = (m, back) => { const el = $('askMascot'); if (!el || !el.mood) return; clearTimeout(moodT); el.mood(m); if (back) moodT = setTimeout(() => el.mood('idle'), back); };
  const typing = () => {
    const r = document.createElement('div'); r.className = 'arow2 is-typing';
    r.innerHTML = '<lojo-mascot class="arow2__m" shape="cloud" expression="calm" motion="tilt" aria-hidden="true"></lojo-mascot><div class="am am--bot"><span class="dots"><i></i><i></i><i></i></span><span class="tt">Checking approved answers…</span></div>';
    log.appendChild(r); scroll(); return r;
  };
  function meta() {
    const n = store().length;
    $('askMeta').textContent = n ? 'Approved answers only' : 'Nothing approved yet';
  }
  function welcome() {
    const s = store(), n = s.length, qs = s.map(x => x.q);
    const firstQ = qs.find(x => /contact|support/i.test(x)); if (firstQ) qs.unshift(...qs.splice(qs.indexOf(firstQ), 1));
    const w = document.createElement('div'); w.className = 'awb'; w.id = 'askWelcome';
    w.innerHTML = n ? 'Ask me about Oslo. I only use the <b>' + n + ' approved answer' + (n === 1 ? '' : 's') + '</b>.'
      : 'Nothing is approved yet, so there’s nothing I can answer from. <a href="build.html">Review the first drafts</a> to fill the store.';
    log.appendChild(w);
    $('askSugg').innerHTML = qs.slice(0, 3).map(x => '<button type="button" class="chip">' + esc(x) + '</button>').join('');
  }
  // related questions from the latest answer move next to the chat box
  function liftRelated() {
    const rels = log.querySelectorAll('.related'); if (!rels.length) return;
    const last = rels[rels.length - 1], qs = [...last.querySelectorAll('[data-ask]')].map(b => b.dataset.ask);
    rels.forEach(r => r.remove());
    $('askSugg').innerHTML = qs.length ? '<span class="sugg__lbl">Related</span>' + qs.map(x => '<button type="button" class="chip">' + esc(x) + '</button>').join('') : '';
  }
  function ask(q) {
    $('askSugg').innerHTML = ''; const w0 = $('askWelcome'); if (w0) w0.remove();
    say('me', esc(q));
    const tp = typing(); mood('thinking');
    setTimeout(() => {
      tp.remove();
      if (SMALLTALK.test(q)) { say('bot', esc(smalltalkReply(q))); countChat('smalltalk'); mood('happy', 1600); return; }
      // "Write the SOP for X": the SOP builder drafts it from approved answers and sends it to review
      const ws = q.match(/write (?:the |an? )?sop (?:for|on|about) (.+)/i);
      if (ws && window.LOJO_ROLE !== 'viewer') {
        const t = ws[1].replace(/[.?!]+$/, '');
        const rids = DRAFTS.filter(r => decision(r).status === 'approved' && validInfo(r.id).live).map(r => [r.id, score(t, allQuestions().find(x => x.id === r.qid).q + ' ' + answerOf(r)).c]).filter(x => x[1] > 0).sort((a, b) => b[1] - a[1]).slice(0, 3).map(x => x[0]);
        if (!rids.length) { mood('curious', 2400); say('bot am--miss', '<div class="miss"><b>No approved answer covers “' + esc(t) + '” yet</b><p>Every step of an SOP needs a source. Approve an answer about it in Build first.</p></div>'); return; }
        const me = ST.people.find(p => p.id === ROLE_PERSON[window.LOJO_ROLE || 'admin']);
        const sop = draftSop({ title: t.charAt(0).toUpperCase() + t.slice(1), rids, from: 'ask', by: me ? me.name : 'You' }); save();
        mood('proud', 1800); say('bot', 'I drafted <b>' + esc(sop.title) + '</b> (' + sop.id + ') from ' + rids.length + ' approved answer' + (rids.length === 1 ? '' : 's') + ', in the 10-section template, with a source for every step. It’s in review: nobody sees it until it’s approved.<p style="margin:10px 0 0"><a class="btn btn--secondary btn--sm" href="sops.html?id=' + sop.id + '">Open the draft</a></p>');
        return;
      }
      const d = window.__askDoc && window.__askDoc(q, store); if (d) { say('bot', d); countChat('answered'); mood('happy', 1600); return; }
      let best = null, bs = 0;
      store().forEach(x => { const s = score(q, x.q + ' ' + x.a); if (s.c > 0 && s.s > bs) { best = x; bs = s.s; } });
      if (best && bs >= 2) { setTimeout(liftRelated, 0); say('bot', answerHTML(q, best.a, best.q, best.r.src.map(([d, loc]) => srcChip(d, loc)).join(''))); countChat('answered'); mood('happy', 1600); }
      else if (!store().length) { say('bot am--miss', '<div class="miss"><b>Nothing is approved yet, so I can’t answer anything.</b><p>Approve a draft in Build and ask again.</p></div>'); countChat('declined'); mood('curious', 2400); }
      else {
        // a decline is recorded as a question at once, so it gets drafted like any other
        let v = q.trim(); if (!v.endsWith('?')) v += '?';
        let qq = allQuestions().find(x => x.q.toLowerCase() === v.toLowerCase());
        if (!qq) { qq = { id: 'x' + Date.now(), q: v, origin: 'chat', docs: [] }; ST.extra.push(qq); ST.matters[qq.id] = true; save(); }
        const canOpen = window.LOJO_ROLE !== 'viewer';
        say('bot am--miss', '<div class="miss"><b>Not in approved knowledge yet</b><p>Nothing approved answers this, so I won’t guess. <b>Added to your questions</b>: once a draft is written, a reviewer approves it and I can answer.</p>' +
          '<div class="miss__acts">' + (canOpen ? '<a class="btn btn--secondary btn--sm" href="build.html?q=' + encodeURIComponent(qq.id) + '">Open the draft</a>' : '') + '<button type="button" class="btn btn--ghost btn--sm" data-rephrase="' + esc(q) + '">Rephrase</button></div></div>');
        countChat('declined'); mood('curious', 2400);
      }
    }, 750);
  }
  window.__askQ = (q) => { if (panel.hidden) toggle(true); ask(q); };
  function load() {
    log.innerHTML = ''; meta(); $('askSugg').innerHTML = '';
    const msgs = askHistory.all();
    if (!msgs.length) welcome();
    msgs.forEach(m => say(m.kind === 'me' ? 'me' : m.kind === 'miss' ? 'bot am--miss' : 'bot', m.html, true));
    liftRelated();
  }
  function toggle(open) {
    if (isPage) return;
    panel.hidden = !open; fab.classList.toggle('is-open', open); fab.setAttribute('aria-expanded', open);
    document.body.classList.toggle('ask-open', open);
    if (!open) { full(false); panel.classList.remove('show-hist'); }
    if (open && !log.children.length) load();
    if (open) $('askIn').focus();
  }
  fab.addEventListener('click', () => toggle(panel.hidden));
  window.__openAsk = () => toggle(true);
  $('askX').addEventListener('click', () => toggle(false));
  // full screen: same conversation, bigger room, chats on the left
  function full(on) {
    if (isPage) return;
    panel.classList.toggle('is-full', on); $('askBg').hidden = !on; panel.classList.remove('show-hist');
    document.body.classList.toggle('ask-open', !on && !panel.hidden);
    $('askFull').setAttribute('aria-label', on ? 'Exit full screen' : 'Full screen'); $('askFull').title = on ? 'Exit full screen' : 'Full screen';
    $('askFull').innerHTML = on ? '<svg viewBox="0 0 24 24"><path d="M4 14h6v6M20 10h-6V4M14 10l7-7M3 21l7-7"/></svg>' : '<svg viewBox="0 0 24 24"><path d="M15 3h6v6M9 21H3v-6M21 3l-7 7M3 21l7-7"/></svg>';
  }
  $('askFull').addEventListener('click', () => { full(!panel.classList.contains('is-full')); $('askIn').focus(); });
  $('askBg').addEventListener('click', () => toggle(false));
  $('askHistBtn').addEventListener('click', () => panel.classList.toggle('show-hist'));
  const fresh = () => {
    const had = askHistory.all().length;
    askHistory.newChat(); panel.classList.remove('show-hist'); load();
    $('askIn').value = ''; $('askIn').dispatchEvent(new Event('input')); $('askIn').focus();
    toast(had ? 'New chat started. Your last one is saved in Chats.' : 'New chat started');
  };
  $('askNew').addEventListener('click', fresh); $('askNew2').addEventListener('click', fresh);
  convList($('askConvs'), () => { panel.classList.remove('show-hist'); load(); });
  // say what the button is once per visit
  try { if (!isPage && !sessionStorage.getItem('lojo-ask-hint')) { sessionStorage.setItem('lojo-ask-hint', '1'); setTimeout(() => { fab.classList.add('is-hint'); setTimeout(() => fab.classList.remove('is-hint'), 3200); }, 900); } } catch (e) {}
  $('askSugg').addEventListener('click', (e) => { const c = e.target.closest('.chip'); if (c) ask(c.textContent); });
  const aboutDoc = chatDocs(panel, $('askForm'), say, (list) => { $('askSugg').innerHTML = (list || []).map(t => '<button type="button" class="chip">' + esc(t) + '</button>').join(''); });
  window.__askDoc = aboutDoc;
  $('askForm').addEventListener('submit', (e) => { e.preventDefault(); const v = $('askIn').value.trim(); if (!v) return; $('askIn').value = ''; ask(v); });
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && !panel.hidden && !isPage) { if (panel.classList.contains('show-hist')) panel.classList.remove('show-hist'); else toggle(false); }
    if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') { e.preventDefault(); if (isPage) $('askIn').focus(); else toggle(panel.hidden || document.activeElement !== $('askIn')); }
  });
  if (isPage) {
    load();
    const SAY = new URLSearchParams(location.search).get('say');
    if (SAY) SAY.split('|').forEach((q, i) => setTimeout(() => ask(q), 200 + i * 1000)); else $('askIn').focus({ preventScroll: true });
  }
})();
"""

FAB_HTML = '''<button class="fab" id="fab" type="button" aria-label="Ask lojo" aria-expanded="false"><img src="assets/lojo-cloud.svg" alt=""></button>
<div class="askp-bg" id="askBg" hidden></div>
<section class="askp" id="askp" hidden aria-label="Ask lojo">
  <div class="askp__head"><lojo-mascot class="askp__mascot" id="askMascot" shape="cloud" expression="smile" motion="breathe" aria-hidden="true"></lojo-mascot><div class="askp__id"><b>Ask lojo</b><span><i class="live"></i><span id="askMeta">Approved answers</span></span></div><span class="spacer"></span>
    <button class="hbtn" id="askHistBtn" type="button" aria-label="Chats" title="Chats"><svg viewBox="0 0 24 24"><path d="M3 12a9 9 0 1 0 3-6.7L3 8"/><path d="M3 3v5h5M12 7v5l3 2"/></svg></button>
    <button class="hbtn" id="askNew" type="button" aria-label="New chat" title="New chat"><svg viewBox="0 0 24 24"><path d="M21 11.5a8.5 8.5 0 0 1-12.4 7.6L3 21l1.9-5.6A8.5 8.5 0 1 1 21 11.5z"/><path d="M12 8v7M8.5 11.5h7"/></svg></button>
    <button class="hbtn" id="askFull" type="button" aria-label="Full screen" title="Full screen"><svg viewBox="0 0 24 24"><path d="M15 3h6v6M9 21H3v-6M21 3l-7 7M3 21l7-7"/></svg></button>
    <button class="hbtn" id="askX" type="button" aria-label="Close" title="Close (Esc)"><svg viewBox="0 0 24 24"><path d="M18 6 6 18M6 6l12 12"/></svg></button></div>
  <div class="askp__body"><aside class="askp__hist" aria-label="Chats"><button class="cl__new" id="askNew2" type="button"><svg viewBox="0 0 24 24"><path d="M21 11.5a8.5 8.5 0 0 1-12.4 7.6L3 21l1.9-5.6A8.5 8.5 0 1 1 21 11.5z"/><path d="M12 8v7M8.5 11.5h7"/></svg>New chat</button><div class="cl" id="askConvs"></div></aside><div class="askp__main">
  <div class="askp__log" id="askLog" aria-live="polite"></div>
  <div class="askp__foot"><div class="chips" id="askSugg"></div><form class="composer" id="askForm"><textarea id="askIn" rows="1" placeholder="Ask about Oslo…" aria-label="Ask lojo"></textarea><div class="composer__bar"><span class="composer__tools"></span><span class="spacer"></span><button class="send" type="submit" aria-label="Send" disabled><svg viewBox="0 0 24 24"><path d="M12 19V5M5 12l7-7 7 7"/></svg></button></div></form>
  <p class="askp__note"><svg viewBox="0 0 24 24"><path d="M12 3 4 6v6c0 4.5 3.4 8.3 8 9 4.6-.7 8-4.5 8-9V6z"/><path d="m9 12 2 2 4-4"/></svg>Answers come only from approved knowledge</p></div>
  </div></div>
</section>
'''

def head_tips(body):
    # a page's one-line description lives behind an info icon next to its title
    return re.sub(r'<h1>(.*?)</h1>\s*<p>(.*?)</p>',
        lambda m: '<h1>' + m.group(1) + ' <i class="htip" tabindex="0" role="note" aria-label="' + m.group(2).replace('"', '&quot;') + '" data-tip="' + m.group(2).replace('"', '&quot;') + '">i</i></h1>',
        body, count=1)


def page(active, title, css, body, js, desc='', persona='admin'):
    # super admin never sees a company's answers, so no Ask lojo
    FAB = '' if persona == 'super' else FAB_HTML
    body = head_tips(body)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · lojo</title>
<link rel="icon" type="image/svg+xml" href="assets/lojo-icon.svg">
<script src="assets/oslo-pack.js"></script>
<script type="module" src="assets/vercel-toolbar.js"></script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@500;600;700;800&family=Geist:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<!-- Proof-of-concept screen, scoped to the four-week build. Generated from one template so the sidebar stays identical. -->
{HEAD_JS}
{desc}
<style>{auto_dark(CSS + css)}{CSS}{SEG_CSS}{css}{DARK_BASE}{DARK_APP}{DARK_SOFT}</style>
</head>
<body data-persona="{persona}">
<div class="pgload" id="pgLoad" role="status" aria-live="polite"><span class="lojo-load"><span class="lojo-load__c"><img class="pgload__logo" src="assets/lojo-cloud-mark.svg" alt=""></span><span id="pgLoadT">Loading…</span></span></div>
<script>(function(){{try{{if(localStorage.getItem('lojo-side')!=='open')document.body.classList.add('is-collapsed');}}catch(e){{document.body.classList.add('is-collapsed');}}}})();</script>
<script>(function(){{try{{var n=sessionStorage.getItem('lojo-switching');if(n){{document.getElementById('pgLoadT').textContent='Opening '+n+'…';sessionStorage.removeItem('lojo-switching');}}}}catch(e){{}}
var t0=Date.now(),done=function(){{var el=document.getElementById('pgLoad');if(!el)return;setTimeout(function(){{el.classList.add('is-out');setTimeout(function(){{el.remove();}},300);}},Math.max(0,450-(Date.now()-t0)));}};
if(document.readyState==='complete')done();else addEventListener('load',done);}})();</script>

{sidebar(active, persona)}

<button class="mnav" id="mnav" type="button" aria-label="Open menu" aria-expanded="false"><svg viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button><a class="mbrand" href="dashboard.html" aria-label="lojo home"><img src="assets/lojo-icon.svg" alt="" width="26" height="26"><b>lojo<i>.</i></b></a>
<div class="mscrim" id="mscrim"></div>
<div class="main">
  {TOP}
  <main class="wrap">
{body}
  </main>
</div>

{FAB}<div class="toast" id="toast" role="status"></div>

<script>
{DATA_JS}
{HELPERS_JS}
{SEG_JS}
{js}
</script>
<script>{POP_JS}</script>
<script src="https://cdn.jsdelivr.net/npm/flubber@0.4.2/build/flubber.min.js"></script>
<script src="assets/lojo-mascot.js"></script>
<script src="assets/journey.js"></script>
</body>
</html>
"""
