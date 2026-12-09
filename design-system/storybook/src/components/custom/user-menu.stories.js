// User menu stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

const ic = (n, c = '') => `<i data-lucide="${n}" class="lojo-icon${c}" aria-hidden="true"></i>`;

const menu = (dark = false) => `<div class="lojo-usermenu" role="menu" aria-label="Eric Ouisse">
  <div class="lojo-usermenu__h">eric@oslo.com</div>
  <a class="lojo-usermenu__row" href="#" role="menuitem">Your profile</a>
  <a class="lojo-usermenu__row" href="#" role="menuitem">Settings</a>
  <div class="lojo-usermenu__row lojo-usermenu__row--theme"><span id="um-dark">Dark mode</span><button class="lojo-usermenu__toggle" type="button" role="menuitemcheckbox" aria-checked="${dark}" aria-labelledby="um-dark">${ic('sun', ' lojo-usermenu__sun')}${ic('moon', ' lojo-usermenu__moon')}</button></div>
  <a class="lojo-usermenu__row" href="#" role="menuitem">Sign out</a>
</div>`;

const bindToggle = () => document.querySelectorAll('.lojo-usermenu__toggle').forEach((b) => {
  if (b.dataset.bound) return;
  b.dataset.bound = '1';
  b.addEventListener('click', () => b.setAttribute('aria-checked', String(b.getAttribute('aria-checked') !== 'true')));
});

export default {
  title: "Components/Custom/User menu",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "Your account and the theme. Opens upwards from the user button at the foot of the Side navigation.\n\n**Anatomy**\n\n1. Email (header)\n2. Your profile\n3. Settings\n4. Dark mode row with the theme switch (sun / moon)\n5. Sign out\n\n**Do**\n\n- Keep it short: account items only.\n- Put Sign out last.\n\n**Don't**\n\n- Do not put workspace or page actions here.\n\n**Accessibility**\n\n- role=\"menu\" with menuitem rows; arrow keys move between items, Escape closes and returns focus to the user button.\n- The theme switch is a menuitemcheckbox with aria-checked, labelled \"Dark mode\". The sun and moon icons are decorative.\n- Rows are 32px tall with no gap smaller than 24px targets allow.\n\n**Classes**: `lojo-usermenu`, `lojo-usermenu__h`, `lojo-usermenu__row`, `lojo-usermenu__row--theme`, `lojo-usermenu__toggle`, `lojo-usermenu__sun`, `lojo-usermenu__moon`, `lojo-usermenu__sep`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => { init(); bindToggle(); }); return html; }],
};

export const Default = { name: "Default", render: () => menu() };
export const DarkOn = { name: "Dark mode on", render: () => menu(true) };
