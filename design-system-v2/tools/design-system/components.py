"""STARTER component catalogue: neutral CSS, live demos and docs.

This is a placeholder set, not a copy of any existing system. Its look is
driven by component tokens (--btn-*, --control-*, --card-*) which build.py
fills from config "style". Teams restyle by changing "style", by adding
"custom_css", or by replacing a component's demo/docs via "components".

Every class uses the placeholder PFX- which build.py swaps for the
configured class prefix (e.g. nv-). Built for applications (no website header/footer).
Each component entry drives one
documentation page with the same section order:
Overview > Anatomy > Variants (live) > States > RTL > Usage > Accessibility > API.
"""

ICON_ARROW = '<i data-lucide="arrow-right" class="PFX-icon PFX-flip" aria-hidden="true"></i>'
ICON_PLUS = '<i data-lucide="plus" class="PFX-icon" aria-hidden="true"></i>'
ICON_INFO = '<i data-lucide="info" class="PFX-icon" aria-hidden="true"></i>'


def icon(name, extra=""):
    """Lucide icon placeholder; replaced by an <svg> at runtime (lucide.createIcons)."""
    return f'<i data-lucide="{name}" class="PFX-icon{(" " + extra) if extra else ""}" aria-hidden="true"></i>'

CSS = r"""
/* ---------- Icons (Lucide) ---------- */
.PFX-icon,svg.lucide{width:var(--icon-size);height:var(--icon-size);stroke-width:var(--icon-stroke);flex:none;vertical-align:middle}
.PFX-icon--sm{--icon-size:16px}.PFX-icon--lg{--icon-size:24px}.PFX-icon--xl{--icon-size:32px}
.PFX-btn svg.lucide,.PFX-dropdown svg.lucide,.PFX-pagination svg.lucide{width:1.15em;height:1.15em}
.PFX-close svg.lucide{width:20px;height:20px}
.PFX-upload svg.lucide{width:32px;height:32px;color:var(--primary-600)}

/* ---------- Buttons ---------- */
.PFX-btn{--_bg:var(--color-primary);--_fg:var(--color-on-primary);--_bd:transparent;display:inline-flex;align-items:center;justify-content:center;gap:.5rem;font:var(--btn-weight) var(--text-base)/1 var(--font-body);text-transform:var(--btn-case);letter-spacing:var(--btn-tracking);padding:var(--btn-py) var(--btn-px);min-height:var(--control-height);border-radius:var(--btn-radius);border:var(--border-width) solid var(--_bd);background:var(--_bg);color:var(--_fg);cursor:pointer;text-decoration:none;transition:background .15s,box-shadow .15s,transform .05s}
.PFX-btn:hover{--_bg:color-mix(in srgb,var(--color-primary) 82%,#000)}
.PFX-btn:active{transform:translateY(1px)}
.PFX-btn:focus-visible{outline:3px solid var(--focus-ring);outline-offset:2px}
.PFX-btn--secondary{--_bg:var(--color-secondary);--_fg:var(--color-on-secondary)}
.PFX-btn--secondary:hover{--_bg:color-mix(in srgb,var(--color-secondary) 85%,#000)}
.PFX-btn--outline{--_bg:transparent;--_fg:var(--primary-700);--_bd:var(--primary-600)}
.PFX-btn--outline:hover{--_bg:var(--primary-50)}
.PFX-btn--ghost{--_bg:transparent;--_fg:var(--primary-700)}
.PFX-btn--ghost:hover{--_bg:var(--primary-50)}
.PFX-btn--neutral{--_bg:var(--neutral-900);--_fg:#fff}
.PFX-btn--neutral:hover{--_bg:var(--neutral-700)}
.PFX-btn--danger{--_bg:var(--error-600);--_fg:#fff}
.PFX-btn--danger:hover{--_bg:var(--error-700)}
.PFX-btn--sm{padding:.5rem .875rem;min-height:36px;font-size:var(--text-sm)}
.PFX-btn--lg{padding:1rem 1.75rem;min-height:52px;font-size:var(--text-lg)}
.PFX-btn--icon{padding:0;width:44px}
.PFX-btn--block{width:100%}
.PFX-btn[disabled],.PFX-btn[aria-disabled=true]{--_bg:var(--neutral-200);--_fg:var(--neutral-500);--_bd:transparent;cursor:not-allowed}
.PFX-btn.is-loading::before{content:"";width:1em;height:1em;border:2px solid currentColor;border-right-color:transparent;border-radius:50%;animation:PFX-spin .7s linear infinite}
@keyframes PFX-spin{to{transform:rotate(360deg)}}
.PFX-btn-group{display:inline-flex}
.PFX-btn-group .PFX-btn{border-radius:0}
.PFX-btn-group .PFX-btn:first-child{border-start-start-radius:var(--btn-radius);border-end-start-radius:var(--btn-radius)}
.PFX-btn-group .PFX-btn:last-child{border-start-end-radius:var(--btn-radius);border-end-end-radius:var(--btn-radius)}
.PFX-btn-group .PFX-btn+.PFX-btn{margin-inline-start:-1.5px}
[dir=rtl] .PFX-flip{transform:scaleX(-1)}

/* ---------- Link ---------- */
.PFX-link{color:var(--primary-700);text-decoration:underline;text-underline-offset:3px;text-decoration-thickness:1px;font-weight:500}
.PFX-link:hover{text-decoration-thickness:2px;color:var(--primary-800)}
.PFX-link:focus-visible{outline:3px solid var(--focus-ring);outline-offset:2px;border-radius:2px}

/* ---------- Badge ---------- */
.PFX-badge{display:inline-flex;align-items:center;gap:.25rem;font:600 var(--text-xs)/1 var(--font-body);padding:.35rem .6rem;border-radius:var(--badge-radius);background:var(--primary-100);color:var(--primary-800)}
.PFX-badge--secondary{background:var(--secondary-100);color:var(--secondary-900)}
.PFX-badge--success{background:var(--success-100);color:var(--success-800)}
.PFX-badge--warning{background:var(--warning-100);color:var(--warning-900)}
.PFX-badge--error{background:var(--error-100);color:var(--error-800)}
.PFX-badge--neutral{background:var(--neutral-100);color:var(--neutral-800)}
.PFX-badge--solid{background:var(--color-primary);color:var(--color-on-primary)}

/* ---------- Avatar ---------- */
.PFX-avatar{display:inline-grid;place-items:center;width:48px;height:48px;border-radius:50%;background:var(--primary-100);color:var(--primary-800);font:600 var(--text-base) var(--font-body);overflow:hidden;flex:none}
.PFX-avatar--sm{width:32px;height:32px;font-size:var(--text-xs)}
.PFX-avatar--lg{width:64px;height:64px;font-size:var(--text-xl)}
.PFX-avatar--square{border-radius:var(--radius-md)}
.PFX-avatar-group{display:flex}.PFX-avatar-group .PFX-avatar{border:2px solid var(--surface);margin-inline-start:-10px}.PFX-avatar-group .PFX-avatar:first-child{margin:0}

/* ---------- Aspect ratio ---------- */
.PFX-ratio{position:relative;width:100%;overflow:hidden;border-radius:var(--radius-lg);background:linear-gradient(135deg,var(--primary-200),var(--secondary-200))}
.PFX-ratio>*{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.PFX-ratio--16x9{aspect-ratio:16/9}.PFX-ratio--4x3{aspect-ratio:4/3}.PFX-ratio--1x1{aspect-ratio:1}

/* ---------- Accordion ---------- */
.PFX-accordion{border-top:1px solid var(--border)}
.PFX-accordion details{border-bottom:1px solid var(--border)}
.PFX-accordion summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;align-items:center;gap:1rem;padding:1rem .25rem;font:600 var(--text-lg) var(--font-heading);color:var(--text)}
.PFX-accordion summary::-webkit-details-marker{display:none}
.PFX-accordion summary::after{content:"+";font-size:1.5rem;color:var(--primary-600);transition:transform .2s}
.PFX-accordion details[open] summary::after{transform:rotate(45deg)}
.PFX-accordion summary:focus-visible{outline:3px solid var(--focus-ring);outline-offset:2px}
.PFX-accordion .PFX-accordion__body{padding:0 .25rem 1.25rem;color:var(--text-muted)}

/* ---------- Banner ---------- */
.PFX-banner{display:flex;gap:.75rem;align-items:center;justify-content:center;padding:.75rem 1rem;background:var(--primary-900);color:#fff;font-size:var(--text-sm);border-radius:var(--radius-md)}
.PFX-banner a{color:#fff;font-weight:600}
.PFX-banner--secondary{background:var(--secondary-100);color:var(--secondary-900)}.PFX-banner--secondary a{color:inherit}

/* ---------- Blockquote ---------- */
.PFX-blockquote{margin:0;padding:1rem 1.5rem;border-inline-start:4px solid var(--color-secondary);font:500 var(--text-xl)/1.5 var(--font-heading);color:var(--text)}
.PFX-blockquote cite{display:block;margin-top:.75rem;font:400 var(--text-sm) var(--font-body);color:var(--text-muted);font-style:normal}

/* ---------- Breadcrumbs ---------- */
.PFX-breadcrumbs ol{display:flex;flex-wrap:wrap;gap:.5rem;list-style:none;margin:0;padding:0;font-size:var(--text-sm)}
.PFX-breadcrumbs li{display:flex;gap:.5rem;align-items:center;color:var(--text-muted)}
.PFX-breadcrumbs li+li::before{content:"/";color:var(--neutral-400)}
.PFX-breadcrumbs a{color:var(--primary-700)}
.PFX-breadcrumbs [aria-current]{color:var(--text);font-weight:600}

/* ---------- Callout ---------- */
.PFX-callout{display:flex;gap:.75rem;padding:1rem 1.25rem;border-radius:var(--radius-md);background:var(--info-50);border:1px solid var(--info-200);color:var(--info-900)}
.PFX-callout strong{display:block;margin-bottom:.25rem}
.PFX-callout--success{background:var(--success-50);border-color:var(--success-200);color:var(--success-900)}
.PFX-callout--warning{background:var(--warning-50);border-color:var(--warning-200);color:var(--warning-900)}
.PFX-callout--error{background:var(--error-50);border-color:var(--error-200);color:var(--error-900)}

/* ---------- Card ---------- */
.PFX-card{display:flex;flex-direction:column;gap:.75rem;background:var(--surface);border:var(--card-border);border-radius:var(--card-radius);padding:var(--card-pad);box-shadow:var(--card-shadow);transition:box-shadow .2s,border-color .2s}
.PFX-card:hover{box-shadow:var(--card-shadow-hover)}
.PFX-card h3,.PFX-card h4{margin:0;font-family:var(--font-heading)}
.PFX-card p{margin:0;color:var(--text-muted)}
.PFX-card--filled{background:var(--primary-50);border-color:var(--primary-100)}
.PFX-card--media{padding:0;overflow:hidden}.PFX-card--media .PFX-card__body{padding:1.25rem;display:flex;flex-direction:column;gap:.5rem}

/* ---------- Dialogs: modal + drawer ---------- */
.PFX-modal{border:none;border-radius:var(--radius-lg);padding:0;width:min(520px,92vw);box-shadow:var(--shadow-lg);color:var(--text);background:var(--surface)}
.PFX-modal::backdrop{background:rgb(10 15 20/.55)}
.PFX-modal__head{display:flex;justify-content:space-between;align-items:center;padding:1.25rem 1.5rem;border-bottom:1px solid var(--border)}
.PFX-modal__head h2{margin:0;font-size:var(--text-xl)}
.PFX-modal__body{padding:1.5rem;color:var(--text-muted)}
.PFX-modal__foot{display:flex;gap:.75rem;justify-content:flex-end;padding:1rem 1.5rem;background:var(--surface-muted)}
.PFX-close{display:inline-grid;place-items:center;background:none;border:none;font-size:1.5rem;line-height:1;cursor:pointer;color:var(--text-muted);width:40px;height:40px;border-radius:var(--radius-md)}
.PFX-close:hover{background:var(--neutral-100)}
.PFX-drawer{margin:0;margin-inline-start:auto;height:100vh;max-height:100vh;width:min(400px,90vw);border-radius:0}
.PFX-drawer[open]{animation:PFX-slide .25s ease}
@keyframes PFX-slide{from{transform:translateX(100%)}}
[dir=rtl] .PFX-drawer[open]{animation-name:PFX-slide-rtl}
@keyframes PFX-slide-rtl{from{transform:translateX(-100%)}}

/* ---------- Dropdown + popover (details based) ---------- */
.PFX-dropdown,.PFX-popover{position:relative;display:inline-block}
.PFX-dropdown>summary,.PFX-popover>summary{list-style:none}
.PFX-dropdown>summary::-webkit-details-marker,.PFX-popover>summary::-webkit-details-marker{display:none}
.PFX-dropdown__menu{position:absolute;z-index:20;top:calc(100% + 6px);inset-inline-start:0;min-width:200px;background:var(--surface);border:1px solid var(--border);border-radius:var(--radius-md);box-shadow:var(--shadow-lg);padding:.375rem;margin:0;list-style:none}
.PFX-dropdown__menu a,.PFX-dropdown__menu button{display:block;width:100%;text-align:start;padding:.6rem .75rem;border-radius:var(--radius-sm);color:var(--text);text-decoration:none;background:none;border:none;font:inherit;cursor:pointer}
.PFX-dropdown__menu a:hover,.PFX-dropdown__menu button:hover{background:var(--primary-50);color:var(--primary-800)}
.PFX-popover__panel{position:absolute;z-index:20;top:calc(100% + 8px);inset-inline-start:0;width:280px;background:var(--surface);border:1px solid var(--border);border-radius:var(--radius-md);box-shadow:var(--shadow-lg);padding:1rem}
.PFX-popover__panel h4{margin:0 0 .25rem}

/* ---------- Navbar ---------- */
.PFX-navbar{display:flex;gap:.25rem;flex-wrap:wrap;padding:.375rem;background:var(--surface-muted);border-radius:var(--radius-md)}
.PFX-navbar a{padding:.6rem 1rem;border-radius:var(--radius-sm);color:var(--text);text-decoration:none;font-weight:500}
.PFX-navbar a:hover{background:var(--surface)}
.PFX-navbar a[aria-current]{background:var(--surface);color:var(--primary-700);box-shadow:var(--shadow-sm)}

/* ---------- Pagination ---------- */
.PFX-pagination ul{display:flex;gap:.375rem;list-style:none;margin:0;padding:0}
.PFX-pagination a{display:grid;place-items:center;min-width:40px;height:40px;padding:0 .5rem;border-radius:var(--radius-md);color:var(--text);text-decoration:none;border:1px solid var(--border)}
.PFX-pagination a:hover{border-color:var(--primary-500)}
.PFX-pagination a[aria-current]{background:var(--color-primary);color:var(--color-on-primary);border-color:transparent}

/* ---------- Progress ---------- */
.PFX-progress{height:8px;background:var(--neutral-200);border-radius:var(--radius-full);overflow:hidden}
.PFX-progress>span{display:block;height:100%;background:var(--color-primary);border-radius:inherit}
.PFX-progress--secondary>span{background:var(--color-secondary)}
.PFX-steps{display:flex;gap:.5rem;list-style:none;padding:0;margin:0;counter-reset:s}
.PFX-steps li{flex:1;counter-increment:s;font-size:var(--text-sm);color:var(--text-muted);border-top:4px solid var(--neutral-200);padding-top:.5rem}
.PFX-steps li::before{content:"Step " counter(s);display:block;font-weight:600}
.PFX-steps .is-done{border-color:var(--color-primary)}.PFX-steps [aria-current]{border-color:var(--color-secondary);color:var(--text)}

/* ---------- Separator ---------- */
.PFX-separator{border:none;border-top:1px solid var(--border);margin:1.5rem 0}
.PFX-separator--text{display:flex;align-items:center;gap:1rem;color:var(--text-muted);font-size:var(--text-sm);border:none}
.PFX-separator--text::before,.PFX-separator--text::after{content:"";flex:1;border-top:1px solid var(--border)}

/* ---------- Tabs ---------- */
.PFX-tabs [role=tablist]{display:flex;gap:.25rem;border-bottom:1px solid var(--border);overflow-x:auto}
.PFX-tabs [role=tab]{background:none;border:none;border-bottom:3px solid transparent;padding:.75rem 1rem;font:500 var(--text-base) var(--font-body);color:var(--text-muted);cursor:pointer;margin-bottom:-1px}
.PFX-tabs [role=tab][aria-selected=true]{color:var(--primary-700);border-color:var(--color-primary);font-weight:600}
.PFX-tabs [role=tab]:focus-visible{outline:3px solid var(--focus-ring)}
.PFX-tabs [role=tabpanel]{padding:1rem 0;color:var(--text-muted)}
.PFX-tabs--pills [role=tablist]{border:none}.PFX-tabs--pills [role=tab]{border:none;border-radius:var(--radius-full)}.PFX-tabs--pills [role=tab][aria-selected=true]{background:var(--primary-100)}

/* ---------- Timeline ---------- */
.PFX-timeline{list-style:none;margin:0;padding:0;border-inline-start:2px solid var(--primary-200)}
.PFX-timeline li{position:relative;padding:0 0 1.5rem 1.5rem;padding-inline-start:1.5rem;padding-inline-end:0}
.PFX-timeline li::before{content:"";position:absolute;inset-inline-start:-7px;top:.35rem;width:12px;height:12px;border-radius:50%;background:var(--color-primary);box-shadow:0 0 0 4px var(--primary-100)}
.PFX-timeline time{font-size:var(--text-sm);color:var(--text-muted)}
.PFX-timeline h4{margin:.125rem 0 .25rem}

/* ---------- Toast ---------- */
.PFX-toast-region{position:fixed;z-index:100;bottom:1.5rem;inset-inline-end:1.5rem;display:flex;flex-direction:column;gap:.5rem}
.PFX-toast{display:flex;gap:.75rem;align-items:flex-start;min-width:280px;max-width:380px;padding:1rem;background:var(--neutral-900);color:#fff;border-radius:var(--radius-md);box-shadow:var(--shadow-lg);animation:PFX-up .2s ease}
.PFX-toast--success{border-inline-start:4px solid var(--success-500)}
@keyframes PFX-up{from{transform:translateY(12px);opacity:0}}

/* ---------- Tooltip ---------- */
.PFX-tooltip{position:relative;display:inline-flex}
.PFX-tooltip [role=tooltip]{position:absolute;bottom:calc(100% + 8px);left:50%;transform:translateX(-50%);background:var(--neutral-900);color:#fff;font-size:var(--text-xs);padding:.4rem .6rem;border-radius:var(--radius-sm);white-space:nowrap;opacity:0;pointer-events:none;transition:opacity .15s}
.PFX-tooltip:hover [role=tooltip],.PFX-tooltip:focus-within [role=tooltip]{opacity:1}

/* ---------- Forms ---------- */
.PFX-field{display:flex;flex-direction:column;gap:.375rem;max-width:420px}
.PFX-label{font:600 var(--text-sm) var(--font-body);color:var(--text)}
.PFX-label .req{color:var(--error-600)}
.PFX-hint{font-size:var(--text-sm);color:var(--text-muted)}
.PFX-error-msg{font-size:var(--text-sm);color:var(--error-700);font-weight:500}
.PFX-input,.PFX-select,.PFX-textarea{width:100%;font:400 var(--text-base) var(--font-body);color:var(--text);background:var(--surface);border:var(--border-width) solid var(--control-border);border-radius:var(--control-radius);padding:var(--control-py) var(--control-px);min-height:var(--control-height);transition:border-color .15s,box-shadow .15s}
.PFX-input:hover,.PFX-select:hover,.PFX-textarea:hover{border-color:var(--neutral-600)}
.PFX-input:focus,.PFX-select:focus,.PFX-textarea:focus{outline:none;border-color:var(--color-primary);box-shadow:0 0 0 3px var(--focus-ring)}
.PFX-input[aria-invalid=true]{border-color:var(--error-600)}
.PFX-input:disabled{background:var(--neutral-100);color:var(--neutral-500);cursor:not-allowed}
.PFX-textarea{min-height:120px;resize:vertical}
.PFX-input-group{display:flex}.PFX-input-group .PFX-addon{display:grid;place-items:center;padding:0 .875rem;background:var(--surface-muted);border:1.5px solid var(--neutral-400);border-inline-end:none;border-start-start-radius:var(--radius-md);border-end-start-radius:var(--radius-md);color:var(--text-muted);font-weight:500}
.PFX-input-group .PFX-input{border-start-start-radius:0;border-end-start-radius:0}
.PFX-check{display:flex;gap:.625rem;align-items:flex-start;cursor:pointer}
.PFX-check input{width:20px;height:20px;margin:.1rem 0 0;accent-color:var(--color-primary);flex:none}
.PFX-check input:focus-visible{outline:3px solid var(--focus-ring);outline-offset:2px}
.PFX-toggle{display:inline-flex;gap:.75rem;align-items:center;cursor:pointer}
.PFX-toggle input{appearance:none;width:44px;height:24px;border-radius:12px;background:var(--neutral-300);position:relative;cursor:pointer;transition:background .2s;margin:0}
.PFX-toggle input::after{content:"";position:absolute;top:3px;inset-inline-start:3px;width:18px;height:18px;border-radius:50%;background:#fff;box-shadow:var(--shadow-sm);transition:inset-inline-start .2s}
.PFX-toggle input:checked{background:var(--color-primary)}
.PFX-toggle input:checked::after{inset-inline-start:23px}
.PFX-toggle input:focus-visible{outline:3px solid var(--focus-ring);outline-offset:2px}
.PFX-range{width:100%;max-width:420px;accent-color:var(--color-primary)}
.PFX-otp{display:flex;gap:.5rem;direction:ltr}
.PFX-otp input{width:48px;height:56px;text-align:center;font:600 var(--text-xl) var(--font-mono);border:1.5px solid var(--neutral-400);border-radius:var(--radius-md)}
.PFX-otp input:focus{outline:none;border-color:var(--color-primary);box-shadow:0 0 0 3px var(--focus-ring)}
.PFX-upload{display:flex;flex-direction:column;align-items:center;gap:.5rem;padding:2rem;border:2px dashed var(--neutral-300);border-radius:var(--radius-lg);text-align:center;color:var(--text-muted);cursor:pointer;max-width:520px;position:relative}
.PFX-upload:hover,.PFX-upload:focus-within{border-color:var(--color-primary);background:var(--primary-50)}
.PFX-upload input{position:absolute;inset:0;opacity:0;cursor:pointer}
.PFX-upload strong{color:var(--primary-700)}
fieldset.PFX-fieldset{border:none;padding:0;margin:0;display:flex;flex-direction:column;gap:.75rem}
fieldset.PFX-fieldset legend{font:600 var(--text-base) var(--font-body);margin-bottom:.5rem;padding:0}

/* ---------- App bar ---------- */
.PFX-appbar{display:flex;align-items:center;gap:1rem;height:64px;padding:0 1rem;background:var(--surface);border-bottom:1px solid var(--border)}
.PFX-appbar__title{font:700 var(--text-lg) var(--font-heading);color:var(--text);display:flex;align-items:center;gap:.6rem}
.PFX-appbar__title i{width:28px;height:28px;border-radius:8px;background:linear-gradient(135deg,var(--color-primary),var(--color-secondary))}
.PFX-appbar__search{flex:1;max-width:420px}
.PFX-appbar__actions{margin-inline-start:auto;display:flex;align-items:center;gap:.5rem}

/* ---------- Side navigation ---------- */
.PFX-sidenav{width:248px;padding:.75rem;background:var(--surface-muted);border-inline-end:1px solid var(--border);display:flex;flex-direction:column;gap:2px}
.PFX-sidenav h6{margin:1rem .75rem .35rem;font:600 var(--text-xs) var(--font-body);text-transform:uppercase;letter-spacing:.06em;color:var(--text-muted)}
.PFX-sidenav a{display:flex;align-items:center;gap:.75rem;padding:.6rem .75rem;border-radius:var(--radius-md);color:var(--text);text-decoration:none;font-weight:500}
.PFX-sidenav a:hover{background:var(--neutral-100)}
.PFX-sidenav a[aria-current]{background:var(--primary-100);color:var(--primary-800)}
.PFX-sidenav a:focus-visible{outline:3px solid var(--focus-ring)}
.PFX-sidenav .count{margin-inline-start:auto;font-size:var(--text-xs);background:var(--neutral-200);border-radius:var(--radius-full);padding:.1rem .5rem}
.PFX-sidenav--collapsed{width:64px}.PFX-sidenav--collapsed span,.PFX-sidenav--collapsed h6,.PFX-sidenav--collapsed .count{display:none}

/* ---------- Data table ---------- */
.PFX-table-wrap{border:1px solid var(--border);border-radius:var(--radius-lg);overflow:auto;background:var(--surface)}
.PFX-table{width:100%;border-collapse:collapse;font-size:var(--text-sm)}
.PFX-table th{position:sticky;top:0;background:var(--surface-muted);text-align:start;font-weight:600;color:var(--text-muted);padding:.75rem 1rem;border-bottom:1px solid var(--border);white-space:nowrap}
.PFX-table th button{all:unset;cursor:pointer;display:inline-flex;gap:.35rem;align-items:center}
.PFX-table th button:focus-visible{outline:3px solid var(--focus-ring)}
.PFX-table th[aria-sort=ascending] button::after{content:"▲";font-size:.6rem}.PFX-table th[aria-sort=descending] button::after{content:"▼";font-size:.6rem}
.PFX-table td{padding:.75rem 1rem;border-bottom:1px solid var(--border);color:var(--text)}
.PFX-table tbody tr:hover{background:var(--primary-50)}
.PFX-table tr[aria-selected=true]{background:var(--primary-50)}
.PFX-table .num{text-align:end;font-variant-numeric:tabular-nums}
.PFX-table--compact td,.PFX-table--compact th{padding:.45rem .75rem}
.PFX-table-foot{display:flex;justify-content:space-between;align-items:center;padding:.75rem 1rem;font-size:var(--text-sm);color:var(--text-muted)}

/* ---------- Empty state ---------- */
.PFX-empty{display:flex;flex-direction:column;align-items:center;text-align:center;gap:.5rem;padding:3rem 1.5rem;border:1px dashed var(--neutral-300);border-radius:var(--radius-lg);color:var(--text-muted)}
.PFX-empty__icon{width:56px;height:56px;display:grid;place-items:center;border-radius:50%;background:var(--primary-50);color:var(--primary-700);margin-bottom:.5rem}
.PFX-empty h3{margin:0;color:var(--text);font-family:var(--font-heading)}
.PFX-empty p{margin:0 0 1rem;max-width:40ch}

/* ---------- Stats ---------- */
.PFX-stat{padding:1.25rem;border-radius:var(--radius-lg);background:var(--surface);border:1px solid var(--border)}
.PFX-stat .v{font:700 var(--text-3xl) var(--font-heading);color:var(--primary-800)}.PFX-stat .l{color:var(--text-muted);font-size:var(--text-sm)}
"""


