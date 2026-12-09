// Link stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Common/Link",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "Takes people to another page or place.\n\n**Anatomy**\n\n1. Text\n2. Underline\n3. External icon (optional)\n\n**Do**\n\n- Link text must make sense on its own.\n\n**Don't**\n\n- Do not use \"click here\".\n\n**Accessibility**\n\n- Underline links in body text.\n- Say when a link opens a new tab.\n\n**Classes**: `lojo-link`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const Default = {
  name: "Default",
  render: () => "<p>Read the <a class=\"lojo-link\" href=\"#\">eligibility rules</a> before you apply. Or see <a class=\"lojo-link\" href=\"#\" target=\"_blank\" rel=\"noopener\">the full policy (opens in a new tab)</a>.</p>",
};

export const RTL = {
  render: () => `<div dir="rtl" lang="ar">${"<p>Read the <a class=\"lojo-link\" href=\"#\">eligibility rules</a> before you apply. Or see <a class=\"lojo-link\" href=\"#\" target=\"_blank\" rel=\"noopener\">the full policy (opens in a new tab)</a>.</p>"}</div>`,
};

