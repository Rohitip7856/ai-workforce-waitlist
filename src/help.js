/* Help centre: filter questions as you type. */
import { initChrome } from './chrome.js';

initChrome();

const input = document.querySelector('[data-help-search]');
const groups = [...document.querySelectorAll('[data-help-group]')];
const empty = document.querySelector('[data-help-empty]');

input?.addEventListener('input', () => {
  const q = input.value.trim().toLowerCase();
  let total = 0;
  groups.forEach((g) => {
    let hits = 0;
    g.querySelectorAll('[data-help-q]').forEach((d) => {
      const hit = !q || d.textContent.toLowerCase().includes(q);
      d.hidden = !hit;
      if (q && hit) d.open = true;
      if (hit) hits++;
    });
    g.hidden = hits === 0;
    total += hits;
  });
  empty.hidden = total > 0;
});
