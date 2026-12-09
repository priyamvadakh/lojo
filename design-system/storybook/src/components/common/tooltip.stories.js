// Tooltip stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

const I = (n) => `<i data-lucide="${n}" class="lojo-icon" aria-hidden="true"></i>`;

export default {
  title: "Components/Common/Tooltip",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "A short hint shown on hover or keyboard focus.\n\n**Anatomy**\n\n1. Trigger (often the round info button)\n2. Tip (ink bubble, white text)\n\n**Variants**\n\n- Default: above the trigger, centred.\n- Below / start: change the position near edges.\n- Light: white card with a title, for a longer hint.\n\n**Do**\n\n- Use only for short helper text.\n\n**Don't**\n\n- Do not hide key information in a tooltip.\n\n**Accessibility**\n\n- Shows on focus as well as hover.\n- Linked with aria-describedby.\n\n**Classes**: `lojo-tooltip`, `lojo-tooltip--below`, `lojo-tooltip--start`, `lojo-tooltip--light`, `lojo-tooltip__i`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

const DEMO = `<div style="display:flex;gap:3rem;align-items:center;padding:110px 24px 24px;flex-wrap:wrap">
  <span style="display:inline-flex;align-items:center;gap:4px;font-weight:600">Gaps
    <span class="lojo-tooltip">
      <button class="lojo-tooltip__i" aria-describedby="tt1" aria-label="About gaps">${I('info')}</button>
      <span role="tooltip" id="tt1">Topics your sources mention but never explain.</span>
    </span>
  </span>
  <span class="lojo-tooltip">
    <button class="lojo-btn lojo-btn--icon lojo-btn--secondary" aria-describedby="tt2" aria-label="Search">${I('search')}</button>
    <span role="tooltip" id="tt2">Search drafts</span>
  </span>
  <span class="lojo-tooltip lojo-tooltip--light">
    <button class="lojo-badge lojo-badge--bad" style="border:0;cursor:help" aria-describedby="tt3">No source</button>
    <span role="tooltip" id="tt3"><b>No source</b>No document answers this question yet. Ask a person or add a source.</span>
  </span>
</div>`;

export const Default = {
  name: "Default",
  render: () => DEMO,
};

export const AlwaysVisible = {
  name: "Visible (preview)",
  render: () => `<div style="padding:70px 24px 24px 140px">
  <span class="lojo-tooltip">
    <button class="lojo-tooltip__i" aria-describedby="tt4" aria-label="About review progress">${I('info')}</button>
    <span role="tooltip" id="tt4" style="opacity:1;transform:translate(-50%,0)">Drafts you approved or rejected, out of all drafts.</span>
  </span>
</div>`,
};

