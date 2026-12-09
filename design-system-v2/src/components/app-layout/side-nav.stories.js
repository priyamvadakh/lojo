// Side navigation stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/App layout/Side navigation",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "The main navigation of the application, grouped by section.\n\n**Anatomy**\n\n1. Container\n2. Section label\n3. Item (icon + label + count)\n4. Current item\n\n**Do**\n\n- Use 5 to 9 top items.\n- Group items under short section labels.\n\n**Don't**\n\n- Do not nest more than one level.\n\n**Accessibility**\n\n- Mark the current page with aria-current=\"page\".\n- Collapsed items keep an aria-label.\n\n**Classes**: `lojo-sidenav`, `lojo-sidenav--collapsed`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const Expanded = {
  name: "Expanded",
  render: () => "<nav class=\"lojo-sidenav\" aria-label=\"Main\">\n  <a href=\"#\" aria-current=\"page\">\n    <i data-lucide=\"layout-dashboard\" class=\"lojo-icon\" aria-hidden=\"true\">\n    </i>\n    <span>Dashboard</span>\n  </a>\n  <a href=\"#\">\n    <i data-lucide=\"list\" class=\"lojo-icon\" aria-hidden=\"true\">\n    </i>\n    <span>Requests</span>\n    <b class=\"count\">12</b>\n  </a>\n  <h6>Admin</h6>\n  <a href=\"#\">\n    <i data-lucide=\"settings\" class=\"lojo-icon\" aria-hidden=\"true\">\n    </i>\n    <span>Settings</span>\n  </a>\n</nav>",
};

export const Collapsed = {
  name: "Collapsed",
  render: () => "<nav class=\"lojo-sidenav lojo-sidenav--collapsed\" aria-label=\"Main\">\n  <a href=\"#\" aria-current=\"page\" aria-label=\"Dashboard\">\n    <i data-lucide=\"layout-dashboard\" class=\"lojo-icon\" aria-hidden=\"true\">\n    </i>\n    <span>Dashboard</span>\n  </a>\n  <a href=\"#\" aria-label=\"Requests\">\n    <i data-lucide=\"list\" class=\"lojo-icon\" aria-hidden=\"true\">\n    </i>\n    <span>Requests</span>\n  </a>\n  <a href=\"#\" aria-label=\"Settings\">\n    <i data-lucide=\"settings\" class=\"lojo-icon\" aria-hidden=\"true\">\n    </i>\n    <span>Settings</span>\n  </a>\n</nav>",
};

export const RTL = {
  render: () => `<div dir="rtl" lang="ar">${"<nav class=\"lojo-sidenav\" aria-label=\"Main\">\n  <a href=\"#\" aria-current=\"page\">\n    <i data-lucide=\"layout-dashboard\" class=\"lojo-icon\" aria-hidden=\"true\">\n    </i>\n    <span>Dashboard</span>\n  </a>\n  <a href=\"#\">\n    <i data-lucide=\"list\" class=\"lojo-icon\" aria-hidden=\"true\">\n    </i>\n    <span>Requests</span>\n    <b class=\"count\">12</b>\n  </a>\n  <h6>Admin</h6>\n  <a href=\"#\">\n    <i data-lucide=\"settings\" class=\"lojo-icon\" aria-hidden=\"true\">\n    </i>\n    <span>Settings</span>\n  </a>\n</nav>"}</div>`,
};

