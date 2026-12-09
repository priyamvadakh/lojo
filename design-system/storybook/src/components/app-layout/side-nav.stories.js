// Side navigation stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

// lojo brand mark (prototype/assets/lojo-icon.svg)
export const LOGO = '<svg viewBox="0 0 90.71 90.71" aria-hidden="true" focusable="false"><rect fill="#C63C54" width="90.71" height="90.71" rx="15.67"/><path fill="#fff" d="M71.94,36.03c.49-4.95-3.58-9.7-8.34-9.22-.97,0-1.06-.67-1.65-2.13-3.1-6.79-11.63-6.98-16.58-2.33-.68.68-1.06.78-1.94.1-6.11-4.65-14.16-1.75-15.71,5.43-.19.87-.77,1.16-1.94,1.07-5.23-.2-9.69,4.75-8.05,10.08.59,1.85.3,2.23-1.26,3.4-5.52,4.65-4.07,11.54,2.62,15.03,1.46.68,1.65.58,2.04,2.42,1.06,5.43,6.69,11.45,11.05,11.64,2.33.19,3.79-1.46,5.24-3.78,2.52-3.98,6.11-5.24,9.7-3.2,5.72,3.39,10.37,1.16,11.73-3.88.2-.97.39-1.07,1.17-.58,5.13,3.68,11.15.29,11.92-5.53.2-1.84-.48-2.81,1.07-3.78,5.92-3.49,6.21-9.22.58-13.09C72.33,36.8,71.85,36.61,71.94,36.03Z"/><path fill="#C63C54" d="M61.65,45.32c-.03-.77.61-1.4,1.11-1.54s1.46.15,1.69,1.01c.67,3.1-1.33,6.17-4.38,7.25-2.8,1-5.89-.19-7.6-2.57-.25-.34-.31-.47-.44-.99-.17-1.18.66-1.69.89-1.81s.97-.48,1.75.72c.94,1.69,2.72,2.39,4.45,1.8C60.71,48.65,61.71,47.07,61.65,45.32Z"/></svg>';

const ITEMS = [
  ['house', 'Dashboard'],
  ['refresh-ccw-dot', 'My loop'],
  ['book-open', 'Sources'],
  ['inbox', 'Inbox · Review', 'review'],
  ['target', 'Insights'],
  ['network', 'Distribute'],
  ['chart-column-big', 'Knowledge'],
  ['route', 'SOPs'],
  ['chart-no-axes-column', 'Activity'],
];

const icon = (n, cls = 'lojo-icon') => `<i data-lucide="${n}" class="${cls}" aria-hidden="true"></i>`;

export const sidenav = ({ collapsed = false, dark = false, active = 'Dashboard', review = 11, hot = false, bell = 8 } = {}) => {
  const nav = ITEMS.map(([ic, label, key]) => {
    const cur = label === active ? ' aria-current="page"' : '';
    const count = key === 'review' && review ? `<span class="lojo-sidenav__count${hot ? ' lojo-sidenav__count--hot' : ''}">${review}<span class="sr-only"> to review</span></span>` : '';
    return `    <a class="lojo-sidenav__item" href="#"${cur}>${icon(ic)}<span class="lojo-sidenav__label">${label}</span>${count}</a>`;
  }).join('\n');
  const mods = (collapsed ? ' lojo-sidenav--collapsed' : '') + (dark ? ' lojo-sidenav--dark' : '');
  return `<aside class="lojo-sidenav${mods}" aria-label="Main navigation">
  <div class="lojo-sidenav__top">
    <a class="lojo-sidenav__brand" href="#" aria-label="lojo home">${LOGO}<b>lojo<i>.</i></b></a>
    <button class="lojo-sidenav__icon-btn lojo-sidenav__bell" type="button" aria-label="Notifications${bell ? `, ${bell} unread` : ''}" aria-haspopup="dialog" aria-expanded="false">${icon('bell')}${bell ? `<em class="lojo-sidenav__badge" aria-hidden="true">${bell}</em>` : ''}</button>
    <button class="lojo-sidenav__icon-btn lojo-sidenav__collapse" type="button" aria-label="${collapsed ? 'Expand sidebar' : 'Collapse sidebar'}" aria-expanded="${!collapsed}">${icon('panel-left')}</button>
  </div>
  <button class="lojo-sidenav__account" type="button" aria-haspopup="dialog" aria-expanded="false"><span class="lojo-sidenav__org" aria-hidden="true">O</span><span class="lojo-sidenav__who"><b>Oslo</b><span>Oslo · 2 workspaces</span></span>${icon('chevrons-up-down', 'lojo-icon lojo-sidenav__chev')}</button>
  <hr class="lojo-sidenav__rule">
  <nav class="lojo-sidenav__nav" aria-label="Main">
${nav}
  </nav>
  <div class="lojo-sidenav__foot">
    <hr class="lojo-sidenav__rule">
    <button class="lojo-sidenav__account" type="button" aria-haspopup="menu" aria-expanded="false"><span class="lojo-sidenav__avatar" aria-hidden="true">E</span><span class="lojo-sidenav__who"><b>Eric Ouisse</b><span>Admin</span></span>${icon('chevrons-up-down', 'lojo-icon lojo-sidenav__chev')}</button>
  </div>
</aside>`;
};

