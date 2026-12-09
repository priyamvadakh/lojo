// Coming soon tag stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

const DESC = "A small uppercase tag for something lojo will add later, and the muted state of the tile it sits on. Seen in Add a source (apps that come later), SOPs and onboarding.\n\n**Anatomy**\n\n1. Tag (`lojo-soon__tag`): Coming later\n2. Muted tile (`lojo-soon`): grey icon, muted name, no lift on hover\n\n**Do**\n\n- Say what to use for now when someone picks it: \"Connect Website, Notion, Gmail, Slack, ZIWO, respond.io or Maqsam for now.\"\n- Keep the tag to two words.\n\n**Don't**\n\n- Do not promise a date in the tag.\n- Do not hide the tile: people should see what is coming.\n\n**Accessibility**\n\n- Use `aria-disabled=\"true\"`, not `disabled`, so the tile stays focusable and can explain itself.\n- The tag text is part of the tile's name, so screen readers hear \"Coming later\".\n- Text keeps 4.5:1 contrast; only the icon is faded.\n\n**Classes**: `lojo-soon`, `lojo-soon__tag`, `lojo-apptile`, `lojo-apptile__ic`, `lojo-apptile__t`";

export default {
  title: 'Components/Custom/Coming soon tag',
  tags: ['autodocs'],
  parameters: { docs: { description: { component: DESC } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

const tile = (icon, name, sub, soon = false) => `<button type="button" class="lojo-apptile${soon ? ' lojo-soon' : ''}"${soon ? ' aria-disabled="true"' : ''}>
  <span class="lojo-apptile__ic"><i data-lucide="${icon}" class="lojo-icon" aria-hidden="true"></i></span>
  <span class="lojo-apptile__t"><b>${name}</b><span>${soon ? '<em class="lojo-soon__tag">Coming later</em>' : sub}</span></span>
</button>`;

const GRID = `<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:10px;max-width:720px">
  ${tile('globe', 'Website', 'Web parsing')}
  ${tile('book-open', 'Notion', 'Pages &amp; wikis')}
  ${tile('mail', 'Gmail', 'Email')}
  ${tile('folder', 'Google Drive', '', true)}
  ${tile('share-2', 'SharePoint', '', true)}
  ${tile('phone', 'Aircall', '', true)}
</div>`;

export const Tag = {
  name: 'Tag',
  render: () => `<p style="display:flex;align-items:center;gap:8px;margin:0;font-weight:600">Write an SOP from a call <em class="lojo-soon__tag">Coming later</em></p>`,
};

export const OnTiles = { name: 'On app tiles', render: () => GRID };

