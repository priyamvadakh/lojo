// Popover stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

const I = (n) => `<i data-lucide="${n}" class="lojo-icon" aria-hidden="true"></i>`;

export default {
  title: "Components/Common/Popover",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "A small panel with extra information, opened on click.\n\n**Anatomy**\n\n1. Trigger\n2. Panel (white, 14px radius, deep soft shadow)\n3. Title (Outfit)\n4. Body\n5. Footer note (optional)\n\n**Do**\n\n- Keep content short.\n\n**Don't**\n\n- Do not put form fields in a popover.\n\n**Accessibility**\n\n- Opens on click, not hover, so it works on touch and keyboard.\n\n**Classes**: `lojo-popover`, `lojo-popover__panel`, `lojo-popover__panel--end`, `lojo-popover__panel--up`, `lojo-popover__foot`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

const DEMO = `<div style="min-height:220px">
<details class="lojo-popover" open>
  <summary class="lojo-btn lojo-btn--secondary lojo-btn--sm">${I('file-text')}Billing FAQ</summary>
  <div class="lojo-popover__panel">
    <h4>Billing FAQ</h4>
    <p>“Refunds are paid back to the original card within 5 working days.”</p>
    <p>Section 3 · Refunds</p>
    <div class="lojo-popover__foot">${I('circle-check')}Approved by Jakob Strand</div>
  </div>
</details>
</div>`;

export const Default = {
  name: "Default",
  render: () => DEMO,
};

