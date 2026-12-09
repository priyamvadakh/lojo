// Pagination stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Common/Pagination",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "Moves between pages of results.\n\n**Anatomy**\n\n1. Previous\n2. Page numbers\n3. Next\n\n**Do**\n\n- Show the first, last and nearby pages.\n\n**Don't**\n\n- Do not use for fewer than 2 pages.\n\n**Accessibility**\n\n- Arrows need aria-label.\n- Mark the current page with aria-current.\n\n**Classes**: `lojo-pagination`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const Default = {
  name: "Default",
  render: () => "<nav class=\"lojo-pagination\" aria-label=\"Pagination\">\n  <ul>\n    <li>\n      <a href=\"#\" aria-label=\"Previous page\">\n        <i data-lucide=\"chevron-left\" class=\"lojo-icon lojo-flip\" aria-hidden=\"true\">\n        </i>\n      </a>\n    </li>\n    <li>\n      <a href=\"#\">1</a>\n    </li>\n    <li>\n      <a href=\"#\" aria-current=\"page\">2</a>\n    </li>\n    <li>\n      <a href=\"#\">3</a>\n    </li>\n    <li>\n      <a href=\"#\">&hellip;</a>\n    </li>\n    <li>\n      <a href=\"#\">9</a>\n    </li>\n    <li>\n      <a href=\"#\" aria-label=\"Next page\">\n        <i data-lucide=\"chevron-right\" class=\"lojo-icon lojo-flip\" aria-hidden=\"true\">\n        </i>\n      </a>\n    </li>\n  </ul>\n</nav>",
};

export const RTL = {
  render: () => `<div dir="rtl" lang="ar">${"<nav class=\"lojo-pagination\" aria-label=\"Pagination\">\n  <ul>\n    <li>\n      <a href=\"#\" aria-label=\"Previous page\">\n        <i data-lucide=\"chevron-left\" class=\"lojo-icon lojo-flip\" aria-hidden=\"true\">\n        </i>\n      </a>\n    </li>\n    <li>\n      <a href=\"#\">1</a>\n    </li>\n    <li>\n      <a href=\"#\" aria-current=\"page\">2</a>\n    </li>\n    <li>\n      <a href=\"#\">3</a>\n    </li>\n    <li>\n      <a href=\"#\">&hellip;</a>\n    </li>\n    <li>\n      <a href=\"#\">9</a>\n    </li>\n    <li>\n      <a href=\"#\" aria-label=\"Next page\">\n        <i data-lucide=\"chevron-right\" class=\"lojo-icon lojo-flip\" aria-hidden=\"true\">\n        </i>\n      </a>\n    </li>\n  </ul>\n</nav>"}</div>`,
};

