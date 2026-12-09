// App bar stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';
import { LOGO, sidenav } from './side-nav.stories.js';

const bar = (open = false) => `<header class="lojo-appbar">
  <button class="lojo-appbar__menu" type="button" aria-label="Open menu" aria-expanded="${open}" aria-controls="ab-drawer"><i data-lucide="menu" class="lojo-icon" aria-hidden="true"></i></button>
  <a class="lojo-appbar__brand" href="#" aria-label="lojo home">${LOGO}<b>lojo<i>.</i></b></a>
</header>`;

const phone = (html) => `<div style="width:390px;height:680px;border:1px solid var(--border);border-radius:var(--radius-lg);overflow:hidden">${html}</div>`;

export default {
  title: "Components/App layout/App bar",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "The top bar on phones (up to 760px wide): a menu button and the lojo logo. The menu button opens the Side navigation as a drawer over a scrim.\n\nOn desktop there is no top bar: the Side navigation is the only navigation, and page titles and actions live in each page's own header.\n\n**Anatomy**\n\n1. Bar (60px, white, bottom border)\n2. Menu button\n3. lojo logo (links home)\n4. Actions (optional, end side)\n5. Drawer: the expanded Side navigation, 272px, with a close button beside it\n6. Scrim\n\n**Do**\n\n- Show the bar only on small screens.\n- Keep the bar to the menu and the logo.\n\n**Don't**\n\n- Do not show it on desktop next to the sidebar.\n- Do not put page actions in the bar.\n\n**Accessibility**\n\n- Use the `header` landmark.\n- The menu button has aria-expanded and aria-controls pointing to the drawer.\n- When the drawer is open, move focus into it, close it with Escape or the close button, and return focus to the menu button.\n- Tapping the scrim closes the drawer.\n\n**Classes**: `lojo-appbar`, `lojo-appbar__menu`, `lojo-appbar__brand`, `lojo-appbar__actions`, `lojo-appbar-shell`, `lojo-appbar__scrim`, `lojo-appbar__drawer`, `lojo-appbar__close`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const Default = {
  name: "Default (phone)",
  render: () => phone(`<div class="lojo-appbar-shell" style="height:100%">${bar()}</div>`),
};

export const MenuOpen = {
  name: "Menu open",
  render: () => phone(`<div class="lojo-appbar-shell" style="height:100%">
${bar(true)}
<div class="lojo-appbar__scrim"></div>
<div class="lojo-appbar__drawer" id="ab-drawer">${sidenav({ bell: 8 })}</div>
<button class="lojo-appbar__menu lojo-appbar__close" type="button" aria-label="Close menu"><i data-lucide="x" class="lojo-icon" aria-hidden="true"></i></button>
</div>`),
};

