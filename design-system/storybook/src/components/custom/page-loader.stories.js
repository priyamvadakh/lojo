// Page loader stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

// lojo cloud mark (the user's own brand asset, from prototype/assets/lojo-cloud-mark.svg)
const CLOUD = '<svg viewBox="0 0 90.71 73.57" aria-hidden="true"><path style="fill:var(--color-primary)" d="M82.71,23.68c.68-6.95-5.04-13.63-11.72-12.94-1.36,0-1.49-.96-2.31-3-4.36-9.54-16.35-9.81-23.3-3.27-.95.95-1.5,1.09-2.73.13-8.58-6.54-19.89-2.45-22.07,7.63-.27,1.23-1.09,1.64-2.72,1.5-7.36-.27-13.63,6.68-11.31,14.17.81,2.59.41,3.14-1.77,4.77-7.77,6.54-5.73,16.22,3.67,21.12,2.05.95,2.32.82,2.87,3.41,1.49,7.63,9.4,16.08,15.53,16.35,3.27.27,5.31-2.05,7.36-5.32,3.54-5.58,8.58-7.35,13.62-4.49,8.04,4.77,14.58,1.63,16.49-5.45.27-1.37.54-1.5,1.63-.82,7.22,5.18,15.67.41,16.76-7.77.27-2.59-.68-3.95,1.5-5.31,8.31-4.91,8.72-12.94.82-18.39C83.26,24.77,82.58,24.5,82.71,23.68Z"/><path style="fill:var(--surface)" d="M65.47,37.78c-.06-1.26,1-2.28,1.81-2.52s2.36.26,2.75,1.66c1.08,5.03-2.17,10.03-7.13,11.79-4.56,1.62-9.58-.32-12.37-4.18-.41-.56-.5-.76-.7-1.62-.29-1.92,1.06-2.75,1.44-2.94s1.57-.79,2.84,1.18c1.53,2.74,4.44,3.88,7.24,2.92C63.94,43.19,65.56,40.62,65.47,37.78Z"/></svg>';

export default {
  title: 'Components/Custom/Page loader',
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "The lojo cloud bouncing over a soft shadow, with a short label. Shown over the page while it loads or while switching workspace, and inline for longer waits inside a panel.\n\n**Anatomy**\n\n1. Overlay (`lojo-pgload`): blurred page behind\n2. Loader (`lojo-load`): the cloud (`lojo-load__c`) and its shadow\n3. Label: Loading…, Opening Oslo…\n\n**Do**\n\n- Say what is loading: \"Opening Oslo…\".\n- Fade the overlay out (`is-out`) as soon as the page is ready.\n- Use the small size inside rows and panels, the large one for the page.\n\n**Don't**\n\n- Do not show it for waits under half a second.\n- Do not stack it with a skeleton for the same content.\n\n**Accessibility**\n\n- The loader has `role=\"status\"` and `aria-live=\"polite\"`, so the label is read out.\n- The cloud is decorative (`aria-hidden`).\n- The bounce and shadow stop with reduced motion.\n\n**Classes**: `lojo-pgload`, `lojo-pgload.is-out`, `lojo-load`, `lojo-load--sm`, `lojo-load--lg`, `lojo-load__c`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

const load = (size, label) => `<span class="lojo-load${size ? ' lojo-load--' + size : ''}" role="status" aria-live="polite"><span class="lojo-load__c">${CLOUD}</span><span>${label}</span></span>`;

// a transformed box is the containing block for fixed children, so the overlay stays in the frame
export const PageOverlay = {
  name: 'Page overlay',
  render: () => `<div style="position:relative;height:420px;transform:translateZ(0);border:1px solid var(--border);border-radius:var(--radius-lg);overflow:hidden;padding:24px">
  <h2 style="margin:0 0 8px;font:700 1.25rem/1.3 var(--font-heading)">Knowledge</h2>
  <p style="margin:0;color:var(--text-muted)">18 answers · 7 live in Ask lojo</p>
  <div class="lojo-pgload">${load('lg', 'Opening Oslo…')}</div>
</div>`,
};

export const Sizes = {
  name: 'Sizes',
  render: () => `<div style="display:flex;align-items:flex-end;gap:56px;padding:40px 8px 24px">${load('sm', 'Reading…')}${load('', 'Checking approved answers…')}${load('lg', 'Loading…')}</div>`,
};

