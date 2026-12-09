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


// lojo empty states: the prototype's illustrations and copy
import { ART } from './empty-art.js';
const lojoEmpty = (art, title, text, action) => `<div class="lojo-empty lojo-empty--art"><div class="lojo-empty__art" aria-hidden="true">${ART[art]}</div><h3>${title}</h3><p>${text}</p>${action ? `<button class="lojo-btn lojo-btn--secondary lojo-btn--sm">${action}</button>` : ''}</div>`;
export const NothingToReview = { name: "Nothing to review (lojo)", render: () => lojoEmpty("no-items-to-review", "Nothing to review", "Every draft is decided. New drafts land here as lojo writes them.", "") };
export const NoAnswers = { name: "No answers yet (lojo)", render: () => lojoEmpty("no-answers", "No answers yet", "Approved answers show up here once you approve a draft.", "Go to To review") };
export const NoQuestions = { name: "No questions (lojo)", render: () => lojoEmpty("no-questions", "No questions", "Questions lojo finds in your sources will show up here.", "Add a source") };
export const NoGaps = { name: "No open gaps (lojo)", render: () => lojoEmpty("no-gaps", "No open gaps", "Every gap is handled. New ones appear when a question has no source.", "") };
export const NothingSaved = { name: "Nothing here yet (lojo)", render: () => lojoEmpty("no-saved-items", "Nothing here yet", "Items you star or save show up here.", "") };
export const NothingMatches = { name: "No drafts found (lojo)", render: () => lojoEmpty("nothing-matches", "No drafts found", "We couldn\u2019t find any results for \u201crefund\u201d. Try a different keyword or filter.", "Clear filters") };
export const AllLojo = { name: 'All lojo empty states', render: () => `<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:16px">${[["no-items-to-review","Nothing to review","Every draft is decided. New drafts land here as lojo writes them."],["no-answers","No answers yet","Approved answers show up here once you approve a draft."],["no-questions","No questions","Questions lojo finds in your sources will show up here."],["no-gaps","No open gaps","Every gap is handled. New ones appear when a question has no source."],["no-saved-items","Nothing here yet","Items you star or save show up here."],["nothing-matches","No drafts found","We couldn\u2019t find any results for \u201crefund\u201d. Try a different keyword or filter."]].map(([a,t,p]) => lojoEmpty(a,t,p,'')).join('')}</div>` };
