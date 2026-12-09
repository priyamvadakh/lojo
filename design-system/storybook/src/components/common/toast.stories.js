// Toast stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

const I = (n) => `<i data-lucide="${n}" class="lojo-icon" aria-hidden="true"></i>`;

export default {
  title: "Components/Common/Toast",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "A short message that confirms an action, then disappears.\n\n**Anatomy**\n\n1. Region (bottom centre)\n2. Toast (ink, 12px radius)\n3. Icon (optional)\n4. Message\n5. Undo (optional)\n\n**Variants**\n\n- Default: confirmations (Draft approved).\n- Error: light red, stays until closed (Could not save).\n\n**Do**\n\n- Use for confirmations. Offer Undo when the action can be reversed.\n\n**Don't**\n\n- Do not put long text or links in a toast.\n\n**Accessibility**\n\n- The region uses role=\"status\" so screen readers announce it.\n- Stays at least 5 seconds.\n\n**Classes**: `lojo-toast-region`, `lojo-toast`, `lojo-toast--success`, `lojo-toast--error`, `lojo-toast__undo`, `lojo-toast--static`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const Trigger = {
  name: "Trigger",
  render: () => `<button class="lojo-btn" data-toast="Draft approved">Approve</button>`,
};

const STATIC = `<div style="display:grid;gap:12px;justify-items:start">
  <div class="lojo-toast lojo-toast--static lojo-toast--success">${I('circle-check')}<span>Draft approved</span><button class="lojo-toast__undo">Undo</button></div>
  <div class="lojo-toast lojo-toast--static">Invite sent to mina@lojo.ai</div>
  <div class="lojo-toast lojo-toast--static lojo-toast--error" role="alert">${I('circle-alert')}<span>Could not sync Billing FAQ.</span><button class="lojo-toast__undo">Try again</button></div>
</div>`;

export const Variants = {
  name: "Variants",
  render: () => STATIC,
};

