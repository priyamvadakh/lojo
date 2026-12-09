// Card stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Common/Card",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "Groups related content and actions into one block.\n\n**Anatomy**\n\n1. Container\n2. Media (optional)\n3. Title\n4. Body\n5. Actions\n\n**Do**\n\n- Keep cards in a group the same height and structure.\n\n**Don't**\n\n- Do not put more than two actions in a card.\n\n**Accessibility**\n\n- Use a heading inside each card so people can jump between them.\n\n**Classes**: `lojo-card`, `lojo-card--filled`, `lojo-card--media`, `lojo-card__body`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const Variants = {
  name: "Variants",
  render: () => "<div style=\"display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:1rem\">\n  <article class=\"lojo-card\">\n    <span class=\"lojo-badge\">Service</span>\n    <h3>Renew a licence</h3>\n    <p>Renew online in about 10 minutes.</p>\n    <a class=\"lojo-link\" href=\"#\">Start now</a>\n  </article>\n  <article class=\"lojo-card lojo-card--filled\">\n    <h3>Filled card</h3>\n    <p>Use to highlight one item in a group.</p>\n  </article>\n  <article class=\"lojo-card lojo-card--media\">\n    <div class=\"lojo-ratio lojo-ratio--16x9\" style=\"border-radius:0\">\n    </div>\n    <div class=\"lojo-card__body\">\n      <h3>Media card</h3>\n      <p>Image on top, content below.</p>\n    </div>\n  </article>\n</div>",
};

export const RTL = {
  render: () => `<div dir="rtl" lang="ar">${"<div style=\"display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:1rem\">\n  <article class=\"lojo-card\">\n    <span class=\"lojo-badge\">Service</span>\n    <h3>Renew a licence</h3>\n    <p>Renew online in about 10 minutes.</p>\n    <a class=\"lojo-link\" href=\"#\">Start now</a>\n  </article>\n  <article class=\"lojo-card lojo-card--filled\">\n    <h3>Filled card</h3>\n    <p>Use to highlight one item in a group.</p>\n  </article>\n  <article class=\"lojo-card lojo-card--media\">\n    <div class=\"lojo-ratio lojo-ratio--16x9\" style=\"border-radius:0\">\n    </div>\n    <div class=\"lojo-card__body\">\n      <h3>Media card</h3>\n      <p>Image on top, content below.</p>\n    </div>\n  </article>\n</div>"}</div>`,
};

