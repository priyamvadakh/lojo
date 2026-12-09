// Blockquote stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Common/Blockquote",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "Highlights a quote with its source.\n\n**Anatomy**\n\n1. Border accent\n2. Quote text\n3. Citation\n\n**Do**\n\n- Always show who said it.\n\n**Don't**\n\n- Do not use for decoration.\n\n**Accessibility**\n\n- Use the native blockquote and cite elements.\n\n**Classes**: `lojo-blockquote`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const Default = {
  name: "Default",
  render: () => "<blockquote class=\"lojo-blockquote\">Good services are simple to find, simple to use and simple to trust.<cite>Service standard, principle 1</cite>\n</blockquote>",
};

export const RTL = {
  render: () => `<div dir="rtl" lang="ar">${"<blockquote class=\"lojo-blockquote\">Good services are simple to find, simple to use and simple to trust.<cite>Service standard, principle 1</cite>\n</blockquote>"}</div>`,
};

