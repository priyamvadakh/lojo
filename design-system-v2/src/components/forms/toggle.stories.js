// Toggle stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Forms/Toggle",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "Switches a setting on or off right away.\n\n**Anatomy**\n\n1. Track\n2. Thumb\n3. Label\n\n**Do**\n\n- Use when the change applies at once.\n\n**Don't**\n\n- Do not use inside forms that need submit.\n\n**Accessibility**\n\n- Uses role=\"switch\".\n\n**Classes**: `lojo-toggle`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const Default = {
  name: "Default",
  render: () => "<div style=\"display:grid;gap:1rem\">\n  <label class=\"lojo-toggle\">\n    <input type=\"checkbox\" role=\"switch\" checked> Email notifications</label>\n    <label class=\"lojo-toggle\">\n      <input type=\"checkbox\" role=\"switch\"> Dark mode</label>\n    </div>",
};

export const RTL = {
  render: () => `<div dir="rtl" lang="ar">${"<div style=\"display:grid;gap:1rem\">\n  <label class=\"lojo-toggle\">\n    <input type=\"checkbox\" role=\"switch\" checked> Email notifications</label>\n    <label class=\"lojo-toggle\">\n      <input type=\"checkbox\" role=\"switch\"> Dark mode</label>\n    </div>"}</div>`,
};

