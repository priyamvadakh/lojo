// Textarea stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Forms/Textarea",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "A multi-line text field.\n\n**Anatomy**\n\n1. Label\n2. Hint\n3. Field\n4. Counter\n\n**Do**\n\n- Size it to the expected answer.\n\n**Don't**\n\n- Do not limit length without saying so.\n\n**Accessibility**\n\n- Announce the character limit in the hint.\n\n**Classes**: `lojo-textarea`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const Default = {
  name: "Default",
  render: () => "<div class=\"lojo-field\">\n  <label class=\"lojo-label\" for=\"ta1\">Describe the problem</label>\n  <span class=\"lojo-hint\" id=\"ta1h\">Up to 500 characters</span>\n  <textarea class=\"lojo-textarea\" id=\"ta1\" aria-describedby=\"ta1h\">\n  </textarea>\n</div>",
};

export const RTL = {
  render: () => `<div dir="rtl" lang="ar">${"<div class=\"lojo-field\">\n  <label class=\"lojo-label\" for=\"ta1\">Describe the problem</label>\n  <span class=\"lojo-hint\" id=\"ta1h\">Up to 500 characters</span>\n  <textarea class=\"lojo-textarea\" id=\"ta1\" aria-describedby=\"ta1h\">\n  </textarea>\n</div>"}</div>`,
};

