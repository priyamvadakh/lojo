// Popover stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Common/Popover",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "A small panel with extra information, opened on click.\n\n**Anatomy**\n\n1. Trigger\n2. Panel\n3. Title\n4. Body\n\n**Do**\n\n- Keep content short.\n\n**Don't**\n\n- Do not put form fields in a popover.\n\n**Accessibility**\n\n- Opens on click, not hover, so it works on touch and keyboard.\n\n**Classes**: `lojo-popover`, `lojo-popover__panel`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const Default = {
  name: "Default",
  render: () => "<details class=\"lojo-popover\">\n  <summary class=\"lojo-btn lojo-btn--ghost\">What is this?</summary>\n  <div class=\"lojo-popover__panel\">\n    <h4>Reference number</h4>\n    <p class=\"lojo-hint\">You can find it in the email we sent you.</p>\n  </div>\n</details>",
};

export const RTL = {
  render: () => `<div dir="rtl" lang="ar">${"<details class=\"lojo-popover\">\n  <summary class=\"lojo-btn lojo-btn--ghost\">What is this?</summary>\n  <div class=\"lojo-popover__panel\">\n    <h4>Reference number</h4>\n    <p class=\"lojo-hint\">You can find it in the email we sent you.</p>\n  </div>\n</details>"}</div>`,
};

