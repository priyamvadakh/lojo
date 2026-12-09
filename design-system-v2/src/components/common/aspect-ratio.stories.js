// Aspect Ratio stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Common/Aspect Ratio",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "Keeps media in a fixed shape at every screen size.\n\n**Anatomy**\n\n1. Ratio wrapper\n2. Media (img, video, iframe)\n\n**Do**\n\n- Use for images, video and maps.\n- Pick one ratio per content type.\n\n**Don't**\n\n- Do not stretch images to fit.\n\n**Accessibility**\n\n- Give every image a meaningful alt text, or alt=\"\" if decorative.\n\n**Classes**: `lojo-ratio`, `lojo-ratio--16x9`, `lojo-ratio--4x3`, `lojo-ratio--1x1`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const S1694311 = {
  name: "16:9, 4:3, 1:1",
  render: () => "<div style=\"display:grid;grid-template-columns:2fr 1.5fr 1fr;gap:1rem;align-items:start\">\n  <div class=\"lojo-ratio lojo-ratio--16x9\">\n  </div>\n  <div class=\"lojo-ratio lojo-ratio--4x3\">\n  </div>\n  <div class=\"lojo-ratio lojo-ratio--1x1\">\n  </div>\n</div>",
};

export const RTL = {
  render: () => `<div dir="rtl" lang="ar">${"<div style=\"display:grid;grid-template-columns:2fr 1.5fr 1fr;gap:1rem;align-items:start\">\n  <div class=\"lojo-ratio lojo-ratio--16x9\">\n  </div>\n  <div class=\"lojo-ratio lojo-ratio--4x3\">\n  </div>\n  <div class=\"lojo-ratio lojo-ratio--1x1\">\n  </div>\n</div>"}</div>`,
};

