// Card stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

const I = (n) => `<i data-lucide="${n}" class="lojo-icon" aria-hidden="true"></i>`;

export default {
  title: "Components/Common/Card",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "Groups related content and actions into one block.\n\n**Anatomy**\n\n1. Container (white, 1px line, 16px radius)\n2. Head with title and an action (optional, hairline under it)\n3. Body\n\n**Variants**\n\n- Default: a plain white card.\n- With head: `lojo-card__head` + `lojo-card__body`, like Settings panels.\n- Section: a page section with a small uppercase rose title and a soft shadow (Dashboard: Your knowledge today).\n- Filled: brand-faint background for one highlighted card.\n- Muted: grey panel for secondary blocks.\n\n**Do**\n\n- Keep cards in a group the same height and structure.\n\n**Don't**\n\n- Do not put more than two actions in a card.\n\n**Accessibility**\n\n- Use a heading inside each card so people can jump between them.\n- A clickable card is one link (`a.lojo-card`) with a focus ring.\n\n**Classes**: `lojo-card`, `lojo-card__head`, `lojo-card__body`, `lojo-card--section`, `lojo-card__eyebrow`, `lojo-card--filled`, `lojo-card--muted`, `lojo-card--link`, `lojo-card--media`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

const DEMO = `<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:1rem;align-items:start">
  <article class="lojo-card">
    <span class="lojo-badge lojo-badge--ok" style="align-self:flex-start">Connected</span>
    <h3>Billing FAQ</h3>
    <p>42 passages · synced 2 hours ago</p>
    <a class="lojo-btn lojo-btn--secondary lojo-btn--sm" href="#" style="align-self:flex-start">Open source</a>
  </article>
  <article class="lojo-card">
    <div class="lojo-card__head">
      <h3>Workspace</h3>
      <button class="lojo-btn lojo-btn--ghost lojo-btn--sm">Edit</button>
    </div>
    <div class="lojo-card__body">
      <p>Oslo · 4 users · 3 sources</p>
      <p>Answers are shared only after a person approves them.</p>
    </div>
  </article>
  <a class="lojo-card lojo-card--filled" href="#">
    <h3>Review 11 drafts</h3>
    <p>Approve, edit or reject with a reason.</p>
  </a>
</div>`;

export const Variants = {
  name: "Variants",
  render: () => DEMO,
};

export const Section = {
  name: "Section",
  render: () => `<section class="lojo-card lojo-card--section">
  <div class="lojo-card__eyebrow"><h2>Since you last looked</h2><span>· Oslo</span><a href="#">See all</a></div>
  <div style="display:flex;gap:12px;align-items:flex-start">
    <span class="lojo-empty__icon" style="width:40px;height:40px;border-radius:12px;margin:0;background:var(--neutral-100);color:var(--text)">${I('refresh-cw')}</span>
    <div><b>2 rejected drafts were written again</b><p>Using your reasons · overnight</p></div>
  </div>
  <div style="display:flex;gap:12px;align-items:flex-start">
    <span class="lojo-empty__icon" style="width:40px;height:40px;border-radius:12px;margin:0;background:var(--neutral-100);color:var(--text)">${I('circle-help')}</span>
    <div><b>4 new questions found</b><p>In Sales call notes and Billing FAQ · yesterday</p></div>
  </div>
</section>`,
};

