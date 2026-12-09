// Badge stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Common/Badge",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "Small label for status, count or category.\n\n**Anatomy**\n\n1. Container\n2. Optional icon\n3. Label\n\n**Do**\n\n- Use one or two words.\n- Match colour to meaning.\n\n**Don't**\n\n- Do not make badges clickable.\n\n**Accessibility**\n\n- Never rely on colour alone. The text must carry the meaning.\n\n**Classes**: `lojo-badge`, `lojo-badge--secondary`, `lojo-badge--success`, `lojo-badge--warning`, `lojo-badge--error`, `lojo-badge--neutral`, `lojo-badge--solid`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const Colours = {
  name: "Colours",
  render: () => "<div style=\"display:flex;gap:.5rem;flex-wrap:wrap\">\n  <span class=\"lojo-badge\">Primary</span>\n  <span class=\"lojo-badge lojo-badge--secondary\">Secondary</span>\n  <span class=\"lojo-badge lojo-badge--success\">Approved</span>\n  <span class=\"lojo-badge lojo-badge--warning\">Pending</span>\n  <span class=\"lojo-badge lojo-badge--error\">Rejected</span>\n  <span class=\"lojo-badge lojo-badge--neutral\">Draft</span>\n  <span class=\"lojo-badge lojo-badge--solid\">New</span>\n</div>",
};

export const RTL = {
  render: () => `<div dir="rtl" lang="ar">${"<div style=\"display:flex;gap:.5rem;flex-wrap:wrap\">\n  <span class=\"lojo-badge\">Primary</span>\n  <span class=\"lojo-badge lojo-badge--secondary\">Secondary</span>\n  <span class=\"lojo-badge lojo-badge--success\">Approved</span>\n  <span class=\"lojo-badge lojo-badge--warning\">Pending</span>\n  <span class=\"lojo-badge lojo-badge--error\">Rejected</span>\n  <span class=\"lojo-badge lojo-badge--neutral\">Draft</span>\n  <span class=\"lojo-badge lojo-badge--solid\">New</span>\n</div>"}</div>`,
};


export const Playground = {
  args: { label: 'Approved', tone: 'success' },
  argTypes: { tone: { control: 'select', options: ['primary', 'secondary', 'success', 'warning', 'error', 'neutral', 'solid'] } },
  render: ({ label, tone }) => `<span class="lojo-badge ${tone === 'primary' ? '' : 'lojo-badge--' + tone}">${label}</span>`,
};
