# Smart contact form: a Distribute channel. Answers the question before a ticket is created,
# routes the rest, captures the lead, keeps bots out, and shows the admin what it saved.
# Mock data only: invented names, no real sign-in or API calls.

CF_CSS = r"""
  /* ---------- Contact form channel ---------- */
  #tabCf{--cfl:#EEEDEA}
  .cfgrid{display:grid;gap:14px}
  .cfkpis{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:12px;margin-bottom:14px}
  .cfk{border:1px solid var(--cfl);border-radius:16px;padding:14px 16px;background:var(--panel);min-width:0}
  .cfk span{display:block;font-size:.78rem;color:var(--muted)}
  .cfk b{display:block;font-size:1.65rem;font-weight:700;letter-spacing:-.02em;line-height:1.25;margin:4px 0 2px;font-variant-numeric:tabular-nums}
  .cfk small{display:block;font-size:.74rem;color:var(--muted)}
  .cfk--hero{background:#EAF5EF;border-color:#D3EADD}
  .cfk--hero b{color:#1D7350}
  .cfk--hero small{color:#1D7350;font-weight:600}
  .cfrow{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:14px;margin-bottom:14px}
  .cfc{border:1px solid var(--cfl);border-radius:16px;background:var(--panel);padding:16px 18px;min-width:0}
  .cfc__h{display:flex;align-items:baseline;gap:10px;margin:0 0 12px}
  .cfc__h b{font-size:.92rem;font-weight:650}
  .cfc__h small{margin-left:auto;font-size:.74rem;color:var(--muted)}
  .cfun{display:grid;grid-template-columns:110px minmax(0,1fr);gap:8px 12px;align-items:center;font-size:.84rem}
  .cfun i{display:block;height:24px;border-radius:7px;background:#FBE3E8;font-style:normal;font-size:.76rem;font-weight:600;color:#7E2335;padding:0 10px;line-height:24px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  .cfsplit{display:flex;height:26px;border-radius:8px;overflow:hidden;margin:14px 0 8px;font-size:.74rem;font-weight:600;color:#fff}
  .cfsplit span{display:flex;align-items:center;padding:0 10px;white-space:nowrap;overflow:hidden;min-width:0}
  .cfleg{display:flex;gap:14px;flex-wrap:wrap;font-size:.74rem;color:var(--muted)}
  .cfleg span::before{content:"";display:inline-block;width:8px;height:8px;border-radius:50%;margin-right:6px;background:var(--c)}
  .cft{width:100%;border-collapse:collapse;font-size:.83rem}
  .cft th{font-size:.72rem;font-weight:600;color:var(--muted);text-align:left;padding:0 8px 8px 0;white-space:nowrap}
  .cft td{padding:8px 8px 8px 0;border-top:1px solid var(--cfl);vertical-align:middle}
  .cft td.n,.cft th.n{text-align:right;font-variant-numeric:tabular-nums}
  .cfbar{display:flex;align-items:center;gap:8px;white-space:nowrap}
  .cfbar i{display:block;height:7px;border-radius:4px;background:#1D7350}
  .cfgap{display:flex;align-items:center;gap:12px;padding:10px 0;border-top:1px solid var(--cfl)}
  .cfgap:first-of-type{border-top:0}
  .cfgap div{flex:1;min-width:0}
  .cfgap b{display:block;font-size:.85rem;font-weight:550}
  .cfgap small{font-size:.75rem;color:var(--muted)}
  .cftag{display:inline-flex;align-items:center;height:24px;padding:0 9px;border-radius:7px;font-size:.73rem;font-weight:600;background:#FBE3E8;color:#8C2A3E;text-decoration:none;white-space:nowrap}
  .cftag--ok{background:#EAF5EF;color:#1D7350}
  .cftag--mut{background:#F2F1EF;color:#5E5F61}
  a.cftag:hover{filter:brightness(.96)}
  .cfq{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:9px 0;border-top:1px solid var(--cfl);font-size:.84rem}
  .cfq:first-of-type{border-top:0}
  .cfq b{font-variant-numeric:tabular-nums}
  .cfset{display:flex;gap:10px;flex-wrap:wrap;margin-top:10px;padding-top:12px;border-top:1px solid var(--cfl)}
  .cfset label{display:flex;align-items:center;gap:8px;font-size:.8rem;color:var(--muted)}
  .cfset input{width:70px;height:32px}
  .cfbar0{display:flex;align-items:center;gap:10px;margin:0 0 14px;flex-wrap:wrap}
  #tabCf .chip{font:inherit;font-size:.8rem;color:var(--ink)}
  #tabCf .chip[aria-pressed="true"]{color:#fff}
  #tabCf a.badge{text-decoration:none}
  .cfbar0 .spacer{flex:1}
  .cfseg{display:inline-flex;gap:2px;padding:3px;border-radius:10px;background:#F2F1EF}
  .cfseg button{height:28px;padding:0 11px;border:0;border-radius:8px;background:none;font:inherit;font-size:.8rem;font-weight:600;color:var(--muted);cursor:pointer}
  .cfseg button[aria-pressed="true"]{background:var(--panel);color:var(--ink);box-shadow:0 1px 2px rgba(0,0,0,.08)}
  .cfoff{display:flex;align-items:center;gap:10px;border-radius:12px;background:#FFF6E5;color:#7A5300;font-size:.84rem;padding:10px 14px;margin:0 0 14px}
  .cfoff .btn{margin-left:auto}

  /* form tab: settings beside a working preview */
  .cfform{display:grid;grid-template-columns:minmax(0,1fr) 400px;gap:22px;align-items:start}
  .cfpvw{position:sticky;top:12px}
  .cfpvw__h{display:flex;align-items:center;gap:8px;margin:0 0 8px;font-size:.78rem;color:var(--muted)}
  .cfpvw__h b{color:var(--ink);font-size:.82rem}
  .cftry{display:flex;gap:6px;flex-wrap:wrap;margin:10px 0 0}
  .cftry button{height:28px;padding:0 10px;border-radius:999px;border:1px solid var(--line-2);background:var(--panel);font:inherit;font-size:.76rem;font-weight:600;cursor:pointer;color:var(--ink)}
  .cftry button:hover{background:#FAFAFA}
  .cftry span{font-size:.74rem;color:var(--muted);align-self:center}
  .cfs{border:1px solid var(--cfl);border-radius:16px;background:var(--panel);padding:16px 18px;margin:0 0 14px}
  .cfs > b{display:block;font-size:.9rem;font-weight:650}
  .cfs > p{margin:2px 0 12px;font-size:.8rem;color:var(--muted)}
  .cff{display:grid;gap:5px;margin:0 0 12px}
  .cff:last-child{margin-bottom:0}
  .cff > span{font-size:.78rem;font-weight:600}
  .cfsw{display:flex;align-items:center;gap:12px;padding:9px 0;border-top:1px solid var(--cfl)}
  .cfsw:first-of-type{border-top:0}
  .cfsw > div{flex:1;min-width:0}
  .cfsw > .chips{flex:none}
  .cfsw b{display:block;font-size:.84rem;font-weight:550}
  .cfsw small{display:block;font-size:.76rem;color:var(--muted)}
  .cfdet{display:grid;gap:6px;padding:0 0 10px}
  .cfdsr{display:flex;align-items:center;gap:12px}
  .cfdsr img{width:40px;height:40px;border-radius:10px;border:1px solid var(--cfl);object-fit:contain;background:#fff;padding:4px}
  .cfdsr div{flex:1;min-width:0}
  .cfdsr b{display:block;font-size:.86rem}
  .cfdsr small{font-size:.76rem;color:var(--muted)}
  .cfdsr a{font-size:.8rem;font-weight:600;color:var(--ink)}
  .cfchips{display:flex;gap:6px;flex-wrap:wrap}
  .cfchips button{height:30px;padding:0 12px;border-radius:999px;border:1px solid var(--line-2);background:var(--panel);font:inherit;font-size:.8rem;font-weight:600;cursor:pointer;color:var(--muted)}
  .cfchips button[aria-pressed="true"]{border-color:var(--ink);color:var(--ink);box-shadow:inset 0 0 0 1px var(--ink)}
  .cfchips button[aria-pressed="true"]::before{content:"✓ "}

  /* the visitor's widget: takes the brand from the design system */
  .cfw{border:1px solid #ECEAE6;border-radius:20px;overflow:hidden;background:#fff;color:var(--ds-t);font-family:var(--ds-bf);box-shadow:0 2px 6px rgba(36,26,20,.05),0 10px 24px -14px rgba(36,26,20,.14);display:flex;flex-direction:column;}
  .cfw__top{display:flex;align-items:center;gap:10px;padding:18px 18px 6px}
  .cfw__logo{height:24px;width:auto;max-width:140px;object-fit:contain}
  .cfw__brand{font:700 1rem/1 var(--ds-hf)}
  .cfw__team{display:flex;margin-left:auto}
  .cfw__team i{width:32px;height:32px;border-radius:50%;display:grid;place-items:center;font-style:normal;font-size:.7rem;font-weight:700;color:#3A3D40;border:2px solid #fff;margin-left:-8px}
  .cfw__x,.cfw__bk{width:32px;height:32px;border:0;background:none;border-radius:50%;display:grid;place-items:center;cursor:pointer;color:var(--ds-t);flex:none}
  .cfw__x:hover,.cfw__bk:hover{background:#F2F1EF}
  .cfw__x svg,.cfw__bk svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
  .cfw__sc{flex:1;padding:10px 16px 12px;display:grid;align-content:start;gap:4px}
  .cfw__hi{margin:14px 6px 4px;font:700 1.55rem/1.25 var(--ds-hf);letter-spacing:-.01em}
  .cfw__rt{margin:0 6px 14px;font-size:.8rem;color:#6B6E72}
  .cfw__card{border:0;box-shadow:none;background:#fff}
  .cfw:not(.is-home) .cfw__card{border:0;box-shadow:none}
  .cfw.is-home .cfw__card:empty{display:none}
  .cfw__b{padding:16px 16px 12px;display:grid;gap:12px;align-content:start;font-size:.84rem}
  .cfw__b h4{margin:0;font:700 .98rem/1.3 var(--ds-hf)}
  .cfw__b p{margin:0}
  .cfw__mut{color:#6B6E72;font-size:.8rem}
  .cfw__2{display:grid;grid-template-columns:1fr;gap:12px}
  .cfw label{display:grid;gap:4px;font-size:.78rem;font-weight:600}
  .cfw label em{font-style:normal;font-weight:400;color:#8A8C90}
  .cfw input,.cfw textarea{width:100%;box-sizing:border-box;border:1px solid #DCDAD6;border-radius:var(--ds-r);padding:8px 10px;font:inherit;font-size:.84rem;font-weight:400;color:inherit;background:#fff}
  .cfw textarea{min-height:76px;resize:vertical}
  .cfw input:focus,.cfw textarea:focus{outline:2px solid var(--ds-p);outline-offset:-1px;border-color:transparent}
  .cfw__hp{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}
  .cfw__sug{border-radius:var(--ds-r);background:color-mix(in srgb,var(--ds-p) 7%,#fff);padding:10px 12px;display:grid;gap:6px}
  .cfw__sug > small{font-size:.74rem;font-weight:700;color:var(--ds-p)}
  .cfw__sug button{display:flex;justify-content:space-between;gap:10px;border:0;background:#fff;border-radius:calc(var(--ds-r) * .6);padding:8px 10px;font:inherit;font-size:.8rem;text-align:left;cursor:pointer;color:inherit}
  .cfw__sug button span:last-child{color:var(--ds-p);font-weight:600;white-space:nowrap}
  .cfw__ans{border-radius:var(--ds-r);background:#EEF7F2;border:1px solid #D5EBDF;padding:12px 14px;display:grid;gap:6px}
  .cfw__ans header{display:flex;align-items:center;justify-content:space-between;gap:8px}
  .cfw__ans header b{font-size:.84rem}
  .cfw__ok{font-size:.7rem;font-weight:700;color:#1D7350;background:#fff;border-radius:999px;padding:3px 8px;white-space:nowrap}
  .cfw__src{font-size:.74rem;color:#1D7350}
  .cfw__greet{display:grid;gap:4px}
  .cfw__rel{display:grid;gap:6px}
  .cfw__rel button{display:flex;align-items:center;justify-content:space-between;gap:8px;width:100%;border:1px solid #ECEAE6;border-radius:var(--ds-r);background:#fff;padding:9px 12px;font:inherit;font-size:.8rem;text-align:left;color:var(--ds-p);cursor:pointer}
  .cfw__rel button:hover{background:color-mix(in srgb,var(--ds-p) 6%,#fff)}
  .cfw__rel button svg{width:14px;height:14px;flex-shrink:0;fill:none;stroke:currentColor;stroke-width:2}
  .cfw__mbox{display:grid;gap:8px;border:1px solid #E6E4E0;border-radius:var(--ds-r);padding:10px 12px}
  .cfw__mbox header{display:flex;align-items:center;justify-content:space-between}
  .cfw__mbox p{font-size:.82rem;white-space:pre-wrap}
  .cfw__edl{border:0;background:none;padding:0;font:inherit;font-size:.76rem;font-weight:650;color:var(--ds-p);cursor:pointer;text-decoration:underline;text-underline-offset:2px}
  .cfw__sp{flex:1}
  .cfw.is-home .cfw__b{padding:8px 6px 12px}
  .cfw.is-home .cfw__f{padding:4px 6px 12px}
  .cfw__lbl{font-size:.7rem;font-weight:700;letter-spacing:.08em;color:#8A8C90;text-transform:uppercase}
  .cfw__topic{justify-self:start;font-size:.72rem;font-weight:700;color:var(--ds-p);background:color-mix(in srgb,var(--ds-p) 10%,#fff);border-radius:999px;padding:3px 9px}
  .cfw__msg{border:1px solid #E6E4E0;border-radius:var(--ds-r);padding:9px 11px;font-size:.82rem;white-space:pre-wrap}
  .cfw__none{border-radius:var(--ds-r);background:#F6F5F3;padding:12px 14px;font-size:.8rem}
  .cfw__q{border-radius:var(--ds-r);background:color-mix(in srgb,var(--ds-p) 7%,#fff);padding:12px 14px;display:grid;gap:4px}
  .cfw__f{padding:4px 16px 16px;display:grid;gap:8px}
  .cfw__btns{display:flex;flex-direction:column;gap:8px}
  .cfw__btns > *{min-height:42px}
  .cfw__btns > *{flex:1}
  .cfw__p,.cfw__s{min-height:40px;border-radius:var(--ds-r);font:inherit;font-size:.84rem;font-weight:650;cursor:pointer;padding:0 14px}
  .cfw__p{border:0;background:var(--ds-btn);color:var(--ds-btnt)}
  .cfw__s{border:0;background:color-mix(in srgb,var(--ds-p) 10%,#fff);color:var(--ds-p)}
  .cfw__s--line{background:#fff;border:1px solid #DCDAD6;color:inherit}
  .cfw__p:hover,.cfw__s:hover{filter:brightness(.96)}
  .cfw__ed{justify-self:center;border:0;background:none;font:inherit;font-size:.78rem;color:#6B6E72;text-decoration:underline;cursor:pointer}
  .cfw__by{text-align:center;font-size:.7rem;color:#9A9CA0;padding:0 0 10px}
  .cfw__by b{color:var(--ds-p)}
  .cfw__req{font-style:normal;color:#B3261E;font-weight:600}
  .cfw__err{color:#B3261E;font-size:.76rem;font-weight:600}
  .cfw__done{text-align:center;display:grid;gap:8px;justify-items:center;padding-top:16px}
  .cfw__tick{width:54px;height:54px;border-radius:50%;display:grid;place-items:center;background:#EAF5EF;color:#1D7350}
  .cfw__tick--no{background:#FCEBEA;color:#B3261E}
  .cfw__tick svg{width:24px;height:24px;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}
  .cfw__ref{display:inline-flex;align-items:center;gap:8px;border:0;font:inherit;font-size:.8rem;font-weight:700;color:var(--ds-t);background:#F2F1EF;border-radius:8px;padding:6px 12px;cursor:copy}
  .cfw__cp{display:inline-flex;align-items:center;gap:4px;max-width:0;overflow:hidden;opacity:0;transition:max-width .18s,opacity .18s;color:var(--ds-p)}
  .cfw__cp svg{width:14px;height:14px;fill:none;stroke:currentColor;stroke-width:2;flex:none}
  .cfw__cp em{font-style:normal;font-size:.74rem;font-weight:600;white-space:nowrap}
  .cfw__ref:hover .cfw__cp,.cfw__ref:focus-visible .cfw__cp,.cfw__ref.is-copied .cfw__cp{max-width:90px;opacity:1}
  .cfw__ref:hover{background:#ECEAE6}
  .cfw__ref.is-copied .cfw__cp{color:#1D7350}
  .cfw__tbl{width:100%;border:1px solid #EEEDEA;border-radius:10px;padding:6px 12px;display:grid;font-size:.78rem;text-align:left}
  .cfw__tbl div{display:flex;justify-content:space-between;padding:5px 0}
  .cfw__tbl span{color:#6B6E72}
  .cfw__opt{display:flex !important;grid-template-columns:none;align-items:flex-start;gap:8px !important;font-weight:400 !important;color:#6B6E72}
  .cfw__opt input{width:auto;margin-top:2px;accent-color:var(--ds-p)}

  /* sections on the left, like Settings */
  .cflay{display:grid;grid-template-columns:180px minmax(0,1fr);gap:24px;align-items:start}
  .cfmain{min-width:0}
  .cfnav{position:sticky;top:calc(var(--headH,43px) + 16px);display:flex;flex-direction:column;gap:2px}
  .cfnav button{display:flex;align-items:center;justify-content:space-between;gap:8px;height:40px;padding:0 12px;border:0;border-radius:10px;background:none;font:inherit;font-size:.95rem;font-weight:500;color:var(--ink);text-align:left;cursor:pointer}
  .cfnav button:hover{background:rgba(36,26,20,.04)}
  .cfnav button[aria-selected="true"]{background:#ECEAE6}
  .cfnav .n{min-width:22px;height:20px;padding:0 7px;border-radius:999px;display:grid;place-items:center;font-size:.7rem;font-weight:700;background:var(--bg-soft);color:var(--muted)}
  :root[data-theme="dark"] .cfnav button[aria-selected="true"]{background:rgba(255,236,222,.1)}
  @media (max-width:900px){.cflay{grid-template-columns:1fr}.cfnav{position:static;flex-direction:row;overflow-x:auto}}
  /* form tab: laid out like the Help Center editor */
  .cfve{height:max(560px,calc(100vh - 200px))}
  /* like the Help Center: the editor runs to the right and bottom edges of the page card */
  @media (min-width:901px){
    #tabCf .cflay:has(.cfve){margin:-22px -36px -24px 0}
    /* the tabs become a sidebar: one line from the header to the bottom, meeting the toolbar line */
    #tabCf .cflay:has(.cfve){gap:0;align-items:stretch}
    #tabCf .cflay:has(.cfve)>.cfnav{position:static;padding:8px 16px 0 0;border-right:1px solid var(--line)}
    #tabCf .cfve{height:max(560px,calc(100vh - 82px - 12px));border-radius:0 0 17px 0}
    #tabCf .cfve>.ve__main{border-radius:0}
    #tabCf .cfve>.ve__rail{border-left:1px solid var(--line)}
  }
  .cfve .ve__main,.cfprops{min-height:0}
  .cfprops .vp__b{flex:1;overflow:auto}
  .cfve .ve__tb{flex-wrap:nowrap}
  .cfve .cftry{margin:0;align-items:center;flex-wrap:nowrap;min-width:0}
  /* when the preview is narrow: drop "Try:" and show Design system as an icon, so nothing scrolls or wraps */
  .cfve .ve__main{container-type:inline-size}
  @container (max-width:560px){.cfve .cftry>span{display:none}.cfve .ve__ds{width:34px;padding:0;justify-content:center;font-size:0;gap:0;margin-right:0}}
  @container (max-width:420px){.cfve .cftry .chip{padding:0 8px}}
  .cfve .cftry>*{flex:none}
  .cfve .ve__tb>:not(.cftry){flex:none}
  .cfve .ve__tb>.spacer{flex:0 0 0;min-width:0}
  .cfve .cftry{flex:0 1 auto}
  .cfve .ve__ds{margin-left:auto}
  .cfstage{display:flex;flex-direction:column;align-items:center;gap:14px;padding:32px 24px 48px}
  .cfstage #cfPv{width:100%;max-width:400px}
  /* settings groups (shared with the Help Center editor) */
  .sgf{position:sticky;top:-16px;z-index:2;display:flex;align-items:center;gap:8px;height:38px;padding:0 12px;margin:0 0 6px;border:1px solid var(--line-2,#E4E1DC);border-radius:10px;background:#fff;box-shadow:0 0 0 6px #fff}
  .sgf svg{width:15px;height:15px;fill:none;stroke:var(--muted);stroke-width:2;flex:none}
  /* same as the Inbox search: grey pill, white with a soft ring when focused */
  .sgf{height:34px;padding:0 13px 0 11px;gap:7px;border-color:transparent;border-radius:999px;background:var(--bg-soft);box-shadow:0 0 0 6px var(--panel,#fff);transition:background .15s,border-color .15s}
  .sgf:hover{background:#EDEAE6}
  .sgf:focus-within{background:var(--panel,#fff);border-color:var(--line-2,#E4E1DC);box-shadow:0 0 0 3px rgba(36,26,20,.06),0 0 0 6px var(--panel,#fff)}
  .sgf svg{width:16px;height:16px}
  .sgf input{font-size:13.5px}
  :root[data-theme="dark"] .sgf{background:rgba(255,255,255,.06)}
  .sgf input{flex:1;min-width:0;border:0;outline:0;background:none;font:inherit;font-size:.84rem;color:var(--ink)}
  .sgf input::-webkit-search-cancel-button{display:none}
  .sgf kbd{font:600 .68rem/1 var(--body);color:var(--muted);border:1px solid var(--line-2,#E4E1DC);border-radius:5px;padding:3px 6px}
  .sgf:focus-within{border-color:var(--ink)}
  .sgf:focus-within kbd{display:none}
  .sgf__none{margin:16px 4px;font-size:.82rem;color:var(--muted)}
  .sg{border-bottom:1px solid var(--line,#EEEBE7)}
  .sg[hidden]{display:none}
  .sg>summary{list-style:none;display:flex;align-items:center;gap:10px;min-height:48px;padding:0 12px;margin:0 -12px;cursor:pointer;border-radius:10px}
  .sg>summary::-webkit-details-marker{display:none}
  .sg>summary:hover{background:#F7F6F4}
  .sg>summary:focus-visible{outline:2px solid var(--ink);outline-offset:-2px}
  .sg__t{font-weight:650;font-size:.88rem;color:var(--ink);flex:none}
  .sg__s{flex:1;min-width:0;text-align:right;font-size:.78rem;color:var(--muted);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  .sg[open] .sg__s{visibility:hidden}
  .sg__w{font-style:normal;color:#9A5B00;font-weight:600}
  .sg__c{width:16px;height:16px;fill:none;stroke:var(--muted);stroke-width:2;flex:none;transition:transform .15s}
  .sg[open] .sg__c{transform:rotate(180deg)}
  .sg__b{padding:4px 0 18px;display:grid;gap:12px}
  .sg__b .cff{margin:0}
  .sg__n{margin:0;font-size:.76rem;line-height:1.45;color:var(--muted)}
  .sg__intro{margin:0 4px 8px;font-size:.8rem;line-height:1.45;color:var(--muted)}
  .sg__lk{font-size:.8rem;font-weight:600;color:var(--ink)}
  .sg__in{margin-top:-4px}
  .sgr{display:flex;align-items:center;gap:12px;min-height:36px}
  .sgr__l{flex:1;min-width:0}
  .sgr__l b{display:block;font-size:.84rem;font-weight:550;color:var(--ink)}
  .sgr__l small{display:block;font-size:.74rem;color:var(--muted);margin-top:1px}
  .sgr__c{flex:none;display:flex;align-items:center;gap:8px}
  .sgds{display:flex;align-items:center;gap:12px;padding:10px 12px;border:1px solid var(--line,#EEEBE7);border-radius:12px}
  .sgds img{width:56px;height:32px;object-fit:contain;flex:none}
  .sgds div{flex:1;min-width:0}
  .sgds b{display:block;font-size:.86rem}
  .sgds small{display:block;font-size:.74rem;color:var(--muted);line-height:1.35}
  .sgds a{width:30px;height:30px;border-radius:8px;display:grid;place-items:center;color:var(--ink);text-decoration:none;font-weight:700;flex:none}
  .sgds a:hover{background:#F2F1EF}
  .sgt{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}
  .sgt--4{grid-template-columns:repeat(4,minmax(0,1fr))}
  .sgt__o{display:grid;justify-items:center;gap:6px;padding:10px 6px;border:1px solid var(--line-2,#E4E1DC);border-radius:12px;cursor:pointer;font-size:.74rem;font-weight:600;color:var(--muted);text-align:center;position:relative}
  .sgt__o input{position:absolute;opacity:0;pointer-events:none}
  .sgt__o:hover{border-color:#BDB8B1}
  .sgt__o:has(input:checked){border-color:var(--ink);box-shadow:inset 0 0 0 1px var(--ink);color:var(--ink)}
  .sgt__o:has(input:focus-visible){outline:2px solid var(--ink);outline-offset:2px}
  .sgt__p{height:30px;min-width:30px;max-width:100%;display:grid;place-items:center}
  .sgt__p img{height:22px;width:auto;max-width:72px;object-fit:contain}
  .sgt__p svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
  .cffabup small{font-size:.74rem;color:var(--muted);align-self:center}
  .cffabup{margin-top:0}
  .sg__dots{display:inline-flex;gap:4px;vertical-align:middle}
  .sg__dot{width:14px;height:14px;border-radius:50%;box-shadow:inset 0 0 0 1px rgba(0,0,0,.12);display:inline-block}
  #veProps .sg__b .vp__r:first-child,#veProps .sg__b .srow{margin-top:0;padding-top:0;border-top:0}
  #veProps .sg__b .dspk__h{display:none}
  .vlg{position:relative;display:grid;place-items:center;width:100%;height:96px;padding:0 16px;border:0;border-top:1.5px dashed #CFCAC3;border-bottom:1.5px dashed #CFCAC3;background:#FBFAF9;font:inherit;color:var(--ink);cursor:pointer;overflow:hidden}
  .vlg img{max-height:40px;max-width:80%;object-fit:contain}
  .vlg>b{font-size:1.1rem}
  .vlg__r{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;background:rgba(255,255,255,.9);font-size:.84rem;font-weight:650;opacity:0;transition:opacity .15s}
  .vlg__r svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
  .vlg__r small{font-size:.72rem;font-weight:500;color:var(--muted)}
  .vlg:hover .vlg__r,.vlg:focus-visible .vlg__r,.vlg.is-over .vlg__r{opacity:1}
  .vlg:focus-visible{outline:2px solid var(--ink);outline-offset:2px}
  .vlg.is-over{background:#F3F1EE;border-color:var(--ink)}
  .vlg__a,.vlg__m{display:flex;align-items:center;justify-content:center;gap:6px}
  /* logo size tape: a ruler with small ticks and a tall tick at each size */
  .tape{--n:3;width:100%;display:grid;gap:6px;padding:0 4px}
  .tape__r{position:relative;height:30px;border-radius:8px;background:
      repeating-linear-gradient(90deg,#CFCAC3 0 1px,transparent 1px calc((100% - 1px) / 24)) 0 100%/100% 8px no-repeat,
      repeating-linear-gradient(90deg,#8F8A84 0 1.5px,transparent 1.5px calc((100% - 1.5px) / 3)) 0 100%/100% 16px no-repeat,
      #F4F2EF;box-shadow:inset 0 0 0 1px var(--line,#EEEBE7)}
  .tape__r input{position:absolute;inset:0 -11px;width:calc(100% + 22px);height:100%;margin:0;-webkit-appearance:none;appearance:none;background:none;cursor:pointer}
  .tape__r input::-webkit-slider-thumb{-webkit-appearance:none;width:22px;height:30px;border-radius:7px;background:var(--ink);border:3px solid #fff;box-shadow:0 1px 4px rgba(0,0,0,.3)}
  .tape__r input::-moz-range-thumb{width:16px;height:24px;border-radius:7px;background:var(--ink);border:3px solid #fff}
  .tape__r input:focus-visible{outline:2px solid var(--ink);outline-offset:4px;border-radius:8px}
  .tape__l{display:flex;justify-content:space-between;margin:0 -22px}
  .tape__l button{width:44px;display:grid;justify-items:center;gap:1px;padding:2px 0;border:0;background:none;font:inherit;cursor:pointer;color:var(--muted)}
  .tape__l b{font-size:.72rem;font-weight:700;letter-spacing:.04em}
  .tape__l small{font-size:.66rem}
  .tape__l [aria-pressed="true"]{color:var(--ink)}
  .sg__b .vlg__a{padding:0 6px}
  .vlg__m{margin-top:-4px;font-size:.74rem;color:var(--muted)}
  .vlg__m>*{margin:0!important}
  .sg__b>.vlg{width:calc(100% + 32px);margin:0 -16px}
  .vfp{position:relative;display:grid;justify-items:center;gap:2px;width:100%;padding:16px 12px;border:1px solid var(--line,#EEEBE7);border-radius:12px;background:#FBFAF9;font:inherit;color:var(--ink);cursor:pointer;text-align:center}
  .vfp:hover{border-color:#CFCAC3;background:#F6F5F2}
  .vfp b{font-size:1.15rem;font-weight:600;line-height:1.25}
  .vfp span{font-size:.8rem;color:var(--muted)}
  .vfp em{position:absolute;right:12px;top:50%;transform:translateY(-50%);}
  .vfp[data-vpfpair] em{top:8px;right:10px;transform:none;background:#fff;border:1px solid var(--line,#EEEBE7);border-radius:999px;padding:2px 7px;}
  .vfp em{font-style:normal;font-size:.66rem;font-weight:700;color:var(--muted)}
  .vfp em svg{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:2}
  .vfp.is-on{border-color:var(--ink);box-shadow:inset 0 0 0 1px var(--ink);background:#fff}
  .vfp:focus-visible,.vcs:focus-visible{outline:2px solid var(--ink);outline-offset:2px}
  .vfp__row{display:none}
  .vfp__tabs{width:100%;margin-bottom:12px}
  .vfp__tabs button{flex:1}
  .vfp__link{display:flex;align-items:center;gap:10px;padding:10px 12px;margin-bottom:12px;border-radius:12px;background:#F4F2EF;font-size:.84rem}
  .vfp__link svg{width:18px;height:18px;fill:none;stroke:var(--ink);stroke-width:2;stroke-linecap:round;flex:none}
  .vfp__link b{flex:1;font-weight:600}
  .vfp__list{display:grid;gap:8px}
  .vfp__cus .vp__r:first-child{margin-top:0}
  .vcs{display:flex;width:100%;height:44px;padding:0;border:1px solid var(--line-2,#E4E1DC);border-radius:12px;overflow:hidden;cursor:pointer;background:#fff}
  .vcs i{flex:1;border-right:1px solid rgba(0,0,0,.06)}
  .vcs i:last-child{border-right:0}
  .vcs:hover{border-color:#BDB8B1}
  .vcs.is-on{border-color:var(--ink);box-shadow:0 0 0 1px var(--ink)}
  .vcs__big .vcs{height:56px;cursor:default;margin-bottom:6px}
  .vcs__list{display:grid;gap:12px}
  .vcs__i{display:grid;gap:6px}
  .vcs__i>span{font-size:.78rem;font-weight:600;color:var(--ink)}
  .vcr__h{margin:14px 0 2px;font-size:.8rem;font-weight:700;color:var(--ink)}
  .vcr{border-bottom:0}
  .vcr>summary{min-height:44px}
  .vcr .sg__t{font-weight:500}
  .vcr[open] .sg__s{visibility:visible}
  .vcr[open] .sg__c{transform:rotate(90deg)}
  .vcr__sw{width:26px;height:26px;border-radius:8px;flex:none;box-shadow:inset 0 0 0 1px rgba(0,0,0,.1)}
  .vcr .sg__b{padding:0 0 12px 36px}
  .sg__h{display:flex;align-items:center;min-height:44px;margin:0;padding-top:6px}
  .sg__h .sg__t{font-size:.88rem}
  .vcr.is-flat{display:grid;gap:6px;padding:6px 0 10px}
  .vcr.is-flat .sg__t{font-weight:600;font-size:.8rem;color:var(--ink)}
  .vinfo{position:relative;width:20px;height:20px;display:grid;place-items:center;color:var(--muted);flex:none;cursor:help;border-radius:50%}
  .vinfo svg{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round}
  .vinfo:hover,.vinfo:focus-visible{color:var(--ink);outline:none}
  .vinfo::after{content:attr(data-tip);position:absolute;left:50%;transform:translateX(-50%);top:calc(100% + 6px);z-index:5;white-space:nowrap;background:#1A1C1F;color:#fff;font-size:.72rem;font-weight:500;padding:6px 9px;border-radius:7px;opacity:0;pointer-events:none;transition:opacity .12s}
  .vinfo:hover::after,.vinfo:focus-visible::after{opacity:1}
  .vinfo--wide::after{white-space:normal;width:220px;left:0;transform:none;line-height:1.4}
  a.vinfo{cursor:pointer}
  .vp__h b:has(+ .vinfo){flex:none}
  /* clearer division between groups: a full-width line, edge to edge, with even space above and below */
  .vp__b .sg:not(.vcr){border-bottom:0;padding:18px 0 20px;position:relative}
  .vp__b .sg:not(.vcr)+.sg:not(.vcr)::before{content:"";position:absolute;top:0;left:-16px;right:-16px;height:1px;background:var(--line,#EEEBE7)}
  .vp__b .sgf+.sgf__none+.sg,.vp__b .sgf__none+.sg{padding-top:10px}
  .vp__b .sg__h{min-height:0;padding:0;margin:0 0 12px}
  .vp__b .sg__b{padding:0}
  .vp__b .sg.sg--go:not(.vcr){display:block;width:calc(100% + 32px);margin:0 -16px;padding:18px 16px 20px;border:0;background:none;font:inherit;color:inherit;text-align:left;cursor:pointer;transition:background .15s}
  .vp__b .sg--go:hover{background:#F7F6F4}
  .vp__b .sg--go:focus-visible{outline:2px solid var(--ink);outline-offset:-2px}
  .vp__b .sg--go+.sg::before,.vp__b .sg+.sg--go::before{left:-16px;right:-16px}
  .vp__b .sg+.sg--go::before{left:0;right:0}
  .vp__b .sg--go .sg__h{display:flex;align-items:center;justify-content:space-between}
  .vp__b .sg--go .sg__h svg{width:18px;height:18px;fill:none;stroke:var(--ink);stroke-width:2}
  .vp__b .sg--go .sg__b{display:block}
  .vp__b .sg--go .vcs,.vp__b .sg--go .vfp{display:flex;pointer-events:none}
  .vp__b .sg--go .vfp{flex-direction:column;align-items:center}
  .sgcr{display:flex;align-items:center;justify-content:space-between;gap:10px}
  .sg-hl{outline:2px dashed #C63C54!important;outline-offset:4px;border-radius:8px}
  .cfstage{position:relative}
  .cfstage.is-closed{justify-content:flex-end;min-height:100%}
  .cffabw{position:sticky;bottom:16px;align-self:flex-end;margin-top:auto;z-index:3}
  .cffabw--left{align-self:flex-start}
  /* the form opens just above the button, in the same corner, like a real messenger */
  .cfstage{gap:12px}
  .cfstage .cfhint{order:-1;margin-bottom:auto !important;align-self:center}
  .cfstage #cfPv{align-self:center}
  .cfstage:not(.is-closed) .cffabw{margin-top:0;position:relative;bottom:auto;align-self:center;width:100%;max-width:400px;display:flex;justify-content:flex-end}
  .cfstage--left:not(.is-closed) .cffabw{justify-content:flex-start}
  .cffab{display:inline-flex;align-items:center;gap:10px;height:52px;padding:0 20px 0 8px;border:0;border-radius:999px;background:var(--ds-btn);color:var(--ds-btnt);font-family:var(--ds-bf);font-size:.95rem;cursor:pointer;box-shadow:0 12px 28px -10px rgba(0,0,0,.45)}
  .cffab b{font-weight:600;letter-spacing:.005em}
  .cffab:not(.has-img):not(.is-icon)[aria-expanded="false"]{gap:8px;padding:0 22px 0 18px}
  .cffab:not(.has-img) .cffab__i{width:24px;height:24px}
  .cffab:not(.has-img) .cffab__i svg{width:22px;height:22px}
  .cffab.is-icon,.cffab[aria-expanded="true"]{width:52px;padding:0;justify-content:center}
  .cffab__i{width:36px;height:36px;border-radius:50%;display:grid;place-items:center;flex:none}
  .cffab__i svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}
  .cffab.has-img[aria-expanded="false"] .cffab__i{background:#fff;padding:6px 10px;width:auto;max-width:110px;border-radius:999px}
  .cffab__i img{height:24px;width:auto;max-width:100%;object-fit:contain;display:block}
  .cffab:focus-visible{outline:3px solid var(--ds-btn);outline-offset:3px}
  .cffabo{align-items:center}
  .opt.cffabo>.cffabo__p{flex:0 0 auto;width:auto;min-width:36px;max-width:110px}
  .opt.cffabo>span:last-child{flex:1;min-width:0}
  .cffabo__p img{width:auto!important;max-width:100%;height:24px}
  .cffabo__p{width:36px;height:36px;border-radius:10px;border:1px solid var(--cfl);display:grid;place-items:center;flex:none;background:#fff;padding:5px}
  .cffabo__p img{width:100%;height:100%;object-fit:contain}
  .cffabo__p svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:1.8}
  .cffabo small{display:block;font-size:.76rem;color:var(--muted);margin-top:2px}
  .cffabup{display:flex;gap:8px;margin-top:10px}
  .cffabup label{cursor:pointer}
  .cfhint{position:static !important;margin:0;transform:none !important}
  .cfprops{width:340px}
  .cfprops .cfs{border:0;border-radius:0;padding:16px 0;margin:0;background:none;border-bottom:1px solid var(--line)}
  .cfprops .cfs:last-child{border-bottom:0}
  .cfprops .cfsw:first-of-type{border-top:0}
  .cfprops .cfdsr{flex-wrap:wrap}
  .cfoutl{margin:14px 0 8px;font-size:.8rem;color:var(--muted)}
  .cfoutl b{color:var(--ink)}
  .cfw__cap{display:flex!important;align-items:center;gap:10px;padding:14px 16px;border:1px solid #DAD7D2;border-radius:var(--ds-r,10px);background:#FAFAF9;font-weight:500;margin-top:12px}
  .cfw__cap input{width:20px;height:20px;margin:0;accent-color:var(--ds-btn)}
  .cffb{margin-top:14px;padding-top:14px;border-top:1px solid var(--cfl)}
  .cffb .btn{flex-shrink:0}
  .cffbw{margin:12px 0 0;padding:10px 12px;border-radius:10px;background:#FFF4E5;color:#7A4A00;font-size:.8rem;line-height:1.45}
  .cfve .ve__rail button svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}
  /* routing */
  .cfrt td{padding:10px 10px 10px 0}
  .cfrt td:first-child{font-weight:600}
  .cfdd{position:relative;display:inline-block}
  .cfdd > button{display:inline-flex;align-items:center;gap:8px;height:34px;padding:0 10px 0 12px;border:1px solid var(--line-2);border-radius:10px;background:var(--panel);font:inherit;font-size:.82rem;cursor:pointer;color:var(--ink);white-space:nowrap}
  .cfdd > button::after{content:"";width:6px;height:6px;border-right:1.5px solid currentColor;border-bottom:1.5px solid currentColor;transform:rotate(45deg) translateY(-2px);opacity:.6}
  .cfdd > button[disabled]{cursor:default;color:var(--muted)}
  .cfdd > button[disabled]::after{display:none}
  .cfmn{position:absolute;z-index:30;top:calc(100% + 4px);left:0;min-width:220px;background:var(--panel);border:1px solid var(--line);border-radius:12px;box-shadow:0 16px 32px -16px rgba(0,0,0,.25);padding:6px;display:grid}
  .cfmn button{display:flex;align-items:center;gap:8px;border:0;background:none;border-radius:8px;padding:8px 10px;font:inherit;font-size:.82rem;text-align:left;cursor:pointer;color:var(--ink)}
  .cfmn button:hover,.cfmn button:focus-visible{background:#F4F3F1}
  .cfmn button[aria-checked="true"]{font-weight:650}
  .cfmn button[aria-checked="true"]::after{content:"✓";margin-left:auto}
  .cfmn small{padding:6px 10px 2px;font-size:.72rem;color:var(--muted)}
  .cfx{width:30px;height:30px;border:0;border-radius:8px;background:none;color:var(--muted);cursor:pointer;font-size:1rem}
  .cfx:hover{background:#F4F3F1;color:var(--ink)}
  .cftravel{border-radius:16px;background:#FBF3F4;padding:16px 18px}
  .cftravel b{display:block;font-size:.9rem;color:#8C2A3E;margin:0 0 8px}
  .cftravel ul{margin:0;padding-left:18px;display:grid;gap:5px;font-size:.83rem}
  .cfrtw{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:14px;align-items:start}
  .cfrt__n{margin:14px 0 0;font-size:.78rem;color:var(--muted)}
  /* assign: the same component as the Inbox reviewer picker */
  .kasg{position:relative;flex:none;display:inline-block}
  .kasgbtn{display:inline-flex;align-items:center;gap:6px;height:32px;padding:0 10px 0 8px;border:1px solid var(--line);border-radius:999px;background:var(--panel);font:inherit;font-size:.8rem;font-weight:600;color:var(--ink);cursor:pointer}
  .kasgbtn:hover,.kasgbtn[aria-expanded="true"]{border-color:var(--line-2);background:var(--bg-soft)}
  .kasgbtn:focus-visible{outline:2px solid var(--ink);outline-offset:2px}
  .kasgbtn svg{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round;color:var(--muted)}
  .kasgbtn.is-on{padding:0 12px 0 4px}
  .kasg__av{display:inline-grid;place-items:center;width:24px;height:24px;border-radius:50%;flex:none;background:#FCE4E9;color:#A82E45;font-size:.62rem;font-weight:800}
  .kasgbtn .kasg__n{white-space:nowrap;max-width:160px;overflow:hidden;text-overflow:ellipsis}
  .kasgmenu{position:absolute;left:0;top:calc(100% + 6px);z-index:30;width:300px;max-width:calc(100vw - 32px);padding:12px 8px 8px;border:1px solid var(--line);border-radius:14px;background:var(--panel);box-shadow:0 22px 44px -22px rgba(36,26,20,.45);max-height:380px;overflow:auto}
  .kasgmenu .ktm__h{margin:0 10px 10px;font-size:.66rem;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:var(--muted)}
  .kasgmenu .ktm__sep{height:1px;margin:8px 10px;background:var(--line)}
  .ktm__ck{width:16px;height:16px;flex:none;fill:none;stroke:var(--rose);stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round}
  .kasg__q{display:flex;align-items:center;gap:8px;height:36px;margin:0 2px 4px;padding:0 12px;border-radius:9px;background:var(--color-bg-subtle)}
  .kasg__q svg{width:14px;height:14px;flex:none;fill:none;stroke:var(--muted);stroke-width:2;stroke-linecap:round}
  .kasg__q input{flex:1;min-width:0;border:0;outline:0;background:none;font:inherit;font-size:.82rem;color:var(--ink)}
  .kasg__none{margin:6px 10px;font-size:.78rem;color:var(--muted)}
  .kasg__none[hidden],.kasg__o[hidden],.kasg__sub[hidden],.ktm__sep[hidden]{display:none}
  .kasg__sub{margin:12px 10px 6px;font-size:.7rem;font-weight:700;color:var(--muted)}
  .kasg__o{display:flex;align-items:center;gap:10px;width:100%;padding:9px 10px;border:0;border-radius:9px;background:none;font:inherit;text-align:left;color:var(--ink);cursor:pointer}
  .kasg__o + .kasg__o{margin-top:2px}
  .kasg__o:hover,.kasg__o:focus-visible{background:var(--bg-soft);outline:none}
  .kasg__o[aria-checked="true"]{background:#F2F2F2}
  .kasg__o--sg small{color:var(--color-text-brand,#A82E45)}
  .kasg__t{flex:1;min-width:0;display:grid;gap:1px}
  .kasg__t b{font-size:.84rem;font-weight:600}
  .kasg__t small{font-size:.72rem;color:var(--muted)}

  /* leads */
  .cfld tbody tr{cursor:pointer}
  .cfld tbody tr:hover td{background:#FAFAF9}
  .cfld tbody tr.is-open td{background:#FAFAF9;border-bottom:0}
  .cfld .cfx2 td{padding:0 0 14px;cursor:default;background:#FAFAF9}
  .cfldd{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px 20px;padding:12px 14px 0;font-size:.8rem}
  .cfldd span{display:block;color:var(--muted);font-size:.74rem}
  .cfav{width:30px;height:30px;border-radius:50%;display:inline-grid;place-items:center;background:#EAF5EF;color:#1D7350;font-size:.72rem;font-weight:700;margin-right:10px;vertical-align:middle}
  .cfcust .cfav{background:#EEF1F6;color:#3A4F73}

  /* spam */
  .cfsp{display:grid;gap:10px}
  .cfspl{display:grid;grid-template-columns:34px minmax(0,1fr) 120px 44px;align-items:center;gap:14px;border:1px solid var(--cfl);border-radius:14px;padding:12px 16px;background:var(--panel)}
  .cfspl > i{width:30px;height:30px;border-radius:9px;display:grid;place-items:center;font-style:normal;font-weight:800;color:#A82E45;background:#FBE3E8}
  .cfspl.is-off > i{color:var(--muted);background:#F2F1EF}
  .cfspl b{display:block;font-size:.86rem}
  .cfspl small{display:block;font-size:.77rem;color:var(--muted)}
  .cfspl q{display:block;font-size:.77rem;color:#5E5F61;margin-top:3px;quotes:"“" "”"}
  .cfspl em{font-style:normal;text-align:right;font-size:.8rem;color:var(--muted)}
  .cfspl em b{font-size:1rem;color:var(--ink);font-variant-numeric:tabular-nums}

  /* add to website: the Help Center's Share popover */
  .cfemb{display:grid;gap:12px}
  .cfemb .opts{display:grid;gap:8px}
  .cfemb .opt{padding:12px 14px}
  .cfemb .opt b{font-size:.84rem}
  .cfemb .opt > span > span{font-size:.76rem;color:var(--muted)}
  .cfcode{margin:0;background:#F6F5F3;border-radius:12px;padding:12px 14px;font-size:.76rem;line-height:1.5;white-space:pre-wrap;word-break:break-all}
  .cfurl code{display:block;background:#F6F5F3;border-radius:12px;padding:12px 14px;font-size:.82rem}

  @media (max-width:1180px){.cfkpis{grid-template-columns:repeat(3,minmax(0,1fr))}.cfrow,.cfrtw{grid-template-columns:1fr}.cfform{grid-template-columns:1fr}.cfpvw{position:static}}
  @media (max-width:700px){.cfkpis{grid-template-columns:1fr 1fr}.cfldd{grid-template-columns:1fr 1fr}.cfspl{grid-template-columns:30px minmax(0,1fr) 44px}.cfspl em{display:none}}
"""

