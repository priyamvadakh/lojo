// Stat card stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/App layout/Stat card",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "Shows one key number on a dashboard.\n\n**Anatomy**\n\n1. Container\n2. Value\n3. Label\n\n**Do**\n\n- Use a short label.\n- Show units.\n\n**Don't**\n\n- Do not show more than 6 at once.\n\n**Accessibility**\n\n- Keep value and label in the same element order as they read.\n\n**Classes**: `lojo-stat`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const Group = {
  name: "Group",
  render: () => "<div style=\"display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:1rem\">\n  <div class=\"lojo-stat\">\n    <div class=\"v\">128</div>\n    <div class=\"l\">Open requests</div>\n  </div>\n  <div class=\"lojo-stat\">\n    <div class=\"v\">3.2 days</div>\n    <div class=\"l\">Average time</div>\n  </div>\n  <div class=\"lojo-stat\">\n    <div class=\"v\">97%</div>\n    <div class=\"l\">On time</div>\n  </div>\n</div>",
};

export const RTL = {
  render: () => `<div dir="rtl" lang="ar">${"<div style=\"display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:1rem\">\n  <div class=\"lojo-stat\">\n    <div class=\"v\">128</div>\n    <div class=\"l\">Open requests</div>\n  </div>\n  <div class=\"lojo-stat\">\n    <div class=\"v\">3.2 days</div>\n    <div class=\"l\">Average time</div>\n  </div>\n  <div class=\"lojo-stat\">\n    <div class=\"v\">97%</div>\n    <div class=\"l\">On time</div>\n  </div>\n</div>"}</div>`,
};

