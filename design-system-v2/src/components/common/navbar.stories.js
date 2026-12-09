// Navbar stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Common/Navbar",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "Horizontal navigation between sections of the same area.\n\n**Anatomy**\n\n1. Container\n2. Links\n3. Current item\n\n**Do**\n\n- Use 3 to 7 items.\n\n**Don't**\n\n- Do not mix links and buttons.\n\n**Accessibility**\n\n- Mark the current item with aria-current=\"page\".\n\n**Classes**: `lojo-navbar`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const Default = {
  name: "Default",
  render: () => "<nav class=\"lojo-navbar\" aria-label=\"Account\">\n  <a href=\"#\" aria-current=\"page\">Overview</a>\n  <a href=\"#\">Applications</a>\n  <a href=\"#\">Payments</a>\n  <a href=\"#\">Settings</a>\n</nav>",
};

export const RTL = {
  render: () => `<div dir="rtl" lang="ar">${"<nav class=\"lojo-navbar\" aria-label=\"Account\">\n  <a href=\"#\" aria-current=\"page\">Overview</a>\n  <a href=\"#\">Applications</a>\n  <a href=\"#\">Payments</a>\n  <a href=\"#\">Settings</a>\n</nav>"}</div>`,
};

