// Activity card stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

// lojo cloud (the user's own brand asset, from prototype/assets/lojo-cloud.svg)
const CLOUD = '<svg viewBox="0 -8.57 90.71 90.71" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="M82.71,23.68c.68-6.95-5.04-13.63-11.72-12.94-1.36,0-1.49-.96-2.31-3-4.36-9.54-16.35-9.81-23.3-3.27-.95.95-1.5,1.09-2.73.13-8.58-6.54-19.89-2.45-22.07,7.63-.27,1.23-1.09,1.64-2.72,1.5-7.36-.27-13.63,6.68-11.31,14.17.81,2.59.41,3.14-1.77,4.77-7.77,6.54-5.73,16.22,3.67,21.12,2.05.95,2.32.82,2.87,3.41,1.49,7.63,9.4,16.08,15.53,16.35,3.27.27,5.31-2.05,7.36-5.32,3.54-5.58,8.58-7.35,13.62-4.49,8.04,4.77,14.58,1.63,16.49-5.45.27-1.37.54-1.5,1.63-.82,7.22,5.18,15.67.41,16.76-7.77.27-2.59-.68-3.95,1.5-5.31,8.31-4.91,8.72-12.94.82-18.39C83.26,24.77,82.58,24.5,82.71,23.68ZM65.47,37.78c-.06-1.26,1-2.28,1.81-2.52s2.36.26,2.75,1.66c1.08,5.03-2.17,10.03-7.13,11.79-4.56,1.62-9.58-.32-12.37-4.18-.41-.56-.5-.76-.7-1.62-.29-1.92,1.06-2.75,1.44-2.94s1.57-.79,2.84,1.18c1.53,2.74,4.44,3.88,7.24,2.92C63.94,43.19,65.56,40.62,65.47,37.78Z"/></svg>';

const DESC = "One agent on Activity (Agents at work): who it is, which stage it belongs to, what it does, three numbers, its last run and the models it uses.\n\n**Anatomy**\n\n1. Avatar: the lojo cloud on a colour tile, with a small icon for the job (`lojo-acardx__av`)\n2. State pill (`lojo-apill`): Working, Idle, Failed\n3. Name and stage tag (`lojo-acardx__stage`)\n4. One-line description\n5. Three numbers; a problem number in red (`is-bad`)\n6. Last run line, with a live dot while running\n7. Models (`lojo-amods`): a disclosure listing each model and where it runs\n\n**Do**\n\n- Put running agents first, in their own group, with the green card (`is-run`).\n- Say where each model runs: self-hosted or the vendor's name.\n- Use the agent's own words: \"Keeps your uploads and connected apps current\".\n\n**Don't**\n\n- Do not show more than three numbers.\n- Do not rely on the pulse alone: the pill says \"Working\".\n\n**Accessibility**\n\n- The avatar is decorative (`aria-hidden`); the name is a heading.\n- The pill text carries the state. The pulse stops with reduced motion.\n- Models use `details`/`summary`, so they open with the keyboard.\n\n**Classes**: `lojo-acards`, `lojo-acardx`, `lojo-acardx.is-run`, `lojo-acardx.is-off`, `lojo-acardx__top`, `lojo-acardx__av`, `lojo-acardx__av--index`, `lojo-acardx__av--draft`, `lojo-acardx__av--rewrite`, `lojo-acardx__stage`, `lojo-acardx__d`, `lojo-acardx__nums`, `lojo-acardx__last`, `lojo-acardx__ld`, `lojo-apill`, `lojo-apill--run`, `lojo-apill--fail`, `lojo-amods`, `lojo-amods__h`, `lojo-amods__sum`, `lojo-amods__chev`, `lojo-amods__row`, `lojo-amods__l`, `lojo-amods__m`, `lojo-amods__none`";

