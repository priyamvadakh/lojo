// Accordion stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Common/Accordion",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "Stacked headings that show or hide related content. Use it to shorten long pages such as FAQs.\n\n**Anatomy**\n\n1. Container\n2. Summary row (heading + icon)\n3. Expandable body\n\n**Do**\n\n- Use for content people can scan and open on demand.\n- Keep summary text short and specific.\n\n**Don't**\n\n- Do not hide content everyone must read.\n- Do not nest accordions.\n\n**Accessibility**\n\n- Built on native details/summary, so it works with keyboard and screen readers.\n- Enter or Space toggles each item.\n\n**Classes**: `lojo-accordion`, `lojo-accordion__body`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const Default = {
  name: "Default",
  render: () => "<div class=\"lojo-accordion\">\n  <details open>\n    <summary>Who can apply for this service?</summary>\n    <div class=\"lojo-accordion__body\">Any resident aged 18 or over with a valid national ID.</div>\n  </details>\n  <details>\n    <summary>How long does it take?</summary>\n    <div class=\"lojo-accordion__body\">Most requests are completed within 3 working days.</div>\n  </details>\n  <details>\n    <summary>What does it cost?</summary>\n    <div class=\"lojo-accordion__body\">The service is free of charge.</div>\n  </details>\n</div>",
};

export const RTL = {
  render: () => `<div dir="rtl" lang="ar">${"<div class=\"lojo-accordion\">\n  <details open>\n    <summary>Who can apply for this service?</summary>\n    <div class=\"lojo-accordion__body\">Any resident aged 18 or over with a valid national ID.</div>\n  </details>\n  <details>\n    <summary>How long does it take?</summary>\n    <div class=\"lojo-accordion__body\">Most requests are completed within 3 working days.</div>\n  </details>\n  <details>\n    <summary>What does it cost?</summary>\n    <div class=\"lojo-accordion__body\">The service is free of charge.</div>\n  </details>\n</div>"}</div>`,
};