CF_JS = r"""
// ---------- Contact form: mock data per workspace ----------
const CF_SPAM = [
  ['hp', 'Honeypot field', 'A hidden “website” field that only bots fill in. Dropped silently.', 'Nothing. People never see it.'],
  ['email', 'Email check', 'Format, a mail server on the domain, and no throwaway addresses.', 'Enter a valid email address.'],
  ['text', 'Text quality', 'At least 10 characters, real words, and no ads or link spam.', 'We can’t send this message. It looks like advertising.'],
  ['rate', 'Rate limit', 'A few sends a minute per address and per email.', 'Too many attempts. Wait a minute and try again.'],
  ['captcha', 'CAPTCHA on risk', 'An invisible check. A puzzle only when the risk is high.', 'Shown to a few people, never by default.'],
];
const CF_WS = {
  oslo: {
    site: 'osloinsurance.pet/contact', ref: 'OSL', ph: 'Can I take my dog to any vet?',
    topics: ['Coverage & policy', 'Claims', 'Quote & new policy', 'Billing & payments', 'Vet & medical records', 'Other'],
    team: { 'Coverage & policy': 'Policy team', Claims: 'Claims team', 'Quote & new policy': 'Sales team', 'Billing & payments': 'Finance team', 'Vet & medical records': 'Claims team', Other: 'Support team' },
    kw: { 'Coverage & policy': /cover|policy|waiting|exclu|condition|surgery|dental/, Claims: /claim|refund|reimburs|paid back|invoice/, 'Quote & new policy': /quote|price|cost|second pet|new policy|sign up|add my/, 'Billing & payments': /bill|payment|pay |charge|card|direct debit|premium/, 'Vet & medical records': /vet|clinic|medical|record|jumeirah/ },
    s: { opened: 1284, typing: 1051, cont: 912, shown: 671, solved: 389, sent: 468, blocked: 55, leads: 641, optin: 212, pts: 6, reopen: 3 },
    by: [['Coverage & policy', 241, 61], ['Claims', 198, 32], ['Quote & new policy', 167, 52], ['Billing & payments', 121, 46], ['Vet & medical records', 86, 40], ['Other', 44, 14]],
    gaps: [['Is knee surgery covered after the waiting period?', 27, 'Coverage & policy', 'draft'], ['How long does a claim refund take?', 19, 'Claims', 'draft'], ['Can I add my cat to my dog’s policy?', 11, 'Quote & new policy', 'new'], ['Do you cover behaviour training?', 7, 'Coverage & policy', 'new']],
    ans: [
      { q: 'Can I visit any veterinarian?', t: 'Vet & medical records', kw: ['vet', 'vets', 'veterinarian', 'clinic', 'clinics', 'partner', 'usual'], a: ['Yes. You can take your pet to any licensed vet in the UAE, there is no partner-clinic network.', 'After the visit, send us the invoice and the medical report from your phone and we pay you back to your bank account.'], src: 'Policy wording §4 · Help Center “How it works”' },
      { q: 'How do I file a claim?', t: 'Claims', kw: ['claim', 'file', 'submit', 'invoice'], a: ['Open the Oslo app, tap Claims, and add a photo of the invoice and the vet’s report.', 'Most claims are checked within 5 working days.'], src: 'Claims guide · Help Center “Claims”' },
      { q: 'What is an annual deductible?', t: 'Coverage & policy', kw: ['deductible', 'excess', 'annual', 'yearly'], a: ['It is the amount you pay each policy year before we start paying. Once it is reached, we pay our share of every eligible bill until your renewal.'], src: 'Policy wording §2' },
      { q: 'Is dental cleaning covered?', t: 'Coverage & policy', kw: ['dental', 'teeth', 'cleaning', 'tooth'], a: ['Dental illness and accidents are covered on the Plus and Premium plans. Routine cleaning is not covered.'], src: 'Plan comparison table' },
      { q: 'How much does it cost to add a second pet?', t: 'Quote & new policy', kw: ['second', 'another', 'price', 'quote', 'cost', 'discount'], a: ['You get 10% off every extra pet on the same account. Start a quote and choose “Add a pet”.'], src: 'Pricing page' },
    ],
    samples: { hit: 'Can I take Bruno to my usual vet in Jumeirah, or only to partner clinics?', miss: 'My claim for Bruno’s knee surgery was sent 10 days ago and I have no news. Can you check?', spam: 'Boost your SEO ranking today!!! Visit http://cheap-seo.example for 90% off' },
    who: ['Sara Haddad', 'sara@gmail.com'],
    detail: { Claims: { on: true, q: 'What is your policy number?', h: 'You’ll find it on your welcome email, it starts with OSL-.' }, 'Billing & payments': { on: true, q: 'What is your policy number?', h: 'It is on your welcome email and starts with OSL-.' }, 'Quote & new policy': { on: false, q: 'What kind of pet, and how old?', h: 'So we can give you the right price.' } },
    rules: [{ t: 'Claims', who: 'Lena Okafor', p: 'auto' }, { t: 'Quote & new policy', who: 'Maria Eide', p: 'normal' }, { t: 'Billing & payments', who: 'Sofie Berg', p: 'normal' }, { t: 'Vet & medical records', who: 'Lena Okafor', p: 'auto' }, { t: '*', who: 'Lena Okafor', p: 'normal' }],
    leads: [
      ['Sara Haddad', 'sara@gmail.com', 'Quote & new policy', 'Wants a price for a second pet', 'lead', true, '/contact · from Google', 'Today, 10:12'],
      ['Omar Rahimi', 'omar.r@outlook.com', 'Claims', 'Asks where his claim is', 'cust', false, '/claims', 'Today, 09:40'],
      ['Lina Farouk', 'lina.farouk@gmail.com', 'Coverage & policy', 'Asks if hip dysplasia is covered', 'lead', true, '/plans · from Instagram', 'Yesterday'],
      ['Daniel Weiss', 'd.weiss@proton.me', 'Billing & payments', 'Wants to change his card', 'cust', false, '/contact', 'Yesterday'],
      ['Mira Joshi', 'mira.j@gmail.com', 'Quote & new policy', 'Wants a quote for a puppy', 'lead', false, '/ · from Google', '2 days ago'],
      ['Yusuf Karim', 'yusuf.k@yahoo.com', 'Vet & medical records', 'Asks which vets he can use', 'lead', true, '/help', '3 days ago'],
    ],
  },
  drapewell: {
    site: 'drapewell.co/contact', ref: 'DW', ph: 'Do you measure the windows for me?',
    topics: ['Measuring & home visit', 'Delivery & fitting', 'Orders & changes', 'Fabrics & care', 'Quote & new order', 'Other'],
    team: { 'Measuring & home visit': 'Home visit team', 'Delivery & fitting': 'Delivery team', 'Orders & changes': 'Orders team', 'Fabrics & care': 'Design team', 'Quote & new order': 'Sales team', Other: 'Support team' },
    kw: { 'Measuring & home visit': /measur|home visit|visit|window size/, 'Delivery & fitting': /deliver|arriv|fit|install|came/, 'Orders & changes': /order|change|cancel|dw-/, 'Fabrics & care': /fabric|wash|clean|linen|velvet|blackout|care/, 'Quote & new order': /quote|price|cost|how much/ },
    s: { opened: 642, typing: 520, cont: 446, shown: 338, solved: 181, sent: 236, blocked: 29, leads: 318, optin: 121, pts: 4, reopen: 4 },
    by: [['Measuring & home visit', 118, 58], ['Delivery & fitting', 96, 34], ['Orders & changes', 82, 29], ['Fabrics & care', 64, 63], ['Quote & new order', 41, 44], ['Other', 16, 12]],
    gaps: [['Can you fit curtains on a bay window?', 14, 'Delivery & fitting', 'draft'], ['Can I return made-to-measure curtains?', 12, 'Orders & changes', 'draft'], ['Do you fit motorised blinds?', 8, 'Delivery & fitting', 'new']],
    ans: [
      { q: 'Can you measure my windows?', t: 'Measuring & home visit', kw: ['measure', 'measuring', 'windows', 'window', 'visit', 'yourself', 'myself'], a: ['Yes. A Drapewell fitter comes to your home for free, measures every window and brings fabric samples.', 'Book a home visit online and pick a two-hour slot. If you prefer to measure yourself, our guide shows how.'], src: 'Home visit page · Measuring guide' },
      { q: 'How long does delivery take?', t: 'Delivery & fitting', kw: ['delivery', 'long', 'days', 'weeks', 'ready'], a: ['Made-to-measure curtains are ready in 10 to 14 days. We deliver and fit them in one visit.'], src: 'Delivery & fitting page' },
      { q: 'How do I wash linen curtains?', t: 'Fabrics & care', kw: ['wash', 'linen', 'clean', 'care', 'washing'], a: ['Linen can be hand washed cold or dry cleaned. Hang it while still a little damp so it drops straight.'], src: 'Fabric care guide' },
      { q: 'Do blackout curtains block all light?', t: 'Fabrics & care', kw: ['blackout', 'light', 'dark', 'bedroom'], a: ['Our blackout lining blocks almost all light. For a fully dark room, choose a wave heading with a return to the wall.'], src: 'Fabric guide · Blackout' },
      { q: 'How much do made-to-measure curtains cost?', t: 'Quote & new order', kw: ['cost', 'price', 'quote', 'much', 'expensive'], a: ['It depends on the fabric and the window size. Most windows are between 400 and 1,200 AED, fitting included. A home visit gives you an exact quote.'], src: 'Pricing page' },
    ],
    samples: { hit: 'Do you come to measure the windows before I order, or do I measure myself?', miss: 'My order DW-3381 was meant to arrive Tuesday and nothing came. Where is it?', spam: 'Cheap followers and SEO links!!! Visit http://best-deals.example now' },
    who: ['Hana Kassem', 'hana.k@gmail.com'],
    detail: { 'Orders & changes': { on: true, q: 'What is your order number?', h: 'It is in your confirmation email and starts with DW-.' }, 'Delivery & fitting': { on: true, q: 'What is your order number?', h: 'It is in your confirmation email and starts with DW-.' }, 'Measuring & home visit': { on: false, q: 'Which area do you live in?', h: 'So we can send the nearest fitter.' } },
    rules: [{ t: 'Orders & changes', who: 'Aisha Rahman', p: 'auto' }, { t: 'Delivery & fitting', who: 'Omar Haddad', p: 'high' }, { t: 'Quote & new order', who: 'Nadia Karim', p: 'normal' }, { t: 'Measuring & home visit', who: 'Nadia Karim', p: 'normal' }, { t: '*', who: 'Aisha Rahman', p: 'normal' }],
    leads: [
      ['Hana Kassem', 'hana.k@gmail.com', 'Quote & new order', 'Wants curtains for three bedrooms', 'lead', true, '/contact · from Google', 'Today, 11:05'],
      ['Marco Bellini', 'marco.b@gmail.com', 'Delivery & fitting', 'Asks when his order arrives', 'cust', false, '/orders', 'Today, 08:52'],
      ['Leila Mansour', 'leila.m@outlook.com', 'Measuring & home visit', 'Wants a home visit on Saturday', 'lead', true, '/home-visit', 'Yesterday'],
      ['Tom Becker', 'tom.becker@proton.me', 'Fabrics & care', 'Asks if velvet fades in the sun', 'lead', false, '/fabric-care · from Pinterest', '2 days ago'],
      ['Noor Saleh', 'noor.s@gmail.com', 'Orders & changes', 'Wants to change the fabric colour', 'cust', false, '/contact', '3 days ago'],
    ],
  },
};
CF_WS.other = Object.assign({}, CF_WS.oslo);
const cfKey = () => CF_WS[dsWsKey()] ? dsWsKey() : 'oslo';
const cfW = () => CF_WS[cfKey()];
ST.cf = ST.cf || {};
function cfS() {
  const k = cfKey(), W = CF_WS[k];
  if (ST.cf[k] && ST.cf[k].rules.some(r => !r.who)) delete ST.cf[k];
  if (!ST.cf[k]) ST.cf[k] = { on: true, title: 'How can we help?', reply: 'We usually reply within one business day.', name: true, consent: true, langs: { en: true, ar: true }, cost: 6, aht: 8,
    detail: JSON.parse(JSON.stringify(W.detail)), rules: JSON.parse(JSON.stringify(W.rules)), spam: { hp: true, email: true, text: true, rate: true, captcha: true } };
  if (ST.cf[k].title === 'Contact us') ST.cf[k].title = 'How can we help?';
  ST.cf[k].fab = ST.cf[k].fab || { ic: 'logo', img: null, label: '', showLabel: true, side: 'right' };
  return ST.cf[k];
}
let cfRail = 'design', cfEmb = false, cfWay = 'inline', cfDevTo = '';
let cfTab = 'form', cfPer = '30', cfMenu = null, cfLead = null, cfLeadF = 'all';
let CFV = null;
let cfSends = []; // when this visitor sent, for the rate limit // when this visitor sent, for the rate limit
let cfFocused = false; // autofocus the form once, when it first shows
let cfFb = false; // previewing lojo's backup design system
const cfNew = () => { const W = cfW(); return { step: 'write', name: W.who[0], email: W.who[1], msg: W.samples.hit, hp: '', ans: null, rel: [], topic: '', det: '', err: '', ref: '', why: '' }; };
const cfFmt = (n) => Math.round(n).toLocaleString('en-US');
const cfIc = (p) => '<svg viewBox="0 0 24 24" aria-hidden="true">' + p + '</svg>';

// ---------- the brain check: approved answers matched on words ----------
const cfWords = (t) => (t.toLowerCase().match(/[a-z\u0600-\u06ff]+/g) || []);
function cfMatch(text) {
  const w = new Set(cfWords(text));
  return cfW().ans.map(a => ({ a, n: a.kw.filter(k => w.has(k)).length })).filter(x => x.n).sort((x, y) => y.n - x.n);
}
function cfTopic(text, ans) {
  const W = cfW(), l = text.toLowerCase();
  const hit = Object.keys(W.kw).find(t => W.kw[t].test(l));
  return hit || (ans ? ans.t : 'Other');
}
const cfRule = (t) => { const R = cfS().rules; return R.find(r => r.t === t) || R.find(r => r.t === '*'); };
const cfPeople = () => (ST.people || []).filter(p => p.status === 'member' && p.ws && p.ws[curWsId()] && p.ws[curWsId()] !== 'viewer');
const cfIni = (n) => String(n || '').split(/\s+/).filter(Boolean).map(x => x[0]).join('').slice(0, 2).toUpperCase();
const cfFirst = (n) => String(n || '').split(' ')[0];
// people whose role matches the topic come first, like the Inbox's reviewer suggestions
function cfSuggest(t) {
  const re = cfW().kw[t]; const P = cfPeople();
  const m = re ? P.filter(p => re.test(((p.about || '') + ' ' + (p.title || '')).toLowerCase())) : [];
  return m.length ? m.map(p => ({ p, why: 'works on ' + t.toLowerCase() })) : P.filter(p => p.ws[curWsId()] === 'admin').map(p => ({ p, why: 'workspace admin' }));
}
const cfDestL = (r) => r.who || 'Not assigned';
const cfPrioL = { auto: 'From the message', high: 'Always high', normal: 'Normal' };

// ---------- render ----------
// lojo's own design system is the backup: anything missing or broken in the customer's comes from it
// ---------- settings groups: one pattern for the Smart form and the Help Center editor ----------
// a group folds open, shows what is set in one line, and outlines what it changes in the preview
const SG_OPEN = {};
function sgG(id, title, sum, body, hl, open) {
  const o = id in SG_OPEN ? SG_OPEN[id] : !!open;
  // no slide-downs: every group is always open, with a plain heading
  return '<section class="sg" data-sg="' + id + '"' + (hl ? ' data-hl="' + esc(hl) + '"' : '') + '><h3 class="sg__h"><span class="sg__t">' + title + '</span></h3><div class="sg__b">' + body + '</div></section>';
}
// a row: what it is on the left, the control on the right
const sgR = (label, ctl, sub) => '<div class="sgr"><div class="sgr__l"><b>' + label + '</b>' + (sub ? '<small>' + sub + '</small>' : '') + '</div><div class="sgr__c">' + ctl + '</div></div>';
const sgSw = (on, attr, l) => '<button class="sw" type="button" role="switch" aria-checked="' + !!on + '" aria-label="' + esc(l) + '" ' + attr + '></button>';
const sgFind = () => '<label class="sgf"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg><input type="search" data-sgf placeholder="Find a setting" aria-label="Find a setting" autocomplete="off"></label><p class="sgf__none" hidden>No setting matches. Try “colour”, “logo” or “language”.</p>';
document.addEventListener('toggle', (e) => { const g = e.target; if (g.matches && g.matches('details.sg') && !g.closest('.is-finding')) SG_OPEN[g.dataset.sg] = g.open; }, true);
document.addEventListener('input', (e) => {
  const i = e.target; if (!(i.matches && i.matches('[data-sgf]'))) return;
  const box = i.closest('.vp__b'), q = i.value.trim().toLowerCase(); if (!box) return;
  box.classList.toggle('is-finding', !!q); let n = 0;
  box.querySelectorAll('.sg[data-sg]:not(.vcr)').forEach(g => { const hit = !q || g.textContent.toLowerCase().includes(q); g.hidden = !hit; if (hit) n++; });
  const no = box.querySelector('.sgf__none'); if (no) no.hidden = n > 0;
});
document.addEventListener('keydown', (e) => { const i = e.target; if (i.matches && i.matches('[data-sgf]') && e.key === 'Escape' && i.value) { e.preventDefault(); e.stopPropagation(); i.value = ''; i.dispatchEvent(new Event('input', { bubbles: true })); } }, true);
// outline the part of the preview a group changes
function sgHl(g, on) {
  const ve = g.closest('.ve'), root = ve && (ve.querySelector('#vePage') || ve.querySelector('.cfstage')); if (!root) return;
  root.querySelectorAll('.sg-hl').forEach(n => n.classList.remove('sg-hl')); if (!on || !g.dataset.hl) return;
  root.querySelectorAll(g.dataset.hl).forEach(n => n.classList.add('sg-hl'));
}
document.addEventListener('mouseover', (e) => { const g = e.target.closest && e.target.closest('details.sg[data-hl]'); if (g && !g.contains(e.relatedTarget)) sgHl(g, true); });
document.addEventListener('mouseout', (e) => { const g = e.target.closest && e.target.closest('details.sg[data-hl]'); if (g && !g.contains(e.relatedTarget)) sgHl(g, false); });
document.addEventListener('focusin', (e) => { const g = e.target.closest && e.target.closest('details.sg[data-hl]'); if (g) sgHl(g, true); });
document.addEventListener('focusout', (e) => { const g = e.target.closest && e.target.closest('details.sg[data-hl]'); if (g && !g.contains(e.relatedTarget)) sgHl(g, false); });
// autofocus: the first empty field, else the message
function cfFocus() { setTimeout(() => { const p = $('cfPv'); if (!p || p.hidden) return; const fs = [...p.querySelectorAll('input:not([type=checkbox]):not([tabindex="-1"]),textarea')]; const f = fs.find(x => !x.value.trim()) || p.querySelector('textarea') || fs[0]; if (f) f.focus({ preventScroll: true }); }, 30); }
function cfFbRow(d) {
  const f = typeof dsSafe === 'function' ? dsSafe(d) : { fb: '' };
  const warn = f.fb ? '<p class="cffbw" role="status">' + (f.fb === 'all' ? 'The form is using lojo’s default design system. ' + esc(f.why) + '.' : esc(f.why) + ' (' + esc(f.bad.map(k => { const c = typeof DS_COL !== 'undefined' && DS_COL.find(x => x[0] === k); return c ? c[1] : { head: 'Heading font', body: 'Body font', corners: 'Corners' }[k] || k; }).join(', ')) + '), so lojo’s default fills them in.') + '</p>' : '';
  return warn + sgR('Backup', '<button type="button" class="btn btn--secondary btn--sm" data-cffb aria-pressed="' + cfFb + '">' + (cfFb ? 'Stop preview' : 'Preview') + '</button>', 'lojo’s default, if yours can’t load');
}
// the popup button visitors click on every page: the design system logo by default, a chat icon, or the team's own image
const CF_CHAT = '<path d="M20.5 11.5a8 8 0 0 1-11.7 7.1L4 20l1.4-4.6a8 8 0 1 1 15.1-3.9z"/><circle cx="8.6" cy="11.6" r="1.1" fill="currentColor" stroke="none"/><circle cx="12.5" cy="11.6" r="1.1" fill="currentColor" stroke="none"/><circle cx="16.4" cy="11.6" r="1.1" fill="currentColor" stroke="none"/>';
function cfFabIcon(d) {
  const F = cfS().fab, logo = d && d.logo;
  if (F.ic === 'img' && F.img) return '<img src="' + F.img + '" alt="">';
  if (F.ic === 'logo' && logo) return '<img src="' + logo + '" alt="">';
  return cfIc(CF_CHAT);
}
function cfFab(d) {
  const S = cfS(), F = S.fab, label = F.label || 'Ask us', img = (F.ic === 'img' && F.img) || (F.ic === 'logo' && d && d.logo);
  return '<button type="button" class="cffab cffab--' + F.side + (F.showLabel ? '' : ' is-icon') + (img ? ' has-img' : '') + '" data-cffab style="' + (typeof dsVars === 'function' ? dsVars(cfFb && typeof DS_LOJO !== 'undefined' ? DS_LOJO : d) : '') + '" aria-expanded="' + !CFV.closed + '" aria-label="' + esc(label) + '"><span class="cffab__i">' + (CFV.closed ? cfFabIcon(d) : cfIc('<path d="M6 6l12 12M18 6L6 18"/>')) + '</span>' + (F.showLabel && CFV.closed ? '<b>' + esc(label) + '</b>' : '') + '</button>';
}
function cfFabPanel(d) {
  const S = cfS(), F = S.fab, logo = d && d.logo;
  const opt = (k, t, sub, prev) => '<label class="opt cffabo"><input type="radio" name="cffabic" value="' + k + '"' + (F.ic === k ? ' checked' : '') + '><span class="cffabo__p">' + prev + '</span><span><b>' + t + '</b><small>' + sub + '</small></span></label>';
  return '<section class="cfs"><b>Popup button</b><p>The button in the corner of every page, when you add the form as a popup.</p>' +
    '<div class="opts" role="radiogroup" aria-label="Button icon">' +
    opt('logo', 'Logo from your design system', logo ? 'Changes when your design system changes.' : 'Your design system has no logo yet, so the chat icon shows.', logo ? '<img src="' + logo + '" alt="">' : cfIc(CF_CHAT)) +
    opt('chat', 'Chat icon', 'A simple speech bubble.', cfIc(CF_CHAT)) +
    opt('img', 'Your own image', F.img ? 'Uploaded. Square images work best.' : 'PNG, JPG or SVG, up to 1 MB. Square works best.', F.img ? '<img src="' + F.img + '" alt="">' : cfIc('<path d="M12 16V4M7 9l5-5 5 5M4 20h16"/>')) +
    '</div>' + (F.ic === 'img' ? '<div class="cffabup"><label class="btn btn--secondary btn--sm">' + (F.img ? 'Change image' : 'Upload image') + '<input type="file" accept="image/png,image/jpeg,image/svg+xml,image/webp" data-cffabimg hidden></label>' + (F.img ? '<button type="button" class="btn btn--ghost btn--sm" data-cffabrm>Remove</button>' : '') + '</div>' : '') +
    '<div class="cfsw"><div><b>Show a label</b><small>Text next to the icon. Off shows only a round icon.</small></div><button class="sw" type="button" role="switch" aria-checked="' + !!F.showLabel + '" aria-label="Show a label" data-cffablbl></button></div>' +
    (F.showLabel ? '<label class="cff"><span>Label</span><input class="text" data-cffabt value="' + esc(F.label) + '" placeholder="Ask us" maxlength="24" autocomplete="off"></label>' : '') +
    '<div class="cff"><span>Corner</span><div class="chips" role="group" aria-label="Corner">' + [['left', 'Bottom left'], ['right', 'Bottom right']].map(([k, l]) => '<button type="button" class="chip" aria-pressed="' + (F.side === k) + '" data-cffabside="' + k + '">' + l + '</button>').join('') + '</div></div></section>';
}
function renderCf() {
  if (!cfFocused && cfTab === 'form') { cfFocused = true; cfFocus(); }
  const host = $('tabCf'); if (!host) return;
  const S = cfS();
  if (!CFV) CFV = cfNew();
  const T = [['form', 'Form'], ['overview', 'Overview'], ['routing', 'Routing'], ['leads', 'Leads', cfW().leads.length], ['spam', 'Spam']];
  const nav = '<nav class="cfnav" role="tablist" aria-orientation="vertical" aria-label="Smart form">' + T.map(([k, l, n]) => '<button type="button" role="tab" data-cftab="' + k + '" aria-selected="' + (cfTab === k) + '">' + l + (n ? '<span class="n">' + n + '</span>' : '') + '</button>').join('') + '</nav>';
  let h = '';
  if (!S.on) h += '<div class="cfoff">The form is off. Visitors see your normal email address instead, and nothing is counted.<button class="btn btn--secondary btn--sm" type="button" data-cfon>Turn on</button></div>';
  h += ({ overview: cfOverview, form: cfForm, routing: cfRouting, leads: cfLeads, spam: cfSpam })[cfTab]();
  host.innerHTML = '<div class="cflay">' + nav + '<div class="cfmain">' + h + '</div></div>';
  cfActs();
}
function cfActs() {
  const a = $('hcActs'); if (!a || location.hash.slice(1).split('/')[0] !== 'cf') return;
  const S = cfS();
  a.innerHTML = '<button class="btn btn--secondary" type="button" data-cfembed>Add to website</button><label class="hcsw" style="display:inline-flex;align-items:center;gap:8px;font-size:.84rem;font-weight:600"><button class="sw" type="button" role="switch" aria-checked="' + S.on + '" aria-label="Contact form is live" data-cflive></button>' + (S.on ? 'Live' : 'Off') + '</label>';
}
function cfNums() {
  const s = cfW().s, f = { '7': .24, '30': 1, '90': 2.9 }[cfPer], S = cfS();
  const o = {}; Object.keys(s).forEach(k => { o[k] = ['pts', 'reopen'].includes(k) ? s[k] : Math.round(s[k] * f); });
  o.aband = Math.max(0, o.typing - o.cont); o.real = o.solved + o.sent; o.rate = Math.round(o.solved / o.real * 100); o.cov = Math.round(o.shown / o.cont * 100);
  o.saved = o.solved * S.cost; o.hours = Math.round(o.solved * S.aht / 60);
  return o;
}
function cfOverview() {
  const W = cfW(), S = cfS(), n = cfNums(), mx = n.opened;
  const k = (cls, l, v, sm) => '<div class="cfk' + cls + '"><span>' + l + '</span><b>' + v + '</b><small>' + sm + '</small></div>';
  const sent = {}; W.by.forEach(([t, r, p]) => { const ru = cfRule(t); sent[ru.who] = (sent[ru.who] || 0) + Math.round(r * (100 - p) / 100); });
  const tot = Object.values(sent).reduce((a, b) => a + b, 0) || 1, split = Object.entries(sent).filter(x => x[1]).sort((a, b) => b[1] - a[1]).slice(0, 3).map(([d, v]) => cfFirst(d) + ' ' + cfFmt(n.sent * v / tot)).join(' · ');
  const bar = (l, v, c) => '<span>' + l + '</span><i style="width:' + Math.max(18, v / mx * 100) + '%;' + (c ? 'background:' + c + ';color:' + (/^#F6|^#EE/.test(c) ? '#6E1F30' : '#fff') : '') + '">' + cfFmt(v) + (l === 'Answer shown' ? ' · ' + n.cov + '% coverage' : '') + '</i>';
  const all = n.solved + n.sent + n.blocked + n.aband;
  return '<div class="cfbar0"><div class="chips" role="group" aria-label="Period">' + [['7', 'Last 7 days'], ['30', 'Last 30 days'], ['90', 'Last 90 days']].map(([v, l]) => '<button type="button" class="chip" data-cfper="' + v + '" aria-pressed="' + (cfPer === v) + '">' + l + '</button>').join('') + '</div><span class="sub">' + esc(W.site) + ' · example data</span><span class="spacer"></span><button class="btn btn--secondary btn--sm" type="button" data-cfcsv="overview">Export CSV</button></div>' +
    '<div class="cfkpis">' + k(' cfk--hero', 'Solved alone', n.rate + '%', cfFmt(n.solved) + ' of ' + cfFmt(n.real) + ' requests · +' + n.pts + ' pts') + k('', 'Requests sent', cfFmt(n.cont), 'from ' + cfFmt(n.opened) + ' forms opened') + k('', 'Sent to team', cfFmt(n.sent), split) + k('', 'Cost saved', '$' + cfFmt(n.saved), cfFmt(n.solved) + ' × $' + S.cost + ' per contact') + k('', 'New leads', cfFmt(n.leads), cfFmt(n.optin) + ' opted in to marketing') + '</div>' +
    '<div class="cfrow"><section class="cfc"><div class="cfc__h"><b>Form funnel</b><small>Blocked spam is left out of every rate</small></div><div class="cfun">' + bar('Opened', n.opened, '#F6CBD4') + bar('Started typing', n.typing, '#EE9CAD') + bar('Clicked Continue', n.cont, '#DD5F79') + bar('Answer shown', n.shown, '#C23A55') + '</div>' +
      '<p class="cfoutl"><b>Tracked outcomes</b> of ' + cfFmt(n.typing) + ' visitors who started typing</p><div class="cfsplit" role="img" aria-label="Solved alone ' + n.solved + ', sent to team ' + n.sent + ', blocked ' + n.blocked + ', abandoned ' + n.aband + '"><span style="width:' + n.solved / all * 100 + '%;background:#1D7350">Solved alone ' + cfFmt(n.solved) + '</span><span style="width:' + n.sent / all * 100 + '%;background:#C23A55">Sent to team ' + cfFmt(n.sent) + '</span><span style="width:' + n.blocked / all * 100 + '%;background:#A3A19D;justify-content:center">' + cfFmt(n.blocked) + '</span><span style="width:' + n.aband / all * 100 + '%;background:#E4E1DC;color:#4A4D50;justify-content:center">' + cfFmt(n.aband) + '</span></div>' +
      '<div class="cfleg"><span style="--c:#1D7350">Solved alone</span><span style="--c:#C23A55">Sent (back to the loop)</span><span style="--c:#A3A19D">Blocked spam and bots</span><span style="--c:#E4E1DC">Abandoned (left before sending)</span></div></section>' +
    '<section class="cfc"><div class="cfc__h"><b>Solved alone by topic</b><small>solved alone / real requests</small></div><table class="cft"><thead><tr><th>Topic</th><th class="n">Requests</th><th>Solved alone</th><th>Assigned to</th></tr></thead><tbody>' +
      W.by.map(([t, r, p]) => '<tr><td>' + esc(t) + '</td><td class="n">' + cfFmt(r * { '7': .24, '30': 1, '90': 2.9 }[cfPer]) + '</td><td><span class="cfbar"><i style="width:' + p * .7 + 'px"></i>' + p + '%</span></td><td>' + esc(cfRule(t).who) + '</td></tr>').join('') + '</tbody></table></section></div>' +
    '<div class="cfrow"><section class="cfc"><div class="cfc__h"><b>Back to the loop: top unanswered questions</b><small><a href="insights.html#gaps">' + W.gaps.length + ' gaps open in Insights</a></small></div>' +
      W.gaps.map(([q, c, t, st]) => '<div class="cfgap"><div><b>' + esc(q) + '</b><small>' + c + ' requests · ' + esc(t) + '</small></div>' + (st === 'draft' ? '<a class="badge badge--rose" href="build.html">Draft sent to expert</a>' : '<a class="btn btn--secondary btn--sm" href="insights.html#gaps">Draft an answer</a>') + '</div>').join('') + '</section>' +
    '<section class="cfc"><div class="cfc__h"><b>Time and quality</b><small>vs. the 30 days before</small></div>' +
      '<div class="cfq"><span>Team hours saved (' + cfFmt(n.solved) + ' × ' + S.aht + ' min)</span><b>' + cfFmt(n.hours) + ' h</b></div>' +
      '<div class="cfq"><span>Answer coverage (an approved answer was shown)</span><b>' + n.cov + '%</b></div>' +
      '<div class="cfq"><span>“This answers my question”, then wrote again within 7 days</span><b>' + n.reopen + '%</b></div>' +
      '<div class="cfset"><label>Cost per contact ($) <input class="text" type="number" min="0" step="0.5" value="' + S.cost + '" data-cfset="cost" aria-label="Cost per contact in dollars"></label><label>Handling time (min) <input class="text" type="number" min="1" value="' + S.aht + '" data-cfset="aht" aria-label="Average handling time in minutes"></label></div></section></div>';
}

function cfForm() {
  const S = cfS(), W = cfW(), d = typeof dsForHc === 'function' ? dsForHc() : null;
  const sw = (on, attr, l) => '<button class="sw" type="button" role="switch" aria-checked="' + !!on + '" aria-label="' + l + '" ' + attr + '></button>';
  const hcOn = !(ST.hc && ST.hc.help && ST.hc.help.form && ST.hc.help.form.on === false);
  const F = S.fab, logo = d && d.logo, dsf = typeof dsSafe === 'function' ? dsSafe(d) : { fb: '' };
  const icT = (k, l, prev) => '<label class="sgt__o"><input type="radio" name="cffabic" value="' + k + '"' + (F.ic === k ? ' checked' : '') + '><span class="sgt__p">' + prev + '</span><span>' + l + '</span></label>';
  const ICN = { logo: 'Logo', chat: 'Chat icon', img: 'Own image' }, WAYN = { inline: 'On a page', popup: 'Popup button', link: 'Link', dev: 'Developer' };
  const panel = sgFind() + (cfRail === 'settings'
    ? sgG('cf-fields', 'Fields', (S.name ? 'Name, email' : 'Email') + ', message', sgR('Name', sgSw(S.name, 'data-cfb="name"', 'Ask for a name')) + sgR('Marketing opt-in', sgSw(S.consent, 'data-cfb="consent"', 'Ask for marketing consent'), 'Unticked by default') + '<p class="sg__n">Every field shown is required. Topic and language come from the message.</p>', '.cfw__b label', true) +
      sgG('cf-lang', 'Languages', 'English' + (S.langs.ar ? ', Arabic' : ''), sgR('English', sgSw(true, 'disabled', 'English'), 'Main') + sgR('Arabic', sgSw(S.langs.ar, 'data-cflang="ar"', 'Arabic'), 'Right to left, answers translated')) +
      sgG('cf-where', 'Help Center', hcOn ? 'Shown' : 'Hidden', sgR('Show under “Still need help?”', sgSw(hcOn, 'data-cfhc', 'Show on the Help Center')) + '<a class="sg__lk" href="distribute.html#hc">Open the Help Center ↗</a>') +
      '<div id="cfAdd">' + sgG('cf-add', 'Add to your website', WAYN[cfWay], cfEmbBody()) + '</div>'
    : cfRail === 'questions'
    ? '<p class="sg__intro">Asked after the visitor chooses to send, only for the topics you pick. They can skip it.</p>' + W.topics.filter(t => t !== 'Other').map((t, ix) => { const o = S.detail[t] || { on: false, q: '', h: '' };
        return sgG('cf-q-' + ix, esc(t), o.on ? 'Asks one question' : 'Off', sgR('Ask one more detail', sgSw(o.on, 'data-cfdet="' + esc(t) + '"', 'Ask one more detail for ' + t)) + (o.on ? '<div class="cfdet"><input class="text" data-cfdq="' + esc(t) + '" value="' + esc(o.q) + '" placeholder="The question" aria-label="Question for ' + esc(t) + '" autocomplete="off"><input class="text" data-cfdh="' + esc(t) + '" value="' + esc(o.h) + '" placeholder="A hint, such as where to find it" aria-label="Hint for ' + esc(t) + '" autocomplete="off"></div>' : ''), '', ix === 0); }).join('')
    : sgG('cf-brand', 'Brand', esc(d ? d.name || 'Design system' : 'lojo default') + (dsf.fb ? ' · <em class="sg__w">needs a look</em>' : ''),
        '<div class="sgds">' + (logo ? '<img src="' + logo + '" alt="">' : '') + '<div><b>' + esc(d ? d.name || 'Design system' : 'lojo default') + '</b><small>Logo, colours, fonts and corners. Same as your Help Center.</small></div><a href="' + (typeof DS_HREF !== 'undefined' ? DS_HREF : 'settings.html#design') + '" data-cfds aria-label="Open design system">↗</a></div>' + cfFbRow(d), '.cfw', true) +
      sgG('cf-text', 'Greeting', esc(S.title || 'How can we help?'), '<label class="cff"><span>Title</span><input class="text" data-cff="title" value="' + esc(S.title) + '" maxlength="40" autocomplete="off"></label><label class="cff"><span>Reply time</span><input class="text" data-cff="reply" value="' + esc(S.reply) + '" maxlength="70" autocomplete="off"></label>', '.cfw__hi,.cfw__rt') +
      sgG('cf-fab', 'Popup button', ICN[F.ic] + ' · ' + (F.showLabel ? esc(F.label || 'Ask us') : 'No label') + ' · ' + (F.side === 'left' ? 'Left' : 'Right'),
        '<div class="sgt" role="radiogroup" aria-label="Button icon">' + icT('logo', 'Logo', logo ? '<img src="' + logo + '" alt="">' : cfIc(CF_CHAT)) + icT('chat', 'Chat', cfIc(CF_CHAT)) + icT('img', 'Image', F.img ? '<img src="' + F.img + '" alt="">' : cfIc('<path d="M12 16V4M7 9l5-5 5 5M4 20h16"/>')) + '</div>' +
        (F.ic === 'logo' && !logo ? '<p class="sg__n">No logo in your design system yet, so the chat icon shows.</p>' : '') +
        (F.ic === 'img' ? '<div class="cffabup"><label class="btn btn--secondary btn--sm">' + (F.img ? 'Change image' : 'Upload image') + '<input type="file" accept="image/png,image/jpeg,image/svg+xml,image/webp" data-cffabimg hidden></label>' + (F.img ? '<button type="button" class="btn btn--ghost btn--sm" data-cffabrm>Remove</button>' : '<small>PNG, JPG, SVG or WebP · up to 1 MB</small>') + '</div>' : '') +
        sgR('Label', sgSw(F.showLabel, 'data-cffablbl', 'Show a label')) + (F.showLabel ? '<input class="text sg__in" data-cffabt value="' + esc(F.label) + '" placeholder="Ask us" maxlength="24" aria-label="Label" autocomplete="off">' : '') +
        sgR('Corner', '<span class="seg seg--xs" role="group" aria-label="Corner">' + [['left', 'Left'], ['right', 'Right']].map(([k, l]) => '<button type="button" aria-pressed="' + (F.side === k) + '" data-cffabside="' + k + '">' + l + '</button>').join('') + '</span>'), '.cffab'));
  const T = { design: 'Design', settings: 'Settings', questions: 'Follow-up questions' };
  const ic = (d) => '<svg viewBox="0 0 24 24" aria-hidden="true">' + d + '</svg>';
  const RAIL = [['design', 'Design', '<path d="M12 3a9 9 0 1 0 0 18c1.1 0 1.8-.8 1.8-1.8 0-.5-.2-.9-.5-1.2-.3-.3-.5-.7-.5-1.2 0-1 .8-1.8 1.8-1.8H17a4 4 0 0 0 4-4c0-4.4-4-8-9-8z"/><circle cx="7.5" cy="10.5" r="1.2"/><circle cx="10.5" cy="7" r="1.2"/><circle cx="15" cy="7.5" r="1.2"/>'],
    ['settings', 'Settings', '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>'],
    ['questions', 'Follow-up questions', '<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/>']];
  const ds = d ? '<a class="ve__ds" href="' + DS_HREF + '" data-cfds title="Open the design system the form uses" aria-label="Design system">' + ic(RAIL[0][2]) + 'Design system</a>' : '';
  return '<div class="ve cfve">' +
    '<div class="ve__main"><div class="ve__tb"><span class="cftry chips"><span>Try:</span><button type="button" class="chip" data-cftry="hit">A question we can answer</button><button type="button" class="chip" data-cftry="miss">One we can’t</button><button type="button" class="chip" data-cftry="spam">Spam</button></span><span class="spacer" style="flex:1"></span>' + ds + '</div>' +
    '<div class="ve__stage cfstage cfstage--' + cfS().fab.side + (CFV && CFV.closed ? ' is-closed' : '') + '"><div id="cfPv"' + (CFV && CFV.closed ? ' hidden' : '') + '>' + cfWidget() + '</div><p class="ve__hint cfhint">' + (CFV && CFV.closed ? 'Visitors see only the button until they click it.' : 'This is how visitors see it. Test messages are not counted.') + '</p><div class="cffabw cffabw--' + cfS().fab.side + '">' + cfFab(d) + '</div></div></div>' +
    (cfRail ? '<aside class="ve__props cfprops" aria-label="' + T[cfRail] + '"><div class="vp__h"><b>' + T[cfRail] + '</b><button type="button" class="ve__ib" data-cfrail="' + cfRail + '" aria-label="Close the panel">' + ic('<path d="M6 6l12 12M18 6L6 18"/>') + '</button></div><div class="vp__b">' + panel + '</div></aside>' : '') +
    '<nav class="ve__rail" aria-label="Change the form">' + RAIL.map(([k, l, dd]) => '<button type="button" data-cfrail="' + k + '" aria-pressed="' + (cfRail === k) + '" aria-label="' + l + '" data-tip="' + l + '">' + ic(dd) + '</button>').join('') + '</nav></div>';
}

function cfWidget() {
  const S = cfS(), W = cfW(), v = CFV, d = typeof dsForHc === 'function' ? dsForHc() : null;
  const style = typeof dsVars === 'function' ? dsVars(cfFb && typeof DS_LOJO !== 'undefined' ? DS_LOJO : d) : '';
  let b = '', f = '';
  if (v.step === 'write') {
    const words = cfWords(v.msg).length, sug = words >= 3 ? cfMatch(v.msg).slice(0, 2) : [];
    b = '<div class="' + (S.name ? 'cfw__2' : '') + '">' + (S.name ? '<label><span>Name <i class="cfw__req" aria-hidden="true">*</i></span><input data-cfv="name" value="' + esc(v.name) + '" required aria-required="true" autocomplete="off"></label>' : '') + '<label><span>Email <i class="cfw__req" aria-hidden="true">*</i></span><input data-cfv="email" type="email" value="' + esc(v.email) + '" required aria-required="true" autocomplete="off"></label></div>' +
      '<label class="cfw__hp" aria-hidden="true">Website<input data-cfv="hp" tabindex="-1" value="' + esc(v.hp) + '" autocomplete="off"></label>' +
      '<label><span>Message <i class="cfw__req" aria-hidden="true">*</i></span><textarea data-cfv="msg" required aria-required="true" placeholder="' + esc(W.ph) + '">' + esc(v.msg) + '</textarea></label>' +
      (v.err ? '<p class="cfw__err" role="alert">' + esc(v.err) + '</p>' : '') +
      '<div id="cfSug">' + cfSug(sug) + '</div>' +
      (S.consent ? '<label class="cfw__opt"><input type="checkbox" data-cfv="opt"' + (v.opt ? ' checked' : '') + '> Send me news and offers. You can stop any time.</label>' : '');
    f = '<div class="cfw__btns"><button type="button" class="cfw__p" data-cfgo="check" style="flex:0 0 auto">Continue →</button></div>';
  } else if (v.step === 'check') {
    b = '<div class="cfw__greet"><h4>Hi there 👋</h4><p class="cfw__mut">' + (v.ans ? 'Before you send, here is what we already know. It may answer you right away.' : 'We don’t have a ready answer for this yet, but our team is here to help.') + '</p></div>' +
      (v.ans ? '<div class="cfw__ans"><header><b>Our answer</b><span class="cfw__ok">✓ Approved by our team</span></header>' + v.ans.a.map(p => '<p>' + esc(p) + '</p>').join('') + '<span class="cfw__src">Based on: ' + esc(v.ans.src) + '</span></div>' +
        (v.rel.length ? '<div class="cfw__rel"><span class="cfw__lbl">Related answers</span>' + v.rel.map(r => '<button type="button" data-cfrel="' + esc(r.q) + '"><span>' + esc(r.q) + '</span>' + cfIc('<path d="M9 6l6 6-6 6"/>') + '</button>').join('') + '</div>' : '')
        : '<div class="cfw__none">Send it and our ' + esc(W.team[v.topic] || 'support team') + ' will reply. Your question also helps us write an answer for the next person.</div>') +
      '<div class="cfw__mbox"><header><span class="cfw__lbl">Your message</span><button type="button" class="cfw__edl" data-cfgo="write">Edit</button></header><span class="cfw__topic">About: ' + esc(v.topic) + '</span><p>' + esc(v.msg) + '</p></div>';
    f = '<div class="cfw__btns">' + (v.ans ? '<button type="button" class="cfw__s" data-cfgo="solved">This answers my question</button>' : '') + '<button type="button" class="cfw__p" data-cfgo="send">Send my message</button></div>';
  } else if (v.step === 'captcha') {
    b = '<h4>Quick check</h4><p class="cfw__mut">Your message has a link or came soon after another one. Please confirm you’re a person.</p>' +
      '<label class="cfw__cap"><input type="checkbox" data-cfv="human"' + (v.human ? ' checked' : '') + '> I’m not a robot</label>' + (v.err ? '<p class="cfw__err" role="alert">' + esc(v.err) + '</p>' : '');
    f = '<div class="cfw__btns"><button type="button" class="cfw__p" data-cfgo="cap" style="flex:0 0 auto">Continue →</button></div><button type="button" class="cfw__ed" data-cfgo="write">Edit message</button>';
  } else if (v.step === 'detail') {
    const o = S.detail[v.topic];
    b = '<h4>One more detail</h4><p class="cfw__mut">So the right person can help you faster:</p><div class="cfw__q"><b>' + esc(o.q) + '</b><span class="cfw__mut">' + esc(o.h) + '</span></div>' +
      '<label><span class="cfw__lbl" style="display:none">Answer</span><input data-cfv="det" value="' + esc(v.det) + '" aria-label="' + esc(o.q) + '" autocomplete="off"></label>' +
      '<span class="cfw__lbl">Your message</span><span class="cfw__topic">About: ' + esc(v.topic) + '</span><div class="cfw__msg">' + esc(v.msg) + '</div>';
    f = '<div class="cfw__btns"><button type="button" class="cfw__s cfw__s--line" data-cfgo="sent">Skip</button><button type="button" class="cfw__p" data-cfgo="sent">Send my message</button></div>';
  } else if (v.step === 'sent') {
    b = '<div class="cfw__done"><span class="cfw__tick">' + cfIc('<path d="M5 12l5 5L20 7"/>') + '</span><h4>Message sent</h4><p class="cfw__mut">Our ' + esc(W.team[v.topic] || 'support team') + ' has your message and will reply to ' + esc(v.email) + ' within one business day.</p><button type="button" class="cfw__ref" data-cfref="' + v.ref + '" aria-label="Reference ' + v.ref + '. Copy">Ref. ' + v.ref + '<span class="cfw__cp">' + cfIc('<rect x="9" y="9" width="11" height="11" rx="2"/><path d="M5 15V5a2 2 0 0 1 2-2h10"/>') + '<em>Copy</em></span></button></div>';
    f = '<button type="button" class="cfw__p" data-cfgo="again">Write another message</button>';
  } else if (v.step === 'solved') {
    b = '<div class="cfw__done"><span class="cfw__tick">' + cfIc('<path d="M5 12l5 5L20 7"/>') + '</span><h4>Glad we could help!</h4><p class="cfw__mut">Nothing was sent. If you still need us, you can write again any time.</p></div>';
    f = '<button type="button" class="cfw__p" data-cfgo="again">Write another message</button>';
  } else if (v.step === 'blocked') {
    b = '<div class="cfw__done"><span class="cfw__tick cfw__tick--no">' + cfIc('<path d="M6 6l12 12M18 6L6 18"/>') + '</span><h4>We can’t send this message</h4><p class="cfw__mut">' + esc(v.why) + '</p></div>';
    f = '<button type="button" class="cfw__p" data-cfgo="write">Edit message</button>';
  }
  const logo = (cfFb ? null : d && d.logo) ? '<img class="cfw__logo" src="' + d.logo + '" alt="' + esc(d.name || '') + '">' : '<b class="cfw__brand">' + esc((d && d.name) || W.site) + '</b>';
  const home = v.step === 'write';
  const top = '<div class="cfw__top">' + (home ? logo : '<button type="button" class="cfw__bk" data-cfgo="' + (v.step === 'sent' || v.step === 'solved' ? 'again' : 'write') + '" aria-label="Back">' + cfIc('<path d="M15 6l-6 6 6 6"/>') + '</button>' + logo) +
    '<span class="cfw__sp"></span>' +
    '<button type="button" class="cfw__x" data-cffab aria-label="Close">' + cfIc('<path d="M6 6l12 12M18 6L6 18"/>') + '</button></div>';
  const hello = home ? '<h3 class="cfw__hi">Hi there 👋<br>' + esc(S.title || 'How can we help?') + '</h3><p class="cfw__rt">' + esc(S.reply) + '</p>' : '';
  return '<div class="cfw' + (home ? ' is-home' : '') + '" style="' + style + '"' + (S.langs.ar && /[\u0600-\u06ff]/.test(v.msg) ? ' dir="rtl"' : '') + '>' + top + '<div class="cfw__sc">' + hello + '<div class="cfw__card">' + '<div class="cfw__b">' + b + '</div>' + (f ? '<div class="cfw__f">' + f + '</div>' : '') + '</div></div>' + '<div class="cfw__by">Answers approved by our team · powered by <b>lojo</b></div></div>';
}
const cfSug = (sug) => sug.length ? '<div class="cfw__sug"><small>✦ Answers that may help</small>' + sug.map(x => '<button type="button" data-cfrel="' + esc(x.a.q) + '"><span>' + esc(x.a.q) + '</span><span>Read answer</span></button>').join('') + '</div>' : '';

function cfCheck() {
  const v = CFV, S = cfS(), sp = S.spam; v.err = '';
  if (sp.hp && v.hp) { v.step = 'blocked'; v.why = 'Something went wrong. Please try again later.'; return; }
  if (S.name && !String(v.name || '').trim()) { v.err = 'Enter your name.'; return; }
  if (!String(v.email || '').trim()) { v.err = 'Enter your email address.'; return; }
  if (!v.msg.trim()) { v.err = 'Write your message.'; return; }
  if (!/^[^\s@]+@[^\s@]+\.[a-z]{2,}$/i.test(v.email) || (sp.email && /@(mailinator|tempmail|10minutemail)\./i.test(v.email))) { v.err = 'Enter a valid email address.'; return; }
  if (v.msg.trim().length < (sp.text ? 10 : 1)) { v.err = 'Tell us a little more, at least 10 characters.'; return; }
  if (sp.text && (/https?:\/\//i.test(v.msg) && /seo|followers|deal|offer|cheap|crypto|casino|\!\!\!/i.test(v.msg))) { v.step = 'blocked'; v.why = 'It looks like advertising. If this is a mistake, write to us without links.'; return; }
  const now = Date.now(); cfSends = cfSends.filter(t => now - t < 60000);
  if (sp.rate && cfSends.length >= 3) { v.step = 'blocked'; v.why = 'You sent a few messages in the last minute. Wait a moment, then try again.'; return; }
  if (sp.captcha && !v.human && (/https?:\/\/|www\./i.test(v.msg) || cfSends.length >= 2)) { v.step = 'captcha'; return; }
  const m = cfMatch(v.msg), top = m[0] && m[0].n >= 2 ? m[0].a : null;
  v.ans = top; v.rel = cfW().ans.filter(a => a !== top && (m.some(x => x.a === a) || (top && a.t === top.t))).slice(0, 2);
  if (top && v.rel.length < 2) v.rel = v.rel.concat(cfW().ans.filter(a => a !== top && !v.rel.includes(a)).slice(0, 2 - v.rel.length));
  v.topic = cfTopic(v.msg, top); v.step = 'check';
}
function cfPv() { const p = $('cfPv'); if (p) p.innerHTML = cfWidget(); }

function cfAsg(i, r) {
  const who = r.who, open = cfMenu === 'to' + i, P = cfPeople(), sg = cfSuggest(r.t === '*' ? '' : r.t), sgN = sg.map(x => x.p.name);
  const ck = '<svg class="ktm__ck" viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12 5 5 9-10"/></svg>';
  const opt = (p, why) => '<button type="button" class="kasg__o' + (why ? ' kasg__o--sg' : '') + '" role="menuitemradio" aria-checked="' + (p.name === who) + '" data-cfwho="' + i + '|' + esc(p.name) + '" data-find="' + esc((p.name + ' ' + (p.title || '')).toLowerCase()) + '"><span class="kasg__av">' + cfIni(p.name) + '</span><span class="kasg__t"><b>' + esc(p.name) + '</b><small>' + esc(p.title || '') + (why ? ' · ' + esc(why) : '') + '</small></span>' + (p.name === who ? ck : '') + '</button>';
  return '<div class="kasg cfasg"><button type="button" class="kasgbtn' + (who ? ' is-on' : '') + '" data-cfdd="to' + i + '" aria-haspopup="true" aria-expanded="' + open + '" aria-label="' + (who ? 'Assigned to ' + esc(who) + '. Change' : 'Assign someone') + '">' +
    (who ? '<span class="kasg__av">' + cfIni(who) + '</span><span class="kasg__n">' + esc(who) + '</span>' : '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10" cy="8" r="4"/><path d="M3 21a7 7 0 0 1 14 0M19 8v6M16 11h6"/></svg><span class="kasg__n">Assign</span>') + '</button>' +
    (open ? '<div class="kasgmenu" role="menu"><p class="ktm__h">Who gets these messages</p><label class="kasg__q"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg><input class="cfasgq" type="text" placeholder="Search by name or role" autocomplete="off" aria-label="Search people"></label><p class="kasg__none" hidden>No one matches.</p>' +
      (sg.length ? '<p class="kasg__sub">Suggested</p>' + sg.map(x => opt(x.p, x.why)).join('') + '<div class="ktm__sep"></div><p class="kasg__sub">Everyone else</p>' : '') +
      P.filter(p => !sgN.includes(p.name)).map(p => opt(p)).join('') + '</div>' : '') + '</div>';
}
function cfRouting() {
  const S = cfS(), W = cfW(), used = S.rules.map(r => r.t), free = W.topics.filter(t => t !== 'Other' && !used.includes(t));
  const dd = (id, label, items) => '<div class="cfdd"><button type="button" data-cfdd="' + id + '" aria-haspopup="menu" aria-expanded="' + (cfMenu === id) + '">' + label + '</button>' + (cfMenu === id ? '<div class="cfmn" role="menu">' + items + '</div>' : '') + '</div>';
  const rows = S.rules.map((r, i) => {
    const pr = Object.keys(cfPrioL).map(k => '<button type="button" role="menuitemradio" aria-checked="' + (r.p === k) + '" data-cfpr="' + i + '|' + k + '">' + cfPrioL[k] + '</button>').join('');
    return '<tr><td>' + (r.t === '*' ? 'Other or unknown' : esc(r.t)) + '</td><td>' + cfAsg(i, r) + '</td><td>' + dd('pr' + i, cfPrioL[r.p], pr) + '</td><td class="n">' + (r.t === '*' ? '<span class="badge badge--muted">Default</span>' : '<button type="button" class="cfx" data-cfdel="' + i + '" aria-label="Remove the rule for ' + esc(r.t) + '">×</button>') + '</td></tr>';
  }).join('');
  return '<div class="cfrtw"><section class="cfc"><div class="cfc__h"><b>Routing rules</b><small>The first rule that matches the topic is used</small></div><table class="cft cfrt"><thead><tr><th>If the topic is</th><th>Assign to</th><th>Priority</th><th></th></tr></thead><tbody>' + rows + '</tbody></table>' +
    (free.length ? '<div style="margin-top:12px">' + dd('add', '+ Add a rule', free.map(t => '<button type="button" role="menuitem" data-cfadd="' + esc(t) + '">' + esc(t) + '</button>').join('')) + '</div>' : '') +
    '<p class="cfrt__n">The person gets the message by email and in their lojo Inbox, and replies from there.</p></section>' +
    '<aside class="cftravel"><b>What travels with every request</b><ul><li>The message and the extra detail asked</li><li>Topic, intent, language and mood</li><li>The answer already shown, and whether it was read</li><li>The customer record, when the email is known</li><li>The lead record and consent</li><li>The reference given to the visitor</li><li>A suggested reply with sources</li></ul></aside></div>';
}

function cfLeads() {
  const L = cfW().leads, F = { all: () => true, lead: l => l[4] === 'lead', cust: l => l[4] === 'cust', opt: l => l[5] };
  const rows = L.filter(F[cfLeadF]);
  return '<div class="cfbar0"><div class="chips" role="group" aria-label="Show">' + [['all', 'All'], ['lead', 'New leads'], ['cust', 'Customers'], ['opt', 'Opted in']].map(([k, l]) => '<button type="button" class="chip" data-cflf="' + k + '" aria-pressed="' + (cfLeadF === k) + '">' + l + '</button>').join('') + '</div><span class="sub">One contact per email. New messages join the same contact.</span><span class="spacer"></span><button class="btn btn--secondary btn--sm" type="button" data-cfcsv="leads">Export CSV</button></div>' +
    '<section class="cfc"><table class="cft cfld"><thead><tr><th>Contact</th><th>Topic</th><th>Intent</th><th>Status</th><th>Last message</th></tr></thead><tbody>' +
    (rows.length ? rows.map(l => { const open = cfLead === l[1], ini = l[0].split(' ').map(x => x[0]).join('');
      return '<tr class="' + (l[4] === 'cust' ? 'cfcust' : '') + (open ? ' is-open' : '') + '" data-cflead="' + esc(l[1]) + '" tabindex="0" aria-expanded="' + open + '"><td><span class="cfav">' + ini + '</span><b>' + esc(l[0]) + '</b><br><small style="color:var(--muted);margin-left:40px">' + esc(l[1]) + '</small></td><td>' + esc(l[2]) + '</td><td>' + esc(l[3]) + '</td><td>' + (l[4] === 'lead' ? '<span class="badge badge--ok">New lead</span>' : '<span class="badge badge--muted">Customer</span>') + '</td><td>' + esc(l[7]) + '</td></tr>' +
        (open ? '<tr class="cfx2"><td colspan="5"><div class="cfldd"><div><span>Language</span>English</div><div><span>Page</span>' + esc(l[6]) + '</div><div><span>Consent</span>' + (l[5] ? 'Marketing opt-in ✓' : 'Service replies only') + '</div><div><span>' + (l[4] === 'lead' ? 'Pushed to' : 'Matched to') + '</span>' + (l[4] === 'lead' ? (l[2].startsWith('Quote') ? 'HubSpot · Sales pipeline' : 'HubSpot · Contacts') : 'Existing customer record') + '</div><div><span>Sent to</span>' + esc(cfDestL(cfRule(l[2]))) + '</div><div><span>Reference</span>' + cfW().ref + '-' + (l[1].length * 7919 % 9000 + 1000) + '</div></div></td></tr>' : ''); }).join('') : '<tr><td colspan="5" style="color:var(--muted)">No contacts here yet.</td></tr>') + '</tbody></table></section>';
}

function cfSpam() {
  const S = cfS(), b = cfNums().blocked, share = { hp: .42, email: .21, text: .27, rate: .08, captcha: .02 };
  return '<p class="sub" style="margin:0 0 12px">Five checks, cheapest first. A real person should almost never see a puzzle. Blocked messages are counted, never sent to the team and never turned into leads.</p><div class="cfsp">' +
    CF_SPAM.map(([k, t, d, msg], i) => { const on = S.spam[k]; return '<div class="cfspl' + (on ? '' : ' is-off') + '"><i>' + (i + 1) + '</i><div><b>' + t + '</b><small>' + d + '</small>' + (k === 'hp' ? '<small>' + msg + '</small>' : '<q>' + msg + '</q>') + '</div><em>' + (on ? '<b>' + cfFmt(b * share[k]) + '</b> blocked' : 'Off') + '</em><button class="sw" type="button" role="switch" aria-checked="' + on + '" aria-label="' + t + '" data-cfspam="' + k + '"></button></div>'; }).join('') + '</div>';
}

function cfCsv(kind) {
  const n = cfNums(), W = cfW();
  const rows = kind === 'leads' ? [['Name', 'Email', 'Topic', 'Intent', 'Status', 'Consent', 'Page']].concat(W.leads.map(l => [l[0], l[1], l[2], l[3], l[4] === 'lead' ? 'New lead' : 'Customer', l[5] ? 'Yes' : 'No', l[6]]))
    : [['Metric', 'Value'], ['Solved alone', n.rate + '%'], ['Requests sent', n.cont], ['Sent to team', n.sent], ['Blocked', n.blocked], ['Cost saved ($)', n.saved], ['Hours saved', n.hours], ['New leads', n.leads]].concat(W.by.map(([t, r, p]) => ['Topic: ' + t, r + ' requests, ' + p + '% solved alone']));
  const csv = rows.map(r => r.map(c => '"' + String(c).replace(/"/g, '""') + '"').join(',')).join('\n');
  const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([csv], { type: 'text/csv' })); a.download = 'contact-form-' + kind + '.csv'; a.click();
  toast('Downloaded ' + a.download);
}
// add to website: four ways, shown like the Help Center's Share popover and address options
const CF_WAYS = [
  ['inline', 'On your contact page', 'The form sits inside the page, where you paste the code.'],
  ['popup', 'Popup button', 'A “Contact us” button in the corner of every page.'],
  ['link', 'Link', 'A ready page. Use it in emails, menus or a button. No code.'],
  ['dev', 'Send to your developer', 'We email the code and short steps.'],
];
const cfFormId = () => 'cf_' + cfKey() + '_7f3k2';
const cfLink = () => 'https://' + cfKey() + '.lojo.ai/contact';
function cfCode(way) {
  const src = '<script src="https://cdn.lojo.ai/form.js" data-form="' + cfFormId() + '"';
  const F = cfS().fab;
  return way === 'popup' ? src + ' data-mode="button" data-icon="' + (F.ic === 'img' && F.img ? 'custom' : F.ic === 'img' ? 'chat' : F.ic) + '" data-side="' + F.side + '"' + (F.showLabel ? ' data-label="' + (F.label || 'Ask us') + '"' : '') + ' async></' + 'script>'
    : '<div data-lojo-form></div>\n' + src + ' async></' + 'script>';
}
function cfEmbBody() {
  const ic = (d) => '<svg viewBox="0 0 24 24" aria-hidden="true">' + d + '</svg>';
  let body = '';
  if (cfWay === 'inline' || cfWay === 'popup') body = '<pre class="cfcode">' + esc(cfCode(cfWay)) + '</pre><div class="ve__shb"><button class="btn btn--primary btn--sm" type="button" data-cfcp="code">Copy code</button></div>' +
    '<p class="ve__shn">' + (cfWay === 'inline' ? 'Paste it in the page’s HTML, where the form should be. On WordPress, Webflow or Shopify, use a Custom HTML or Embed block.' : 'Paste it once before &lt;/body&gt;, or in your site’s footer settings. The button shows on every page.') + '</p>';
  else if (cfWay === 'link') body = '<div class="cfurl"><code>' + esc(cfLink()) + '</code></div><div class="ve__shb"><button class="btn btn--primary btn--sm" type="button" data-cfcp="link">Copy link</button></div><p class="ve__shn">The page uses your design system. It works as soon as the form is live.</p>';
  else body = '<label class="cff"><span>Developer’s email</span><input class="text" type="email" id="cfDevTo" value="' + esc(cfDevTo) + '" placeholder="name@company.com" autocomplete="off"></label><div class="ve__shb"><button class="btn btn--primary btn--sm" type="button" data-cfsend>Send code and steps</button></div><p class="ve__shn">They get the code for each way and the form’s link. They don’t need a lojo account.</p>';
  const WI = { inline: '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7 9h10M7 13h6"/>', popup: '<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="16.5" cy="15.5" r="2"/>', link: '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>', dev: '<path d="M8 8l-4 4 4 4M16 8l4 4-4 4"/>' };
  const cur = CF_WAYS.find(w => w[0] === cfWay) || CF_WAYS[0];
  return '<div class="cfemb"><div class="sgt sgt--4" role="radiogroup" aria-label="How visitors reach the form">' + CF_WAYS.map(([k, t]) => '<label class="sgt__o"><input type="radio" name="cfway" value="' + k + '"' + (cfWay === k ? ' checked' : '') + '><span class="sgt__p">' + ic(WI[k]) + '</span><span>' + ({ inline: 'On a page', popup: 'Popup', link: 'Link', dev: 'Developer' })[k] + '</span></label>').join('') + '</div><p class="sg__n">' + cur[2] + '</p>' + body + '</div>';
}

// ---------- events ----------
document.addEventListener('click', (e) => {
  const t = e.target, S = cfS(), W = cfW();
  if (t.closest('[data-cfembed]')) { e.stopPropagation(); cfTab = 'form'; cfRail = 'settings'; SG_OPEN['cf-add'] = true; renderCf(); const a = $('cfAdd'); if (a) { const b = a.closest('.vp__b'); b.scrollTop = a.offsetTop - b.offsetTop - 8; const f = a.querySelector('input:checked'); if (f) f.focus({ preventScroll: true }); } return; }
  { const rl = t.closest('[data-cfrail]'); if (rl) { const k = rl.dataset.cfrail; cfRail = cfRail === k ? null : k; renderCf(); const b = document.querySelector('.ve__rail [data-cfrail="' + k + '"]'); if (b) b.focus(); return; } }
  { const c = t.closest('[data-cfcp]'); if (c) { e.stopPropagation(); const v = c.dataset.cfcp === 'link' ? cfLink() : cfCode(cfWay); try { navigator.clipboard.writeText(v); } catch (er) {} toast(c.dataset.cfcp === 'link' ? 'Link copied' : 'Code copied. Paste it on your website.'); return; } }
  if (t.closest('[data-cfsend]')) { e.stopPropagation(); const v = ($('cfDevTo') || {}).value || ''; if (!/^[^\s@]+@[^\s@]+\.[a-z]{2,}$/i.test(v.trim())) { toastError('Type your developer’s email first.'); $('cfDevTo').focus(); return; } cfDevTo = ''; renderCf(); toast('Sent the code and steps to ' + v.trim()); return; }
  if (t.closest('[data-cflive]') || t.closest('[data-cfon]')) { S.on = !S.on; save(); renderCf(); toast(S.on ? 'The contact form is live' : 'The contact form is off'); return; }
  if (!t.closest('#tabCf')) { if (cfMenu && !t.closest('.cfdd,.cfasg')) { cfMenu = null; renderCf(); } return; }
  const g = (s) => t.closest('[' + s + ']'), gv = (s) => { const x = g(s); return x ? x.getAttribute(s) : null; };
  let v;
  if ((v = gv('data-cftab'))) { cfTab = v; cfMenu = null; renderCf(); return; }
  if ((v = gv('data-cfper'))) { cfPer = v; renderCf(); return; }
  if ((v = gv('data-cfcsv'))) { cfCsv(v); return; }
  if (g('data-cffab')) { if (!CFV) CFV = cfNew(); CFV.closed = !CFV.closed; renderCf(); if (!CFV.closed) cfFocus(); return; }
  if (g('data-cffablbl')) { S.fab.showLabel = !S.fab.showLabel; save(); renderCf(); return; }
  if ((v = gv('data-cffabside'))) { S.fab.side = v; save(); renderCf(); return; }
  if (g('data-cffabrm')) { S.fab.img = null; save(); renderCf(); toast('Image removed. The chat icon shows until you upload another.'); return; }
  if ((v = gv('data-cfref'))) { try { navigator.clipboard.writeText(v); } catch (er) {} const b = t.closest('[data-cfref]'), em = b.querySelector('em'); if (em) em.textContent = 'Copied'; b.classList.add('is-copied'); setTimeout(() => { if (em) em.textContent = 'Copy'; b.classList.remove('is-copied'); }, 1400); return; }
  if (g('data-cffb')) { cfFb = !cfFb; renderCf(); toast(cfFb ? 'Showing the form in lojo’s default design system' : 'Back to your design system'); return; }
  if (g('data-cfds')) { try { sessionStorage.setItem('lojo-ds-open', (dsForHc() || {}).id || ''); } catch (er) {} return; }
  if ((v = gv('data-cfb'))) { S[v] = !S[v]; save(); renderCf(); return; }
  if ((v = gv('data-cflang'))) { if (v === 'en') { toast('English is always on'); return; } S.langs[v] = !S.langs[v]; save(); renderCf(); return; }
  if ((v = gv('data-cfdet'))) { const o = S.detail[v] = S.detail[v] || { on: false, q: 'Which order is this about?', h: 'It helps the team find it faster.' }; o.on = !o.on; save(); renderCf(); return; }
  if (g('data-cfhc')) { ST.hc.help = ST.hc.help || {}; const o = ST.hc.help.form = ST.hc.help.form || {}; o.on = o.on === false; save(); renderCf(); toast(o.on ? 'Shown on the Help Center under “Still need help?”' : 'Removed from the Help Center'); return; }
  if ((v = gv('data-cftry'))) { CFV = cfNew(); CFV.msg = W.samples[v]; if (v === 'miss') { CFV.name = W.leads[1][0]; CFV.email = W.leads[1][1]; } cfPv(); const m = document.querySelector('#cfPv textarea'); if (m) m.focus({ preventScroll: true }); return; }
  if ((v = gv('data-cfrel'))) { const a = W.ans.find(x => x.q === v); if (a) { CFV.ans = a; CFV.rel = W.ans.filter(x => x !== a).slice(0, 2); CFV.topic = a.t; CFV.step = 'check'; cfPv(); } return; }
  if ((v = gv('data-cfgo'))) {
    if (v === 'check') cfCheck();
    else if (v === 'cap') { if (!CFV.human) { CFV.err = 'Tick the box to continue.'; } else { CFV.err = ''; cfCheck(); } }
    else if (v === 'write') { CFV.step = 'write'; }
    else if (v === 'solved') CFV.step = 'solved';
    else if (v === 'send') { CFV.step = S.detail[CFV.topic] && S.detail[CFV.topic].on ? 'detail' : 'sent'; }
    if ((v === 'sent' || CFV.step === 'sent') && !CFV.ref) { cfSends.push(Date.now()); }
    if (v === 'sent' || CFV.step === 'sent') { CFV.step = 'sent'; CFV.ref = CFV.ref || W.ref + '-' + Math.random().toString(36).slice(2, 7).toUpperCase(); }
    if (v === 'again') CFV = cfNew();
    cfPv(); if (CFV.step === 'write') cfFocus(); else { const f = document.querySelector('#cfPv input:not([tabindex="-1"]),#cfPv .cfw__p'); if (f) f.focus({ preventScroll: true }); } return;
  }
  if ((v = gv('data-cfdd'))) { cfMenu = cfMenu === v ? null : v; renderCf(); const m = document.querySelector('.cfasgq') || document.querySelector('.cfmn button'); if (m) m.focus(); return; }
  if ((v = gv('data-cfwho'))) { const k = v.indexOf('|'), i = +v.slice(0, k), n = v.slice(k + 1), r = S.rules[i]; r.who = n; cfMenu = null; save(); renderCf(); toast((r.t === '*' ? 'Other messages' : r.t) + ' now go to ' + n); const b = document.querySelector('[data-cfdd="to' + i + '"]'); if (b) b.focus(); return; }
  if ((v = gv('data-cfpr'))) { const [i, k] = v.split('|'); S.rules[+i].p = k; cfMenu = null; save(); renderCf(); return; }
  if ((v = gv('data-cfadd'))) { S.rules.splice(S.rules.length - 1, 0, { t: v, who: (cfSuggest(v)[0] || { p: { name: cfRule('*').who } }).p.name, p: 'normal' }); cfMenu = null; save(); renderCf(); toast('Rule added for ' + v); return; }
  if ((v = gv('data-cfdel'))) { const old = S.rules.slice(), r = S.rules.splice(+v, 1)[0]; save(); renderCf(); toastUndo('Rule for ' + r.t + ' removed. Its messages use the default rule.', () => { S.rules = old; save(); renderCf(); }); return; }
  if ((v = gv('data-cflf'))) { cfLeadF = v; renderCf(); return; }
  if ((v = gv('data-cflead'))) { cfLead = cfLead === v ? null : v; renderCf(); return; }
  if ((v = gv('data-cfspam'))) { S.spam[v] = !S.spam[v]; save(); renderCf(); return; }
  if (cfMenu && !t.closest('.cfdd,.cfasg')) { cfMenu = null; renderCf(); }
});
document.addEventListener('keydown', (e) => {
  if ((e.key === 'ArrowDown' || e.key === 'ArrowUp') && e.target.closest && e.target.closest('.cfnav')) { e.preventDefault(); const b = [...document.querySelectorAll('.cfnav [data-cftab]')], i = b.indexOf(e.target.closest('[data-cftab]')), n = b[(i + (e.key === 'ArrowDown' ? 1 : b.length - 1)) % b.length]; cfTab = n.dataset.cftab; cfMenu = null; renderCf(); document.querySelector('.cfnav [data-cftab="' + cfTab + '"]').focus(); return; }
  if (e.key === 'Escape' && cfMenu) { const id = cfMenu; cfMenu = null; renderCf(); const b = document.querySelector('[data-cfdd="' + id + '"]'); if (b) b.focus(); }
  if ((e.key === 'Enter' || e.key === ' ') && e.target.matches && e.target.matches('[data-cflead]')) { e.preventDefault(); e.target.click(); }
});
document.addEventListener('input', (e) => {
  const t = e.target; if (!t.closest || !t.closest('#tabCf')) return;
  const S = cfS();
  if (t.classList.contains('cfasgq')) { const q = t.value.trim().toLowerCase(), m = t.closest('.kasgmenu'); let n = 0;
    m.querySelectorAll('.kasg__o[data-find]').forEach(o => { const ok = !q || o.dataset.find.split(/\s+/).some(w => w.startsWith(q)) || o.dataset.find.startsWith(q); o.hidden = !ok; if (ok) n++; });
    m.querySelectorAll('.kasg__sub, .ktm__sep').forEach(x => x.hidden = !!q); m.querySelector('.kasg__none').hidden = n > 0; return; }
  if (t.id === 'cfDevTo') { cfDevTo = t.value; return; }
  if (t.dataset.cfv) { CFV[t.dataset.cfv] = t.type === 'checkbox' ? t.checked : t.value; if (t.dataset.cfv === 'msg') { CFV.err = ''; const s = $('cfSug'); if (s) s.innerHTML = cfWords(t.value).length >= 3 ? cfSug(cfMatch(t.value).slice(0, 2)) : ''; } return; }
  if (t.dataset.cff) { S[t.dataset.cff] = t.value; save(); cfPv(); const i = document.querySelector('[data-cff="' + t.dataset.cff + '"]'); if (i && i !== t) i.focus(); return; }
  if ('cffabt' in t.dataset) { S.fab.label = t.value; save(); const b = document.querySelector('.cffab b'); if (b) b.textContent = t.value || 'Ask us'; return; }
  if (t.dataset.cfdq) { S.detail[t.dataset.cfdq].q = t.value; save(); return; }
  if (t.dataset.cfdh) { S.detail[t.dataset.cfdh].h = t.value; save(); return; }
});
document.addEventListener('change', (e) => {
  const t = e.target;
  if (t.name === 'cffabic') { const S = cfS(); S.fab.ic = t.value; save(); const b = document.querySelector('.cfprops .vp__b'), y = b ? b.scrollTop : 0; renderCf(); const b2 = document.querySelector('.cfprops .vp__b'); if (b2) b2.scrollTop = y; const r = document.querySelector('input[name="cffabic"]:checked'); if (r) r.focus(); return; }
  if ('cffabimg' in t.dataset) { const f = t.files && t.files[0]; if (!f) return;
    if (!/^image\/(png|jpeg|svg\+xml|webp)$/.test(f.type)) { toastError('Use a PNG, JPG, SVG or WebP image.'); t.value = ''; return; }
    if (f.size > 1024 * 1024) { toastError('That image is ' + (f.size / 1048576).toFixed(1) + ' MB. Use one under 1 MB.'); t.value = ''; return; }
    const rd = new FileReader(); rd.onload = () => { const S = cfS(); S.fab.img = rd.result; S.fab.ic = 'img'; save(); const b = document.querySelector('.cfprops .vp__b'), y = b ? b.scrollTop : 0; renderCf(); const b2 = document.querySelector('.cfprops .vp__b'); if (b2) b2.scrollTop = y; toast('Image added to the popup button'); }; rd.readAsDataURL(f); return; }
  if (t.name === 'cfway') { cfWay = t.value; const b = document.querySelector('.cfprops .vp__b'), y = b ? b.scrollTop : 0; renderCf(); const b2 = document.querySelector('.cfprops .vp__b'); if (b2) b2.scrollTop = y; const f = document.querySelector('.cfemb input:checked'); if (f) f.focus({ preventScroll: true }); return; } if (!t.dataset || !t.dataset.cfset) return;
  const S = cfS(), n = parseFloat(t.value); if (!(n >= 0)) { t.value = S[t.dataset.cfset]; return; }
  S[t.dataset.cfset] = n; save(); renderCf();
});
"""
