// GENERATED: the component Docs page, laid out like the standalone docs site.
// Breadcrumb, title, lead, examples with code, then the guidance sections from the
// component description. "Do" and "Don't" are shown side by side.
import { createElement as h, Fragment } from 'react';
import { useOf, Markdown, Stories, Controls, Unstyled } from '@storybook/addon-docs/blocks';

// Split the description markdown into a lead and sections headed by **Bold** lines.
function sections(md) {
  const out = { lead: '', list: [] };
  let cur = null;
  for (const line of (md || '').split('\n')) {
    const m = line.match(/^\*\*(.+?)\*\*:?\s*(.*)$/);
    if (m) {
      cur = { name: m[1].trim(), body: m[2] ? m[2] + '\n' : '' };
      out.list.push(cur);
    } else if (cur) {
      cur.body += line + '\n';
    } else {
      out.lead += line + '\n';
    }
  }
  return out;
}

const md = (text) => h(Markdown, null, text.trim());

export function DocsPage() {
  const { preparedMeta } = useOf('meta', ['meta']);
  const parts = preparedMeta.title.split('/');
  const name = parts.pop();
  const { lead, list } = sections(preparedMeta.parameters?.docs?.description?.component);
  const find = (n) => list.find((s) => s.name.toLowerCase() === n);
  const doS = find('do');
  const dontS = find("don't") || find('dont');
  const hasArgs = Object.keys(preparedMeta.argTypes || {}).length > 0;

  const body = [];
  for (const s of list) {
    if (s === dontS) continue;
    if (s === doS) {
      body.push(h('h2', { key: 'usage' }, 'Usage'),
        h('div', { key: 'dd', className: 'dd' },
          h('div', { className: 'do' }, h('h4', null, 'Do'), md(doS.body)),
          dontS ? h('div', { className: 'dont' }, h('h4', null, "Don't"), md(dontS.body)) : null));
      continue;
    }
    body.push(h(Fragment, { key: s.name }, h('h2', null, s.name), md(s.body)));
  }

  return h(Unstyled, null, h('div', { className: 'page docs-page' },
    h('p', { className: 'crumbs' }, parts.join(' / ')),
    h('h1', null, name),
    lead.trim() ? h('div', { className: 'lead' }, md(lead)) : null,
    h('h2', null, 'Examples'),
    h('div', { className: 'docs-stories' }, h(Stories, { title: '', includePrimary: true })),
    ...body,
    hasArgs ? h(Fragment, null, h('h2', null, 'Properties'), h(Controls, null)) : null));
}
