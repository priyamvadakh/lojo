// Button stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Common/Button",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "Starts an action, such as submitting a form or opening a dialog.\n\n**Anatomy**\n\n1. Container\n2. Leading icon (optional)\n3. Label\n4. Trailing icon (optional)\n\n**Do**\n\n- Use one primary button per view.\n- Start labels with a verb: Submit, Pay, Continue.\n- Use a link instead if it only goes to another page.\n\n**Don't**\n\n- Do not use more than three buttons side by side.\n- Do not disable the submit button to hide errors. Show the errors.\n\n**Accessibility**\n\n- Minimum target 44 by 44 px.\n- Icon-only buttons need aria-label.\n- Loading state sets aria-busy=\"true\".\n- Focus ring is 3px and meets 3:1 contrast.\n\n**Classes**: `lojo-btn`, `lojo-btn--secondary`, `lojo-btn--outline`, `lojo-btn--ghost`, `lojo-btn--neutral`, `lojo-btn--danger`, `lojo-btn--sm`, `lojo-btn--lg`, `lojo-btn--icon`, `lojo-btn--block`, `is-loading`, `lojo-btn-group`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const Variants = {
  name: "Variants",
  render: () => "<div style=\"display:flex;gap:.75rem;flex-wrap:wrap\">\n  <button class=\"lojo-btn\">Primary</button>\n  <button class=\"lojo-btn lojo-btn--secondary\">Secondary</button>\n  <button class=\"lojo-btn lojo-btn--outline\">Outline</button>\n  <button class=\"lojo-btn lojo-btn--ghost\">Ghost</button>\n  <button class=\"lojo-btn lojo-btn--neutral\">Neutral</button>\n  <button class=\"lojo-btn lojo-btn--danger\">Delete</button>\n</div>",
};

export const Sizes = {
  name: "Sizes",
  render: () => "<div style=\"display:flex;gap:.75rem;align-items:center;flex-wrap:wrap\">\n  <button class=\"lojo-btn lojo-btn--sm\">Small</button>\n  <button class=\"lojo-btn\">Medium</button>\n  <button class=\"lojo-btn lojo-btn--lg\">Large</button>\n</div>",
};

export const Icons = {
  name: "Icons",
  render: () => "<div style=\"display:flex;gap:.75rem;flex-wrap:wrap\">\n  <button class=\"lojo-btn\">\n    <i data-lucide=\"plus\" class=\"lojo-icon\" aria-hidden=\"true\">\n    </i>Add item</button>\n    <button class=\"lojo-btn lojo-btn--outline\">Continue<i data-lucide=\"arrow-right\" class=\"lojo-icon lojo-flip\" aria-hidden=\"true\">\n    </i>\n  </button>\n  <button class=\"lojo-btn lojo-btn--icon\" aria-label=\"Add\">\n    <i data-lucide=\"plus\" class=\"lojo-icon\" aria-hidden=\"true\">\n    </i>\n  </button>\n</div>",
};

export const States = {
  name: "States",
  render: () => "<div style=\"display:flex;gap:.75rem;flex-wrap:wrap\">\n  <button class=\"lojo-btn\">Base</button>\n  <button class=\"lojo-btn is-loading\" aria-busy=\"true\">Saving</button>\n  <button class=\"lojo-btn\" disabled>Disabled</button>\n</div>",
};

export const FullWidthAndGroup = {
  name: "Full width and group",
  render: () => "<div style=\"display:grid;gap:1rem;max-width:420px\">\n  <button class=\"lojo-btn lojo-btn--block\">Submit application</button>\n  <div class=\"lojo-btn-group\" role=\"group\" aria-label=\"View\">\n    <button class=\"lojo-btn lojo-btn--outline\">Day</button>\n    <button class=\"lojo-btn lojo-btn--outline\">Week</button>\n    <button class=\"lojo-btn lojo-btn--outline\">Month</button>\n  </div>\n</div>",
};

export const RTL = {
  render: () => `<div dir="rtl" lang="ar">${"<div style=\"display:flex;gap:.75rem;flex-wrap:wrap\">\n  <button class=\"lojo-btn\">Primary</button>\n  <button class=\"lojo-btn lojo-btn--secondary\">Secondary</button>\n  <button class=\"lojo-btn lojo-btn--outline\">Outline</button>\n  <button class=\"lojo-btn lojo-btn--ghost\">Ghost</button>\n  <button class=\"lojo-btn lojo-btn--neutral\">Neutral</button>\n  <button class=\"lojo-btn lojo-btn--danger\">Delete</button>\n</div>"}</div>`,
};


export const Playground = {
  args: { label: 'Continue', variant: 'primary', size: 'md', disabled: false, block: false },
  argTypes: {
    variant: { control: 'select', options: ['primary', 'secondary', 'outline', 'ghost', 'neutral', 'danger'] },
    size: { control: 'inline-radio', options: ['sm', 'md', 'lg'] },
  },
  render: ({ label, variant, size, disabled, block }) => {
    const cls = ['lojo-btn', variant !== 'primary' && `lojo-btn--${variant}`, size !== 'md' && `lojo-btn--${size}`, block && 'lojo-btn--block']
      .filter(Boolean).join(' ');
    return `<button class="${cls}" ${disabled ? 'disabled' : ''}>${label}</button>`;
  },
};
