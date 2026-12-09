// GENERATED from the config. Do not edit: run `npm run tokens`.
import { init } from '../../.storybook/interactions.js';

export default {
  title: "Resources",
  parameters: { layout: 'padded' },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const FrequentlyAskedQuestions = {
  name: "Frequently asked questions",
  render: () => "<div class=\"page\"><p class=\"crumbs\">Resources</p><h1>Frequently asked questions</h1><p class=\"lead\">Quick answers for designers and developers.</p><div class=\"lojo-accordion\"><details><summary>Do I have to use every component?</summary><div class='lojo-accordion__body'>No. Use what you need, but follow the guidelines for what you use.</div></details><details><summary>Can I change the colours?</summary><div class='lojo-accordion__body'>Yes. Change the brand tokens. Keep contrast at AA.</div></details><details><summary>Does it work with React or Vue?</summary><div class='lojo-accordion__body'>Yes. The components are plain HTML and CSS classes.</div></details><details><summary>How do I report a problem?</summary><div class='lojo-accordion__body'>Use the issue tracker linked in Resources.</div></details></div></div>",
};

export const Roadmap = {
  name: "Roadmap",
  render: () => "<div class=\"page\"><p class=\"crumbs\">Resources</p><h1>Roadmap</h1><p class=\"lead\">What we are working on next.</p><div class=\"grid3\"><div class=\"tile\"><span class=\"lojo-badge lojo-badge--success\">Now</span><p>Half-circle review gauge for the dashboard</p></div><div class=\"tile\"><span class=\"lojo-badge lojo-badge--warning\">Next</span><p>Staff console sidebar for the Users screens</p></div><div class=\"tile\"><span class=\"lojo-badge lojo-badge--neutral\">Later</span><p>Matching Figma library from these components</p></div></div></div>",
};

export const AssetsAndTools = {
  name: "Assets and tools",
  render: () => "<div class=\"page\"><p class=\"crumbs\">Resources</p><h1>Assets and tools</h1><p class=\"lead\">Files to download and tools to use.</p><ul class=\"list\"><li><a class=\"lojo-link\" href=\"./tokens/tokens.css\" download>tokens.css</a>: tokens and component variables</li><li><a class=\"lojo-link\" href=\"./tokens/tokens.json\" download>tokens.json</a>: design tokens for Figma (W3C format)</li><li><a class=\"lojo-link\" href=\"./tokens/figma-variables.json\" download>figma-variables.json</a>: variable collections and styles for a Figma library</li></ul></div>",
};

export const AccessibilityStatementTemplate = {
  name: "Accessibility statement template",
  render: () => "<div class=\"page\"><p class=\"crumbs\">Resources</p><h1>Accessibility statement template</h1><p class=\"lead\">Copy, fill and publish on your site.</p><pre class=\"code\"><button class=\"copy\" type=\"button\">Copy</button><code>Accessibility statement for [service name]\n\n[Organization] is committed to making this service accessible.\nWe aim to meet WCAG 2.2 level AA.\n\nKnown issues:\n- [issue and planned fix date]\n\nContact us: [email / phone]\nLast reviewed: [date]</code></pre></div>",
};
