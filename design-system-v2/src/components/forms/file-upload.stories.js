// File upload stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Forms/File upload",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "Lets people attach documents.\n\n**Anatomy**\n\n1. Drop zone\n2. Instructions\n3. File list\n\n**Do**\n\n- State file types and size limit.\n\n**Don't**\n\n- Do not ask for files you can get yourself.\n\n**Accessibility**\n\n- The native input stays focusable and labelled.\n\n**Classes**: `lojo-upload`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const Default = {
  name: "Default",
  render: () => "<label class=\"lojo-upload\">\n  <input type=\"file\" multiple data-upload>\n  <i data-lucide=\"upload\" class=\"lojo-icon\" aria-hidden=\"true\">\n  </i>\n  <strong>Choose files</strong> or drag them here<span class=\"lojo-hint\">PDF, JPG or PNG. Max 5 MB each.</span>\n  <span class=\"lojo-hint\" data-upload-list>\n  </span>\n</label>",
};

export const RTL = {
  render: () => `<div dir="rtl" lang="ar">${"<label class=\"lojo-upload\">\n  <input type=\"file\" multiple data-upload>\n  <i data-lucide=\"upload\" class=\"lojo-icon\" aria-hidden=\"true\">\n  </i>\n  <strong>Choose files</strong> or drag them here<span class=\"lojo-hint\">PDF, JPG or PNG. Max 5 MB each.</span>\n  <span class=\"lojo-hint\" data-upload-list>\n  </span>\n</label>"}</div>`,
};

