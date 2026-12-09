// Badge stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Common/Badge",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "Small label for a status or category.\n\n**Anatomy**\n\n1. Container (21px pill)\n2. Optional icon\n3. Label (uppercase)\n\n**Tones**\n\n- Rose: needs your call.\n- OK / success: approved, connected.\n- Amber / warning: needs input, waiting.\n- Bad / error: failed, no source.\n- Info: in progress.\n- Gap: a question with no answer yet.\n- Muted / neutral: draft, left out.\n- Q: a question count.\n\nUse `lojo-badge--cell` for sentence-case status inside table rows (Active, Not signed in yet).\n\n**Do**\n\n- Use one or two words.\n- Match the tone to the meaning.\n\n**Don't**\n\n- Do not make badges clickable.\n\n**Accessibility**\n\n- Never rely on colour alone. The text carries the meaning.\n- Every tone passes 4.5:1.\n\n**Classes**: `lojo-badge`, `lojo-badge--rose`, `lojo-badge--success`, `lojo-badge--ok`, `lojo-badge--warning`, `lojo-badge--amber`, `lojo-badge--error`, `lojo-badge--bad`, `lojo-badge--info`, `lojo-badge--gap`, `lojo-badge--neutral`, `lojo-badge--muted`, `lojo-badge--q`, `lojo-badge--secondary`, `lojo-badge--solid`, `lojo-badge--cell`, `lojo-badge--row`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

const TONES = `<div style="display:flex;gap:.5rem;flex-wrap:wrap;align-items:center">
  <span class="lojo-badge lojo-badge--rose">Need your call</span>
  <span class="lojo-badge lojo-badge--ok">Approved</span>
  <span class="lojo-badge lojo-badge--amber">Needs input</span>
  <span class="lojo-badge lojo-badge--bad">No source</span>
  <span class="lojo-badge lojo-badge--info">Reading</span>
  <span class="lojo-badge lojo-badge--gap">Gap</span>
  <span class="lojo-badge lojo-badge--muted">Draft</span>
  <span class="lojo-badge lojo-badge--q">12 questions</span>
  <span class="lojo-badge lojo-badge--solid">New</span>
</div>`;

export const Colours = {
  name: "Tones",
  render: () => TONES,
};

export const WithIcons = {
  name: "With icons",
  render: () => `<div style="display:flex;gap:.5rem;flex-wrap:wrap;align-items:center">
  <span class="lojo-badge lojo-badge--ok"><i data-lucide="check" class="lojo-icon" aria-hidden="true"></i>Connected</span>
  <span class="lojo-badge lojo-badge--amber"><i data-lucide="clock" class="lojo-icon" aria-hidden="true"></i>Waiting</span>
  <span class="lojo-badge lojo-badge--bad"><i data-lucide="file-x" class="lojo-icon" aria-hidden="true"></i>No source</span>
</div>`,
};

export const InTableRows = {
  name: "In table rows",
  render: () => `<div style="display:flex;gap:.5rem;flex-wrap:wrap;align-items:center">
  <span class="lojo-badge lojo-badge--cell lojo-badge--ok">Active</span>
  <span class="lojo-badge lojo-badge--cell lojo-badge--amber">Not signed in yet</span>
  <span class="lojo-badge lojo-badge--cell lojo-badge--muted">Disabled</span>
  <span class="lojo-badge lojo-badge--row">Billing FAQ</span>
</div>`,
};

export const Playground = {
  args: { label: 'Approved', tone: 'ok', cell: false },
  argTypes: { tone: { control: 'select', options: ['rose', 'ok', 'amber', 'bad', 'info', 'gap', 'muted', 'q', 'solid'] } },
  render: ({ label, tone, cell }) => `<span class="lojo-badge lojo-badge--${tone}${cell ? ' lojo-badge--cell' : ''}">${label}</span>`,
};