// Clicking the collapse button toggles the rail, as in the prototype.
const bindToggle = () => {
  document.querySelectorAll('.lojo-sidenav__collapse').forEach((b) => {
    if (b.dataset.bound) return;
    b.dataset.bound = '1';
    b.addEventListener('click', () => {
      const side = b.closest('.lojo-sidenav');
      const collapsed = side.classList.toggle('lojo-sidenav--collapsed');
      b.setAttribute('aria-expanded', String(!collapsed));
      b.setAttribute('aria-label', collapsed ? 'Expand sidebar' : 'Collapse sidebar');
    });
  });
};

const frame = (html, bg = 'var(--surface-muted)') => `<div style="display:flex;min-height:100vh;background:${bg}">${html}</div>`;

export default {
  title: "Components/App layout/Side navigation",
  tags: ['autodocs'],
  excludeStories: ['sidenav', 'LOGO'],
  parameters: { layout: 'fullscreen', docs: { description: { component: "The lojo sidebar: the only navigation on desktop. It sits on the light grey page canvas; the page content sits beside it in a white panel. By default it is a 60px icon rail (collapsed). The collapse button opens it to 240px with labels. On phones it becomes a drawer opened from the App bar.\n\n**Anatomy**\n\n1. Top row: lojo logo, notifications bell with unread count, collapse button\n2. Workspace button: org avatar, workspace name, company and number of workspaces (opens the Workspace switcher)\n3. Divider\n4. Nav items: icon + label (+ count). The current page has a grey background\n5. Footer: user button with avatar, name and role (opens the User menu)\n\n**Do**\n\n- Keep the nine items in this order: Dashboard, My loop, Sources, Inbox · Review, Insights, Distribute, Knowledge, SOPs, Activity.\n- Show a count only where there is work waiting (Inbox · Review).\n- Use the collapsed rail by default so content has room.\n\n**Don't**\n\n- Do not add a desktop top bar: the sidebar is the only navigation.\n- Do not nest items or add section labels.\n- Do not use colour alone for the current page: it also has aria-current.\n\n**Accessibility**\n\n- `aside` with aria-label, `nav` inside it.\n- The current page has aria-current=\"page\".\n- When collapsed, labels stay in the accessibility tree and show as a tooltip on hover and keyboard focus.\n- The collapse button has aria-expanded and a label that says what it will do.\n- The bell's label includes the unread count; the badge itself is hidden from screen readers.\n- Items are 40px tall; icon buttons 32–36px.\n\n**Classes**: `lojo-sidenav`, `lojo-sidenav--collapsed`, `lojo-sidenav--dark`, `lojo-sidenav__top`, `lojo-sidenav__brand`, `lojo-sidenav__icon-btn`, `lojo-sidenav__bell`, `lojo-sidenav__badge`, `lojo-sidenav__collapse`, `lojo-sidenav__account`, `lojo-sidenav__org`, `lojo-sidenav__avatar`, `lojo-sidenav__who`, `lojo-sidenav__chev`, `lojo-sidenav__rule`, `lojo-sidenav__nav`, `lojo-sidenav__item`, `lojo-sidenav__label`, `lojo-sidenav__count`, `lojo-sidenav__count--hot`, `lojo-sidenav__foot`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => { init(); bindToggle(); }); return html; }],
};

export const Collapsed = {
  name: "Collapsed (default)",
  render: () => frame(sidenav({ collapsed: true })),
};

export const Expanded = {
  name: "Expanded",
  render: () => frame(sidenav()),
};

export const CountsAndActive = {
  name: "With counts and active states",
  render: () => frame(`${sidenav({ active: 'Inbox · Review', review: 11, hot: true, bell: 3 })}<div style="width:24px"></div>${sidenav({ active: 'Knowledge', review: 4, bell: 0 })}`),
};

export const Dark = {
  name: "Dark mode",
  render: () => `<div data-theme="dark" style="display:flex;gap:24px;min-height:100vh;background:var(--sidenav-dark-bg)">${sidenav({ collapsed: true, dark: true })}${sidenav({ dark: true })}</div>`,
};

export const InAppShell = {
  name: "In the app shell",
  render: () => `<div style="display:flex;min-height:100vh;background:var(--surface-muted)">${sidenav({ collapsed: true })}<main style="flex:1;margin:12px 12px 12px 0;background:var(--surface);border:1px solid var(--border);border-radius:var(--radius-lg);padding:20px 24px"><h1 style="margin:0;font:700 1.25rem var(--font-heading)">Dashboard</h1></main></div>`,
};

