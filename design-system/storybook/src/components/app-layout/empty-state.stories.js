// Empty state stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

const I = (n) => `<i data-lucide="${n}" class="lojo-icon" aria-hidden="true"></i>`;

export default {
  title: "Components/App layout/Empty state",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "Explains why a screen is empty and what to do next.\n\n**Anatomy**\n\n1. Icon tile (or a lojo illustration)\n2. Title (Outfit)\n3. Message\n4. Actions\n\n**Variants**\n\n- Default: centred, no frame, for a whole page or list.\n- Boxed: dashed frame, for an empty panel inside a page.\n- Compact: less padding, for menus and side panels.\n- Art: one of the lojo illustrations (see the lojo stories below).\n\n**Do**\n\n- Say what is missing and how to fix it.\n\n**Don't**\n\n- Do not leave a screen blank.\n\n**Accessibility**\n\n- The action is a real button, reachable by keyboard.\n- The icon is decorative (aria-hidden).\n\n**Classes**: `lojo-empty`, `lojo-empty__icon`, `lojo-empty__actions`, `lojo-empty--boxed`, `lojo-empty--compact`, `lojo-empty--neutral`, `lojo-empty--art`, `lojo-empty__art`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

const DEMO = `<div class="lojo-empty">
  <div class="lojo-empty__icon">${I('folder-open')}</div>
  <h3>No sources yet</h3>
  <p>Add the documents your team already uses. lojo reads them and finds the questions people ask.</p>
  <div class="lojo-empty__actions">
    <button class="lojo-btn">${I('plus')}Add source</button>
    <button class="lojo-btn lojo-btn--secondary">See an example</button>
  </div>
</div>`;

export const Default = {
  name: "Default",
  render: () => DEMO,
};

export const Boxed = {
  name: "Boxed and compact",
  render: () => `<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:16px">
  <div class="lojo-empty lojo-empty--boxed">
    <div class="lojo-empty__icon">${I('users')}</div>
    <h3>No one invited yet</h3>
    <p>Invite the people who approve answers.</p>
    <button class="lojo-btn lojo-btn--secondary lojo-btn--sm">${I('user-plus')}Add user</button>
  </div>
  <div class="lojo-empty lojo-empty--boxed lojo-empty--compact lojo-empty--neutral">
    <div class="lojo-empty__icon">${I('search-x')}</div>
    <h3>No matches</h3>
    <p>Nothing matches “refund”. Try another word.</p>
  </div>
</div>`,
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
