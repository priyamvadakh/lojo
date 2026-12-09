// Textarea stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Forms/Textarea",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "A multi-line text field.\n\n**Anatomy**\n\n1. Label\n2. Hint\n3. Field (90px minimum, grows by dragging)\n\n**Do**\n\n- Size it to the expected answer.\n\n**Don't**\n\n- Do not limit length without saying so.\n\n**Accessibility**\n\n- Announce the character limit in the hint.\n\n**Classes**: `lojo-textarea`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

const DEMO = (id) => `<div class="lojo-field">
  <label class="lojo-label" for="${id}">Reason for rejecting</label>
  <span class="lojo-hint" id="${id}h">lojo uses this to write the draft again. Up to 500 characters.</span>
  <textarea class="lojo-textarea" id="${id}" aria-describedby="${id}h">The refund window is 30 days, not 14.</textarea>
</div>`;

export const Default = {
  name: "Default",
  render: () => DEMO('ta1'),
};

