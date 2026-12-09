// App bar stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/App layout/App bar",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "The top bar of the application: product name, global search, actions and the user menu.\n\n**Anatomy**\n\n1. Product name\n2. Search (optional)\n3. Actions\n4. User menu\n\n**Do**\n\n- Keep it the same on every screen.\n- Put only global actions here.\n\n**Don't**\n\n- Do not put page actions in the app bar.\n\n**Accessibility**\n\n- Use the header landmark.\n- Icon buttons need aria-label.\n\n**Classes**: `lojo-appbar`, `lojo-appbar__title`, `lojo-appbar__search`, `lojo-appbar__actions`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const Default = {
  name: "Default",
  render: () => "<header class=\"lojo-appbar\">\n  <div class=\"lojo-appbar__title\">\n    <i>\n    </i>lojo</div>\n    <div class=\"lojo-appbar__search\">\n      <label class=\"sr-only\" for=\"ab-s\">Search</label>\n      <input class=\"lojo-input\" id=\"ab-s\" type=\"search\" placeholder=\"Search\">\n    </div>\n    <div class=\"lojo-appbar__actions\">\n      <button class=\"lojo-btn lojo-btn--ghost lojo-btn--icon\" aria-label=\"Notifications\">\n        <i data-lucide=\"bell\" class=\"lojo-icon\" aria-hidden=\"true\">\n        </i>\n      </button>\n      <span class=\"lojo-avatar lojo-avatar--sm\">AK</span>\n    </div>\n  </header>",
};

export const RTL = {
  render: () => `<div dir="rtl" lang="ar">${"<header class=\"lojo-appbar\">\n  <div class=\"lojo-appbar__title\">\n    <i>\n    </i>lojo</div>\n    <div class=\"lojo-appbar__search\">\n      <label class=\"sr-only\" for=\"ab-s\">Search</label>\n      <input class=\"lojo-input\" id=\"ab-s\" type=\"search\" placeholder=\"Search\">\n    </div>\n    <div class=\"lojo-appbar__actions\">\n      <button class=\"lojo-btn lojo-btn--ghost lojo-btn--icon\" aria-label=\"Notifications\">\n        <i data-lucide=\"bell\" class=\"lojo-icon\" aria-hidden=\"true\">\n        </i>\n      </button>\n      <span class=\"lojo-avatar lojo-avatar--sm\">AK</span>\n    </div>\n  </header>"}</div>`,
};

