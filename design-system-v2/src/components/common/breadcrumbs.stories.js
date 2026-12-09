// Breadcrumbs stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Common/Breadcrumbs",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "Shows where the page sits in the site and lets people move up a level.\n\n**Anatomy**\n\n1. Nav landmark\n2. Ordered list\n3. Links\n4. Current page\n\n**Do**\n\n- Place at the top of the page, under the header.\n\n**Don't**\n\n- Do not use on the home page.\n\n**Accessibility**\n\n- Wrap in nav with aria-label=\"Breadcrumb\". Mark the last item with aria-current=\"page\".\n\n**Classes**: `lojo-breadcrumbs`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const Default = {
  name: "Default",
  render: () => "<nav class=\"lojo-breadcrumbs\" aria-label=\"Breadcrumb\">\n  <ol>\n    <li>\n      <a href=\"#\">Home</a>\n    </li>\n    <li>\n      <a href=\"#\">Services</a>\n    </li>\n    <li>\n      <span aria-current=\"page\">Renew licence</span>\n    </li>\n  </ol>\n</nav>",
};

export const RTL = {
  render: () => `<div dir="rtl" lang="ar">${"<nav class=\"lojo-breadcrumbs\" aria-label=\"Breadcrumb\">\n  <ol>\n    <li>\n      <a href=\"#\">Home</a>\n    </li>\n    <li>\n      <a href=\"#\">Services</a>\n    </li>\n    <li>\n      <span aria-current=\"page\">Renew licence</span>\n    </li>\n  </ol>\n</nav>"}</div>`,
};

