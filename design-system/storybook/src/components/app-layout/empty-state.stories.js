// Empty state stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/App layout/Empty state",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "Explains why a screen is empty and what to do next.\n\n**Anatomy**\n\n1. Icon\n2. Title\n3. Message\n4. Action\n\n**Do**\n\n- Say what is missing and how to fix it.\n\n**Don't**\n\n- Do not leave a screen blank.\n\n**Accessibility**\n\n- The action is a real button, reachable by keyboard.\n\n**Classes**: `lojo-empty`, `lojo-empty__icon`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const Default = {
  name: "Default",
  render: () => "<div class=\"lojo-empty\">\n  <div class=\"lojo-empty__icon\">\n    <i data-lucide=\"list\" class=\"lojo-icon\" aria-hidden=\"true\">\n    </i>\n  </div>\n  <h3>No requests yet</h3>\n  <p>When you create a request, it will show here.</p>\n  <button class=\"lojo-btn\">Create request</button>\n</div>",
};

export const RTL = {
  render: () => `<div dir="rtl" lang="ar">${"<div class=\"lojo-empty\">\n  <div class=\"lojo-empty__icon\">\n    <i data-lucide=\"list\" class=\"lojo-icon\" aria-hidden=\"true\">\n    </i>\n  </div>\n  <h3>No requests yet</h3>\n  <p>When you create a request, it will show here.</p>\n  <button class=\"lojo-btn\">Create request</button>\n</div>"}</div>`,
};

