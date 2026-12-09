// Label stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Forms/Label",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "Names a form control.\n\n**Anatomy**\n\n1. Text (13px, semibold)\n2. Required marker or optional note\n\n**Do**\n\n- Keep labels short and visible.\n\n**Don't**\n\n- Do not hide labels.\n\n**Accessibility**\n\n- Always use for/id pairing.\n\n**Classes**: `lojo-label`, `req`, `opt`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

const DEMO = `<div style="display:grid;gap:.75rem">
  <label class="lojo-label" for="lb1">Work email <span class="req" aria-hidden="true">*</span></label>
  <label class="lojo-label" for="lb2">Job title <span class="opt">(optional)</span></label>
</div>`;

export const Default = {
  name: "Default",
  render: () => DEMO,
};

