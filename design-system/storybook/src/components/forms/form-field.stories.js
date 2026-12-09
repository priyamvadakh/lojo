// Form field stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Forms/Form field",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "The wrapper that holds a label, hint, control and error.\n\n**Anatomy**\n\n1. Label (13px, semibold)\n2. Hint (muted)\n3. Control (40px, 11px radius)\n4. Error message (red, with an alert icon)\n\n**Do**\n\n- Put the error above the input.\n- Say how to fix it.\n\n**Don't**\n\n- Do not use placeholder as the label.\n\n**Accessibility**\n\n- Link hint and error with aria-describedby.\n- Set aria-invalid on error.\n- The control border passes 3:1 against white.\n\n**Classes**: `lojo-field`, `lojo-label`, `lojo-hint`, `lojo-error-msg`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

const DEMO = `<div style="display:grid;gap:1.5rem">
  <div class="lojo-field">
    <label class="lojo-label" for="ff1">Workspace name <span class="req" aria-hidden="true">*</span></label>
    <span class="lojo-hint" id="ff1h">People see this in the sidebar.</span>
    <input class="lojo-input" id="ff1" aria-describedby="ff1h" required value="Oslo">
  </div>
  <div class="lojo-field">
    <label class="lojo-label" for="ff2">Work email</label>
    <span class="lojo-error-msg" id="ff2e"><i data-lucide="circle-alert" class="lojo-icon" aria-hidden="true"></i>Enter an email like name@company.com</span>
    <input class="lojo-input" id="ff2" type="email" aria-invalid="true" aria-describedby="ff2e" value="mina@">
  </div>
</div>`;

export const DefaultAndError = {
  name: "Default and error",
  render: () => DEMO,
};

