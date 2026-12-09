// Checkbox stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Forms/Checkbox",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "Lets people pick one or more options.\n\n**Anatomy**\n\n1. Fieldset\n2. Legend\n3. Box\n4. Label\n5. Hint\n\n**Do**\n\n- Use when more than one answer is allowed.\n\n**Don't**\n\n- Do not pre-select consent boxes.\n\n**Accessibility**\n\n- Group in a fieldset with a legend.\n- The label is clickable.\n\n**Classes**: `lojo-check`, `lojo-fieldset`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const Group = {
  name: "Group",
  render: () => "<fieldset class=\"lojo-fieldset\">\n  <legend>How should we contact you?</legend>\n  <label class=\"lojo-check\">\n    <input type=\"checkbox\" checked> Email</label>\n    <label class=\"lojo-check\">\n      <input type=\"checkbox\"> SMS</label>\n      <label class=\"lojo-check\">\n        <input type=\"checkbox\" disabled> Post (not available)</label>\n      </fieldset>",
};

export const RTL = {
  render: () => `<div dir="rtl" lang="ar">${"<fieldset class=\"lojo-fieldset\">\n  <legend>How should we contact you?</legend>\n  <label class=\"lojo-check\">\n    <input type=\"checkbox\" checked> Email</label>\n    <label class=\"lojo-check\">\n      <input type=\"checkbox\"> SMS</label>\n      <label class=\"lojo-check\">\n        <input type=\"checkbox\" disabled> Post (not available)</label>\n      </fieldset>"}</div>`,
};

