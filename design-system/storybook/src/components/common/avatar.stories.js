// Avatar stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Common/Avatar",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "Shows a person or entity with a photo or initials.\n\n**Anatomy**\n\n1. Container\n2. Image or initials\n\n**Do**\n\n- Use initials when there is no photo.\n\n**Don't**\n\n- Do not use avatars as the only label for a person.\n\n**Accessibility**\n\n- Add the person's name as alt text or visible text nearby.\n\n**Classes**: `lojo-avatar`, `lojo-avatar--sm`, `lojo-avatar--lg`, `lojo-avatar--square`, `lojo-avatar-group`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const SizesAndGroup = {
  name: "Sizes and group",
  render: () => "<div style=\"display:flex;gap:1.5rem;align-items:center\">\n  <span class=\"lojo-avatar lojo-avatar--sm\">AK</span>\n  <span class=\"lojo-avatar\">MS</span>\n  <span class=\"lojo-avatar lojo-avatar--lg\">RH</span>\n  <span class=\"lojo-avatar lojo-avatar--square\">NV</span>\n  <div class=\"lojo-avatar-group\">\n    <span class=\"lojo-avatar\">A</span>\n    <span class=\"lojo-avatar\">B</span>\n    <span class=\"lojo-avatar\">C</span>\n    <span class=\"lojo-avatar\">+4</span>\n  </div>\n</div>",
};

export const RTL = {
  render: () => `<div dir="rtl" lang="ar">${"<div style=\"display:flex;gap:1.5rem;align-items:center\">\n  <span class=\"lojo-avatar lojo-avatar--sm\">AK</span>\n  <span class=\"lojo-avatar\">MS</span>\n  <span class=\"lojo-avatar lojo-avatar--lg\">RH</span>\n  <span class=\"lojo-avatar lojo-avatar--square\">NV</span>\n  <div class=\"lojo-avatar-group\">\n    <span class=\"lojo-avatar\">A</span>\n    <span class=\"lojo-avatar\">B</span>\n    <span class=\"lojo-avatar\">C</span>\n    <span class=\"lojo-avatar\">+4</span>\n  </div>\n</div>"}</div>`,
};

