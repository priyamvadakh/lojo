// Button stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

const I = (n, x = '') => `<i data-lucide="${n}" class="lojo-icon${x}" aria-hidden="true"></i>`;

export default {
  title: "Components/Common/Button",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "Starts an action, such as approving a draft or adding a source.\n\n**Anatomy**\n\n1. Container (40px pill)\n2. Leading icon (optional, 16px Lucide)\n3. Label\n4. Trailing icon (optional)\n\n**Variants**\n\n- Primary: the one main action on a screen (Add user, Approve).\n- Secondary: white with a line, for the other actions (Enable, Export).\n- Ghost: quiet row actions (Disable, Skip tour).\n- Ink: near-black, for a strong neutral action (Continue in onboarding).\n- Outline: rose line, a second brand action.\n- Danger: red text and line with a trash icon (Delete source). Danger solid confirms inside a delete dialog.\n- Gradient: onboarding and tour call to action.\n- Go: the big rose page call to action (Start reviewing).\n\n**Do**\n\n- Use one primary button per view.\n- Start labels with a verb: Approve, Add source, Invite.\n- Use a link instead if it only goes to another page.\n\n**Don't**\n\n- Do not put more than three buttons side by side.\n- Do not disable the submit button to hide errors. Show the errors.\n\n**Accessibility**\n\n- 40px tall (small: 32px, only inside dense rows).\n- Icon-only buttons need aria-label.\n- Loading state sets aria-busy=\"true\".\n- 2px rose focus ring with a 2px gap.\n\n**Classes**: `lojo-btn`, `lojo-btn--secondary`, `lojo-btn--ghost`, `lojo-btn--ink`, `lojo-btn--neutral`, `lojo-btn--outline`, `lojo-btn--danger`, `lojo-btn--danger-solid`, `lojo-btn--grad`, `lojo-btn--go`, `lojo-btn--sm`, `lojo-btn--lg`, `lojo-btn--icon`, `lojo-btn--block`, `is-loading`, `lojo-btn-group`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

const VARIANTS = `<div style="display:flex;gap:.75rem;flex-wrap:wrap;align-items:center">
  <button class="lojo-btn">${I('plus')}Add user</button>
  <button class="lojo-btn lojo-btn--secondary">Enable</button>
  <button class="lojo-btn lojo-btn--ghost">Disable</button>
  <button class="lojo-btn lojo-btn--ink">Continue</button>
  <button class="lojo-btn lojo-btn--outline">Ask lojo</button>
  <button class="lojo-btn lojo-btn--danger">${I('trash-2')}Delete source</button>
  <button class="lojo-btn lojo-btn--danger-solid">Delete</button>
</div>`;

export const Variants = {
  name: "Variants",
  render: () => VARIANTS,
};

export const CallToAction = {
  name: "Call to action",
  render: () => `<div style="display:flex;gap:.75rem;flex-wrap:wrap;align-items:center">
  <a class="lojo-btn lojo-btn--go" href="#">Start reviewing${I('arrow-right', ' lojo-flip')}</a>
  <button class="lojo-btn lojo-btn--grad">Show me around</button>
</div>`,
};

export const Sizes = {
  name: "Sizes",
  render: () => `<div style="display:flex;gap:.75rem;align-items:center;flex-wrap:wrap">
  <button class="lojo-btn lojo-btn--sm">Approve</button>
  <button class="lojo-btn">Approve</button>
  <button class="lojo-btn lojo-btn--lg">Approve</button>
  <button class="lojo-btn lojo-btn--secondary lojo-btn--sm">Enable</button>
  <button class="lojo-btn lojo-btn--secondary">Enable</button>
</div>`,
};

export const Icons = {
  name: "Icons",
  render: () => `<div style="display:flex;gap:.75rem;flex-wrap:wrap;align-items:center">
  <button class="lojo-btn">${I('plus')}Add source</button>
  <button class="lojo-btn lojo-btn--secondary">${I('download')}Export</button>
  <button class="lojo-btn lojo-btn--secondary">Next draft${I('arrow-right', ' lojo-flip')}</button>
  <button class="lojo-btn lojo-btn--icon lojo-btn--secondary" aria-label="Search">${I('search')}</button>
  <button class="lojo-btn lojo-btn--icon lojo-btn--ghost" aria-label="Filter">${I('list-filter')}</button>
  <button class="lojo-btn lojo-btn--icon lojo-btn--sm lojo-btn--ghost" aria-label="More actions">${I('ellipsis')}</button>
</div>`,
};

export const States = {
  name: "States",
  render: () => `<div style="display:flex;gap:.75rem;flex-wrap:wrap">
  <button class="lojo-btn">Approve</button>
  <button class="lojo-btn is-loading" aria-busy="true">Saving</button>
  <button class="lojo-btn" disabled>Approve</button>
  <button class="lojo-btn lojo-btn--secondary" disabled>Enable</button>
</div>`,
};

export const FullWidthAndGroup = {
  name: "Full width and group",
  render: () => `<div style="display:grid;gap:1rem;max-width:420px">
  <button class="lojo-btn lojo-btn--block">Send invite</button>
  <div class="lojo-btn-group" role="group" aria-label="Period">
    <button class="lojo-btn lojo-btn--secondary" aria-pressed="true">7 days</button>
    <button class="lojo-btn lojo-btn--secondary" aria-pressed="false">30 days</button>
    <button class="lojo-btn lojo-btn--secondary" aria-pressed="false">All time</button>
  </div>
</div>`,
};

export const Playground = {
  args: { label: 'Approve', variant: 'primary', size: 'md', disabled: false, block: false },
  argTypes: {
    variant: { control: 'select', options: ['primary', 'secondary', 'ghost', 'ink', 'outline', 'danger', 'danger-solid', 'grad', 'go'] },
    size: { control: 'inline-radio', options: ['sm', 'md', 'lg'] },
  },
  render: ({ label, variant, size, disabled, block }) => {
    const cls = ['lojo-btn', variant !== 'primary' && `lojo-btn--${variant}`, size !== 'md' && `lojo-btn--${size}`, block && 'lojo-btn--block']
      .filter(Boolean).join(' ');
    return `<button class="${cls}" ${disabled ? 'disabled' : ''}>${label}</button>`;
  },
};
