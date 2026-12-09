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


export const ReviewLojo = {
  name: 'Review (lojo)',
  render: () => '<div style="max-width:460px"><div class="lojo-drawer lojo-drawer--static" role="dialog" aria-labelledby="drv-t"><div class="lojo-modal__head"><div><h2 id="drv-t">Check new answers</h2><p class="lojo-drawer__sub">3 answers changed since your last review</p></div><button class="lojo-close" data-close aria-label="Close"><i data-lucide="x" class="lojo-icon" aria-hidden="true"></i></button></div><div class="lojo-modal__body"><div class="lojo-dcard"><b>How long is the warranty?</b><p>Every product has a 2-year warranty from the delivery date.</p><span class="lojo-dcard__src"><i data-lucide="file-text" class="lojo-icon" aria-hidden="true"></i>Warranty terms.pdf, page 2</span><div class="lojo-dcard__acts"><button class="lojo-btn lojo-btn--sm">Looks good</button><button class="lojo-btn lojo-btn--secondary lojo-btn--sm">Hide from Help Center</button></div></div><div class="lojo-dcard"><b>Do you ship to Canada?</b><p>Yes. Orders to Canada arrive in 5 to 8 working days.</p><span class="lojo-dcard__src"><i data-lucide="file-text" class="lojo-icon" aria-hidden="true"></i>Shipping policy</span><span class="lojo-dcard__flag"><i data-lucide="triangle-alert" class="lojo-icon" aria-hidden="true"></i>Two sources disagree on delivery time</span><div class="lojo-dcard__acts"><button class="lojo-btn lojo-btn--sm">Looks good</button><button class="lojo-btn lojo-btn--secondary lojo-btn--sm">Hide from Help Center</button></div></div></div></div></div>',
};

export const FormLojo = {
  name: 'Form (lojo)',
  render: () => '<div style="max-width:460px"><div class="lojo-drawer lojo-drawer--static" role="dialog" aria-labelledby="drf-t"><div class="lojo-modal__head"><div><h2 id="drf-t">Add a video</h2><p class="lojo-drawer__sub">Link from YouTube, Vimeo or Loom, or upload a file</p></div><button class="lojo-close" data-close aria-label="Close"><i data-lucide="x" class="lojo-icon" aria-hidden="true"></i></button></div><div class="lojo-modal__body"><div class="lojo-field"><label class="lojo-label" for="dv-u">Video link</label><input class="lojo-input" id="dv-u" placeholder="https://"></div><div class="lojo-field" style="margin-top:16px"><label class="lojo-label" for="dv-t">Title</label><input class="lojo-input" id="dv-t" value="How to return an item"></div></div><div class="lojo-modal__foot"><button class="lojo-btn lojo-btn--secondary">Cancel</button><button class="lojo-btn">Save</button></div></div></div>',
};

export const EmptyLojo = {
  name: 'Empty (lojo)',
  render: () => '<div style="max-width:460px"><div class="lojo-drawer lojo-drawer--static" role="dialog" aria-labelledby="dre-t"><div class="lojo-modal__head"><div><h2 id="dre-t">Check new answers</h2><p class="lojo-drawer__sub">Nothing to check</p></div><button class="lojo-close" data-close aria-label="Close"><i data-lucide="x" class="lojo-icon" aria-hidden="true"></i></button></div><div class="lojo-modal__body" style="display:grid;place-items:center;text-align:center"><div><p style="font:600 1.1rem var(--font-heading);margin:0 0 6px">All caught up</p><p style="margin:0;color:var(--text-muted)">New answers show up here when lojo writes them.</p></div></div></div></div>',
};
