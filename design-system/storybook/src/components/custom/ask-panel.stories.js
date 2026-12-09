// Ask lojo panel stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

// lojo cloud (the user's own brand asset, from prototype/assets/lojo-cloud.svg)
const CLOUD = 'M82.71,23.68c.68-6.95-5.04-13.63-11.72-12.94-1.36,0-1.49-.96-2.31-3-4.36-9.54-16.35-9.81-23.3-3.27-.95.95-1.5,1.09-2.73.13-8.58-6.54-19.89-2.45-22.07,7.63-.27,1.23-1.09,1.64-2.72,1.5-7.36-.27-13.63,6.68-11.31,14.17.81,2.59.41,3.14-1.77,4.77-7.77,6.54-5.73,16.22,3.67,21.12,2.05.95,2.32.82,2.87,3.41,1.49,7.63,9.4,16.08,15.53,16.35,3.27.27,5.31-2.05,7.36-5.32,3.54-5.58,8.58-7.35,13.62-4.49,8.04,4.77,14.58,1.63,16.49-5.45.27-1.37.54-1.5,1.63-.82,7.22,5.18,15.67.41,16.76-7.77.27-2.59-.68-3.95,1.5-5.31,8.31-4.91,8.72-12.94.82-18.39C83.26,24.77,82.58,24.5,82.71,23.68Z';
const SMILE = 'M65.47,37.78c-.06-1.26,1-2.28,1.81-2.52s2.36.26,2.75,1.66c1.08,5.03-2.17,10.03-7.13,11.79-4.56,1.62-9.58-.32-12.37-4.18-.41-.56-.5-.76-.7-1.62-.29-1.92,1.06-2.75,1.44-2.94s1.57-.79,2.84,1.18c1.53,2.74,4.44,3.88,7.24,2.92C63.94,43.19,65.56,40.62,65.47,37.78Z';
// cut-out smile, coloured by currentColor (launcher)
const CLOUD_CUT = `<svg viewBox="0 -8.57 90.71 90.71" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="${CLOUD}${SMILE}"/></svg>`;
// cloud in currentColor with a smile in the given colour (mascot)
const mascot = (cls = 'lojo-askp__mascot', mouth = 'var(--surface)') => `<span class="${cls}" aria-hidden="true"><svg viewBox="0 -8.57 90.71 90.71"><path fill="currentColor" d="${CLOUD}"/><path style="fill:${mouth}" d="${SMILE}"/></svg></span>`;
const bot = () => mascot('lojo-askp__mascot', 'var(--primary-700)');

const HEAD = `<div class="lojo-askp__head">
  ${mascot()}
  <div class="lojo-askp__id"><b>Ask lojo</b><span><i class="lojo-askp__live" aria-hidden="true"></i>Approved answers only</span></div>
  <button class="lojo-askp__ic" type="button" aria-label="Chats" title="Chats"><i data-lucide="history" class="lojo-icon" aria-hidden="true"></i></button>
  <button class="lojo-askp__ic" type="button" aria-label="New chat" title="New chat"><i data-lucide="message-square-plus" class="lojo-icon" aria-hidden="true"></i></button>
  <button class="lojo-askp__ic" type="button" aria-label="Full screen" title="Full screen"><i data-lucide="maximize-2" class="lojo-icon" aria-hidden="true"></i></button>
  <button class="lojo-askp__ic" type="button" aria-label="Close" title="Close (Esc)"><i data-lucide="x" class="lojo-icon" aria-hidden="true"></i></button>
</div>`;

const composer = (value = '', disabled = true) => `<form class="lojo-composer" onsubmit="return false">
  <textarea rows="1" placeholder="Ask about Oslo…" aria-label="Ask lojo">${value}</textarea>
  <div class="lojo-composer__bar">
    <span class="lojo-composer__tools"><button class="lojo-clip" type="button" aria-label="Attach a file"><i data-lucide="plus" class="lojo-icon" aria-hidden="true"></i></button></span>
    <button class="lojo-send" type="submit" aria-label="Send"${disabled ? ' disabled' : ''}><i data-lucide="arrow-up" class="lojo-icon" aria-hidden="true"></i></button>
  </div>
</form>`;

const NOTE = `<p class="lojo-askp__note"><i data-lucide="shield-check" class="lojo-icon" aria-hidden="true"></i>Answers come only from approved knowledge</p>`;

const foot = (chips) => `<div class="lojo-askp__foot">
  <div class="lojo-askp__chips">${chips}</div>
  ${composer()}
  ${NOTE}
</div>`;

const SUGG = ['Who is our support contact?', 'How long do customers have to request a refund?', 'What are the limits on the Starter plan?']
  .map((q) => `<button type="button" class="lojo-askp__chip">${q}</button>`).join('');
