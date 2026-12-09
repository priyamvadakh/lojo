// Radio stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Forms/Radio",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "Lets people pick one option from a list.\n\n**Anatomy**\n\n1. Fieldset\n2. Legend\n3. Radios\n4. Labels\n\n**Do**\n\n- Use for up to 6 options.\n\n**Don't**\n\n- Do not use for yes/no when a checkbox fits.\n\n**Accessibility**\n\n- Arrow keys move between options.\n\n**Classes**: `lojo-check`, `lojo-fieldset`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const Group = {
  name: "Group",
  render: () => "<fieldset class=\"lojo-fieldset\">\n  <legend>Delivery method</legend>\n  <label class=\"lojo-check\">\n    <input type=\"radio\" name=\"rd\" checked> Collect in person</label>\n    <label class=\"lojo-check\">\n      <input type=\"radio\" name=\"rd\"> Courier (2 to 3 days)</label>\n    </fieldset>",
};

export const RTL = {
  render: () => `<div dir="rtl" lang="ar">${"<fieldset class=\"lojo-fieldset\">\n  <legend>Delivery method</legend>\n  <label class=\"lojo-check\">\n    <input type=\"radio\" name=\"rd\" checked> Collect in person</label>\n    <label class=\"lojo-check\">\n      <input type=\"radio\" name=\"rd\"> Courier (2 to 3 days)</label>\n    </fieldset>"}</div>`,
};

