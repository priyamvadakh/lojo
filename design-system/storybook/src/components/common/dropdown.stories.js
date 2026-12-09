// Dropdown stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

const I = (n) => `<i data-lucide="${n}" class="lojo-icon" aria-hidden="true"></i>`;

export default {
  title: "Components/Common/Dropdown",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "A button that opens a short list of actions or links.\n\n**Anatomy**\n\n1. Trigger button\n2. Menu panel (white, 14px radius, deep soft shadow)\n3. Header (optional, muted)\n4. Rows (icon + label)\n5. Separator\n\n**Do**\n\n- Keep to 7 rows or fewer.\n- Put the destructive row last, after a separator.\n\n**Don't**\n\n- Do not hide the main action in a dropdown.\n\n**Accessibility**\n\n- Esc closes the menu. Tab moves through rows.\n- Rows are 40px tall.\n\n**Classes**: `lojo-dropdown`, `lojo-dropdown__menu`, `lojo-dropdown__menu--end`, `lojo-dropdown__menu--up`, `lojo-dropdown__h`, `lojo-dropdown__sep`, `is-danger`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

const DEMO = `<div style="min-height:300px">
<details class="lojo-dropdown" open>
  <summary class="lojo-btn lojo-btn--secondary">Source actions ${I('chevron-down')}</summary>
  <ul class="lojo-dropdown__menu">
    <li class="lojo-dropdown__h">Billing FAQ</li>
    <li><button>${I('refresh-cw')}Sync now</button></li>
    <li><a href="#">${I('pencil')}Rename</a></li>
    <li><button>${I('download')}Download</button></li>
    <li class="lojo-dropdown__sep" role="separator"></li>
    <li><button class="is-danger">${I('trash-2')}Delete source</button></li>
  </ul>
</details>
</div>`;

export const Default = {
  name: "Default",
  render: () => DEMO,
};

export const Profile = {
  name: "Profile menu",
  render: () => `<div style="min-height:280px">
<details class="lojo-dropdown" open>
  <summary class="lojo-btn lojo-btn--ghost"><span class="lojo-avatar lojo-avatar--sm lojo-avatar--rose" aria-hidden="true">S</span>Sadaf Farman</summary>
  <ul class="lojo-dropdown__menu">
    <li class="lojo-dropdown__h"><b>Sadaf Farman</b>sadaf@lojo.ai</li>
    <li><a href="#">${I('settings')}Account</a></li>
    <li><button aria-checked="true" role="menuitemradio">${I('building-2')}Oslo</button></li>
    <li><button role="menuitemradio" aria-checked="false">${I('building-2')}Bergen</button></li>
    <li class="lojo-dropdown__sep" role="separator"></li>
    <li><button>${I('log-out')}Sign out</button></li>
  </ul>
</details>
</div>`,
};