def _c(slug, name, group, summary, anatomy, demos, usage_do, usage_dont, a11y, classes):
    return dict(slug=slug, name=name, group=group, summary=summary, anatomy=anatomy,
                demos=demos, do=usage_do, dont=usage_dont, a11y=a11y, classes=classes)


COMPONENTS = [
    # ------------------------------------------------ COMMON
    _c("accordion", "Accordion", "common",
       "Stacked headings that show or hide related content. Use it to shorten long pages such as FAQs.",
       ["Container", "Summary row (heading + icon)", "Expandable body"],
       [("Default", '<div class="PFX-accordion"><details open><summary>Who can apply for this service?</summary><div class="PFX-accordion__body">Any resident aged 18 or over with a valid national ID.</div></details><details><summary>How long does it take?</summary><div class="PFX-accordion__body">Most requests are completed within 3 working days.</div></details><details><summary>What does it cost?</summary><div class="PFX-accordion__body">The service is free of charge.</div></details></div>')],
       ["Use for content people can scan and open on demand.", "Keep summary text short and specific."],
       ["Do not hide content everyone must read.", "Do not nest accordions."],
       ["Built on native details/summary, so it works with keyboard and screen readers.", "Enter or Space toggles each item."],
       ["PFX-accordion", "PFX-accordion__body"]),
    _c("aspect-ratio", "Aspect Ratio", "common",
       "Keeps media in a fixed shape at every screen size.",
       ["Ratio wrapper", "Media (img, video, iframe)"],
       [("16:9, 4:3, 1:1", '<div style="display:grid;grid-template-columns:2fr 1.5fr 1fr;gap:1rem;align-items:start"><div class="PFX-ratio PFX-ratio--16x9"></div><div class="PFX-ratio PFX-ratio--4x3"></div><div class="PFX-ratio PFX-ratio--1x1"></div></div>')],
       ["Use for images, video and maps.", "Pick one ratio per content type."],
       ["Do not stretch images to fit."],
       ["Give every image a meaningful alt text, or alt=\"\" if decorative."],
       ["PFX-ratio", "PFX-ratio--16x9", "PFX-ratio--4x3", "PFX-ratio--1x1"]),
    _c("avatar", "Avatar", "common",
       "Shows a person or entity with a photo or initials.",
       ["Container", "Image or initials"],
       [("Sizes and group", '<div style="display:flex;gap:1.5rem;align-items:center"><span class="PFX-avatar PFX-avatar--sm">AK</span><span class="PFX-avatar">MS</span><span class="PFX-avatar PFX-avatar--lg">RH</span><span class="PFX-avatar PFX-avatar--square">NV</span><div class="PFX-avatar-group"><span class="PFX-avatar">A</span><span class="PFX-avatar">B</span><span class="PFX-avatar">C</span><span class="PFX-avatar">+4</span></div></div>')],
       ["Use initials when there is no photo."], ["Do not use avatars as the only label for a person."],
       ["Add the person's name as alt text or visible text nearby."],
       ["PFX-avatar", "PFX-avatar--sm", "PFX-avatar--lg", "PFX-avatar--square", "PFX-avatar-group"]),
    _c("badge", "Badge", "common",
       "Small label for status, count or category.",
       ["Container", "Optional icon", "Label"],
       [("Colours", '<div style="display:flex;gap:.5rem;flex-wrap:wrap"><span class="PFX-badge">Primary</span><span class="PFX-badge PFX-badge--secondary">Secondary</span><span class="PFX-badge PFX-badge--success">Approved</span><span class="PFX-badge PFX-badge--warning">Pending</span><span class="PFX-badge PFX-badge--error">Rejected</span><span class="PFX-badge PFX-badge--neutral">Draft</span><span class="PFX-badge PFX-badge--solid">New</span></div>')],
       ["Use one or two words.", "Match colour to meaning."], ["Do not make badges clickable."],
       ["Never rely on colour alone. The text must carry the meaning."],
       ["PFX-badge", "PFX-badge--secondary", "PFX-badge--success", "PFX-badge--warning", "PFX-badge--error", "PFX-badge--neutral", "PFX-badge--solid"]),
    _c("banner", "Banner", "common",
       "A full-width message at the top of a page for site-wide notices.",
       ["Container", "Message", "Optional link"],
       [("Default and secondary", '<div style="display:grid;gap:.75rem"><div class="PFX-banner" role="region" aria-label="Notice">This is a new service. <a href="#">Give feedback</a></div><div class="PFX-banner PFX-banner--secondary" role="region" aria-label="Notice">Planned maintenance on Friday from 22:00. <a href="#">Details</a></div></div>')],
       ["Use for one message at a time."], ["Do not use for form errors. Use a callout."],
       ["Give the banner a landmark label so it can be found."], ["PFX-banner", "PFX-banner--secondary"]),
    _c("blockquote", "Blockquote", "common",
       "Highlights a quote with its source.",
       ["Border accent", "Quote text", "Citation"],
       [("Default", '<blockquote class="PFX-blockquote">Good services are simple to find, simple to use and simple to trust.<cite>Service standard, principle 1</cite></blockquote>')],
       ["Always show who said it."], ["Do not use for decoration."],
       ["Use the native blockquote and cite elements."], ["PFX-blockquote"]),
    _c("breadcrumbs", "Breadcrumbs", "common",
       "Shows where the page sits in the site and lets people move up a level.",
       ["Nav landmark", "Ordered list", "Links", "Current page"],
       [("Default", '<nav class="PFX-breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="#">Home</a></li><li><a href="#">Services</a></li><li><span aria-current="page">Renew licence</span></li></ol></nav>')],
       ["Place at the top of the page, under the header."], ["Do not use on the home page."],
       ["Wrap in nav with aria-label=\"Breadcrumb\". Mark the last item with aria-current=\"page\"."],
       ["PFX-breadcrumbs"]),
    _c("button", "Button", "common",
       "Starts an action, such as submitting a form or opening a dialog.",
       ["Container", "Leading icon (optional)", "Label", "Trailing icon (optional)"],
       [("Variants", '<div style="display:flex;gap:.75rem;flex-wrap:wrap"><button class="PFX-btn">Primary</button><button class="PFX-btn PFX-btn--secondary">Secondary</button><button class="PFX-btn PFX-btn--outline">Outline</button><button class="PFX-btn PFX-btn--ghost">Ghost</button><button class="PFX-btn PFX-btn--neutral">Neutral</button><button class="PFX-btn PFX-btn--danger">Delete</button></div>'),
        ("Sizes", '<div style="display:flex;gap:.75rem;align-items:center;flex-wrap:wrap"><button class="PFX-btn PFX-btn--sm">Small</button><button class="PFX-btn">Medium</button><button class="PFX-btn PFX-btn--lg">Large</button></div>'),
        ("Icons", '<div style="display:flex;gap:.75rem;flex-wrap:wrap"><button class="PFX-btn">' + ICON_PLUS + 'Add item</button><button class="PFX-btn PFX-btn--outline">Continue' + ICON_ARROW + '</button><button class="PFX-btn PFX-btn--icon" aria-label="Add">' + ICON_PLUS + '</button></div>'),
        ("States", '<div style="display:flex;gap:.75rem;flex-wrap:wrap"><button class="PFX-btn">Base</button><button class="PFX-btn is-loading" aria-busy="true">Saving</button><button class="PFX-btn" disabled>Disabled</button></div>'),
        ("Full width and group", '<div style="display:grid;gap:1rem;max-width:420px"><button class="PFX-btn PFX-btn--block">Submit application</button><div class="PFX-btn-group" role="group" aria-label="View"><button class="PFX-btn PFX-btn--outline">Day</button><button class="PFX-btn PFX-btn--outline">Week</button><button class="PFX-btn PFX-btn--outline">Month</button></div></div>')],
       ["Use one primary button per view.", "Start labels with a verb: Submit, Pay, Continue.", "Use a link instead if it only goes to another page."],
       ["Do not use more than three buttons side by side.", "Do not disable the submit button to hide errors. Show the errors."],
       ["Minimum target 44 by 44 px.", "Icon-only buttons need aria-label.", "Loading state sets aria-busy=\"true\".", "Focus ring is 3px and meets 3:1 contrast."],
       ["PFX-btn", "PFX-btn--secondary", "PFX-btn--outline", "PFX-btn--ghost", "PFX-btn--neutral", "PFX-btn--danger", "PFX-btn--sm", "PFX-btn--lg", "PFX-btn--icon", "PFX-btn--block", "is-loading", "PFX-btn-group"]),
    _c("callout", "Callout", "common",
       "A highlighted message inside the page: info, success, warning or error.",
       ["Container", "Icon", "Title", "Message"],
       [("Types", '<div style="display:grid;gap:.75rem"><div class="PFX-callout" role="note">' + ICON_INFO + '<div><strong>Before you start</strong>Have your national ID and a recent photo ready.</div></div><div class="PFX-callout PFX-callout--success" role="status">' + icon("circle-check") + '<div><strong>Application sent</strong>We will email you within 3 working days.</div></div><div class="PFX-callout PFX-callout--warning" role="note">' + icon("triangle-alert") + '<div><strong>Your licence expires soon</strong>Renew before the end of the month to avoid a fine.</div></div><div class="PFX-callout PFX-callout--error" role="alert">' + icon("circle-x") + '<div><strong>There is a problem</strong>Enter a valid email address.</div></div></div>')],
       ["Lead with the most important point."], ["Do not stack more than two callouts."],
       ["Use role=\"alert\" only for errors that appear after an action."],
       ["PFX-callout", "PFX-callout--success", "PFX-callout--warning", "PFX-callout--error"]),
    _c("card", "Card", "common",
       "Groups related content and actions into one block.",
       ["Container", "Media (optional)", "Title", "Body", "Actions"],
       [("Variants", '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:1rem"><article class="PFX-card"><span class="PFX-badge">Service</span><h3>Renew a licence</h3><p>Renew online in about 10 minutes.</p><a class="PFX-link" href="#">Start now</a></article><article class="PFX-card PFX-card--filled"><h3>Filled card</h3><p>Use to highlight one item in a group.</p></article><article class="PFX-card PFX-card--media"><div class="PFX-ratio PFX-ratio--16x9" style="border-radius:0"></div><div class="PFX-card__body"><h3>Media card</h3><p>Image on top, content below.</p></div></article></div>')],
       ["Keep cards in a group the same height and structure."], ["Do not put more than two actions in a card."],
       ["Use a heading inside each card so people can jump between them."],
       ["PFX-card", "PFX-card--filled", "PFX-card--media", "PFX-card__body"]),
    _c("drawer", "Drawer", "common",
       "A panel that slides in from the side for filters, menus or extra detail.",
       ["Dialog", "Header with close", "Body", "Footer actions"],
       [("Default", '<button class="PFX-btn PFX-btn--outline" data-open="demo-drawer">Open drawer</button><dialog id="demo-drawer" class="PFX-modal PFX-drawer" aria-labelledby="dr-t"><div class="PFX-modal__head"><h2 id="dr-t">Filters</h2><button class="PFX-close" data-close aria-label="Close"><i data-lucide="x" class="PFX-icon" aria-hidden="true"></i></button></div><div class="PFX-modal__body"><fieldset class="PFX-fieldset"><legend>Status</legend><label class="PFX-check"><input type="checkbox" checked> Open</label><label class="PFX-check"><input type="checkbox"> Closed</label></fieldset></div><div class="PFX-modal__foot"><button class="PFX-btn" data-close>Apply</button></div></dialog>')],
       ["Use for secondary tasks that keep page context."], ["Do not put a full form flow in a drawer."],
       ["Built on native dialog: focus is trapped and Esc closes it.", "Focus returns to the trigger on close."],
       ["PFX-modal", "PFX-drawer"]),
    _c("dropdown", "Dropdown", "common",
       "A button that opens a short list of actions or links.",
       ["Trigger button", "Menu panel", "Items"],
       [("Default", '<details class="PFX-dropdown"><summary class="PFX-btn PFX-btn--outline">Options <i data-lucide="chevron-down" class="PFX-icon" aria-hidden="true"></i></summary><ul class="PFX-dropdown__menu"><li><a href="#">Edit</a></li><li><a href="#">Duplicate</a></li><li><button>Delete</button></li></ul></details>')],
       ["Keep to 7 items or fewer."], ["Do not hide the main action in a dropdown."],
       ["Esc closes the menu. Tab moves through items."], ["PFX-dropdown", "PFX-dropdown__menu"]),
    _c("link", "Link", "common",
       "Takes people to another page or place.",
       ["Text", "Underline", "External icon (optional)"],
       [("Default", '<p>Read the <a class="PFX-link" href="#">eligibility rules</a> before you apply. Or see <a class="PFX-link" href="#" target="_blank" rel="noopener">the full policy (opens in a new tab)</a>.</p>')],
       ["Link text must make sense on its own."], ["Do not use \"click here\"."],
       ["Underline links in body text.", "Say when a link opens a new tab."], ["PFX-link"]),
    _c("modal", "Modal", "common",
       "A dialog that needs a response before people can continue.",
       ["Backdrop", "Dialog", "Title", "Body", "Actions"],
       [("Default", '<button class="PFX-btn" data-open="demo-modal">Open modal</button><dialog id="demo-modal" class="PFX-modal" aria-labelledby="md-t"><div class="PFX-modal__head"><h2 id="md-t">Cancel application?</h2><button class="PFX-close" data-close aria-label="Close"><i data-lucide="x" class="PFX-icon" aria-hidden="true"></i></button></div><div class="PFX-modal__body">Your answers will not be saved.</div><div class="PFX-modal__foot"><button class="PFX-btn PFX-btn--outline" data-close>Keep editing</button><button class="PFX-btn PFX-btn--danger" data-close>Cancel application</button></div></dialog>')],
       ["Use for confirmations and short decisions."], ["Do not open a modal on page load."],
       ["Native dialog traps focus and closes on Esc.", "Label it with aria-labelledby."], ["PFX-modal", "PFX-modal__head", "PFX-modal__body", "PFX-modal__foot"]),
    _c("navbar", "Navbar", "common",
       "Horizontal navigation between sections of the same area.",
       ["Container", "Links", "Current item"],
       [("Default", '<nav class="PFX-navbar" aria-label="Account"><a href="#" aria-current="page">Overview</a><a href="#">Applications</a><a href="#">Payments</a><a href="#">Settings</a></nav>')],
       ["Use 3 to 7 items."], ["Do not mix links and buttons."],
       ["Mark the current item with aria-current=\"page\"."], ["PFX-navbar"]),
    _c("pagination", "Pagination", "common",
       "Moves between pages of results.",
       ["Previous", "Page numbers", "Next"],
       [("Default", '<nav class="PFX-pagination" aria-label="Pagination"><ul><li><a href="#" aria-label="Previous page"><i data-lucide="chevron-left" class="PFX-icon PFX-flip" aria-hidden="true"></i></a></li><li><a href="#">1</a></li><li><a href="#" aria-current="page">2</a></li><li><a href="#">3</a></li><li><a href="#">&hellip;</a></li><li><a href="#">9</a></li><li><a href="#" aria-label="Next page"><i data-lucide="chevron-right" class="PFX-icon PFX-flip" aria-hidden="true"></i></a></li></ul></nav>')],
       ["Show the first, last and nearby pages."], ["Do not use for fewer than 2 pages."],
       ["Arrows need aria-label.", "Mark the current page with aria-current."], ["PFX-pagination"]),
    _c("popover", "Popover", "common",
       "A small panel with extra information, opened on click.",
       ["Trigger", "Panel", "Title", "Body"],
       [("Default", '<details class="PFX-popover"><summary class="PFX-btn PFX-btn--ghost">What is this?</summary><div class="PFX-popover__panel"><h4>Reference number</h4><p class="PFX-hint">You can find it in the email we sent you.</p></div></details>')],
       ["Keep content short."], ["Do not put form fields in a popover."],
       ["Opens on click, not hover, so it works on touch and keyboard."], ["PFX-popover", "PFX-popover__panel"]),
    _c("progress", "Progress", "common",
       "Shows how far a task or process has moved.",
       ["Track", "Bar", "Label", "Steps (optional)"],
       [("Bar and steps", '<div style="display:grid;gap:1.5rem;max-width:520px"><div><div class="PFX-hint" id="pg-l">Uploading: 60%</div><div class="PFX-progress" role="progressbar" aria-labelledby="pg-l" aria-valuenow="60" aria-valuemin="0" aria-valuemax="100"><span style="width:60%"></span></div></div><ol class="PFX-steps"><li class="is-done">Details</li><li class="is-done">Documents</li><li aria-current="step">Payment</li><li>Review</li></ol></div>')],
       ["Show steps for flows of 3 to 6 stages."], ["Do not show progress for very short tasks."],
       ["Use role=\"progressbar\" with aria-valuenow."], ["PFX-progress", "PFX-steps"]),
    _c("separator", "Separator", "common",
       "A line that divides content groups.",
       ["Line", "Label (optional)"],
       [("Default and text", '<p>Section one</p><hr class="PFX-separator"><p>Section two</p><div class="PFX-separator--text" role="separator">or</div>')],
       ["Use white space first; add a line only when needed."], ["Do not use as decoration."],
       ["Use hr or role=\"separator\"."], ["PFX-separator", "PFX-separator--text"]),
    _c("tabs", "Tabs", "common",
       "Switches between related views in the same space.",
       ["Tab list", "Tabs", "Panels"],
       [("Underline", '<div class="PFX-tabs" data-tabs><div role="tablist" aria-label="Service info"><button role="tab" aria-selected="true">Overview</button><button role="tab" aria-selected="false" tabindex="-1">Requirements</button><button role="tab" aria-selected="false" tabindex="-1">Fees</button></div><div role="tabpanel">What the service is and who it is for.</div><div role="tabpanel" hidden>Documents you need before you start.</div><div role="tabpanel" hidden>The service costs nothing.</div></div>'),
        ("Pills", '<div class="PFX-tabs PFX-tabs--pills" data-tabs><div role="tablist" aria-label="Period"><button role="tab" aria-selected="true">Monthly</button><button role="tab" aria-selected="false" tabindex="-1">Yearly</button></div><div role="tabpanel">Monthly view</div><div role="tabpanel" hidden>Yearly view</div></div>')],
       ["Use short labels.", "Order tabs by importance."], ["Do not use tabs for steps in a process."],
       ["Arrow keys move between tabs. Tab moves into the panel.", "Uses the ARIA tabs pattern."], ["PFX-tabs", "PFX-tabs--pills"]),
    _c("timeline", "Timeline", "common",
       "Shows events in date order.",
       ["Line", "Marker", "Date", "Title", "Text"],
       [("Default", '<ol class="PFX-timeline"><li><time>Mar 2026</time><h4>Application received</h4><p class="PFX-hint">We checked your documents.</p></li><li><time>Apr 2026</time><h4>Under review</h4><p class="PFX-hint">A specialist is reviewing your case.</p></li><li><time>May 2026</time><h4>Decision</h4></li></ol>')],
       ["Newest first for news; oldest first for case history."], ["Do not use for unordered items."],
       ["Use an ordered list and the time element."], ["PFX-timeline"]),
    _c("toast", "Toast", "common",
       "A short message that confirms an action, then disappears.",
       ["Region", "Toast", "Message", "Close"],
       [("Trigger", '<button class="PFX-btn PFX-btn--outline" data-toast="Changes saved">Show toast</button>')],
       ["Use for confirmations only."], ["Do not put errors or links in a toast."],
       ["The region uses role=\"status\" so screen readers announce it.", "Stays at least 5 seconds."], ["PFX-toast-region", "PFX-toast"]),
    _c("tooltip", "Tooltip", "common",
       "A short label shown on hover or focus.",
       ["Trigger", "Tip"],
       [("Default", '<span class="PFX-tooltip"><button class="PFX-btn PFX-btn--icon PFX-btn--outline" aria-describedby="tt1">' + ICON_INFO + '<span class="sr-only">Info</span></button><span role="tooltip" id="tt1">Opens in a new tab</span></span>')],
       ["Use only for short helper text."], ["Do not hide key information in a tooltip."],
       ["Shows on focus as well as hover.", "Linked with aria-describedby."], ["PFX-tooltip"]),
    # ------------------------------------------------ FORMS
    _c("checkbox", "Checkbox", "forms",
       "Lets people pick one or more options.",
       ["Fieldset", "Legend", "Box", "Label", "Hint"],
       [("Group", '<fieldset class="PFX-fieldset"><legend>How should we contact you?</legend><label class="PFX-check"><input type="checkbox" checked> Email</label><label class="PFX-check"><input type="checkbox"> SMS</label><label class="PFX-check"><input type="checkbox" disabled> Post (not available)</label></fieldset>')],
       ["Use when more than one answer is allowed."], ["Do not pre-select consent boxes."],
       ["Group in a fieldset with a legend.", "The label is clickable."], ["PFX-check", "PFX-fieldset"]),
    _c("datepicker", "Datepicker", "forms",
       "Picks a date from a calendar.",
       ["Label", "Hint with format", "Input", "Calendar"],
       [("Default", '<div class="PFX-field"><label class="PFX-label" for="dp1">Date of visit</label><span class="PFX-hint" id="dp1h">For example, 27/03/2026</span><input class="PFX-input" type="date" id="dp1" aria-describedby="dp1h"></div>')],
       ["Use for dates close to today."], ["Do not use for date of birth. Use three fields."],
       ["Typed entry must always work, not only the calendar."], ["PFX-input"]),
    _c("file-upload", "File upload", "forms",
       "Lets people attach documents.",
       ["Drop zone", "Instructions", "File list"],
       [("Default", '<label class="PFX-upload"><input type="file" multiple data-upload><i data-lucide="upload" class="PFX-icon" aria-hidden="true"></i><strong>Choose files</strong> or drag them here<span class="PFX-hint">PDF, JPG or PNG. Max 5 MB each.</span><span class="PFX-hint" data-upload-list></span></label>')],
       ["State file types and size limit."], ["Do not ask for files you can get yourself."],
       ["The native input stays focusable and labelled."], ["PFX-upload"]),
    _c("form-field", "Form field", "forms",
       "The wrapper that holds a label, hint, control and error.",
       ["Label", "Hint", "Control", "Error message"],
       [("Default and error", '<div style="display:grid;gap:1.5rem"><div class="PFX-field"><label class="PFX-label" for="ff1">Full name <span class="req">*</span></label><span class="PFX-hint" id="ff1h">As shown on your ID</span><input class="PFX-input" id="ff1" aria-describedby="ff1h" required></div><div class="PFX-field"><label class="PFX-label" for="ff2">Email address</label><span class="PFX-error-msg" id="ff2e">Enter an email address like name@example.com</span><input class="PFX-input" id="ff2" aria-invalid="true" aria-describedby="ff2e" value="name@"></div></div>')],
       ["Put the error above the input.", "Say how to fix it."], ["Do not use placeholder as the label."],
       ["Link hint and error with aria-describedby.", "Set aria-invalid on error."], ["PFX-field", "PFX-label", "PFX-hint", "PFX-error-msg"]),
    _c("input", "Input", "forms",
       "A single-line text field.",
       ["Label", "Field", "Prefix (optional)"],
       [("States", '<div style="display:grid;gap:1rem"><div class="PFX-field"><label class="PFX-label" for="in1">Default</label><input class="PFX-input" id="in1"></div><div class="PFX-field"><label class="PFX-label" for="in2">Disabled</label><input class="PFX-input" id="in2" disabled value="Not editable"></div><div class="PFX-field"><label class="PFX-label" for="in3">With prefix</label><div class="PFX-input-group"><span class="PFX-addon">https://</span><input class="PFX-input" id="in3"></div></div></div>')],
       ["Size the field to the expected answer."], ["Do not disable copy and paste."],
       ["Use the right type and autocomplete values."], ["PFX-input", "PFX-input-group", "PFX-addon"]),
    _c("label", "Label", "forms",
       "Names a form control.",
       ["Text", "Required marker"],
       [("Default", '<label class="PFX-label" for="lb1">Mobile number <span class="req" aria-hidden="true">*</span></label>')],
       ["Keep labels short and visible."], ["Do not hide labels."],
       ["Always use for/id pairing."], ["PFX-label"]),
    _c("otp", "OTP", "forms",
       "Enters a one-time code, one digit per box.",
       ["Label", "Digit boxes", "Resend link"],
       [("6 digits", '<div class="PFX-field"><span class="PFX-label" id="otpl">Enter the code we sent to your phone</span><div class="PFX-otp" role="group" aria-labelledby="otpl" data-otp>' + "".join(f'<input inputmode="numeric" maxlength="1" aria-label="Digit {i}" autocomplete="one-time-code">' for i in range(1, 7)) + '</div><a class="PFX-link" href="#">Send a new code</a></div>')],
       ["Move focus to the next box after each digit.", "Allow paste of the full code."], ["Do not expire the code in under 2 minutes."],
       ["Each box has its own label.", "Always left to right, also in RTL."], ["PFX-otp"]),
    _c("radio", "Radio", "forms",
       "Lets people pick one option from a list.",
       ["Fieldset", "Legend", "Radios", "Labels"],
       [("Group", '<fieldset class="PFX-fieldset"><legend>Delivery method</legend><label class="PFX-check"><input type="radio" name="rd" checked> Collect in person</label><label class="PFX-check"><input type="radio" name="rd"> Courier (2 to 3 days)</label></fieldset>')],
       ["Use for up to 6 options."], ["Do not use for yes/no when a checkbox fits."],
       ["Arrow keys move between options."], ["PFX-check", "PFX-fieldset"]),
    _c("range", "Range", "forms",
       "Picks a value on a scale.",
       ["Label", "Track", "Thumb", "Value"],
       [("Default", '<div class="PFX-field"><label class="PFX-label" for="rg1">Budget: <output id="rgo">50</output>%</label><input class="PFX-range" type="range" id="rg1" value="50" oninput="rgo.value=this.value"></div>')],
       ["Show the current value."], ["Do not use when an exact number is needed."],
       ["Native input supports arrow keys."], ["PFX-range"]),
    _c("select", "Select", "forms",
       "Picks one option from a long list.",
       ["Label", "Field", "Options"],
       [("Default", '<div class="PFX-field"><label class="PFX-label" for="se1">City</label><select class="PFX-select" id="se1"><option>Choose a city</option><option>City one</option><option>City two</option></select></div>')],
       ["Use for 7 or more options."], ["Do not use for fewer options. Use radios."],
       ["Use the native select."], ["PFX-select"]),
    _c("textarea", "Textarea", "forms",
       "A multi-line text field.",
       ["Label", "Hint", "Field", "Counter"],
       [("Default", '<div class="PFX-field"><label class="PFX-label" for="ta1">Describe the problem</label><span class="PFX-hint" id="ta1h">Up to 500 characters</span><textarea class="PFX-textarea" id="ta1" aria-describedby="ta1h"></textarea></div>')],
       ["Size it to the expected answer."], ["Do not limit length without saying so."],
       ["Announce the character limit in the hint."], ["PFX-textarea"]),
    _c("toggle", "Toggle", "forms",
       "Switches a setting on or off right away.",
       ["Track", "Thumb", "Label"],
       [("Default", '<div style="display:grid;gap:1rem"><label class="PFX-toggle"><input type="checkbox" role="switch" checked> Email notifications</label><label class="PFX-toggle"><input type="checkbox" role="switch"> Dark mode</label></div>')],
       ["Use when the change applies at once."], ["Do not use inside forms that need submit."],
       ["Uses role=\"switch\"."], ["PFX-toggle"]),
    # ------------------------------------------------ APP LAYOUT
    _c("app-bar", "App bar", "app",
       "The top bar of the application: product name, global search, actions and the user menu.",
       ["Product name", "Search (optional)", "Actions", "User menu"],
       [("Default", '<header class="PFX-appbar"><div class="PFX-appbar__title"><i></i>{SHORT}</div><div class="PFX-appbar__search"><label class="sr-only" for="ab-s">Search</label><input class="PFX-input" id="ab-s" type="search" placeholder="Search"></div><div class="PFX-appbar__actions"><button class="PFX-btn PFX-btn--ghost PFX-btn--icon" aria-label="Notifications"><i data-lucide="bell" class="PFX-icon" aria-hidden="true"></i></button><span class="PFX-avatar PFX-avatar--sm">AK</span></div></header>')],
       ["Keep it the same on every screen.", "Put only global actions here."], ["Do not put page actions in the app bar."],
       ["Use the header landmark.", "Icon buttons need aria-label."], ["PFX-appbar", "PFX-appbar__title", "PFX-appbar__search", "PFX-appbar__actions"]),
    _c("side-nav", "Side navigation", "app",
       "The main navigation of the application, grouped by section.",
       ["Container", "Section label", "Item (icon + label + count)", "Current item"],
       [("Expanded", '<nav class="PFX-sidenav" aria-label="Main"><a href="#" aria-current="page"><i data-lucide="layout-dashboard" class="PFX-icon" aria-hidden="true"></i><span>Dashboard</span></a><a href="#"><i data-lucide="list" class="PFX-icon" aria-hidden="true"></i><span>Requests</span><b class="count">12</b></a><h6>Admin</h6><a href="#"><i data-lucide="settings" class="PFX-icon" aria-hidden="true"></i><span>Settings</span></a></nav>'),
        ("Collapsed", '<nav class="PFX-sidenav PFX-sidenav--collapsed" aria-label="Main"><a href="#" aria-current="page" aria-label="Dashboard"><i data-lucide="layout-dashboard" class="PFX-icon" aria-hidden="true"></i><span>Dashboard</span></a><a href="#" aria-label="Requests"><i data-lucide="list" class="PFX-icon" aria-hidden="true"></i><span>Requests</span></a><a href="#" aria-label="Settings"><i data-lucide="settings" class="PFX-icon" aria-hidden="true"></i><span>Settings</span></a></nav>')],
       ["Use 5 to 9 top items.", "Group items under short section labels."], ["Do not nest more than one level."],
       ["Mark the current page with aria-current=\"page\".", "Collapsed items keep an aria-label."], ["PFX-sidenav", "PFX-sidenav--collapsed"]),
    _c("data-table", "Data table", "app",
       "Shows records in rows and columns, with sorting and selection.",
       ["Header row", "Sort button", "Rows", "Selection", "Footer with count and pagination"],
       [("Default", '<div class="PFX-table-wrap"><table class="PFX-table"><thead><tr><th scope="col"><input type="checkbox" aria-label="Select all"></th><th scope="col" aria-sort="ascending"><button>Request</button></th><th scope="col"><button>Owner</button></th><th scope="col">Status</th><th scope="col" class="num"><button>Amount</button></th></tr></thead><tbody><tr aria-selected="true"><td><input type="checkbox" checked aria-label="Select REQ-1024"></td><td>REQ-1024</td><td>Amira K.</td><td><span class="PFX-badge PFX-badge--success">Approved</span></td><td class="num">1,250.00</td></tr><tr><td><input type="checkbox" aria-label="Select REQ-1025"></td><td>REQ-1025</td><td>Omar S.</td><td><span class="PFX-badge PFX-badge--warning">Pending</span></td><td class="num">980.00</td></tr><tr><td><input type="checkbox" aria-label="Select REQ-1026"></td><td>REQ-1026</td><td>Lina H.</td><td><span class="PFX-badge PFX-badge--error">Rejected</span></td><td class="num">40.00</td></tr></tbody></table><div class="PFX-table-foot"><span>1 of 3 selected</span><span>Page 1 of 8</span></div></div>')],
       ["Align numbers to the end.", "Keep the header visible when scrolling.", "Show status with a badge and text."],
       ["Do not use tables for layout.", "Do not hide key columns on small screens. Let the table scroll."],
       ["Use th with scope and aria-sort.", "Every row checkbox has its own label."], ["PFX-table-wrap", "PFX-table", "PFX-table--compact", "PFX-table-foot"]),
    _c("empty-state", "Empty state", "app",
       "Explains why a screen is empty and what to do next.",
       ["Icon", "Title", "Message", "Action"],
       [("Default", '<div class="PFX-empty"><div class="PFX-empty__icon"><i data-lucide="list" class="PFX-icon" aria-hidden="true"></i></div><h3>No requests yet</h3><p>When you create a request, it will show here.</p><button class="PFX-btn">Create request</button></div>')],
       ["Say what is missing and how to fix it."], ["Do not leave a screen blank."],
       ["The action is a real button, reachable by keyboard."], ["PFX-empty", "PFX-empty__icon"]),
    _c("stat-card", "Stat card", "app",
       "Shows one key number on a dashboard.",
       ["Container", "Value", "Label"],
       [("Group", '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:1rem"><div class="PFX-stat"><div class="v">128</div><div class="l">Open requests</div></div><div class="PFX-stat"><div class="v">3.2 days</div><div class="l">Average time</div></div><div class="PFX-stat"><div class="v">97%</div><div class="l">On time</div></div></div>')],
       ["Use a short label.", "Show units."], ["Do not show more than 6 at once."],
       ["Keep value and label in the same element order as they read."], ["PFX-stat"]),
]

GROUPS = [("common", "Common components"), ("forms", "Form components"), ("app", "App layout")]
