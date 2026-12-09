// Label stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Forms/Label",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "Names a form control.\n\n**Anatomy**\n\n1. Text\n2. Required marker\n\n**Do**\n\n- Keep labels short and visible.\n\n**Don't**\n\n- Do not hide labels.\n\n**Accessibility**\n\n- Always use for/id pairing.\n\n**Classes**: `lojo-label`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const Default = {
  name: "Default",
  render: () => "<label class=\"lojo-label\" for=\"lb1\">Mobile number <span class=\"req\" aria-hidden=\"true\">*</span>\n</label>",
};

export const RTL = {
  render: () => `<div dir="rtl" lang="ar">${"<label class=\"lojo-label\" for=\"lb1\">Mobile number <span class=\"req\" aria-hidden=\"true\">*</span>\n</label>"}</div>`,
};

