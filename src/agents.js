/* AI Workforce page: department tabs, search and deep links (#marketing, #sales, #business-management). */
import { initChrome } from './chrome.js';
import './demo.js';

initChrome();

const GROUPS = ['marketing', 'sales', 'business-management'];
const tabs = [...document.querySelectorAll('[data-filter]')];
const groups = [...document.querySelectorAll('[data-group]')];
const search = document.querySelector('[data-agent-search]');
const count = document.querySelector('[data-agent-count]');
const empty = document.querySelector('[data-agent-empty]');
const tools = document.querySelector('[data-agent-tools]');
const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
let filter = 'all';

function apply() {
  const q = search.value.trim().toLowerCase();
  let shown = 0;
  groups.forEach((g) => {
    const inGroup = filter === 'all' || g.dataset.group === filter;
    let visibleInGroup = 0;
    g.querySelectorAll('.agent-card').forEach((card) => {
      const match = inGroup && (!q || (card.querySelector('.agent-card-body') || card).textContent.toLowerCase().includes(q));
      card.hidden = !match;
      if (match) visibleInGroup++;
    });
    g.hidden = visibleInGroup === 0;
    shown += visibleInGroup;
  });
  tabs.forEach((t) => {
    const on = t.dataset.filter === filter;
    t.setAttribute('aria-selected', String(on));
    t.tabIndex = on ? 0 : -1;
  });
  empty.hidden = shown > 0;
  const label = filter === 'all' ? '' : ` in ${tabs.find((t) => t.dataset.filter === filter).textContent.replace(/\d+/g, '').trim()}`;
  count.textContent = q ? `${shown} capabilit${shown === 1 ? "y" : "ies"} match “${search.value.trim()}”${label}` : `Showing ${shown} capabilities${label}`;
}

function setFilter(f, { scroll = false } = {}) {
  filter = f;
  apply();
  const hash = f === 'all' ? ' ' : `#${f}`;
  history.replaceState(null, '', hash.trim() || location.pathname);
  if (scroll) tools.scrollIntoView({ behavior: reduced ? 'auto' : 'smooth', block: 'start' });
}

tabs.forEach((t, i) => {
  t.addEventListener('click', () => setFilter(t.dataset.filter));
  t.addEventListener('keydown', (e) => {
    const step = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
    if (!step) return;
    e.preventDefault();
    const next = tabs[(i + step + tabs.length) % tabs.length];
    setFilter(next.dataset.filter);
    next.focus();
  });
});
search.addEventListener('input', apply);

// Department links in the menu (#marketing etc.) filter the directory instead of jumping past it.
document.addEventListener('click', (e) => {
  const a = e.target.closest('a[href^="#"]');
  if (!a) return;
  const id = a.getAttribute('href').slice(1);
  if (!GROUPS.includes(id)) return;
  e.preventDefault();
  setFilter(id, { scroll: true });
});
const fromHash = () => {
  const id = location.hash.slice(1);
  if (GROUPS.includes(id)) setFilter(id, { scroll: true });
};
window.addEventListener('hashchange', fromHash);
if (GROUPS.includes(location.hash.slice(1))) {
  filter = location.hash.slice(1);
  apply();
  window.addEventListener('load', () => tools.scrollIntoView({ block: 'start' }), { once: true });
} else {
  apply();
}
