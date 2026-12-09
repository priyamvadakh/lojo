// Select stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Forms/Select",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "Picks one option from a list.\n\n**Anatomy**\n\n1. Label\n2. Field (40px, chevron on the end)\n3. Options\n\n**Do**\n\n- Use for 5 or more options.\n\n**Don't**\n\n- Do not use for fewer options. Use radios.\n\n**Accessibility**\n\n- Uses the native select.\n\n**Classes**: `lojo-select`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

const DEMO = (id) => `<div class="lojo-field">
  <label class="lojo-label" for="${id}">Role</label>
  <select class="lojo-select" id="${id}">
    <option>Reviewer</option>
    <option>Approver</option>
    <option>Admin</option>
    <option>Viewer</option>
  </select>
</div>`;

export const Default = {
  name: "Default",
  render: () => DEMO('se1'),
};

