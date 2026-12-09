// Modal stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Common/Modal",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "A dialog that needs a response before people can continue.\n\n**Anatomy**\n\n1. Backdrop\n2. Dialog\n3. Title\n4. Body\n5. Actions\n\n**Do**\n\n- Use for confirmations and short decisions.\n\n**Don't**\n\n- Do not open a modal on page load.\n\n**Accessibility**\n\n- Native dialog traps focus and closes on Esc.\n- Label it with aria-labelledby.\n\n**Classes**: `lojo-modal`, `lojo-modal__head`, `lojo-modal__body`, `lojo-modal__foot`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const Default = {
  name: "Default",
  render: () => "<button class=\"lojo-btn\" data-open=\"demo-modal\">Open modal</button>\n<dialog id=\"demo-modal\" class=\"lojo-modal\" aria-labelledby=\"md-t\">\n  <div class=\"lojo-modal__head\">\n    <h2 id=\"md-t\">Cancel application?</h2>\n    <button class=\"lojo-close\" data-close aria-label=\"Close\">\n      <i data-lucide=\"x\" class=\"lojo-icon\" aria-hidden=\"true\">\n      </i>\n    </button>\n  </div>\n  <div class=\"lojo-modal__body\">Your answers will not be saved.</div>\n  <div class=\"lojo-modal__foot\">\n    <button class=\"lojo-btn lojo-btn--outline\" data-close>Keep editing</button>\n    <button class=\"lojo-btn lojo-btn--danger\" data-close>Cancel application</button>\n  </div>\n</dialog>",
};

export const RTL = {
  render: () => `<div dir="rtl" lang="ar">${"<button class=\"lojo-btn\" data-open=\"demo-modal\">Open modal</button>\n<dialog id=\"demo-modal\" class=\"lojo-modal\" aria-labelledby=\"md-t\">\n  <div class=\"lojo-modal__head\">\n    <h2 id=\"md-t\">Cancel application?</h2>\n    <button class=\"lojo-close\" data-close aria-label=\"Close\">\n      <i data-lucide=\"x\" class=\"lojo-icon\" aria-hidden=\"true\">\n      </i>\n    </button>\n  </div>\n  <div class=\"lojo-modal__body\">Your answers will not be saved.</div>\n  <div class=\"lojo-modal__foot\">\n    <button class=\"lojo-btn lojo-btn--outline\" data-close>Keep editing</button>\n    <button class=\"lojo-btn lojo-btn--danger\" data-close>Cancel application</button>\n  </div>\n</dialog>"}</div>`,
};

