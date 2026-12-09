// Source search stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

const DESC = "Search, filter and sort for a list. Two forms: a search bar with round filter and sort buttons (Sources list), and quiet icon tools beside a page title that open a menu or a search field (Sources, Users, Audit log).\n\n**Anatomy**\n\n1. Search field with icon (`lojo-srcbar__q` or `lojo-stools__in`)\n2. Filter button with a count of active filters (`lojo-srcbar__f`, `lojo-srcbar__n`)\n3. Sort button (`lojo-srcbar__s`)\n4. Menu anchored to its button (`lojo-srcdrop` + `lojo-srcmenu`): heading, options, counts\n\n**Do**\n\n- Show how many items each filter option has.\n- Show the number of active filters on the filter button; turn it dark (`is-on`) when filtering.\n- Keep one option selected in a sort menu.\n\n**Don't**\n\n- Do not put more than two tools beside the search.\n- Do not hide the search behind an icon when search is the main task of the page.\n\n**Accessibility**\n\n- Icon buttons have an `aria-label`; the tooltip (`data-tip`) only repeats it.\n- The menu button uses `aria-expanded` (or a `details`/`summary` pair); options use `aria-pressed` or `aria-checked`.\n- The search field has a label (`aria-label`).\n\n**Classes**: `lojo-srcbar`, `lojo-srcbar__q`, `lojo-srcbar__f`, `lojo-srcbar__s`, `lojo-srcbar__n`, `lojo-srcdrop`, `lojo-srcmenu`, `lojo-srcmenu--end`, `lojo-srcmenu__h`, `lojo-srcmenu__c`, `lojo-stools`, `lojo-stools__b`, `lojo-stools__in`, `lojo-stools__q`";

export default {
  title: 'Components/Custom/Source search',
  tags: ['autodocs'],
  parameters: { docs: { description: { component: DESC } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

const FILTER_MENU = (cls = '') => `<div class="lojo-srcmenu ${cls}" role="group" aria-label="Filter by status">
  <p class="lojo-srcmenu__h">Status</p>
  <button type="button" aria-pressed="true">All<em class="lojo-srcmenu__c">5</em></button>
  <button type="button" aria-pressed="false">Active<em class="lojo-srcmenu__c">3</em></button>
  <button type="button" aria-pressed="false">Needs attention<em class="lojo-srcmenu__c">1</em></button>
  <button type="button" aria-pressed="false">Paused<em class="lojo-srcmenu__c">1</em></button>
</div>`;

const SORT_MENU = (cls = '') => `<div class="lojo-srcmenu ${cls}" role="group" aria-label="Sort">
  <p class="lojo-srcmenu__h">Sort by</p>
  <button type="button" aria-pressed="true">Most used</button>
  <button type="button" aria-pressed="false">Name</button>
  <button type="button" aria-pressed="false">Last synced</button>
</div>`;

const BAR = `<div class="lojo-srcbar" style="max-width:420px">
  <label class="lojo-srcbar__q"><i data-lucide="search" class="lojo-icon" aria-hidden="true"></i><input type="search" placeholder="Search sources" aria-label="Search sources"></label>
  <details class="lojo-srcdrop" open><summary class="lojo-srcbar__f is-on" aria-label="Filter, 1 active"><i data-lucide="list-filter" class="lojo-icon" aria-hidden="true"></i><span class="lojo-srcbar__n" aria-hidden="true">1</span></summary>${FILTER_MENU('lojo-srcmenu--end')}</details>
  <details class="lojo-srcdrop"><summary class="lojo-srcbar__s" aria-label="Sort"><i data-lucide="arrow-up-down" class="lojo-icon" aria-hidden="true"></i></summary>${SORT_MENU('lojo-srcmenu--end')}</details>
</div>`;

export const SearchBar = { name: 'Search bar', render: () => `<div style="min-height:260px">${BAR}</div>` };

const TITLE = (tools) => `<div style="display:flex;align-items:center;gap:10px;min-height:280px;align-items:flex-start">
  <h2 style="margin:4px 8px 0 0;font:700 1.25rem/1.3 var(--font-heading)">Sources</h2>
  ${tools}
</div>`;

export const IconTools = {
  name: 'Icon tools beside a title',
  render: () => TITLE(`<div class="lojo-stools">
  <details class="lojo-srcdrop" open><summary class="lojo-stools__b" aria-label="Filter, 1 active" data-tip="Filter"><i data-lucide="list-filter" class="lojo-icon" aria-hidden="true"></i><span class="lojo-srcbar__n" aria-hidden="true">1</span></summary>${FILTER_MENU()}</details>
  <details class="lojo-srcdrop"><summary class="lojo-stools__b" aria-label="Sort" data-tip="Sort"><i data-lucide="sliders-horizontal" class="lojo-icon" aria-hidden="true"></i></summary>${SORT_MENU()}</details>
  <button class="lojo-stools__b" type="button" aria-label="Search" data-tip="Search  /"><i data-lucide="search" class="lojo-icon" aria-hidden="true"></i></button>
</div>`),
};

export const Searching = {
  name: 'Search open',
  render: () => TITLE(`<div class="lojo-stools is-searching">
  <button class="lojo-stools__b" type="button" aria-label="Filter" data-tip="Filter"><i data-lucide="list-filter" class="lojo-icon" aria-hidden="true"></i></button>
  <button class="lojo-stools__b" type="button" aria-label="Sort" data-tip="Sort"><i data-lucide="sliders-horizontal" class="lojo-icon" aria-hidden="true"></i></button>
  <button class="lojo-stools__b" type="button" aria-label="Close search" aria-expanded="true"><i data-lucide="search" class="lojo-icon" aria-hidden="true"></i></button>
  <label class="lojo-stools__in"><i data-lucide="search" class="lojo-icon" aria-hidden="true"></i><input class="lojo-stools__q" type="search" placeholder="Search users" aria-label="Search users" value="Sara"></label>
</div>`),
};