const RELATED = '<span class="lojo-askp__lbl">Related</span>' + SUGG.split('</button>').slice(1, 3).map((s) => s + '</button>').join('');

const WELCOME = `<div class="lojo-askp__welcome">
  ${mascot()}
  <h3>Ask lojo</h3>
  <p>Ask me about Oslo. I only use the <b>7 approved answers</b>.</p>
</div>`;

const LOG = `<div class="lojo-askp__msg lojo-askp__msg--me">Who is our support contact?</div>
<div class="lojo-askp__row">
  ${bot()}
  <div class="lojo-askp__msg">
    <p>Customers can call support on <a href="#">+33 1 84 88 42 10</a> (Monday to Friday, 9:00–18:00 CET) or email <a href="#">support@oslo.com</a>. Answers to common questions are at <a href="#">help.oslo.com</a>.</p>
    <div class="lojo-askp__src"><span class="lojo-askp__srcic"><i data-lucide="shield-check" class="lojo-icon" aria-hidden="true"></i></span><span class="lojo-askp__srct">Approved answer</span><span class="lojo-askp__srcchip"><b>Help Center export</b>Contact us</span></div>
  </div>
</div>
<div class="lojo-askp__msg lojo-askp__msg--me">Do we offer phone support on weekends?</div>
<div class="lojo-askp__row">
  ${mascot('lojo-askp__mascot', 'var(--primary-700)')}
  <div class="lojo-askp__msg">
    <div class="lojo-askp__miss"><b>Not in approved knowledge yet</b><p>Nothing approved answers this, so I won’t guess. <b>Added to your questions</b>: once a draft is written, a reviewer approves it and I can answer.</p>
      <div class="lojo-askp__acts"><a class="lojo-btn lojo-btn--outline lojo-btn--sm" href="#">Open the draft</a><button type="button" class="lojo-btn lojo-btn--ghost lojo-btn--sm">Rephrase</button></div></div>
  </div>
</div>`;

const panel = (log, chips, extra = '', cls = '') => `<section class="lojo-askp ${cls}" aria-label="Ask lojo">
  ${HEAD}
  <div class="lojo-askp__body"><div class="lojo-askp__main">
    <div class="lojo-askp__log" aria-live="polite">${log}</div>
    ${foot(chips)}
  </div>${extra}</div>
</section>`;

const CHATS = `<aside class="lojo-askp__hist" aria-label="Chats">
  <button class="lojo-cl__new" type="button"><i data-lucide="message-square-plus" class="lojo-icon" aria-hidden="true"></i>New chat</button>
  <label class="lojo-cl__find"><i data-lucide="search" class="lojo-icon" aria-hidden="true"></i><input type="search" placeholder="Search chats" aria-label="Search chats"></label>
  <p class="lojo-cl__g">Today</p>
  <ul class="lojo-cl">
    <li class="lojo-cl__i is-on"><button class="lojo-cl__t" type="button" aria-current="true">Who is our support contact?</button><button class="lojo-cl__x" type="button" aria-label="Delete chat: Who is our support contact?"><i data-lucide="trash-2" class="lojo-icon" aria-hidden="true"></i></button></li>
    <li class="lojo-cl__i"><button class="lojo-cl__t" type="button">Can Starter customers pay by invoice?</button><button class="lojo-cl__x" type="button" aria-label="Delete chat: Can Starter customers pay by invoice?"><i data-lucide="trash-2" class="lojo-icon" aria-hidden="true"></i></button></li>
  </ul>
  <p class="lojo-cl__g">Last 7 days</p>
  <ul class="lojo-cl">
    <li class="lojo-cl__i"><button class="lojo-cl__t" type="button">How do I set up SAML with Okta?</button><button class="lojo-cl__x" type="button" aria-label="Delete chat: How do I set up SAML with Okta?"><i data-lucide="trash-2" class="lojo-icon" aria-hidden="true"></i></button></li>
  </ul>
</aside>`;

