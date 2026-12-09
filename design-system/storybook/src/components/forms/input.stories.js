// Input stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Forms/Input",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "A single-line text field.\n\n**Anatomy**\n\n1. Label\n2. Field\n3. Prefix (optional)\n\n**Do**\n\n- Size the field to the expected answer.\n\n**Don't**\n\n- Do not disable copy and paste.\n\n**Accessibility**\n\n- Use the right type and autocomplete values.\n\n**Classes**: `lojo-input`, `lojo-input-group`, `lojo-addon`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const States = {
  name: "States",
  render: () => "<div style=\"display:grid;gap:1rem\">\n  <div class=\"lojo-field\">\n    <label class=\"lojo-label\" for=\"in1\">Default</label>\n    <input class=\"lojo-input\" id=\"in1\">\n  </div>\n  <div class=\"lojo-field\">\n    <label class=\"lojo-label\" for=\"in2\">Disabled</label>\n    <input class=\"lojo-input\" id=\"in2\" disabled value=\"Not editable\">\n  </div>\n  <div class=\"lojo-field\">\n    <label class=\"lojo-label\" for=\"in3\">With prefix</label>\n    <div class=\"lojo-input-group\">\n      <span class=\"lojo-addon\">https://</span>\n      <input class=\"lojo-input\" id=\"in3\">\n    </div>\n  </div>\n</div>",
};

export const RTL = {
  render: () => `<div dir="rtl" lang="ar">${"<div style=\"display:grid;gap:1rem\">\n  <div class=\"lojo-field\">\n    <label class=\"lojo-label\" for=\"in1\">Default</label>\n    <input class=\"lojo-input\" id=\"in1\">\n  </div>\n  <div class=\"lojo-field\">\n    <label class=\"lojo-label\" for=\"in2\">Disabled</label>\n    <input class=\"lojo-input\" id=\"in2\" disabled value=\"Not editable\">\n  </div>\n  <div class=\"lojo-field\">\n    <label class=\"lojo-label\" for=\"in3\">With prefix</label>\n    <div class=\"lojo-input-group\">\n      <span class=\"lojo-addon\">https://</span>\n      <input class=\"lojo-input\" id=\"in3\">\n    </div>\n  </div>\n</div>"}</div>`,
};

