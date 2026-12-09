// Callout stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Common/Callout",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "A highlighted message inside the page: info, success, warning or error.\n\n**Anatomy**\n\n1. Container\n2. Icon\n3. Title\n4. Message\n\n**Do**\n\n- Lead with the most important point.\n\n**Don't**\n\n- Do not stack more than two callouts.\n\n**Accessibility**\n\n- Use role=\"alert\" only for errors that appear after an action.\n\n**Classes**: `lojo-callout`, `lojo-callout--success`, `lojo-callout--warning`, `lojo-callout--error`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const Types = {
  name: "Types",
  render: () => "<div style=\"display:grid;gap:.75rem\">\n  <div class=\"lojo-callout\" role=\"note\">\n    <i data-lucide=\"info\" class=\"lojo-icon\" aria-hidden=\"true\">\n    </i>\n    <div>\n      <strong>Before you start</strong>Have your national ID and a recent photo ready.</div>\n    </div>\n    <div class=\"lojo-callout lojo-callout--success\" role=\"status\">\n      <i data-lucide=\"circle-check\" class=\"lojo-icon\" aria-hidden=\"true\">\n      </i>\n      <div>\n        <strong>Application sent</strong>We will email you within 3 working days.</div>\n      </div>\n      <div class=\"lojo-callout lojo-callout--warning\" role=\"note\">\n        <i data-lucide=\"triangle-alert\" class=\"lojo-icon\" aria-hidden=\"true\">\n        </i>\n        <div>\n          <strong>Your licence expires soon</strong>Renew before the end of the month to avoid a fine.</div>\n        </div>\n        <div class=\"lojo-callout lojo-callout--error\" role=\"alert\">\n          <i data-lucide=\"circle-x\" class=\"lojo-icon\" aria-hidden=\"true\">\n          </i>\n          <div>\n            <strong>There is a problem</strong>Enter a valid email address.</div>\n          </div>\n        </div>",
};

export const RTL = {
  render: () => `<div dir="rtl" lang="ar">${"<div style=\"display:grid;gap:.75rem\">\n  <div class=\"lojo-callout\" role=\"note\">\n    <i data-lucide=\"info\" class=\"lojo-icon\" aria-hidden=\"true\">\n    </i>\n    <div>\n      <strong>Before you start</strong>Have your national ID and a recent photo ready.</div>\n    </div>\n    <div class=\"lojo-callout lojo-callout--success\" role=\"status\">\n      <i data-lucide=\"circle-check\" class=\"lojo-icon\" aria-hidden=\"true\">\n      </i>\n      <div>\n        <strong>Application sent</strong>We will email you within 3 working days.</div>\n      </div>\n      <div class=\"lojo-callout lojo-callout--warning\" role=\"note\">\n        <i data-lucide=\"triangle-alert\" class=\"lojo-icon\" aria-hidden=\"true\">\n        </i>\n        <div>\n          <strong>Your licence expires soon</strong>Renew before the end of the month to avoid a fine.</div>\n        </div>\n        <div class=\"lojo-callout lojo-callout--error\" role=\"alert\">\n          <i data-lucide=\"circle-x\" class=\"lojo-icon\" aria-hidden=\"true\">\n          </i>\n          <div>\n            <strong>There is a problem</strong>Enter a valid email address.</div>\n          </div>\n        </div>"}</div>`,
};

