// Dropdown stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Common/Dropdown",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "A button that opens a short list of actions or links.\n\n**Anatomy**\n\n1. Trigger button\n2. Menu panel\n3. Items\n\n**Do**\n\n- Keep to 7 items or fewer.\n\n**Don't**\n\n- Do not hide the main action in a dropdown.\n\n**Accessibility**\n\n- Esc closes the menu. Tab moves through items.\n\n**Classes**: `lojo-dropdown`, `lojo-dropdown__menu`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const Default = {
  name: "Default",
  render: () => "<details class=\"lojo-dropdown\">\n  <summary class=\"lojo-btn lojo-btn--outline\">Options <i data-lucide=\"chevron-down\" class=\"lojo-icon\" aria-hidden=\"true\">\n  </i>\n</summary>\n<ul class=\"lojo-dropdown__menu\">\n  <li>\n    <a href=\"#\">Edit</a>\n  </li>\n  <li>\n    <a href=\"#\">Duplicate</a>\n  </li>\n  <li>\n    <button>Delete</button>\n  </li>\n</ul>\n</details>",
};

export const RTL = {
  render: () => `<div dir="rtl" lang="ar">${"<details class=\"lojo-dropdown\">\n  <summary class=\"lojo-btn lojo-btn--outline\">Options <i data-lucide=\"chevron-down\" class=\"lojo-icon\" aria-hidden=\"true\">\n  </i>\n</summary>\n<ul class=\"lojo-dropdown__menu\">\n  <li>\n    <a href=\"#\">Edit</a>\n  </li>\n  <li>\n    <a href=\"#\">Duplicate</a>\n  </li>\n  <li>\n    <button>Delete</button>\n  </li>\n</ul>\n</details>"}</div>`,
};

