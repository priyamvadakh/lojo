// Workspace switcher stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

const ic = (n) => `<i data-lucide="${n}" class="lojo-icon" aria-hidden="true"></i>`;
const item = (name, region, current = false) => `    <li class="lojo-wsswitch__item"><span class="lojo-wsswitch__dot" aria-hidden="true">${name[0].toUpperCase()}</span><button class="lojo-wsswitch__name" type="button"${current ? ' aria-current="true"' : ''}><b>${name}</b><span>${region}</span></button>${current ? '<span class="lojo-wsswitch__cur">Current</span>' : ''}<button class="lojo-wsswitch__del" type="button" aria-label="Delete ${name}">${ic('trash')}</button></li>`;

const head = (count) => `  <div class="lojo-wsswitch__org">Oslo · oslo.com</div>
  <hr class="lojo-wsswitch__sep">
  <div class="lojo-wsswitch__h"><span>Workspaces<em>${count}</em></span><button class="lojo-wsswitch__add" type="button" aria-label="New workspace">${ic('plus')}</button></div>`;
const foot = `  <hr class="lojo-wsswitch__sep">
  <a class="lojo-wsswitch__row" href="#">Invite and manage people</a>`;

const basic = `<div class="lojo-wsswitch" role="dialog" aria-label="Workspaces">
${head(2)}
  <ul class="lojo-wsswitch__list" aria-label="Workspaces">
${item('Oslo', 'Europe · Frankfurt', true)}
${item('Oslo Support', 'Europe · Frankfurt')}
  </ul>
${foot}
</div>`;

const many = `<div class="lojo-wsswitch" role="dialog" aria-label="Workspaces">
${head(9)}
  <div class="lojo-wsswitch__find"><input type="search" placeholder="Find a workspace" aria-label="Find a workspace" autocomplete="off"></div>
  <ul class="lojo-wsswitch__list" aria-label="Workspaces">
${item('Oslo', 'Europe · Frankfurt', true)}
${item('Oslo Support', 'Europe · Frankfurt')}
${item('Sales', 'Europe · Frankfurt')}
${item('Billing', 'US · Virginia')}
${item('Onboarding', 'US · Virginia')}
${item('Partners', 'Middle East · Bahrain')}
${item('HR', 'Europe · Frankfurt')}
${item('Legal', 'Europe · Frankfurt')}
${item('Product', 'US · Virginia')}
  </ul>
  <button class="lojo-wsswitch__more" type="button">Scroll for 4 more ${ic('chevron-down')}</button>
${foot}
</div>`;

const newForm = `<div class="lojo-wsswitch" role="dialog" aria-label="Workspaces">
${head(2)}
  <form class="lojo-wsswitch__new lojo-wsswitch__new--dup" onsubmit="return false"><input value="Oslo" placeholder="Workspace name" aria-label="New workspace name" aria-describedby="ws-warn" autocomplete="off"><button class="lojo-wsswitch__create" type="submit">Create</button><p class="lojo-wsswitch__warn" id="ws-warn" role="status">“Oslo” already exists in Oslo. Create another one with the same name? Its URL name becomes <b>/oslo-2</b>.<br><button type="button">Create anyway</button><button type="button">Use “Oslo 2”</button></p></form>
  <ul class="lojo-wsswitch__list" aria-label="Workspaces">
${item('Oslo', 'Europe · Frankfurt', true)}
${item('Oslo Support', 'Europe · Frankfurt')}
  </ul>
${foot}
</div>`;

const noMatch = `<div class="lojo-wsswitch" role="dialog" aria-label="Workspaces">
${head(9)}
  <div class="lojo-wsswitch__find"><input type="search" value="Mar" placeholder="Find a workspace" aria-label="Find a workspace" autocomplete="off"></div>
  <ul class="lojo-wsswitch__list" aria-label="Workspaces"><li class="lojo-wsswitch__none">No workspace matches “Mar”.</li></ul>
${foot}
</div>`;

export default {
  title: "Components/Custom/Workspace switcher",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "Switch between workspaces, find one, add one or delete one. Opens from the workspace button in the Side navigation.\n\n**Anatomy**\n\n1. Company line (name · domain)\n2. Header: \"Workspaces\", count, add button (+)\n3. Find field (only when there are more than 5)\n4. List: initial tile, name and region, \"Current\" mark, delete button\n5. \"Scroll for N more\" when the list overflows\n6. New workspace form, with a warning when the name already exists\n7. \"Invite and manage people\" row\n\n**Do**\n\n- Put the current workspace first.\n- Warn before creating a duplicate name and offer a different one.\n- Ask for confirmation before deleting.\n\n**Don't**\n\n- Do not show the find field for 5 workspaces or fewer.\n- Do not show delete to people who are not admins.\n\n**Accessibility**\n\n- The popover is a dialog with aria-label; Escape closes it and focus returns to the workspace button.\n- The current workspace has aria-current=\"true\".\n- Delete buttons have a label with the workspace name and show on hover and on focus.\n- The duplicate warning is linked to the input with aria-describedby and uses role=\"status\".\n\n**Classes**: `lojo-wsswitch`, `lojo-wsswitch__org`, `lojo-wsswitch__sep`, `lojo-wsswitch__h`, `lojo-wsswitch__add`, `lojo-wsswitch__find`, `lojo-wsswitch__list`, `lojo-wsswitch__item`, `lojo-wsswitch__dot`, `lojo-wsswitch__name`, `lojo-wsswitch__cur`, `lojo-wsswitch__del`, `lojo-wsswitch__none`, `lojo-wsswitch__more`, `lojo-wsswitch__new`, `lojo-wsswitch__new--dup`, `lojo-wsswitch__create`, `lojo-wsswitch__warn`, `lojo-wsswitch__row`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const Default = { name: "Default", render: () => basic };
export const ManyWorkspaces = { name: "Many workspaces", render: () => many };
export const NewWorkspace = { name: "New workspace (name taken)", render: () => newForm };
export const NoMatch = { name: "No match", render: () => noMatch };
