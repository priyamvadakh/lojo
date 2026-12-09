// Stat card stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

const I = (n, x = '') => `<i data-lucide="${n}" class="lojo-icon${x}" aria-hidden="true"></i>`;

export default {
  title: "Components/App layout/Stat card",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "Shows one key number on the dashboard (Your knowledge today).\n\n**Anatomy**\n\n1. Title row: label, info tip (optional), status badge or arrow\n2. Figure in a soft rose blob\n3. Sub line\n4. Bar (optional)\n\n**Variants**\n\n- Default: the dashboard tile, centred figure.\n- Plain: left-aligned big number, for dense KPI rows.\n\n**Do**\n\n- Use a short label. Say what the number counts in the sub line.\n- Make the whole tile one link when it opens a list.\n\n**Don't**\n\n- Do not show more than 4 in a row.\n\n**Accessibility**\n\n- Keep label, value and sub line in reading order.\n- A linked tile has one focus ring around the whole tile.\n\n**Classes**: `lojo-stats`, `lojo-stat`, `lojo-stat__hd`, `lojo-stat__lbl`, `lojo-stat__pill`, `lojo-stat__go`, `lojo-stat__bd`, `lojo-stat__val`, `lojo-stat__sub`, `lojo-stat__bar`, `lojo-stat--plain`, `lojo-stat--muted`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

const tile = (lbl, val, sub, end) => `<a class="lojo-stat" href="#">
    <div class="lojo-stat__hd"><span class="lojo-stat__lbl">${lbl}</span>${end}</div>
    <div class="lojo-stat__bd"><span class="lojo-stat__val">${val}</span><p class="lojo-stat__sub">${sub}</p></div>
  </a>`;

const GROUP = `<div class="lojo-stats">
  ${tile('Review progress', '39%', '7 of 18 decided · 7 approved', `<span class="lojo-stat__go">${I('arrow-right')}</span>`)}
  ${tile('Sources', '3', 'connected · 680 passages', `<span class="lojo-stat__go">${I('arrow-right')}</span>`)}
  ${tile('Questions', '22', '22 found · 3 from you', `<span class="lojo-badge lojo-badge--rose lojo-stat__pill">Need your call</span>`)}
  ${tile('Gaps', '5', 'Referred to, never explained', `<span class="lojo-badge lojo-badge--amber lojo-stat__pill">Needs input</span>`)}
</div>`;

export const Group = {
  name: "Dashboard tiles",
  render: () => GROUP,
};

export const Plain = {
  name: "Plain",
  render: () => `<div class="lojo-stats">
  <div class="lojo-stat lojo-stat--plain"><span class="lojo-stat__lbl">Approved</span><span class="lojo-stat__val">7</span><p class="lojo-stat__sub">this week</p></div>
  <div class="lojo-stat lojo-stat--plain"><span class="lojo-stat__lbl">Approval rate</span><span class="lojo-stat__val">100%</span><span class="lojo-stat__bar"><i style="width:100%"></i></span></div>
  <div class="lojo-stat lojo-stat--plain lojo-stat--muted"><span class="lojo-stat__lbl">Processing</span><span class="lojo-stat__val">$18.40</span><p class="lojo-stat__sub">$1.84 per document</p></div>
</div>`,
};

