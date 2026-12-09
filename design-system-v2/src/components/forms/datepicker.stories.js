// Datepicker stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Forms/Datepicker",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "Picks a date from a calendar.\n\n**Anatomy**\n\n1. Label\n2. Hint with format\n3. Input\n4. Calendar\n\n**Do**\n\n- Use for dates close to today.\n\n**Don't**\n\n- Do not use for date of birth. Use three fields.\n\n**Accessibility**\n\n- Typed entry must always work, not only the calendar.\n\n**Classes**: `lojo-input`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const Default = {
  name: "Default",
  render: () => "<div class=\"lojo-field\">\n  <label class=\"lojo-label\" for=\"dp1\">Date of visit</label>\n  <span class=\"lojo-hint\" id=\"dp1h\">For example, 27/03/2026</span>\n  <input class=\"lojo-input\" type=\"date\" id=\"dp1\" aria-describedby=\"dp1h\">\n</div>",
};

export const RTL = {
  render: () => `<div dir="rtl" lang="ar">${"<div class=\"lojo-field\">\n  <label class=\"lojo-label\" for=\"dp1\">Date of visit</label>\n  <span class=\"lojo-hint\" id=\"dp1h\">For example, 27/03/2026</span>\n  <input class=\"lojo-input\" type=\"date\" id=\"dp1\" aria-describedby=\"dp1h\">\n</div>"}</div>`,
};

