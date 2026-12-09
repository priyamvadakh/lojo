// Banner stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Common/Banner",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "A full-width message at the top of a page for site-wide notices.\n\n**Anatomy**\n\n1. Container\n2. Message\n3. Optional link\n\n**Do**\n\n- Use for one message at a time.\n\n**Don't**\n\n- Do not use for form errors. Use a callout.\n\n**Accessibility**\n\n- Give the banner a landmark label so it can be found.\n\n**Classes**: `lojo-banner`, `lojo-banner--secondary`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const DefaultAndSecondary = {
  name: "Default and secondary",
  render: () => "<div style=\"display:grid;gap:.75rem\">\n  <div class=\"lojo-banner\" role=\"region\" aria-label=\"Notice\">This is a new service. <a href=\"#\">Give feedback</a>\n</div>\n<div class=\"lojo-banner lojo-banner--secondary\" role=\"region\" aria-label=\"Notice\">Planned maintenance on Friday from 22:00. <a href=\"#\">Details</a>\n</div>\n</div>",
};

export const RTL = {
  render: () => `<div dir="rtl" lang="ar">${"<div style=\"display:grid;gap:.75rem\">\n  <div class=\"lojo-banner\" role=\"region\" aria-label=\"Notice\">This is a new service. <a href=\"#\">Give feedback</a>\n</div>\n<div class=\"lojo-banner lojo-banner--secondary\" role=\"region\" aria-label=\"Notice\">Planned maintenance on Friday from 22:00. <a href=\"#\">Details</a>\n</div>\n</div>"}</div>`,
};

