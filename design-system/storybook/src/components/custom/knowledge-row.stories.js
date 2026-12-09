// Knowledge row stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

const DESC = "An answer in the Knowledge list: a state icon, the question, how many sources it uses and a status line. With it, the count tiles that sum up the store and the header of the open answer.\n\n**Anatomy**\n\n1. State icon (`lojo-kr__st`): Live, Draft, Needs review, Refused\n2. Question (one line)\n3. Sources count (`lojo-kr__side`)\n4. Status line: state · category · updated (`lojo-kr__sub`)\n5. Count tile (`lojo-kt`): label, number, sub line, optional tag\n6. Detail header (`lojo-kd__top`): state, chips, icon buttons; status box (`lojo-kd__status`)\n\n**Do**\n\n- Say the state in words in the status line; the icon only repeats it.\n- Keep the question to one line; it ends in an ellipsis.\n- Use the tile colours only for meaning: green live, amber waiting, blue in progress.\n\n**Don't**\n\n- Do not show an answer as live before a person approves it.\n- Do not add more than five count tiles in a row.\n\n**Accessibility**\n\n- Each row is a button; the open one has `aria-current=\"true\"`.\n- The state icon is decorative; the status line carries the state.\n- The sources count has an `aria-label` such as \"2 sources\".\n\n**Classes**: `lojo-krs`, `lojo-kr`, `lojo-kr__st`, `lojo-kr__st--pub`, `lojo-kr__st--drf`, `lojo-kr__st--rev`, `lojo-kr__st--ref`, `lojo-kr__side`, `lojo-kr__sub`, `lojo-kts`, `lojo-kt`, `lojo-kt--ok`, `lojo-kt--warn`, `lojo-kt--sp`, `lojo-kt--ref`, `lojo-kt__sub`, `lojo-kt__tag`, `lojo-kd`, `lojo-kd__top`, `lojo-kd__state`, `lojo-kd__chip`, `lojo-kd__ib`, `lojo-kd__q`, `lojo-kd__status`, `lojo-kd__status--ok`, `lojo-kd__status--drf`, `lojo-kd__status--rev`, `lojo-kd__dot`, `lojo-kd__lbl`, `lojo-kd__note`";

export default {
  title: 'Components/Custom/Knowledge row',
  tags: ['autodocs'],
  parameters: { docs: { description: { component: DESC } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

const ST = { pub: 'check', drf: 'clock', rev: 'circle-alert', ref: 'x' };
const kr = (st, q, n, state, cat, upd, sel = false) => `<li><button type="button" class="lojo-kr${sel ? ' is-sel' : ''}"${sel ? ' aria-current="true"' : ''}>
  <span class="lojo-kr__st lojo-kr__st--${st}" aria-hidden="true"><i data-lucide="${ST[st]}" class="lojo-icon"></i></span>
  <b>${q}</b>
  <span class="lojo-kr__side" aria-label="${n} source${n === 1 ? '' : 's'}"><i data-lucide="book-open" class="lojo-icon" aria-hidden="true"></i>${n}</span>
  <span class="lojo-kr__sub">${state}<i aria-hidden="true">·</i>${cat}<i aria-hidden="true">·</i>Updated ${upd}</span>
</button></li>`;

const LIST = `<ul class="lojo-krs" style="max-width:440px">
  ${kr('drf', 'Où puis-je effectuer mes remboursements si je me rends dans une clinique vétérinaire ailleurs qu’à Dubaï ?', 2, 'Waiting for approval', 'General', 'Sep 9, 2026', true)}
  ${kr('rev', 'Is SSO included on the Growth plan?', 3, 'Needs review', 'General', 'Sep 10, 2026')}
  ${kr('pub', 'Who is our support contact?', 1, 'Live in Ask lojo', 'Support', 'Sep 8, 2026')}
  ${kr('ref', 'Can a customer export their data?', 2, 'Refused', 'Security', 'Sep 1, 2026')}
</ul>`;

export const Rows = { name: 'Rows', render: () => LIST };

export const Tiles = {
  name: 'Count tiles',
  render: () => `<div class="lojo-kts" style="max-width:900px">
  <div class="lojo-kt"><small>All answers</small><b>18</b><span class="lojo-kt__sub">in the store</span></div>
  <div class="lojo-kt lojo-kt--ok"><span class="lojo-kt__tag">Live</span><small>Live in Ask lojo</small><b>7</b><span class="lojo-kt__sub">approved by a person</span></div>
  <div class="lojo-kt lojo-kt--warn"><span class="lojo-kt__tag">To do</span><small>Waiting for approval</small><b>10</b><span class="lojo-kt__sub">in Build</span></div>
  <div class="lojo-kt lojo-kt--sp"><small>Being drafted</small><b>1</b><span class="lojo-kt__sub">by the drafting agent</span></div>
  <div class="lojo-kt lojo-kt--ref"><small>Refused</small><b>2</b><span class="lojo-kt__sub">kept for the record</span></div>
</div>`,
};

const DETAIL = `<div class="lojo-kd" style="max-width:760px">
  <div class="lojo-kd__top">
    <span class="lojo-kd__state">Waiting for approval</span>
    <button class="lojo-kd__chip" type="button"><i data-lucide="layers" class="lojo-icon" aria-hidden="true"></i>General</button>
    <button class="lojo-kd__chip" type="button"><i data-lucide="shield" class="lojo-icon" aria-hidden="true"></i>Internal</button>
    <button class="lojo-kd__chip" type="button">Support</button>
    <button class="lojo-kd__ib" type="button" aria-label="Comments"><i data-lucide="message-circle" class="lojo-icon" aria-hidden="true"></i></button>
    <button class="lojo-kd__ib" type="button" aria-label="Archive"><i data-lucide="archive" class="lojo-icon" aria-hidden="true"></i></button>
  </div>
  <h3 class="lojo-kd__q">Is SSO included on the Growth plan?</h3>
  <div class="lojo-kd__status lojo-kd__status--drf"><span class="lojo-kd__dot" aria-hidden="true"></span><div><b>Waiting for approval</b><span>lojo drafted it with sources. It isn’t used anywhere until a person approves it.</span></div><button class="lojo-btn lojo-btn--sm" type="button">Review in Build</button></div>
  <div class="lojo-kd__status lojo-kd__status--ok"><span class="lojo-kd__dot" aria-hidden="true"></span><div><b>Live in Ask lojo</b><span>Approved by Sara F. on Sep 8.</span></div></div>
  <div class="lojo-kd__status lojo-kd__status--rev"><span class="lojo-kd__dot" aria-hidden="true"></span><div><b>Needs review</b><span>A source changed after it was approved.</span></div></div>
  <p class="lojo-kd__lbl">Answer</p>
  <p style="margin:0 0 18px">Yes. SSO with SAML is included on Growth and Scale.</p>
  <p class="lojo-kd__note"><i data-lucide="shield" class="lojo-icon" aria-hidden="true"></i>lojo proposes. A person approves. Only then does an answer become company truth.</p>
</div>`;

export const Detail = { name: 'Detail header and state', render: () => DETAIL };

