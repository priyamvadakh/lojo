// Status pill stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Custom/Status pill",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "Shows whether something is running: a coloured dot and one word.\n\n**Anatomy**\n\n1. Container\n2. Dot\n3. Label\n\n**Do**\n\n- Use for agents, sources and connectors: things that run.\n\n**Don't**\n\n- Do not use for review states of a draft: use a Badge.\n\n**Accessibility**\n\n- The label carries the meaning; the dot is decorative.\n\n**Classes**: `lojo-spill`, `lojo-spill--active`, `lojo-spill--attention`, `lojo-spill--paused`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const Statuses = {
  name: "Statuses",
  render: () => "<div style=\"display:flex;gap:8px\">\n  <span class=\"lojo-spill lojo-spill--active\">\n    <i aria-hidden=\"true\">\n    </i>Active</span>\n    <span class=\"lojo-spill lojo-spill--attention\">\n      <i aria-hidden=\"true\">\n      </i>Needs attention</span>\n      <span class=\"lojo-spill lojo-spill--paused\">\n        <i aria-hidden=\"true\">\n        </i>Paused</span>\n      </div>",
};

export const RTL = {
  render: () => `<div dir="rtl" lang="ar">${"<div style=\"display:flex;gap:8px\">\n  <span class=\"lojo-spill lojo-spill--active\">\n    <i aria-hidden=\"true\">\n    </i>Active</span>\n    <span class=\"lojo-spill lojo-spill--attention\">\n      <i aria-hidden=\"true\">\n      </i>Needs attention</span>\n      <span class=\"lojo-spill lojo-spill--paused\">\n        <i aria-hidden=\"true\">\n        </i>Paused</span>\n      </div>"}</div>`,
};

