// Data table stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/App layout/Data table",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "Shows records in rows and columns, like the Users, People and Audit log lists.\n\n**Anatomy**\n\n1. Header row (muted, sentence case, sticky)\n2. Sort button (optional)\n3. Rows (no lines, grey on hover, rounded ends)\n4. First cell: avatar, name and email\n5. Status badge (`lojo-badge--cell`)\n6. Row actions on the end\n7. Footer with count\n\n**Do**\n\n- Align numbers to the end.\n- Show status with a badge and text.\n- Keep row actions quiet (ghost); use secondary for the one action that matters (Enable).\n\n**Don't**\n\n- Do not use tables for layout.\n- Do not hide key columns on small screens. Let the table scroll.\n\n**Accessibility**\n\n- Use th with scope and aria-sort.\n- Every row checkbox has its own label.\n\n**Classes**: `lojo-table-wrap`, `lojo-table`, `lojo-table--lined`, `lojo-table--compact`, `lojo-table__act`, `lojo-table-foot`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

const PEOPLE = [
  ['B', 'amber', 'Bob Builder', 'bob@lojo.ai', 'muted', 'Disabled', 'Jakob Strand', '3 Sep', 'Enable'],
  ['J', 'green', 'Jakob Strand', 'jakob@lojo.ai', 'ok', 'Active', 'Sadaf Farman', '14 Aug', 'Disable'],
  ['M', 'amber', 'Mina Aas', 'mina@lojo.ai', 'amber', 'Not signed in yet', 'Sadaf Farman', '28 Nov', 'Disable'],
  ['S', 'rose', 'Sadaf Farman', 'sadaf@lojo.ai', 'ok', 'Active', 'Named at deploy', '1 Jul', 'Disable'],
];

const row = ([i, tone, name, mail, st, state, by, when, act], k, sel) => `      <tr${sel ? ' aria-selected="true"' : ''}>
        <td><input type="checkbox"${sel ? ' checked' : ''} aria-label="Select ${name}"></td>
        <td><span class="lojo-person"><span class="lojo-avatar lojo-avatar--sm lojo-avatar--${tone}" aria-hidden="true">${i}</span><span><span class="lojo-person__name">${name}</span><span class="lojo-person__sub">${mail}</span></span></span></td>
        <td><span class="lojo-badge lojo-badge--cell lojo-badge--${st}">${state}</span></td>
        <td>${by}<small>${when}</small></td>
        <td class="lojo-table__act"><button class="lojo-btn lojo-btn--sm ${act === 'Enable' ? 'lojo-btn--secondary' : 'lojo-btn--ghost'}">${act}</button></td>
      </tr>`;

const TABLE = `<div class="lojo-table-wrap">
  <table class="lojo-table">
    <thead>
      <tr>
        <th scope="col"><input type="checkbox" aria-label="Select all"></th>
        <th scope="col" aria-sort="ascending"><button>User</button></th>
        <th scope="col"><button>State</button></th>
        <th scope="col">Added by</th>
        <th scope="col"><span class="sr-only">Actions</span></th>
      </tr>
    </thead>
    <tbody>
${PEOPLE.map((p, k) => row(p, k, k === 1)).join('\n')}
    </tbody>
  </table>
  <div class="lojo-table-foot">
    <span>1 of 4 selected</span>
    <span>4 users</span>
  </div>
</div>`;

export const Default = {
  name: "Users",
  render: () => TABLE,
};

export const Lined = {
  name: "Lined (audit log)",
  render: () => `<div class="lojo-table-wrap">
  <table class="lojo-table lojo-table--lined">
    <thead><tr><th scope="col">When</th><th scope="col">Who</th><th scope="col">What</th><th scope="col" class="num">Drafts</th></tr></thead>
    <tbody>
      <tr><td class="muted">9 Dec, 14:02</td><td>Jakob Strand</td><td>Approved “How long do refunds take?”</td><td class="num">1</td></tr>
      <tr><td class="muted">9 Dec, 11:40</td><td>lojo</td><td>Wrote 2 rejected drafts again</td><td class="num">2</td></tr>
      <tr><td class="muted">8 Dec, 16:15</td><td>Sadaf Farman</td><td>Added source Security overview</td><td class="num">0</td></tr>
    </tbody>
  </table>
</div>`,
};

