// Select stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Forms/Select",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "Picks one option from a long list.\n\n**Anatomy**\n\n1. Label\n2. Field\n3. Options\n\n**Do**\n\n- Use for 7 or more options.\n\n**Don't**\n\n- Do not use for fewer options. Use radios.\n\n**Accessibility**\n\n- Use the native select.\n\n**Classes**: `lojo-select`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const Default = {
  name: "Default",
  render: () => "<div class=\"lojo-field\">\n  <label class=\"lojo-label\" for=\"se1\">City</label>\n  <select class=\"lojo-select\" id=\"se1\">\n    <option>Choose a city</option>\n    <option>City one</option>\n    <option>City two</option>\n  </select>\n</div>",
};

export const RTL = {
  render: () => `<div dir="rtl" lang="ar">${"<div class=\"lojo-field\">\n  <label class=\"lojo-label\" for=\"se1\">City</label>\n  <select class=\"lojo-select\" id=\"se1\">\n    <option>Choose a city</option>\n    <option>City one</option>\n    <option>City two</option>\n  </select>\n</div>"}</div>`,
};

