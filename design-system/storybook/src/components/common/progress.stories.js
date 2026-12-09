// Progress stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Common/Progress",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "Shows how far a task or process has moved.\n\n**Anatomy**\n\n1. Track\n2. Bar\n3. Label\n4. Steps (optional)\n\n**Do**\n\n- Show steps for flows of 3 to 6 stages.\n\n**Don't**\n\n- Do not show progress for very short tasks.\n\n**Accessibility**\n\n- Use role=\"progressbar\" with aria-valuenow.\n\n**Classes**: `lojo-progress`, `lojo-steps`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const BarAndSteps = {
  name: "Bar and steps",
  render: () => "<div style=\"display:grid;gap:1.5rem;max-width:520px\">\n  <div>\n    <div class=\"lojo-hint\" id=\"pg-l\">Uploading: 60%</div>\n    <div class=\"lojo-progress\" role=\"progressbar\" aria-labelledby=\"pg-l\" aria-valuenow=\"60\" aria-valuemin=\"0\" aria-valuemax=\"100\">\n      <span style=\"width:60%\">\n      </span>\n    </div>\n  </div>\n  <ol class=\"lojo-steps\">\n    <li class=\"is-done\">Details</li>\n    <li class=\"is-done\">Documents</li>\n    <li aria-current=\"step\">Payment</li>\n    <li>Review</li>\n  </ol>\n</div>",
};

export const RTL = {
  render: () => `<div dir="rtl" lang="ar">${"<div style=\"display:grid;gap:1.5rem;max-width:520px\">\n  <div>\n    <div class=\"lojo-hint\" id=\"pg-l\">Uploading: 60%</div>\n    <div class=\"lojo-progress\" role=\"progressbar\" aria-labelledby=\"pg-l\" aria-valuenow=\"60\" aria-valuemin=\"0\" aria-valuemax=\"100\">\n      <span style=\"width:60%\">\n      </span>\n    </div>\n  </div>\n  <ol class=\"lojo-steps\">\n    <li class=\"is-done\">Details</li>\n    <li class=\"is-done\">Documents</li>\n    <li aria-current=\"step\">Payment</li>\n    <li>Review</li>\n  </ol>\n</div>"}</div>`,
};

