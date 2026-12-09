// Tabs stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Common/Tabs",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "Switches between related views in the same space.\n\n**Anatomy**\n\n1. Tab list\n2. Tabs\n3. Panels\n\n**Do**\n\n- Use short labels.\n- Order tabs by importance.\n\n**Don't**\n\n- Do not use tabs for steps in a process.\n\n**Accessibility**\n\n- Arrow keys move between tabs. Tab moves into the panel.\n- Uses the ARIA tabs pattern.\n\n**Classes**: `lojo-tabs`, `lojo-tabs--pills`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const Underline = {
  name: "Underline",
  render: () => "<div class=\"lojo-tabs\" data-tabs>\n  <div role=\"tablist\" aria-label=\"Service info\">\n    <button role=\"tab\" aria-selected=\"true\">Overview</button>\n    <button role=\"tab\" aria-selected=\"false\" tabindex=\"-1\">Requirements</button>\n    <button role=\"tab\" aria-selected=\"false\" tabindex=\"-1\">Fees</button>\n  </div>\n  <div role=\"tabpanel\">What the service is and who it is for.</div>\n  <div role=\"tabpanel\" hidden>Documents you need before you start.</div>\n  <div role=\"tabpanel\" hidden>The service costs nothing.</div>\n</div>",
};

export const Pills = {
  name: "Pills",
  render: () => "<div class=\"lojo-tabs lojo-tabs--pills\" data-tabs>\n  <div role=\"tablist\" aria-label=\"Period\">\n    <button role=\"tab\" aria-selected=\"true\">Monthly</button>\n    <button role=\"tab\" aria-selected=\"false\" tabindex=\"-1\">Yearly</button>\n  </div>\n  <div role=\"tabpanel\">Monthly view</div>\n  <div role=\"tabpanel\" hidden>Yearly view</div>\n</div>",
};

export const RTL = {
  render: () => `<div dir="rtl" lang="ar">${"<div class=\"lojo-tabs\" data-tabs>\n  <div role=\"tablist\" aria-label=\"Service info\">\n    <button role=\"tab\" aria-selected=\"true\">Overview</button>\n    <button role=\"tab\" aria-selected=\"false\" tabindex=\"-1\">Requirements</button>\n    <button role=\"tab\" aria-selected=\"false\" tabindex=\"-1\">Fees</button>\n  </div>\n  <div role=\"tabpanel\">What the service is and who it is for.</div>\n  <div role=\"tabpanel\" hidden>Documents you need before you start.</div>\n  <div role=\"tabpanel\" hidden>The service costs nothing.</div>\n</div>"}</div>`,
};


export const InboxPills = {
  name: "Inbox pills (lojo)",
  render: () => `<div class="lojo-tabs lojo-tabs--pills" data-tabs>
  <div role="tablist" aria-label="Inbox views">
    <button role="tab" aria-selected="false" tabindex="-1"><i data-lucide="triangle-alert" class="lojo-icon" aria-hidden="true"></i>To review <span class="lojo-tabs__n">962</span></button>
    <button role="tab" aria-selected="true"><i data-lucide="circle-help" class="lojo-icon" aria-hidden="true"></i>Needs an answer <span class="lojo-tabs__n">160</span></button>
    <button role="tab" aria-selected="false" tabindex="-1"><i data-lucide="sparkles" class="lojo-icon" aria-hidden="true"></i>Approved <span class="lojo-tabs__n">9</span></button>
    <button role="tab" aria-selected="false" tabindex="-1"><i data-lucide="puzzle" class="lojo-icon" aria-hidden="true"></i>Gaps <span class="lojo-tabs__n">126</span></button>
    <button role="tab" aria-selected="false" tabindex="-1" aria-disabled="true"><i data-lucide="ban" class="lojo-icon" aria-hidden="true"></i>Left out <span class="lojo-tabs__n">0</span></button>
  </div>
  <div role="tabpanel">Questions that no document answers yet.</div>
</div>`,
};