const DESC = "Ask lojo: the assistant that answers only from approved knowledge. A floating launcher opens a panel with a header, the conversation, suggestions and a composer. On the Ask lojo page the same panel sits in the page with the chat list on the side.\n\n**Anatomy**\n\n1. Launcher (`lojo-fab`) with a tooltip\n2. Header: mascot, title, status line, icon buttons (Chats, New chat, Full screen, Close)\n3. Chat list (`lojo-cl`): New chat, search, grouped chats\n4. Log: your message in a dark bubble; lojo's answer as text beside the mascot, with its source line\n5. Suggestion chips (Related)\n6. Composer: text area, attach button, send button\n7. Note: Answers come only from approved knowledge\n8. Drop zone shown while a file is dragged in\n\n**Do**\n\n- Show the source under every answer.\n- When nothing approved answers, say so and offer to open the draft. Never guess.\n- Keep the send button disabled until there is text.\n\n**Don't**\n\n- Do not show the launcher to super admins: they never see a company's answers.\n- Do not put more than three suggestion chips.\n\n**Accessibility**\n\n- The launcher has `aria-label=\"Ask lojo\"` and `aria-expanded`; the tooltip is decorative.\n- The panel is a `section` with `aria-label`; the log is `aria-live=\"polite\"`.\n- Every icon button has an `aria-label`. Esc closes the panel; Cmd/Ctrl+K opens it.\n- Delete buttons in the chat list name the chat they delete.\n\n**Classes**: `lojo-fab`, `lojo-askp`, `lojo-askp--drawer`, `lojo-askp--page`, `lojo-askp__head`, `lojo-askp__mascot`, `lojo-askp__id`, `lojo-askp__live`, `lojo-askp__ic`, `lojo-askp__body`, `lojo-askp__hist`, `lojo-askp__main`, `lojo-askp__log`, `lojo-askp__welcome`, `lojo-askp__msg`, `lojo-askp__msg--me`, `lojo-askp__row`, `lojo-askp__src`, `lojo-askp__miss`, `lojo-askp__chips`, `lojo-askp__chip`, `lojo-askp__foot`, `lojo-askp__note`, `lojo-composer`, `lojo-composer__bar`, `lojo-composer__tools`, `lojo-send`, `lojo-clip`, `lojo-askdrop`, `lojo-cl`, `lojo-cl__new`, `lojo-cl__find`, `lojo-cl__g`, `lojo-cl__i`, `lojo-cl__t`, `lojo-cl__x`, `lojo-cl__empty`";

export default {
  title: 'Components/Custom/Ask lojo panel',
  tags: ['autodocs'],
  parameters: { docs: { description: { component: DESC } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

// a transformed box is the containing block for fixed children, so the launcher stays in the frame
const LAUNCHER = `<div style="position:relative;height:140px;transform:translateZ(0)">
  <button class="lojo-fab is-hint" type="button" aria-label="Ask lojo" aria-expanded="false" data-tip="Ask lojo  ⌘K">${CLOUD_CUT}</button>
</div>`;

export const Launcher = { name: 'Launcher', render: () => LAUNCHER };

export const EmptyPanel = { name: 'Empty panel', render: () => panel(WELCOME, SUGG) };

export const Conversation = { name: 'Conversation', render: () => panel(LOG, RELATED) };

export const Typing = {
  name: 'lojo is checking',
  render: () => panel(`<div class="lojo-askp__msg lojo-askp__msg--me">What are the limits on the Starter plan?</div>
<div class="lojo-askp__row">${bot()}<div class="lojo-askp__msg" role="status"><span class="lojo-askp__dots" aria-hidden="true"><i></i><i></i><i></i></span>Checking approved answers…</div></div>`, ''),
};

export const WithChats = {
  name: 'Page with chat list',
  render: () => `<div style="height:620px">${`<section class="lojo-askp lojo-askp--page" aria-label="Ask lojo">
  <div class="lojo-askp__body">${CHATS}<div class="lojo-askp__main">
    <div class="lojo-askp__log" aria-live="polite">${LOG.split('<div class="lojo-askp__msg lojo-askp__msg--me">Do we')[0]}</div>
    ${foot(RELATED)}
  </div></div>
</section>`}</div>`,
};

export const EmptyChats = {
  name: 'Chat list, empty',
  render: () => `<div class="lojo-askp__hist" style="display:flex;height:260px" aria-label="Chats">
  <button class="lojo-cl__new" type="button"><i data-lucide="message-square-plus" class="lojo-icon" aria-hidden="true"></i>New chat</button>
  <label class="lojo-cl__find"><i data-lucide="search" class="lojo-icon" aria-hidden="true"></i><input type="search" placeholder="Search chats" aria-label="Search chats"></label>
  <p class="lojo-cl__empty">No chats yet. Ask something to start one.</p>
</div>`,
};

export const DropFile = {
  name: 'Drop a file',
  render: () => panel(WELCOME, '', `<div class="lojo-askdrop" role="status"><div class="lojo-askdrop__in"><i data-lucide="upload" class="lojo-icon" aria-hidden="true"></i><b>Drop to ask about it</b><span>Images, PDF, DOCX, Markdown or TXT</span></div></div>`),
};

export const Composer = {
  name: 'Composer',
  render: () => `<div style="display:grid;gap:16px;max-width:560px">
  ${composer()}
  ${composer('Can Starter customers pay by invoice?', false)}
</div>`,
};

