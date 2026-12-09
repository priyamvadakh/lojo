// Toast stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Common/Toast",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "A short message that confirms an action, then disappears.\n\n**Anatomy**\n\n1. Region\n2. Toast\n3. Message\n4. Close\n\n**Do**\n\n- Use for confirmations only.\n\n**Don't**\n\n- Do not put errors or links in a toast.\n\n**Accessibility**\n\n- The region uses role=\"status\" so screen readers announce it.\n- Stays at least 5 seconds.\n\n**Classes**: `lojo-toast-region`, `lojo-toast`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const Trigger = {
  name: "Trigger",
  render: () => "<button class=\"lojo-btn lojo-btn--outline\" data-toast=\"Changes saved\">Show toast</button>",
};

export const RTL = {
  render: () => `<div dir="rtl" lang="ar">${"<button class=\"lojo-btn lojo-btn--outline\" data-toast=\"Changes saved\">Show toast</button>"}</div>`,
};

