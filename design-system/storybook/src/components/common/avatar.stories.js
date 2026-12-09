// Avatar stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Common/Avatar",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "Shows a person, company or workspace with initials or a photo.\n\n**Anatomy**\n\n1. Container (circle for people, rounded square for companies)\n2. Initials or image\n\n**Tones**\n\nPick one of four tones from the name, so the same person always gets the same colour: rose, violet, amber, green.\n\n**Do**\n\n- Use one initial in tables, two in larger spots.\n- Show the name next to the avatar.\n\n**Don't**\n\n- Do not use an avatar as the only label for a person.\n\n**Accessibility**\n\n- Add the name as alt text, or hide the avatar with aria-hidden when the name is next to it.\n\n**Classes**: `lojo-avatar`, `lojo-avatar--sm`, `lojo-avatar--lg`, `lojo-avatar--rose`, `lojo-avatar--violet`, `lojo-avatar--amber`, `lojo-avatar--green`, `lojo-avatar--org`, `lojo-avatar--square`, `lojo-avatar--pending`, `lojo-avatar-group`, `lojo-avatar--more`, `lojo-person`, `lojo-person__name`, `lojo-person__sub`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

const DEMO = `<div style="display:grid;gap:1.5rem">
  <div style="display:flex;gap:1rem;align-items:center;flex-wrap:wrap">
    <span class="lojo-avatar lojo-avatar--sm lojo-avatar--amber" aria-label="Bob Builder" role="img">B</span>
    <span class="lojo-avatar lojo-avatar--green" aria-label="Jakob Strand" role="img">JS</span>
    <span class="lojo-avatar lojo-avatar--lg lojo-avatar--rose" aria-label="Sadaf Farman" role="img">SF</span>
    <span class="lojo-avatar lojo-avatar--violet" aria-label="Oslo team" role="img">O</span>
    <span class="lojo-avatar lojo-avatar--org lojo-avatar--lg" aria-label="Drapewell" role="img">D</span>
    <span class="lojo-avatar lojo-avatar--pending" aria-label="Mina Aas, invited" role="img">M</span>
  </div>
  <div style="display:flex;gap:2rem;align-items:center;flex-wrap:wrap">
    <div class="lojo-avatar-group" aria-label="Approvers: Sadaf, Jakob, Mina and 3 more" role="img">
      <span class="lojo-avatar lojo-avatar--sm lojo-avatar--rose">S</span>
      <span class="lojo-avatar lojo-avatar--sm lojo-avatar--green">J</span>
      <span class="lojo-avatar lojo-avatar--sm lojo-avatar--amber">M</span>
      <span class="lojo-avatar lojo-avatar--sm lojo-avatar--more">+3</span>
    </div>
    <span class="lojo-person">
      <span class="lojo-avatar lojo-avatar--sm lojo-avatar--green" aria-hidden="true">J</span>
      <span><span class="lojo-person__name">Jakob Strand</span><span class="lojo-person__sub">jakob@lojo.ai</span></span>
    </span>
  </div>
</div>`;

export const SizesAndGroup = {
  name: "Tones, shapes and group",
  render: () => DEMO,
};

