// Component behaviours (tabs, modal, drawer, toast, OTP, upload, dropdown).
// Framework-free. Call init(root) after markup is in the DOM.
// Icons: Lucide (https://lucide.dev). <i data-lucide="name"> becomes an <svg>.
// Class prefix is injected by the generator: lojo-
import { createIcons, icons } from 'lucide';

const PFX = 'lojo-';
let docBound = false;

export function init(root = document) {
  const $$ = (s, r = root) => [...r.querySelectorAll(s)];
  createIcons({ icons });

  if (!docBound) {
    docBound = true;
    document.addEventListener('click', (e) => {
      const t = e.target.closest('[data-open],[data-close],[data-toast]');
      if (t) {
        if (t.dataset.open !== undefined) document.getElementById(t.dataset.open)?.showModal();
        if (t.dataset.close !== undefined) t.closest('dialog')?.close();
        if (t.dataset.toast) toast(t.dataset.toast);
      }
      document.querySelectorAll(`details.${PFX}dropdown[open], details.${PFX}popover[open]`).forEach((d) => {
        if (!d.contains(e.target)) d.open = false;
      });
    });
  }

  $$('dialog').forEach((d) => {
    if (d.dataset.bound) return;
    d.dataset.bound = '1';
    d.addEventListener('click', (e) => { if (e.target === d) d.close(); });
  });

  $$('[data-tabs]').forEach((w) => {
    if (w.dataset.bound) return;
    w.dataset.bound = '1';
    const tabs = [...w.querySelectorAll('[role=tab]')];
    const panels = [...w.querySelectorAll('[role=tabpanel]')];
    const sel = (i) => {
      tabs.forEach((t, j) => {
        t.setAttribute('aria-selected', i === j);
        t.tabIndex = i === j ? 0 : -1;
        if (panels[j]) panels[j].hidden = i !== j;
      });
      tabs[i].focus();
    };
    tabs.forEach((t, i) => {
      t.onclick = () => sel(i);
      t.onkeydown = (e) => {
        const rtl = document.documentElement.dir === 'rtl';
        const n = e.key === 'ArrowRight' ? (rtl ? -1 : 1) : e.key === 'ArrowLeft' ? (rtl ? 1 : -1) : 0;
        if (n) sel((i + n + tabs.length) % tabs.length);
      };
    });
  });

  $$('[data-otp]').forEach((g) => {
    const ins = [...g.querySelectorAll('input')];
    ins.forEach((inp, i) => {
      inp.oninput = () => { if (inp.value && ins[i + 1]) ins[i + 1].focus(); };
      inp.onkeydown = (e) => { if (e.key === 'Backspace' && !inp.value && ins[i - 1]) ins[i - 1].focus(); };
      inp.onpaste = (e) => {
        const v = (e.clipboardData.getData('text') || '').replace(/\D/g, '');
        if (v.length > 1) {
          e.preventDefault();
          ins.forEach((x, j) => (x.value = v[j] || ''));
          ins[Math.min(v.length, ins.length) - 1].focus();
        }
      };
    });
  });

  $$('[data-upload]').forEach((i) => {
    i.onchange = () => {
      const list = i.parentElement.querySelector('[data-upload-list]');
      if (list) list.textContent = [...i.files].map((f) => f.name).join(', ');
    };
  });
}

export function toast(message) {
  let region = document.querySelector(`.${PFX}toast-region`);
  if (!region) {
    region = document.createElement('div');
    region.className = `${PFX}toast-region`;
    region.setAttribute('role', 'status');
    region.setAttribute('aria-live', 'polite');
    document.body.append(region);
  }
  const el = document.createElement('div');
  el.className = `${PFX}toast ${PFX}toast--success`;
  el.textContent = message;
  region.append(el);
  setTimeout(() => el.remove(), 5000);
}
