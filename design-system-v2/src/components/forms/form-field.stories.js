// Form field stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Forms/Form field",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "The wrapper that holds a label, hint, control and error.\n\n**Anatomy**\n\n1. Label\n2. Hint\n3. Control\n4. Error message\n\n**Do**\n\n- Put the error above the input.\n- Say how to fix it.\n\n**Don't**\n\n- Do not use placeholder as the label.\n\n**Accessibility**\n\n- Link hint and error with aria-describedby.\n- Set aria-invalid on error.\n\n**Classes**: `lojo-field`, `lojo-label`, `lojo-hint`, `lojo-error-msg`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const DefaultAndError = {
  name: "Default and error",
  render: () => "<div style=\"display:grid;gap:1.5rem\">\n  <div class=\"lojo-field\">\n    <label class=\"lojo-label\" for=\"ff1\">Full name <span class=\"req\">*</span>\n  </label>\n  <span class=\"lojo-hint\" id=\"ff1h\">As shown on your ID</span>\n  <input class=\"lojo-input\" id=\"ff1\" aria-describedby=\"ff1h\" required>\n</div>\n<div class=\"lojo-field\">\n  <label class=\"lojo-label\" for=\"ff2\">Email address</label>\n  <span class=\"lojo-error-msg\" id=\"ff2e\">Enter an email address like name@example.com</span>\n  <input class=\"lojo-input\" id=\"ff2\" aria-invalid=\"true\" aria-describedby=\"ff2e\" value=\"name@\">\n</div>\n</div>",
};

export const RTL = {
  render: () => `<div dir="rtl" lang="ar">${"<div style=\"display:grid;gap:1.5rem\">\n  <div class=\"lojo-field\">\n    <label class=\"lojo-label\" for=\"ff1\">Full name <span class=\"req\">*</span>\n  </label>\n  <span class=\"lojo-hint\" id=\"ff1h\">As shown on your ID</span>\n  <input class=\"lojo-input\" id=\"ff1\" aria-describedby=\"ff1h\" required>\n</div>\n<div class=\"lojo-field\">\n  <label class=\"lojo-label\" for=\"ff2\">Email address</label>\n  <span class=\"lojo-error-msg\" id=\"ff2e\">Enter an email address like name@example.com</span>\n  <input class=\"lojo-input\" id=\"ff2\" aria-invalid=\"true\" aria-describedby=\"ff2e\" value=\"name@\">\n</div>\n</div>"}</div>`,
};

