// GENERATED from the config. Do not edit: run `npm run tokens`.
import { init } from '../../.storybook/interactions.js';

export default {
  title: "Docs",
  parameters: { layout: 'padded' },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const Installation = {
  name: "Installation",
  render: () => "<div class=\"page\"><p class=\"crumbs\">Docs</p><h1>Installation</h1><p class=\"lead\">Add the tokens and component styles to any project.</p><h2 id=\"1.-add-the-styles\">1. Add the styles</h2><pre class=\"code\"><button class=\"copy\" type=\"button\">Copy</button><code>&lt;!-- or import them in your main stylesheet --&gt;\n&lt;link rel=&quot;stylesheet&quot; href=&quot;design-system/src/tokens/tokens.css&quot;&gt;\n&lt;link rel=&quot;stylesheet&quot; href=&quot;design-system/src/styles/components/index.css&quot;&gt;</code></pre><h2 id=\"2.-use-components\">2. Use components</h2><pre class=\"code\"><button class=\"copy\" type=\"button\">Copy</button><code>&lt;button class=&quot;lojo-btn&quot;&gt;Continue&lt;/button&gt;</code></pre><h2 id=\"3.-use-tokens-in-your-own-css\">3. Use tokens in your own CSS</h2><pre class=\"code\"><button class=\"copy\" type=\"button\">Copy</button><code>.my-panel {\n  background: var(--primary-50);\n  border-radius: var(--card-radius);\n  padding: var(--space-6);\n}</code></pre><h2 id=\"icons\">Icons</h2><p>Icons are <a class=\"lojo-link\" href=\"https://lucide.dev\" target=\"_blank\" rel=\"noopener\">Lucide</a>. Add the Lucide script and write <code>&lt;i data-lucide=\"name\"&gt;&lt;/i&gt;</code>.</p><h2 id=\"work-on-the-design-system\">Work on the design system</h2><table class=\"tbl\"><tbody><tr><td><code>npm run storybook</code></td><td>Start Storybook on port 6006</td></tr><tr><td><code>npm run tokens</code></td><td>Rebuild tokens, foundations and these docs from the config</td></tr><tr><td><code>npm run build-storybook</code></td><td>Build the static Storybook to deploy</td></tr><tr><td><code>npm run site</code></td><td>Build the single-page docs site</td></tr></tbody></table><h2 id=\"design-tools\">Design tools</h2><p><code>tokens.json</code> uses the W3C design-token format. Import it into Figma with Tokens Studio or a variables import plugin.</p></div>",
};

export const BrowserSupport = {
  name: "Browser support",
  render: () => "<div class=\"page\"><p class=\"crumbs\">Docs</p><h1>Browser support</h1><p class=\"lead\">Latest two versions of every major browser.</p><table class=\"tbl\"><thead><tr><th>Browser</th><th>Support</th></tr></thead><tbody><tr><td>Chrome</td><td>Last 2 versions</td></tr><tr><td>Edge</td><td>Last 2 versions</td></tr><tr><td>Firefox</td><td>Last 2 versions</td></tr><tr><td>Safari (macOS, iOS)</td><td>Last 2 versions</td></tr><tr><td>Samsung Internet</td><td>Last 2 versions</td></tr></tbody></table></div>",
};

export const ExtendConfig = {
  name: "Extend config",
  render: () => "<div class=\"page\"><p class=\"crumbs\">Docs</p><h1>Extend config</h1><p class=\"lead\">Change brand, fonts and component style without touching component code.</p><h2 id=\"override-tokens\">Override tokens</h2><pre class=\"code\"><button class=\"copy\" type=\"button\">Copy</button><code>:root {\n  --color-primary: #0E6B5C;\n  --btn-radius: 999px;\n  --card-shadow: none;\n}</code></pre><h2 id=\"component-tokens\">Component tokens</h2><table class=\"tbl\"><tbody><tr><td><code>--btn-radius</code></td><td>Button corner radius</td></tr><tr><td><code>--btn-weight</code></td><td>Button font weight</td></tr><tr><td><code>--btn-case</code></td><td>none or uppercase</td></tr><tr><td><code>--control-height</code></td><td>Height of buttons and inputs</td></tr><tr><td><code>--control-radius</code></td><td>Input corner radius</td></tr><tr><td><code>--border-width</code></td><td>Border width of controls</td></tr><tr><td><code>--card-radius</code></td><td>Card corner radius</td></tr><tr><td><code>--card-shadow</code></td><td>Card shadow</td></tr><tr><td><code>--card-border</code></td><td>Card border</td></tr><tr><td><code>--badge-radius</code></td><td>Badge radius</td></tr></tbody></table></div>",
};

export const Changelog = {
  name: "Changelog",
  render: () => "<div class=\"page\"><p class=\"crumbs\">Docs</p><h1>Changelog</h1><p class=\"lead\">What changed in each release.</p><ol class=\"lojo-timeline\"><li><time>vDec 2026</time><h4>Version 2</h4><p class='lojo-hint'>Storybook rebuilt from the prototype: shell, 56 components, real screens.</p></li><li><time>vDec 2026</time><h4>Version 1</h4><p class='lojo-hint'>Tokens, foundations and the first lojo components.</p></li></ol></div>",
};