export default {
  title: 'Components/Custom/Activity card',
  tags: ['autodocs'],
  parameters: { docs: { description: { component: DESC } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

const SELF = '<span class="lojo-badge lojo-badge--success">Self-hosted</span>';
const card = ({ run = false, av = '', icon, name, stage, d, nums, last, mods, pill }) => `<article class="lojo-acardx${run ? ' is-run' : ''}">
  <div class="lojo-acardx__top"><span class="lojo-acardx__av ${av}" aria-hidden="true">${CLOUD}<i data-lucide="${icon}" class="lojo-icon"></i></span>${pill}</div>
  <h3>${name}</h3>
  <a class="lojo-acardx__stage" href="#">${stage}</a>
  <p class="lojo-acardx__d">${d}</p>
  <div class="lojo-acardx__nums">${nums.map(([v, l, bad]) => `<div${bad ? ' class="is-bad"' : ''}><b>${v}</b><span>${l}</span></div>`).join('')}</div>
  ${last}
  ${mods}
</article>`;

const SYNC = card({
  run: true, icon: 'refresh-cw', name: 'Sync agent', stage: '01 Source', d: 'Keeps your uploads and connected apps current',
  pill: '<span class="lojo-apill lojo-apill--run">Working</span>',
  nums: [[13, 'Documents synced'], [5, 'Apps connected'], [1, 'Failed syncs', true]],
  last: '<p class="lojo-acardx__last"><i class="lojo-acardx__ld" aria-hidden="true"></i><b>Running now</b> · Reading Partner terms.docx</p>',
  mods: '<div class="lojo-amods"><p class="lojo-amods__none">No model: it only reads the sources</p></div>',
});
const INDEX = card({
  av: 'lojo-acardx__av--index', icon: 'layers', name: 'Indexer', stage: '01 Source', d: 'Splits documents into passages and indexes them by meaning',
  pill: '<span class="lojo-apill">Idle</span>',
  nums: [[148, 'Passages'], [680, 'Pages read'], [1, 'Could not read', true]],
  last: '<p class="lojo-acardx__last">Last run 13 Nov, 17:09 · 22 s</p>',
  mods: `<details class="lojo-amods" open><summary><span class="lojo-amods__h">Models <em>2</em></span><span class="lojo-amods__sum">${SELF}</span><i data-lucide="chevron-down" class="lojo-icon lojo-amods__chev" aria-hidden="true"></i></summary>
    <div class="lojo-amods__row"><span class="lojo-amods__l">Embed</span><span class="lojo-amods__m">BGE-M3</span>${SELF}</div>
    <div class="lojo-amods__row"><span class="lojo-amods__l">Read</span><span class="lojo-amods__m">Tesseract</span>${SELF}</div></details>`,
});
const DRAFT = card({
  av: 'lojo-acardx__av--draft', icon: 'pencil', name: 'Drafting agent', stage: '02 Build', d: 'Drafts each answer with its sources for review',
  pill: '<span class="lojo-apill lojo-apill--fail">1 failed</span>',
  nums: [[18, 'Drafts written'], [11, 'Approved'], [1, 'Failed', true]],
  last: '<p class="lojo-acardx__last">Last run today, 23:02</p>',
  mods: `<details class="lojo-amods"><summary><span class="lojo-amods__h">Models <em>1</em></span><span class="lojo-amods__sum">${SELF}</span><i data-lucide="chevron-down" class="lojo-icon lojo-amods__chev" aria-hidden="true"></i></summary>
    <div class="lojo-amods__row"><span class="lojo-amods__l">Write</span><span class="lojo-amods__m">Qwen 3.5 9B</span>${SELF}</div></details>`,
});
const REWRITE = card({
  av: 'lojo-acardx__av--rewrite', icon: 'rotate-ccw', name: 'Rewrite agent', stage: '02 Build', d: 'Writes a rejected draft again using your reason',
  pill: '<span class="lojo-apill">Idle</span>',
  nums: [[2, 'Rewrites'], [1, 'Approved'], [0, 'Failed']],
  last: '<p class="lojo-acardx__last">Last run 12 Nov, 10:40</p>',
  mods: `<details class="lojo-amods"><summary><span class="lojo-amods__h">Models <em>1</em></span><span class="lojo-amods__sum">${SELF}</span><i data-lucide="chevron-down" class="lojo-icon lojo-amods__chev" aria-hidden="true"></i></summary>
    <div class="lojo-amods__row"><span class="lojo-amods__l">Write</span><span class="lojo-amods__m">Qwen 3.5 9B</span>${SELF}</div></details>`,
});

export const Running = { name: 'Running', render: () => `<div style="max-width:420px">${SYNC}</div>` };
export const Grid = { name: 'Other agents', render: () => `<div class="lojo-acards">${INDEX}${DRAFT}${REWRITE}</div>` };
