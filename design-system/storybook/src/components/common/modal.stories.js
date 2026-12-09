// Modal stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

const I = (n) => `<i data-lucide="${n}" class="lojo-icon" aria-hidden="true"></i>`;

export default {
  title: "Components/Common/Modal",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "A dialog that needs a response before people can continue.\n\n**Anatomy**\n\n1. Backdrop (warm, 35%)\n2. Dialog (460px, or 560px with --wide)\n3. Title (Outfit) and close button\n4. Body\n5. Footer (grey, actions on the end)\n\n**Do**\n\n- Use for confirmations and short forms (Add user, Delete source).\n- Name the action on the button: Delete source, not OK.\n\n**Don't**\n\n- Do not open a modal on page load.\n\n**Accessibility**\n\n- Native dialog traps focus and closes on Esc.\n- Label it with aria-labelledby.\n\n**Classes**: `lojo-modal`, `lojo-modal--wide`, `lojo-modal__head`, `lojo-modal__body`, `lojo-modal__foot`, `lojo-modal__warn`, `lojo-close`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

const CONFIRM = (id) => `<button class="lojo-btn lojo-btn--danger" data-open="${id}">${I('trash-2')}Delete source</button>
<dialog id="${id}" class="lojo-modal" aria-labelledby="${id}-t">
  <div class="lojo-modal__head">
    <h2 id="${id}-t">Delete Billing FAQ?</h2>
    <button class="lojo-close" data-close aria-label="Close">${I('x')}</button>
  </div>
  <div class="lojo-modal__body">
    <p>lojo stops using its 42 passages. Approved answers that cite it go back to review.</p>
    <div class="lojo-modal__warn">${I('triangle-alert')}<span>7 approved answers use this source.</span></div>
  </div>
  <div class="lojo-modal__foot">
    <button class="lojo-btn lojo-btn--secondary" data-close>Cancel</button>
    <button class="lojo-btn lojo-btn--danger-solid" data-close>Delete source</button>
  </div>
</dialog>`;

export const Default = {
  name: "Confirm",
  render: () => CONFIRM('demo-modal'),
};

export const Form = {
  name: "Form (wide)",
  render: () => `<button class="lojo-btn" data-open="demo-modal-form">${I('plus')}Add user</button>
<dialog id="demo-modal-form" class="lojo-modal lojo-modal--wide" aria-labelledby="mf-t">
  <div class="lojo-modal__head">
    <h2 id="mf-t">Add user</h2>
    <button class="lojo-close" data-close aria-label="Close">${I('x')}</button>
  </div>
  <div class="lojo-modal__body">
    <p>They get an email with a sign-in link.</p>
    <div class="lojo-field"><label class="lojo-label" for="mf-n">Name</label><input class="lojo-input" id="mf-n" value="Mina Aas"></div>
    <div class="lojo-field"><label class="lojo-label" for="mf-e">Work email</label><input class="lojo-input" id="mf-e" type="email" placeholder="name@company.com"></div>
  </div>
  <div class="lojo-modal__foot">
    <button class="lojo-btn lojo-btn--secondary" data-close>Cancel</button>
    <button class="lojo-btn" data-close>Send invite</button>
  </div>
</dialog>`,
};

export const Open = {
  name: "Open (static preview)",
  render: () => `<div style="min-height:340px;display:grid;place-items:center;background:rgb(36 26 20/.35);border-radius:12px;padding:24px">
  <div class="lojo-modal" style="position:static;display:block" role="dialog" aria-labelledby="mo-t">
    <div class="lojo-modal__head"><h2 id="mo-t">Delete Billing FAQ?</h2><button class="lojo-close" aria-label="Close">${I('x')}</button></div>
    <div class="lojo-modal__body"><p>lojo stops using its 42 passages. Approved answers that cite it go back to review.</p></div>
    <div class="lojo-modal__foot"><button class="lojo-btn lojo-btn--secondary">Cancel</button><button class="lojo-btn lojo-btn--danger-solid">Delete source</button></div>
  </div>
</div>`,
};

