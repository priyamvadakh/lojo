// Blocks: whole lojo pages built only from the components in this Storybook.
// Rebuilt from the prototype pages (dashboard, users, settings, login/auth, inbox). Edit freely: never overwritten.
// Page-level layout (frame, shell panel, page header, dashboard grid, auth page) lives in styles/components/blocks.css.
import { init } from '../../.storybook/interactions.js';
import { sidenav, LOGO } from '../components/app-layout/side-nav.stories.js';
import { InboxList } from '../components/custom/draft-list.stories.js';
import { Launcher } from '../components/custom/ask-panel.stories.js';

const I = (n, x = '') => `<i data-lucide="${n}" class="lojo-icon${x}" aria-hidden="true"></i>`;
const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

// the Ask lojo launcher, taken from the Ask lojo panel story so it stays in sync
const FAB = Launcher.render().match(/<button class="lojo-fab[\s\S]*?<\/button>/)[0].replace(" is-hint", "");

// Every block: the page, then its markup in a copyable code block.
const show = (html, { frame = true } = {}) => `${frame ? `<div class="lojo-frame">${html}</div>` : html}
<pre class="code"><button class="copy" type="button">Copy</button><code>${esc(html)}</code></pre>`;

// Shell: collapsed icon rail + white page panel + Ask lojo launcher.
const shell = (page, { collapsed = true, active = 'Dashboard', fab = true } = {}) => `<div class="lojo-shell">
${sidenav({ collapsed, active })}
<main class="lojo-shell__page" id="main">
${page}
</main>
${fab ? FAB : ''}
</div>`;

const tool = (icon, label, tip = label) => `<button class="lojo-stools__b" type="button" aria-label="${label}" data-tip="${tip}">${I(icon)}</button>`;
const TIP = (text) => tool('lightbulb', `About this page: ${text}`, text);

/* 1. App shell ------------------------------------------------------------ */
const SOURCES_PAGE = `<header class="lojo-phead">
  <h1>Sources</h1>
  <div class="lojo-stools">
    ${TIP('Documents lojo reads to write answers.')}
    ${tool('list-filter', 'Filter')}
    ${tool('search', 'Search', 'Search  /')}
  </div>
  <div class="lojo-phead__end"><button class="lojo-btn" type="button">${I('plus')}Add source</button></div>
</header>
<div class="lojo-shell__body">
  <div class="lojo-empty">
    <div class="lojo-empty__icon">${I('folder-open')}</div>
    <h2 class="lojo-empty__title">Page content</h2>
    <p>Each page renders here, under its own header.</p>
  </div>
</div>`;

/* 2. Dashboard ------------------------------------------------------------ */
const tile = (lbl, val, sub, end) => `<a class="lojo-stat" href="#">
        <div class="lojo-stat__hd"><span class="lojo-stat__lbl">${lbl}</span>${end}</div>
        <div class="lojo-stat__bd"><span class="lojo-stat__val">${val}</span><p class="lojo-stat__sub">${sub}</p></div>
      </a>`;
const GO = `<span class="lojo-stat__go">${I('arrow-right')}</span>`;
const DASHBOARD_PAGE = `<header class="lojo-hello">
  <div>
    <h1>Good evening, Eric <span aria-hidden="true">👋</span></h1>
    <p>Wednesday 9 December</p>
  </div>
  <button class="lojo-loopmini" type="button" aria-label="Open the loop. Step 3 of 5, Human validation: 11 drafts waiting. 7 approved.">
    <svg viewBox="0 0 52 52" aria-hidden="true"><circle class="lojo-loopmini__track" cx="26" cy="26" r="21"/><circle class="lojo-loopmini__arc" cx="26" cy="26" r="21" stroke-dasharray="79.2 132" transform="rotate(-90 26 26)"/><text x="26" y="30.5" text-anchor="middle">3/5</text></svg>
    <span><b>Human validation</b><small>11 drafts waiting</small></span>
    <span class="lojo-loopmini__sep" aria-hidden="true"></span>
    <span class="lojo-loopmini__k"><small>Approved</small><b>7</b></span>
  </button>
</header>
<div class="lojo-shell__body lojo-shell__body--flush">
  <div class="lojo-dash">
    <section class="lojo-card lojo-card--section lojo-card--muted lojo-next" aria-labelledby="next-h">
      <div class="lojo-card">
        <p class="lojo-next__label">Up next</p>
        <h2 id="next-h">Review <em>11</em> drafts</h2>
        <p>Approve, edit, or reject with a reason; a rejected draft is written again up to twice.</p>
        <a class="lojo-btn lojo-btn--go" href="#">Start reviewing${I('arrow-right', ' lojo-flip')}</a>
      </div>
      <div class="lojo-card">
        <h3>Also waiting on you</h3>
        <ul class="lojo-also">
          <li><a href="#"><span class="lojo-also__ic lojo-also__ic--bad">${I('triangle-alert')}</span><span><b>3 questions need a human answer</b><span>No source, or sent to a person</span></span>${I('arrow-right', ' lojo-flip')}</a></li>
          <li><a href="#"><span class="lojo-also__ic lojo-also__ic--info">${I('circle-help')}</span><span><b>1 draft could not be written</b><span>Try it again in Build</span></span>${I('arrow-right', ' lojo-flip')}</a></li>
        </ul>
      </div>
    </section>
    <section class="lojo-card lojo-card--section lojo-card--muted" aria-labelledby="today-h">
      <div class="lojo-card__eyebrow"><h2 id="today-h">Your knowledge today</h2><span>· What Oslo has in lojo right now</span></div>
      <div class="lojo-stats">
      ${tile('Review progress', '39%', '7 of 18 decided · 7 approved', GO)}
      ${tile('Sources', '5', 'connected · 680 passages', GO)}
      ${tile('Insights', '25', '22 found · 3 from you', '<span class="lojo-badge lojo-badge--rose lojo-stat__pill">Need your call</span>')}
      ${tile('Gaps', '5', 'Referred to, never explained', '<span class="lojo-badge lojo-badge--amber lojo-stat__pill">Needs input</span>')}
      </div>
      <div class="lojo-checks">
        <span class="lojo-checks__ok">${I('check')}Every draft shows its sources</span>
        <span class="lojo-checks__ok">${I('check')}2 rejected drafts rewritten once</span>
        <span>Approval rate 100% · 7 decided (too early to judge)</span>
        <span>Processing $18.40 · $1.84 per document</span>
        <a href="#">See readout →</a>
      </div>
    </section>
  </div>
</div>`;

/* 3. List page (Users) ---------------------------------------------------- */
const PEOPLE = [
  ['B', 'amber', 'Bob Builder', 'bob@lojo.ai', 'muted', 'Disabled', 'Jakob Strand', '3 Sep', 'Enable'],
  ['J', 'green', 'Jakob Strand', 'jakob@lojo.ai', 'ok', 'Active', 'Sadaf Farman', '14 Aug', 'Disable'],
  ['M', 'amber', 'Mina Aas', 'mina@lojo.ai', 'amber', 'Not signed in yet', 'Sadaf Farman', '28 Nov', 'Disable'],
  ['S', 'rose', 'Sadaf Farman', 'sadaf@lojo.ai', 'ok', 'Active', 'Named at deploy', '1 Jul', 'Disable', true],
];
const userRow = ([i, tone, name, mail, st, state, by, when, act, me]) => `          <tr>
            <td><span class="lojo-person"><span class="lojo-avatar lojo-avatar--sm lojo-avatar--${tone}" aria-hidden="true">${i}</span><span><span class="lojo-person__name">${name}${me ? ' <span class="lojo-you">(you)</span>' : ''}</span><span class="lojo-person__sub">${mail}</span></span></span></td>
            <td><span class="lojo-badge lojo-badge--cell lojo-badge--${st}">${state}</span></td>
            <td>${by}<small>${when}</small></td>
            <td class="lojo-table__act"><button class="lojo-btn lojo-btn--sm ${act === 'Enable' ? 'lojo-btn--secondary' : 'lojo-btn--ghost'}" type="button" aria-label="${act} ${name}">${act}</button></td>
          </tr>`;
const userTable = (rows) => `<div class="lojo-table-wrap">
      <table class="lojo-table">
        <thead><tr><th scope="col">User</th><th scope="col">State</th><th scope="col">Added</th><th scope="col"><span class="sr-only">Actions</span></th></tr></thead>
        <tbody>
${rows.map(userRow).join('\n')}
        </tbody>
      </table>
    </div>`;
const UTABS = [
  ['layout-grid', 'All', () => true],
  ['circle-check', 'Active', (p) => p[5] === 'Active'],
  ['mail', 'Not signed in yet', (p) => p[5] === 'Not signed in yet'],
  ['ban', 'Disabled', (p) => p[5] === 'Disabled'],
];
const USERS_PAGE = `<header class="lojo-phead">
  <h1>Users</h1>
  <div class="lojo-stools">
    ${TIP('People who can sign in to this workspace.')}
    ${tool('list-filter', 'Filter')}
    ${tool('search', 'Search', 'Search  /')}
  </div>
  <div class="lojo-phead__end"><button class="lojo-btn" type="button">${I('plus')}Add user</button></div>
</header>
<div class="lojo-tabs lojo-tabs--pills lojo-ptabs" data-tabs>
  <div class="lojo-pbar">
    <div role="tablist" aria-label="Users">
${UTABS.map(([ic, l, f], k) => `      <button role="tab" id="ut${k}" aria-controls="up${k}" aria-selected="${k === 0}"${k ? ' tabindex="-1"' : ''}>${I(ic)}${l} <span class="lojo-tabs__n">${PEOPLE.filter(f).length}</span></button>`).join('\n')}
    </div>
  </div>
${UTABS.map(([, , f], k) => `  <div role="tabpanel" id="up${k}" aria-labelledby="ut${k}" class="lojo-shell__body"${k ? ' hidden' : ''}>
    ${userTable(PEOPLE.filter(f))}
  </div>`).join('\n')}
</div>`;

/* 4. Settings ------------------------------------------------------------- */
const STABS = ['Profile', 'Keyboard shortcuts', 'Who uses this knowledge?', 'Priority', 'Translations', 'Tags'];
const PROFILE = `<section class="lojo-card lojo-settings" aria-labelledby="pf-h">
      <div class="lojo-card__head"><h2 id="pf-h">Profile</h2></div>
      <form class="lojo-card__body" onsubmit="return false">
        <p>How you appear to your team, and on answers you approve.</p>
        <div class="lojo-photo">
          <span class="lojo-avatar lojo-avatar--rose" role="img" aria-label="Eric Ouisse">E</span>
          <button class="lojo-btn lojo-btn--secondary lojo-btn--sm" type="button">Change photo</button>
        </div>
        <div class="lojo-form-grid">
          <div class="lojo-field"><label class="lojo-label" for="pf-n">Name</label><input class="lojo-input" id="pf-n" autocomplete="name" value="Eric Ouisse"></div>
          <div class="lojo-field"><label class="lojo-label" for="pf-e">Work email</label><input class="lojo-input" id="pf-e" type="email" value="eric@oslo.com" readonly aria-describedby="pf-eh"><span class="lojo-hint" id="pf-eh">Managed by Oslo · you sign in with Google</span></div>
          <div class="lojo-field is-wide"><label class="lojo-label" for="pf-p">Position</label><input class="lojo-input" id="pf-p" autocomplete="organization-title" value="Head of Support Operations"></div>
          <div class="lojo-field is-wide"><label class="lojo-label" for="pf-d">Description</label><textarea class="lojo-textarea" id="pf-d" rows="3">Owns the lojo rollout and approves answers.</textarea></div>
        </div>
        <div class="lojo-preview" role="group" aria-label="Preview">
          <p>Shown on answers you approve</p>
          <p><b>${I('check')} Approved by Eric Ouisse, Head of Support Operations · 9 Dec</b></p>
        </div>
        <div><button class="lojo-btn" type="submit">Save</button></div>
      </form>
    </section>`;
const SETTINGS_PAGE = `<header class="lojo-phead lojo-phead--plain">
  <h1>Settings</h1>
  <div class="lojo-stools">${TIP('How you appear to your team.')}</div>
</header>
<div class="lojo-tabs lojo-ptabs" data-tabs>
  <div class="lojo-pbar lojo-pbar--center">
    <div role="tablist" aria-label="Settings">
${STABS.map((l, k) => `      <button role="tab" id="st${k}" aria-controls="sp${k}" aria-selected="${k === 0}"${k ? ' tabindex="-1"' : ''}>${l}</button>`).join('\n')}
    </div>
  </div>
${STABS.map((l, k) => `  <div role="tabpanel" id="sp${k}" aria-labelledby="st${k}" class="lojo-shell__body"${k ? ' hidden' : ''}>
    ${k ? `<section class="lojo-card lojo-settings"><div class="lojo-card__head"><h2>${l}</h2></div><div class="lojo-card__body"><p>${l} settings go here.</p></div></section>` : PROFILE}
  </div>`).join('\n')}
</div>`;

/* 5. Sign in / Reset password ---------------------------------------------- */
const GOOGLE = '<svg viewBox="0 0 48 48" aria-hidden="true"><path fill="#FFC107" d="M43.6 20.5H42V20H24v8h11.3C33.7 32.7 29.2 36 24 36c-6.6 0-12-5.4-12-12s5.4-12 12-12c3.1 0 5.8 1.2 7.9 3.1l5.7-5.7C34 6.1 29.3 4 24 4 12.9 4 4 12.9 4 24s8.9 20 20 20 20-8.9 20-20c0-1.3-.1-2.4-.4-3.5z"/><path fill="#FF3D00" d="M6.3 14.7l6.6 4.8C14.7 15.1 19 12 24 12c3.1 0 5.8 1.2 7.9 3.1l5.7-5.7C34 6.1 29.3 4 24 4 16.3 4 9.7 8.3 6.3 14.7z"/><path fill="#4CAF50" d="M24 44c5.2 0 9.9-2 13.4-5.2l-6.2-5.2C29.2 35.1 26.7 36 24 36c-5.2 0-9.6-3.3-11.3-7.9l-6.5 5C9.5 39.6 16.2 44 24 44z"/><path fill="#1976D2" d="M43.6 20.5H42V20H24v8h11.3c-.8 2.2-2.2 4.2-4.1 5.6l6.2 5.2C37 39.2 44 34 44 24c0-1.3-.1-2.4-.4-3.5z"/></svg>';
const MICROSOFT = '<svg viewBox="0 0 21 21" aria-hidden="true"><rect x="1" y="1" width="9" height="9" fill="#F25022"/><rect x="11" y="1" width="9" height="9" fill="#7FBA00"/><rect x="1" y="11" width="9" height="9" fill="#00A4EF"/><rect x="11" y="11" width="9" height="9" fill="#FFB900"/></svg>';
const auth = (card) => `<div class="lojo-auth">
  <header class="lojo-auth__top"><a class="lojo-auth__logo" href="#" aria-label="lojo home">${LOGO}<span aria-hidden="true">lojo<i>.</i></span></a></header>
  <main class="lojo-auth__main" id="main">
    <section class="lojo-card lojo-auth__card" aria-labelledby="auth-h">
${card}
    </section>
  </main>
  <footer><p class="lojo-auth__legal">By logging in, you acknowledge that you have read and understood, and agree to lojo’s <a href="#">Terms &amp; Conditions</a> &amp; <a href="#">Privacy Policy</a>.</p></footer>
</div>`;
const SIGN_IN = auth(`      <h1 id="auth-h">Sign in to lojo</h1>
      <p>Use your work account to continue.</p>
      <div class="lojo-auth__ssos">
        <button class="lojo-btn lojo-btn--secondary lojo-btn--block lojo-auth__sso" type="button">${GOOGLE}Google</button>
        <button class="lojo-btn lojo-btn--secondary lojo-btn--block lojo-auth__sso" type="button">${MICROSOFT}Microsoft</button>
      </div>
      <div class="lojo-auth__or">or</div>
      <form onsubmit="return false" novalidate>
        <div class="lojo-field"><label class="lojo-label" for="si-e">Work email</label><input class="lojo-input" id="si-e" type="email" autocomplete="email" placeholder="eric@oslo.com"></div>
        <div class="lojo-field">
          <div class="lojo-auth__row"><label class="lojo-label" for="si-p">Password</label><a href="#">Forgot password?</a></div>
          <input class="lojo-input" id="si-p" type="password" autocomplete="current-password">
        </div>
        <button class="lojo-btn lojo-btn--block" type="submit">Sign in</button>
      </form>
      <p class="lojo-auth__switch">New to lojo? <a href="#">Create a workspace</a></p>`);
const RESET = auth(`      <div class="lojo-auth__ic">${I('key-round')}</div>
      <h1 id="auth-h">Reset your password</h1>
      <p>Enter your work email and we’ll send you a link to set a new password.</p>
      <form onsubmit="return false" novalidate>
        <div class="lojo-field"><label class="lojo-label" for="rp-e">Work email</label><input class="lojo-input" id="rp-e" type="email" autocomplete="email" placeholder="eric@oslo.com"></div>
        <button class="lojo-btn lojo-btn--block" type="submit">Send reset link</button>
      </form>
      <a class="lojo-auth__back" href="#">← Back to sign in</a>`);

/* 6. Inbox ---------------------------------------------------------------- */
const INBOX_PAGE = `<div class="lojo-split">
  <section class="lojo-split__list" aria-labelledby="ib-h">
    <header class="lojo-phead">
      <h1 id="ib-h">Inbox</h1>
      <div class="lojo-phead__end">
        <button class="lojo-fbtn" type="button" aria-haspopup="true" aria-expanded="false" aria-label="Filter">${I('list-filter')}</button>
        <button class="lojo-fbtn" type="button" aria-label="Add a question">${I('plus')}</button>
      </div>
    </header>
    <div class="lojo-split__scroll">
${InboxList.render()}
    </div>
  </section>
  <section class="lojo-split__detail" aria-label="Draft">
    <div class="lojo-empty">
      <div class="lojo-empty__icon">${I('inbox')}</div>
      <h2 class="lojo-empty__title">Pick a draft to review</h2>
      <p>Approve it, edit it, or reject it with a reason.</p>
    </div>
  </section>
</div>`;

/* 7. Confirm dialog ------------------------------------------------------- */
const CONFIRM = `<div class="lojo-scrim">
  <div class="lojo-modal" style="position:static;display:block" role="dialog" aria-modal="true" aria-labelledby="cd-t" aria-describedby="cd-d">
    <div class="lojo-modal__head"><h2 id="cd-t">Delete workspace Oslo Support?</h2><button class="lojo-close" type="button" aria-label="Close">${I('x')}</button></div>
    <div class="lojo-modal__body">
      <p id="cd-d">Its sources, drafts and approved answers are deleted. People in it can no longer sign in to it.</p>
      <div class="lojo-modal__warn">${I('triangle-alert')}<span>This can’t be undone.</span></div>
    </div>
    <div class="lojo-modal__foot"><button class="lojo-btn lojo-btn--secondary" type="button">Cancel</button><button class="lojo-btn lojo-btn--danger-solid" type="button">Delete workspace</button></div>
  </div>
</div>`;

// Copy buttons on the code blocks.
const bindCopy = () => document.querySelectorAll('.code .copy').forEach((b) => {
  if (b.dataset.bound) return;
  b.dataset.bound = '1';
  b.addEventListener('click', () => {
    navigator.clipboard?.writeText(b.nextElementSibling.textContent);
    b.textContent = 'Copied';
    setTimeout(() => { b.textContent = 'Copy'; }, 1500);
  });
});

export default {
  title: 'Blocks',
  parameters: { layout: 'padded' },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => { init(); bindCopy(); }); return html; }],
};

export const AppShell = {
  name: 'App shell',
  render: () => show(shell(SOURCES_PAGE, { active: 'Sources' })),
};

export const AppShellExpanded = {
  name: 'App shell, expanded',
  render: () => show(shell(SOURCES_PAGE, { active: 'Sources', collapsed: false })),
};

export const Dashboard = {
  name: 'Dashboard',
  render: () => show(shell(DASHBOARD_PAGE)),
};

export const ListPage = {
  name: 'List page (Users)',
  render: () => show(shell(USERS_PAGE, { active: '' })),
};

export const Settings = {
  name: 'Settings',
  render: () => show(shell(SETTINGS_PAGE, { active: '' })),
};

export const Inbox = {
  name: 'Inbox',
  render: () => show(shell(INBOX_PAGE, { active: 'Inbox · Review' })),
};

export const SignIn = {
  name: 'Sign in',
  render: () => show(SIGN_IN),
};

export const ResetPassword = {
  name: 'Reset password',
  render: () => show(RESET),
};

export const ConfirmDialog = {
  name: 'Confirm dialog',
  render: () => show(CONFIRM, { frame: false }),
};
