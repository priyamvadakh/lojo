// Tag stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Custom/Tag",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "A topic label with a colour dot. Rows show the first tag and +N for the rest.\n\n**Anatomy**\n\n1. Container\n2. Colour dot\n3. Name\n4. +N (optional)\n\n**Do**\n\n- Keep tag names to one or two words.\n\n**Don't**\n\n- Do not use colour alone to tell tags apart: always show the name.\n\n**Accessibility**\n\n- The dot is decorative; the name carries the meaning.\n\n**Classes**: `lojo-tag`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const Colours = {
  name: "Colours",
  render: () => "<div style=\"display:flex;gap:8px;flex-wrap:wrap\">\n  <span class=\"lojo-tag\">\n    <i style=\"--tc:#C63C54\">\n    </i>Pricing</span>\n    <span class=\"lojo-tag\">\n      <i style=\"--tc:#3E6FA6\">\n      </i>Shipping</span>\n      <span class=\"lojo-tag\">\n        <i style=\"--tc:#1E7A5C\">\n        </i>Returns</span>\n        <span class=\"lojo-tag\">\n          <i style=\"--tc:#D99A2B\">\n          </i>Warranty<em>+2</em>\n        </span>\n      </div>",
};

export const RTL = {
  render: () => `<div dir="rtl" lang="ar">${"<div style=\"display:flex;gap:8px;flex-wrap:wrap\">\n  <span class=\"lojo-tag\">\n    <i style=\"--tc:#C63C54\">\n    </i>Pricing</span>\n    <span class=\"lojo-tag\">\n      <i style=\"--tc:#3E6FA6\">\n      </i>Shipping</span>\n      <span class=\"lojo-tag\">\n        <i style=\"--tc:#1E7A5C\">\n        </i>Returns</span>\n        <span class=\"lojo-tag\">\n          <i style=\"--tc:#D99A2B\">\n          </i>Warranty<em>+2</em>\n        </span>\n      </div>"}</div>`,
};

