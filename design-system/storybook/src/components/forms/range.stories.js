// Range stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Forms/Range",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "Picks a value on a scale.\n\n**Anatomy**\n\n1. Label\n2. Track\n3. Thumb\n4. Value\n\n**Do**\n\n- Show the current value.\n\n**Don't**\n\n- Do not use when an exact number is needed.\n\n**Accessibility**\n\n- Native input supports arrow keys.\n\n**Classes**: `lojo-range`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const Default = {
  name: "Default",
  render: () => "<div class=\"lojo-field\">\n  <label class=\"lojo-label\" for=\"rg1\">Budget: <output id=\"rgo\">50</output>%</label>\n  <input class=\"lojo-range\" type=\"range\" id=\"rg1\" value=\"50\" oninput=\"rgo.value=this.value\">\n</div>",
};

export const RTL = {
  render: () => `<div dir="rtl" lang="ar">${"<div class=\"lojo-field\">\n  <label class=\"lojo-label\" for=\"rg1\">Budget: <output id=\"rgo\">50</output>%</label>\n  <input class=\"lojo-range\" type=\"range\" id=\"rg1\" value=\"50\" oninput=\"rgo.value=this.value\">\n</div>"}</div>`,
};

