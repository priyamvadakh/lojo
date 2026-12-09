// Separator stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Common/Separator",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "A line that divides content groups.\n\n**Anatomy**\n\n1. Line\n2. Label (optional)\n\n**Do**\n\n- Use white space first; add a line only when needed.\n\n**Don't**\n\n- Do not use as decoration.\n\n**Accessibility**\n\n- Use hr or role=\"separator\".\n\n**Classes**: `lojo-separator`, `lojo-separator--text`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const DefaultAndText = {
  name: "Default and text",
  render: () => "<p>Section one</p>\n<hr class=\"lojo-separator\">\n<p>Section two</p>\n<div class=\"lojo-separator--text\" role=\"separator\">or</div>",
};

export const RTL = {
  render: () => `<div dir="rtl" lang="ar">${"<p>Section one</p>\n<hr class=\"lojo-separator\">\n<p>Section two</p>\n<div class=\"lojo-separator--text\" role=\"separator\">or</div>"}</div>`,
};

