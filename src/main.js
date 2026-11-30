/*
 * Veltrix homepage — page behaviour.
 * Performance first: no 3D/WebGL, no animation libraries, no scroll hijacking.
 * Everything is event-driven (clicks, IntersectionObserver), so nothing runs while the page is idle.
 * Visual motion (hero, handoffs) is pure CSS and switches off with prefers-reduced-motion.
 */
import { mountSignups, getStats } from './signup.js';
import { mountLeads } from './leads.js';
import { initChrome } from './chrome.js';
import './demo.js';

const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
const scrollBehavior = () => (reduced ? 'auto' : 'smooth');

/* ---------- Waitlist + buyer preview ---------- */
mountSignups();
mountLeads();

/* ---------- Nav, mobile menu, footer (shared with other pages) ---------- */
const { setMenu } = initChrome();

/* ---------- Search / command menu (Ctrl/⌘ K, or "/") ---------- */
const cmdk = document.querySelector('[data-cmdk]');
const cmdkInput = cmdk.querySelector('[data-cmdk-input]');
const cmdkItems = [...cmdk.querySelectorAll('[role="option"]')];
const cmdkEmpty = cmdk.querySelector('[data-cmdk-empty]');
let cmdkActive = 0;

const visibleItems = () => cmdkItems.filter((li) => !li.hidden);
function markActive(i) {
  const items = visibleItems();
  cmdkActive = Math.max(0, Math.min(items.length - 1, i));
  cmdkItems.forEach((li) => li.setAttribute('aria-selected', 'false'));
  if (items[cmdkActive]) {
    items[cmdkActive].setAttribute('aria-selected', 'true');
    items[cmdkActive].scrollIntoView({ block: 'nearest' });
  }
}
function filterCmdk() {
  const q = cmdkInput.value.trim().toLowerCase();
  cmdkItems.forEach((li) => {
    li.hidden = q !== '' && !`${li.textContent} ${li.dataset.kw}`.toLowerCase().includes(q);
  });
  cmdkEmpty.hidden = visibleItems().length > 0;
  markActive(0);
}
function openCmdk() {
  if (cmdk.open) return;
  setMenu(false);
  cmdkInput.value = '';
  filterCmdk();
  cmdk.showModal();
  cmdkInput.focus();
}
function goTo(li) {
  cmdk.close();
  const href = li.dataset.href;
  if (href.startsWith('/')) {
    location.href = href;
    return;
  }
  history.replaceState(null, '', href);
  document.querySelector(href)?.scrollIntoView({ behavior: scrollBehavior(), block: 'start' });
}
document.querySelectorAll('[data-cmdk-open]').forEach((b) => b.addEventListener('click', openCmdk));
document.addEventListener('keydown', (e) => {
  const typing = /input|textarea|select/i.test(document.activeElement?.tagName || '');
  if ((e.key === 'k' && (e.metaKey || e.ctrlKey)) || (e.key === '/' && !typing && !cmdk.open)) {
    e.preventDefault();
    openCmdk();
  }
});
cmdkInput.addEventListener('input', filterCmdk);
cmdkInput.addEventListener('keydown', (e) => {
  if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
    e.preventDefault();
    markActive(cmdkActive + (e.key === 'ArrowDown' ? 1 : -1));
  } else if (e.key === 'Enter') {
    e.preventDefault();
    const li = visibleItems()[cmdkActive];
    if (li) goTo(li);
  }
});
cmdkItems.forEach((li) => {
  li.addEventListener('click', () => goTo(li));
  li.addEventListener('mousemove', () => markActive(visibleItems().indexOf(li)));
});
cmdk.addEventListener('click', (e) => {
  if (e.target === cmdk) cmdk.close(); // click on the backdrop
});

/* ---------- Founding 100: real spots left, shown once at least 20 businesses have joined ---------- */
const SHOW_COUNT_FROM = 20;
getStats().then((s) => {
  const el = document.querySelector('[data-founder-left]');
  if (!el || !s || typeof s.total !== 'number' || s.total < SHOW_COUNT_FROM) return;
  const left = Math.max(0, 100 - s.total);
  el.textContent = left > 0 ? ` — ${left} of 100 spots left` : ' — all 100 founder spots are taken';
});

/* ---------- Reveal on scroll + start CSS motion only while a section is on screen ---------- */
if ('IntersectionObserver' in window) {
  if (!reduced) {
    document.documentElement.classList.add('can-reveal');
    const io = new IntersectionObserver(
      (entries) =>
        entries.forEach((en) => {
          if (!en.isIntersecting) return;
          en.target.classList.add('is-in');
          io.unobserve(en.target);
        }),
      { rootMargin: '0px 0px -8% 0px' },
    );
    document
      .querySelectorAll('.section-head, .sx-head, .ex-card, .mk-steps > li, .journey > li, .bm-tile, .wf-node, .cmp-col, .tr-visual, .tr-copy, .px-copy, .table-wrap')
      .forEach((el) => {
        el.classList.add('reveal');
        io.observe(el);
      });
  }
  // Animations (hero float, handoff packets) run only while visible.
  const live = new IntersectionObserver((entries) => entries.forEach((en) => en.target.classList.toggle('is-live', en.isIntersecting)));
  document.querySelectorAll('.hx-stage, .wf-track, .px-board').forEach((el) => live.observe(el));
}

/* ---------- Industry examples: switch the three example lines ---------- */
const indTabs = [...document.querySelectorAll('[data-ind]')];
const indOut = document.querySelector('[data-ind-out]');
function showIndustry(btn, focus = false) {
  indTabs.forEach((b) => {
    const on = b === btn;
    b.setAttribute('aria-selected', String(on));
    b.tabIndex = on ? 0 : -1;
  });
  const tpl = document.querySelector(`[data-ind-panel="${btn.dataset.ind}"]`);
  if (tpl && indOut) {
    indOut.replaceChildren(tpl.content.cloneNode(true));
    indOut.setAttribute('aria-labelledby', btn.id);
  }
  if (focus) btn.focus();
}
indTabs.forEach((b, i) => {
  b.tabIndex = i === 0 ? 0 : -1;
  b.addEventListener('click', () => showIndustry(b));
  b.addEventListener('keydown', (e) => {
    const step = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
    if (!step) return;
    e.preventDefault();
    showIndustry(indTabs[(i + step + indTabs.length) % indTabs.length], true);
  });
});
