// Timeline stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Common/Timeline",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "Shows events in date order.\n\n**Anatomy**\n\n1. Line\n2. Marker\n3. Date\n4. Title\n5. Text\n\n**Do**\n\n- Newest first for news; oldest first for case history.\n\n**Don't**\n\n- Do not use for unordered items.\n\n**Accessibility**\n\n- Use an ordered list and the time element.\n\n**Classes**: `lojo-timeline`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const Default = {
  name: "Default",
  render: () => "<ol class=\"lojo-timeline\">\n  <li>\n    <time>Mar 2026</time>\n    <h4>Application received</h4>\n    <p class=\"lojo-hint\">We checked your documents.</p>\n  </li>\n  <li>\n    <time>Apr 2026</time>\n    <h4>Under review</h4>\n    <p class=\"lojo-hint\">A specialist is reviewing your case.</p>\n  </li>\n  <li>\n    <time>May 2026</time>\n    <h4>Decision</h4>\n  </li>\n</ol>",
};

export const RTL = {
  render: () => `<div dir="rtl" lang="ar">${"<ol class=\"lojo-timeline\">\n  <li>\n    <time>Mar 2026</time>\n    <h4>Application received</h4>\n    <p class=\"lojo-hint\">We checked your documents.</p>\n  </li>\n  <li>\n    <time>Apr 2026</time>\n    <h4>Under review</h4>\n    <p class=\"lojo-hint\">A specialist is reviewing your case.</p>\n  </li>\n  <li>\n    <time>May 2026</time>\n    <h4>Decision</h4>\n  </li>\n</ol>"}</div>`,
};

