// Connector row stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

const DESC = "A connected source on the Sources page: its icon, name, share of answers, what it holds and whether it runs. Also the row for a workspace inside a connector, and the documents table with each file's status.\n\n**Anatomy**\n\n1. List and heading with a count (`lojo-srclist`)\n2. Connector row (`lojo-sitem`): icon, name, usage (bold), details, Status pill\n3. Workspace row (`lojo-kcon`): icon, name, counts, actions\n4. Documents view (`lojo-dv`): title, search, status chips, type select, table\n5. Document row (`lojo-drow`): name with file type (`lojo-dname`), status (`lojo-dst`)\n\n**Do**\n\n- Lead the details with usage: \"46% of answers\".\n- Use the Status pill for whether the connector runs: Active, Needs attention, Paused.\n- Keep each row to one line of details; it ends in an ellipsis.\n\n**Don't**\n\n- Do not use colour alone for a failed sync: say \"Failed\" with an icon.\n- Do not use a brand logo you do not have the right to use.\n\n**Accessibility**\n\n- Each connector row is a button; the selected one has `aria-current=\"true\"`.\n- Status chips are toggle buttons with `aria-pressed`.\n- The documents table has a caption (visually hidden is fine) and header cells.\n\n**Classes**: `lojo-srclist`, `lojo-srclist__h`, `lojo-srclist__b`, `lojo-sitem`, `lojo-sitem__ic`, `lojo-sitem__t`, `lojo-sitem__m`, `lojo-sitem__use`, `lojo-sitem__rank`, `lojo-kcon`, `lojo-kcon__ic`, `lojo-kcon__t`, `lojo-kcon__a`, `lojo-dv`, `lojo-dv__h`, `lojo-dv__bar`, `lojo-dv__q`, `lojo-dv__st`, `lojo-dv__chip`, `lojo-dv__type`, `lojo-dv__body`, `lojo-dv__empty`, `lojo-drow`, `lojo-dname`, `lojo-dname__ext`, `lojo-dst`, `lojo-dst--ok`, `lojo-dst--run`, `lojo-dst--fail`";

export default {
  title: 'Components/Custom/Connector row',
  tags: ['autodocs'],
  parameters: { docs: { description: { component: DESC } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

const item = (icon, name, use, line, status = 'active', label = 'Active', sel = false, extra = '') => `<li><button type="button" class="lojo-sitem${sel ? ' is-sel' : ''}${status === 'paused' ? ' is-off' : ''}"${sel ? ' aria-current="true"' : ''}>
  <span class="lojo-sitem__ic"><i data-lucide="${icon}" class="lojo-icon" aria-hidden="true"></i></span>
  <span class="lojo-sitem__t"><b>${name}${extra}</b><span class="lojo-sitem__m"><span class="lojo-sitem__use">${use}% of answers</span> · ${line}</span></span>
  <span class="lojo-spill lojo-spill--${status}"><i aria-hidden="true"></i>${label}</span>
</button></li>`;

const LIST = `<nav class="lojo-srclist" aria-label="Connectors" style="max-width:440px">
  <h2 class="lojo-srclist__h">Connectors <span>5</span></h2>
  <ul class="lojo-srclist__b">
    ${item('book-open', 'Notion', 46, 'Drapewell HQ · 103 pages · synced 13 Nov', 'active', 'Active', true, '<em class="lojo-sitem__rank" title="Source priority: ranked 1st">1st</em>')}
    ${item('globe', 'Website', 31, 'drapewell.co · 55 pages · synced 12 Nov')}
    ${item('messages-square', 'respond.io', 23, '10 days · 10 new · synced 13 Nov')}
    ${item('mail', 'Gmail', 0, 'support@drapewell.co · 2 failed', 'attention', 'Needs attention')}
    ${item('hash', 'Slack', 0, '#support · paused 2 Nov', 'paused', 'Paused')}
  </ul>
</nav>`;

export const Connectors = { name: 'Connector list', render: () => LIST };

export const Workspace = {
  name: 'Workspace row',
  render: () => `<div style="max-width:760px">
  <div class="lojo-kcon">
    <span class="lojo-kcon__ic"><i data-lucide="book-open" class="lojo-icon" aria-hidden="true"></i></span>
    <span class="lojo-kcon__t"><b>Drapewell HQ</b><span>103 pages · 54 changed · synced 13 Nov, 17:09</span></span>
    <span class="lojo-kcon__a"><button class="lojo-btn lojo-btn--outline lojo-btn--sm" type="button">Sync again</button><button class="lojo-btn lojo-btn--outline lojo-btn--sm" type="button">Change pages</button><button class="lojo-btn lojo-btn--ghost lojo-btn--sm" type="button">Disconnect</button></span>
  </div>
</div>`,
};

const row = (ext, name, sub, st, stLabel, icon, when) => `<tr class="lojo-drow"><td><span class="lojo-dname"><span class="lojo-dname__ext">${ext}</span><span><b>${name}</b><small>${sub}</small></span></span></td><td><span class="lojo-dst lojo-dst--${st}"><i data-lucide="${icon}" class="lojo-icon" aria-hidden="true"></i>${stLabel}</span></td><td>${when}</td></tr>`;

export const Documents = {
  name: 'Documents view',
  render: () => `<section class="lojo-dv" aria-labelledby="dvT" style="max-width:900px">
  <div class="lojo-dv__h"><h2 id="dvT">Documents</h2><button class="lojo-btn lojo-btn--sm" type="button">Upload</button></div>
  <div class="lojo-dv__bar">
    <label class="lojo-dv__q"><i data-lucide="search" class="lojo-icon" aria-hidden="true"></i><input type="search" placeholder="Search documents" aria-label="Search documents"></label>
    <div class="lojo-dv__st" role="group" aria-label="Status">
      <button class="lojo-dv__chip" type="button" aria-pressed="true">All <span>13</span></button>
      <button class="lojo-dv__chip" type="button" aria-pressed="false">Ready <span>11</span></button>
      <button class="lojo-dv__chip" type="button" aria-pressed="false">Reading <span>1</span></button>
      <button class="lojo-dv__chip is-bad" type="button" aria-pressed="false">Failed <span>1</span></button>
    </div>
    <select class="lojo-dv__type" aria-label="File type"><option>All types</option><option>PDF</option><option>DOCX</option></select>
  </div>
  <div class="lojo-dv__body"><table>
    <caption style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)">Documents</caption>
    <thead><tr><th scope="col">Name</th><th scope="col">Status</th><th scope="col">Updated</th></tr></thead>
    <tbody>
      ${row('pdf', 'Pricing 2026.pdf', '12 pages · Upload', 'ok', 'Ready', 'circle-check', '13 Nov')}
      ${row('docx', 'Partner terms.docx', '8 pages · Upload', 'run', 'Reading', 'loader', 'now')}
      ${row('pdf', 'Refund policy (scan).pdf', 'Upload', 'fail', 'Failed: could not read', 'circle-alert', '12 Nov')}
      ${row('md', 'Onboarding checklist.md', 'Notion · Drapewell HQ', 'wait', 'Waiting', 'clock', '12 Nov')}
    </tbody>
  </table></div>
</section>`,
};

export const Empty = {
  name: 'Documents view, no match',
  render: () => `<section class="lojo-dv" aria-label="Documents" style="max-width:900px"><div class="lojo-dv__body"><p class="lojo-dv__empty">No documents match “invoice”.</p></div></section>`,
};

