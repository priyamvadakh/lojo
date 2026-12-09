// Icon badge stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Custom/Icon badge",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "A compact badge for list rows: one icon, sometimes a count. The full text shows in a tooltip.\n\n**Anatomy**\n\n1. Container\n2. Icon\n3. Count (optional)\n\n**Do**\n\n- Give every icon badge an aria-label and a tooltip with the full sentence.\n- Use the red No source badge only when nothing answers the question.\n\n**Don't**\n\n- Do not use an icon badge for anything the reader must read to act.\n\n**Accessibility**\n\n- Focusable (tabindex=0) so keyboard users get the tooltip.\n- The count is part of the aria-label.\n\n**Classes**: `lojo-ibadge`, `lojo-ibadge--nosrc`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const Types = {
  name: "Types",
  render: () => "<div style=\"display:flex;gap:8px;align-items:center\">\n  <span class=\"lojo-ibadge lojo-ibadge--nosrc\" tabindex=\"0\" role=\"img\" aria-label=\"No source\" title=\"No source answers this yet\">\n    <svg viewBox=\"0 0 20 20\" fill=\"none\" aria-hidden=\"true\">\n      <path d=\"M3.25 7.38C3.25 5.35 5.03 3.78 7.05 4.03 8.74 4.24 10 5.68 10 7.38v6.75c0 .5 0 .75-.05.96a1.75 1.75 0 0 1-1.24 1.24c-.2.05-.46.05-.96.05-1 0-1.5 0-1.92-.1a3 3 0 0 1-2.48-2.48c-.1-.42-.1-.92-.1-1.92Z\"/>\n      <path d=\"M10 7.38c0-1.7 1.26-3.14 2.95-3.35 2.02-.25 3.8 1.32 3.8 3.35v4.5c0 1 0 1.5-.1 1.92a3 3 0 0 1-2.48 2.48c-.42.1-.92.1-1.92.1-.5 0-.75 0-.96-.05a1.75 1.75 0 0 1-1.24-1.24C10 14.88 10 14.63 10 14.13Z\"/>\n      <path class=\"xg\" d=\"M3 3l14 14\"/>\n      <path class=\"x\" d=\"M3 3l14 14\"/>\n    </svg>\n  </span>\n  <span class=\"lojo-ibadge\" tabindex=\"0\" aria-label=\"Asked 3 times\" title=\"Asked 3 times in Ask lojo and email\">\n    <i data-lucide=\"message-circle\" class=\"lojo-icon\" aria-hidden=\"true\">\n    </i>3\u00d7</span>\n    <span class=\"lojo-ibadge\" tabindex=\"0\" aria-label=\"1 mention\" title=\"Mentioned in 1 draft\">\n      <i data-lucide=\"quote\" class=\"lojo-icon\" aria-hidden=\"true\">\n      </i>1</span>\n    </div>",
};

export const RTL = {
  render: () => `<div dir="rtl" lang="ar">${"<div style=\"display:flex;gap:8px;align-items:center\">\n  <span class=\"lojo-ibadge lojo-ibadge--nosrc\" tabindex=\"0\" role=\"img\" aria-label=\"No source\" title=\"No source answers this yet\">\n    <svg viewBox=\"0 0 20 20\" fill=\"none\" aria-hidden=\"true\">\n      <path d=\"M3.25 7.38C3.25 5.35 5.03 3.78 7.05 4.03 8.74 4.24 10 5.68 10 7.38v6.75c0 .5 0 .75-.05.96a1.75 1.75 0 0 1-1.24 1.24c-.2.05-.46.05-.96.05-1 0-1.5 0-1.92-.1a3 3 0 0 1-2.48-2.48c-.1-.42-.1-.92-.1-1.92Z\"/>\n      <path d=\"M10 7.38c0-1.7 1.26-3.14 2.95-3.35 2.02-.25 3.8 1.32 3.8 3.35v4.5c0 1 0 1.5-.1 1.92a3 3 0 0 1-2.48 2.48c-.42.1-.92.1-1.92.1-.5 0-.75 0-.96-.05a1.75 1.75 0 0 1-1.24-1.24C10 14.88 10 14.63 10 14.13Z\"/>\n      <path class=\"xg\" d=\"M3 3l14 14\"/>\n      <path class=\"x\" d=\"M3 3l14 14\"/>\n    </svg>\n  </span>\n  <span class=\"lojo-ibadge\" tabindex=\"0\" aria-label=\"Asked 3 times\" title=\"Asked 3 times in Ask lojo and email\">\n    <i data-lucide=\"message-circle\" class=\"lojo-icon\" aria-hidden=\"true\">\n    </i>3\u00d7</span>\n    <span class=\"lojo-ibadge\" tabindex=\"0\" aria-label=\"1 mention\" title=\"Mentioned in 1 draft\">\n      <i data-lucide=\"quote\" class=\"lojo-icon\" aria-hidden=\"true\">\n      </i>1</span>\n    </div>"}</div>`,
};

