// Tabs stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

const I = (n) => `<i data-lucide="${n}" class="lojo-icon" aria-hidden="true"></i>`;

export default {
  title: "Components/Common/Tabs",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "Switches between related views in the same space.\n\n**Anatomy**\n\n1. Tab list\n2. Tabs (icon, label, count)\n3. Panels\n\n**Variants**\n\n- Underline (default): views inside a page or panel.\n- Pills: list filters at the top of Inbox and Users. Dashed at rest, grey when selected.\n- Chips: onboarding switches on Sources and Insights. Ink fill when selected.\n\n**Do**\n\n- Use short labels.\n- Show a count when it helps people choose.\n\n**Don't**\n\n- Do not use tabs for steps in a process.\n\n**Accessibility**\n\n- Arrow keys move between tabs. Tab moves into the panel.\n- Uses the ARIA tabs pattern. Every tab is at least 40px tall.\n\n**Classes**: `lojo-tabs`, `lojo-tabs--pills`, `lojo-tabs--chips`, `lojo-tabs__n`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

const UNDERLINE = `<div class="lojo-tabs" data-tabs>
  <div role="tablist" aria-label="Draft">
    <button role="tab" aria-selected="true">Answer</button>
    <button role="tab" aria-selected="false" tabindex="-1">Sources <span class="lojo-tabs__n">3</span></button>
    <button role="tab" aria-selected="false" tabindex="-1">History</button>
  </div>
  <div role="tabpanel">The answer lojo wrote, ready for review.</div>
  <div role="tabpanel" hidden>Billing FAQ, Sales call notes and the Security overview.</div>
  <div role="tabpanel" hidden>Written 9 Dec. Rejected once, written again.</div>
</div>`;

export const Underline = {
  name: "Underline",
  render: () => UNDERLINE,
};

export const Pills = {
  name: "Pills",
  render: () => `<div class="lojo-tabs lojo-tabs--pills" data-tabs>
  <div role="tablist" aria-label="Users">
    <button role="tab" aria-selected="true">${I('layout-grid')}All <span class="lojo-tabs__n">4</span></button>
    <button role="tab" aria-selected="false" tabindex="-1">${I('circle-check')}Active <span class="lojo-tabs__n">2</span></button>
    <button role="tab" aria-selected="false" tabindex="-1">${I('mail')}Not signed in yet <span class="lojo-tabs__n">1</span></button>
    <button role="tab" aria-selected="false" tabindex="-1">${I('ban')}Disabled <span class="lojo-tabs__n">1</span></button>
  </div>
  <div role="tabpanel">Everyone in this workspace.</div>
  <div role="tabpanel" hidden>People who have signed in.</div>
  <div role="tabpanel" hidden>Invites that are still open.</div>
  <div role="tabpanel" hidden>People who can no longer sign in.</div>
</div>`,
};

export const Chips = {
  name: "Chips",
  render: () => `<div class="lojo-tabs lojo-tabs--chips" data-tabs>
  <div role="tablist" aria-label="Add sources">
    <button role="tab" aria-selected="true">${I('upload')}Upload <span class="lojo-tabs__n">2</span></button>
    <button role="tab" aria-selected="false" tabindex="-1">${I('globe')}Website</button>
    <button role="tab" aria-selected="false" tabindex="-1">${I('book-open')}Help centre</button>
  </div>
  <div role="tabpanel">Drop PDFs, Word files or slides.</div>
  <div role="tabpanel" hidden>Paste a link. lojo reads the pages under it.</div>
  <div role="tabpanel" hidden>Connect Zendesk or Intercom.</div>
</div>`,
};

export const InboxPills = {
  name: "Inbox pills (lojo)",
  render: () => `<div class="lojo-tabs lojo-tabs--pills" data-tabs>
  <div role="tablist" aria-label="Inbox views">
    <button role="tab" aria-selected="false" tabindex="-1">${I('triangle-alert')}To review <span class="lojo-tabs__n">962</span></button>
    <button role="tab" aria-selected="true">${I('circle-help')}Needs an answer <span class="lojo-tabs__n">160</span></button>
    <button role="tab" aria-selected="false" tabindex="-1">${I('sparkles')}Approved <span class="lojo-tabs__n">9</span></button>
    <button role="tab" aria-selected="false" tabindex="-1">${I('puzzle')}Gaps <span class="lojo-tabs__n">126</span></button>
    <button role="tab" aria-selected="false" tabindex="-1" aria-disabled="true">${I('ban')}Left out <span class="lojo-tabs__n">0</span></button>
  </div>
  <div role="tabpanel">Questions that no document answers yet.</div>
</div>`,
};

