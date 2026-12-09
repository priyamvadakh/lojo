// Notifications stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

const NOTES = [
  ['Confluence failed to sync', '25 min ago', 'error'],
  ['11 drafts waiting in Review', '40 min ago'],
  ['Build stage finished', '2 h ago'],
  ['22 new questions found', '3 h ago'],
  ['Opportunity finder found 10 opportunities in 4 themes', '4 h ago', 'read'],
  ['680 documents read and indexed', '6 h ago', 'read'],
  ['7 answers approved and ready to ask', '12 h ago', 'read'],
];

const panel = (notes = NOTES) => {
  const unread = notes.filter((n) => n[2] !== 'read').length;
  const list = notes.length
    ? `<ul class="lojo-notif__list">\n${notes.map(([t, ago, s]) => `    <li><a class="lojo-notif__item${s === 'read' ? ' lojo-notif__item--read' : ''}${s === 'error' ? ' lojo-notif__item--error' : ''}" href="#">${s === 'read' ? '' : '<span class="sr-only">Unread: </span>'}<b>${t}</b><span>${ago}</span></a></li>`).join('\n')}\n  </ul>`
    : '<p class="lojo-notif__empty">You’re all caught up.</p>';
  return `<div class="lojo-notif" role="dialog" aria-labelledby="notif-t">
  <div class="lojo-notif__h"><h2 id="notif-t">Notifications</h2><button class="lojo-notif__all" type="button"${unread ? '' : ' disabled'}>Mark all read</button></div>
  ${list}
  <div class="lojo-notif__f">
    <label><input type="checkbox" checked> Email me a daily summary</label>
    <label><input type="checkbox"> Browser notifications while lojo is open</label>
  </div>
</div>`;
};

export default {
  title: "Components/Custom/Notifications",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "What happened while you were away. Opens from the bell in the Side navigation, beside the sidebar.\n\n**Anatomy**\n\n1. Header: title and \"Mark all read\"\n2. List: unread dot, message, time. Errors in red\n3. Empty state\n4. Footer: two settings (daily email, browser notifications)\n\n**Do**\n\n- Say what happened in a few words, with numbers.\n- Link each notification to the page where you act on it.\n- Show errors first.\n\n**Don't**\n\n- Do not notify about things that need no attention.\n- Do not use the dot alone to show unread: bold text and hidden text say it too.\n\n**Accessibility**\n\n- The panel is a dialog labelled by its title; Escape closes it and focus returns to the bell.\n- The bell's label includes the unread count.\n- Unread items start with hidden text \"Unread:\".\n- \"Mark all read\" is disabled when nothing is unread.\n\n**Classes**: `lojo-notif`, `lojo-notif__h`, `lojo-notif__all`, `lojo-notif__list`, `lojo-notif__item`, `lojo-notif__item--read`, `lojo-notif__item--error`, `lojo-notif__empty`, `lojo-notif__f`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const Default = { name: "Default", render: () => panel() };
export const AllRead = { name: "All read", render: () => panel(NOTES.map(([a, b]) => [a, b, 'read'])) };
export const Empty = { name: "Empty", render: () => panel([]) };
