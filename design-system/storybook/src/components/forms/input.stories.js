// Input stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Forms/Input",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "A single-line text field.\n\n**Anatomy**\n\n1. Label\n2. Field (40px, 11px radius, rose ring on focus)\n3. Prefix or leading icon (optional)\n\n**Do**\n\n- Size the field to the expected answer.\n\n**Don't**\n\n- Do not disable copy and paste.\n\n**Accessibility**\n\n- Use the right type and autocomplete values.\n- A search field without a visible label needs aria-label.\n\n**Classes**: `lojo-input`, `lojo-input-group`, `lojo-addon`, `lojo-input-icon`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

const DEMO = `<div style="display:grid;gap:1rem">
  <div class="lojo-field">
    <label class="lojo-label" for="in1">Source name</label>
    <input class="lojo-input" id="in1" placeholder="Billing FAQ">
  </div>
  <div class="lojo-field">
    <label class="lojo-label" for="in2">Workspace ID</label>
    <input class="lojo-input" id="in2" disabled value="oslo-7f3a">
  </div>
  <div class="lojo-field">
    <label class="lojo-label" for="in3">Help centre address</label>
    <div class="lojo-input-group">
      <span class="lojo-addon">https://</span>
      <input class="lojo-input" id="in3" value="help.drapewell.com">
    </div>
  </div>
  <div class="lojo-field">
    <span class="lojo-input-icon">
      <i data-lucide="search" class="lojo-icon" aria-hidden="true"></i>
      <input class="lojo-input" type="search" aria-label="Search questions" placeholder="Search questions">
    </span>
  </div>
</div>`;

export const States = {
  name: "States",
  render: () => DEMO,
};

