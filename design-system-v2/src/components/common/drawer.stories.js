// Drawer stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Common/Drawer",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "A panel that slides in from the side for filters, menus or extra detail.\n\n**Anatomy**\n\n1. Dialog\n2. Header with close\n3. Body\n4. Footer actions\n\n**Do**\n\n- Use for secondary tasks that keep page context.\n\n**Don't**\n\n- Do not put a full form flow in a drawer.\n\n**Accessibility**\n\n- Built on native dialog: focus is trapped and Esc closes it.\n- Focus returns to the trigger on close.\n\n**Classes**: `lojo-modal`, `lojo-drawer`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const Default = {
  name: "Default",
  render: () => "<button class=\"lojo-btn lojo-btn--outline\" data-open=\"demo-drawer\">Open drawer</button>\n<dialog id=\"demo-drawer\" class=\"lojo-modal lojo-drawer\" aria-labelledby=\"dr-t\">\n  <div class=\"lojo-modal__head\">\n    <h2 id=\"dr-t\">Filters</h2>\n    <button class=\"lojo-close\" data-close aria-label=\"Close\">\n      <i data-lucide=\"x\" class=\"lojo-icon\" aria-hidden=\"true\">\n      </i>\n    </button>\n  </div>\n  <div class=\"lojo-modal__body\">\n    <fieldset class=\"lojo-fieldset\">\n      <legend>Status</legend>\n      <label class=\"lojo-check\">\n        <input type=\"checkbox\" checked> Open</label>\n        <label class=\"lojo-check\">\n          <input type=\"checkbox\"> Closed</label>\n        </fieldset>\n      </div>\n      <div class=\"lojo-modal__foot\">\n        <button class=\"lojo-btn\" data-close>Apply</button>\n      </div>\n    </dialog>",
};

export const RTL = {
  render: () => `<div dir="rtl" lang="ar">${"<button class=\"lojo-btn lojo-btn--outline\" data-open=\"demo-drawer\">Open drawer</button>\n<dialog id=\"demo-drawer\" class=\"lojo-modal lojo-drawer\" aria-labelledby=\"dr-t\">\n  <div class=\"lojo-modal__head\">\n    <h2 id=\"dr-t\">Filters</h2>\n    <button class=\"lojo-close\" data-close aria-label=\"Close\">\n      <i data-lucide=\"x\" class=\"lojo-icon\" aria-hidden=\"true\">\n      </i>\n    </button>\n  </div>\n  <div class=\"lojo-modal__body\">\n    <fieldset class=\"lojo-fieldset\">\n      <legend>Status</legend>\n      <label class=\"lojo-check\">\n        <input type=\"checkbox\" checked> Open</label>\n        <label class=\"lojo-check\">\n          <input type=\"checkbox\"> Closed</label>\n        </fieldset>\n      </div>\n      <div class=\"lojo-modal__foot\">\n        <button class=\"lojo-btn\" data-close>Apply</button>\n      </div>\n    </dialog>"}</div>`,
};

