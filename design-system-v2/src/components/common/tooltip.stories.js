// Tooltip stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Common/Tooltip",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "A short label shown on hover or focus.\n\n**Anatomy**\n\n1. Trigger\n2. Tip\n\n**Do**\n\n- Use only for short helper text.\n\n**Don't**\n\n- Do not hide key information in a tooltip.\n\n**Accessibility**\n\n- Shows on focus as well as hover.\n- Linked with aria-describedby.\n\n**Classes**: `lojo-tooltip`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const Default = {
  name: "Default",
  render: () => "<span class=\"lojo-tooltip\">\n  <button class=\"lojo-btn lojo-btn--icon lojo-btn--outline\" aria-describedby=\"tt1\">\n    <i data-lucide=\"info\" class=\"lojo-icon\" aria-hidden=\"true\">\n    </i>\n    <span class=\"sr-only\">Info</span>\n  </button>\n  <span role=\"tooltip\" id=\"tt1\">Opens in a new tab</span>\n</span>",
};

export const RTL = {
  render: () => `<div dir="rtl" lang="ar">${"<span class=\"lojo-tooltip\">\n  <button class=\"lojo-btn lojo-btn--icon lojo-btn--outline\" aria-describedby=\"tt1\">\n    <i data-lucide=\"info\" class=\"lojo-icon\" aria-hidden=\"true\">\n    </i>\n    <span class=\"sr-only\">Info</span>\n  </button>\n  <span role=\"tooltip\" id=\"tt1\">Opens in a new tab</span>\n</span>"}</div>`,
};

