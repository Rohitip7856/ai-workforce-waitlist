/*
 * /profile — pre-launch business profile ("brief your AI employees").
 * Always kept in this browser (localStorage 'wf_profile'). When Supabase is configured and this browser holds
 * the private edit token from joining ('wf_token'), it is also saved with the save_waitlist_profile function.
 * See supabase/migrations/20261129_business_profile.sql.
 */
import { initChrome } from './chrome.js';
import { HAS_BACKEND, rpc } from './signup.js';

initChrome();

const form = document.querySelector('[data-profile-form]');
const steps = [...form.querySelectorAll('.pf-step')];
const back = form.querySelector('[data-profile-back]');
const next = form.querySelector('[data-profile-next]');
const save = form.querySelector('[data-profile-save]');
const status = form.querySelector('[data-profile-status]');
const bar = document.querySelector('[data-profile-bar]');
const MAX_GOALS = 3;
const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;

// Which AI employee would use each answer (planned access rules, shown on the review step).
const FIELDS = {
  business_name: ['Business name', 'mso'],
  industry: ['Industry', 'mso'],
  city: ['City or region', 'mso'],
  team_size: ['Team size', 'o'],
  sells: ['Products or services', 'ms'],
  customers: ['Best customers', 'ms'],
  territory: ['Where you sell', 'ms'],
  goals: ['Goals', 'mso'],
  tone: ['Tone of voice', 'ms'],
  brand_notes: ['Always / never say', 'ms'],
  languages: ['Languages', 'ms'],
  tools: ['Tools you use', 'so'],
  approval: ['Approval rule', 'mso'],
  hours: ['Contact hours', 'ms'],
};
const MULTI = ['goals', 'languages', 'tools'];

const store = {
  get(k) {
    try {
      return localStorage.getItem(k);
    } catch {
      return null;
    }
  },
  set(k, v) {
    try {
      localStorage.setItem(k, v);
    } catch {
      /* storage blocked */
    }
  },
};
const esc = (v) => String(v).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);

function collect() {
  const fd = new FormData(form);
  const out = {};
  Object.keys(FIELDS).forEach((k) => {
    if (MULTI.includes(k)) {
      const vals = fd.getAll(k).map(String);
      if (vals.length) out[k] = vals;
    } else {
      const val = String(fd.get(k) || '').trim();
      if (val) out[k] = val;
    }
  });
  return out;
}

function fill(p) {
  Object.entries(p || {}).forEach(([k, v]) => {
    if (!(k in FIELDS)) return;
    const els = form.querySelectorAll(`[name="${k}"]`);
    els.forEach((el) => {
      if (el.type === 'checkbox' || el.type === 'radio') el.checked = [].concat(v).includes(el.value);
      else el.value = v;
    });
  });
}

let current = 0;
function go(i) {
  current = Math.max(0, Math.min(steps.length - 1, i));
  steps.forEach((s, n) => (s.hidden = n !== current));
  const last = current === steps.length - 1;
  back.hidden = current === 0;
  next.hidden = last;
  save.hidden = !last;
  bar.style.width = `${((current + 1) / steps.length) * 100}%`;
  status.textContent = '';
  if (last) review();
  store.set('wf_profile_draft', JSON.stringify(collect()));
  const title = steps[current].querySelector('.pf-step-title');
  title.setAttribute('tabindex', '-1');
  title.focus({ preventScroll: true });
  form.scrollIntoView({ behavior: reduced ? 'auto' : 'smooth', block: 'start' });
}

function review() {
  const p = collect();
  const rows = Object.entries(FIELDS)
    .filter(([k]) => p[k])
    .map(([k, [label]]) => `<div><dt>${label}</dt><dd>${esc([].concat(p[k]).join(', '))}</dd></div>`);
  form.querySelector('[data-profile-summary]').innerHTML = rows.length
    ? `<dl>${rows.join('')}</dl>`
    : '<p class="pf-empty">You haven’t answered anything yet — that’s fine, but your AI employees will have less to go on.</p>';
  const tick = (on) => (on ? '<td class="y">✓</td>' : '<td class="n">—</td>');
  form.querySelector('[data-profile-access]').innerHTML = `
    <thead><tr><th scope="col">Your answer</th><th scope="col">Marketing AI</th><th scope="col">Sales AI</th><th scope="col">Business Management AI</th></tr></thead>
    <tbody>${Object.values(FIELDS)
      .map(([label, who]) => `<tr><th scope="row">${label}</th>${tick(who.includes('m'))}${tick(who.includes('s'))}${tick(who.includes('o'))}</tr>`)
      .join('')}</tbody>`;
}

// Goals: at most three.
form.addEventListener('change', (e) => {
  if (e.target.name !== 'goals') return;
  const picked = form.querySelectorAll('[name="goals"]:checked');
  if (picked.length > MAX_GOALS) {
    e.target.checked = false;
    status.textContent = `Pick up to ${MAX_GOALS} goals.`;
  } else status.textContent = '';
});

back.addEventListener('click', () => go(current - 1));
next.addEventListener('click', () => go(current + 1));

form.addEventListener('submit', async (e) => {
  e.preventDefault();
  const profile = { ...collect(), version: 1 };
  store.set('wf_profile', JSON.stringify(profile));
  const joined = store.get('wf_joined') === '1';
  const token = store.get('wf_token');
  save.disabled = true;
  save.textContent = 'Saving…';
  try {
    if (!joined) {
      status.innerHTML = 'Saved in this browser. <a href="/#join">Join the waitlist</a> to link it to your place in line.';
    } else if (HAS_BACKEND && token) {
      const ok = await rpc('save_waitlist_profile', { p_token: token, p_profile: profile });
      status.textContent = ok
        ? 'Saved to your waitlist profile. Your AI employees will start from this at launch. You can come back and update it any time.'
        : 'Saved in this browser. We couldn’t match it to your signup, so we’ll ask for it again at launch.';
    } else {
      status.textContent = 'Saved in this browser. We’ll ask you to confirm it when your account is set up at launch.';
    }
  } catch {
    status.textContent = 'Saved in this browser, but we couldn’t reach the server. Try saving again later.';
  } finally {
    save.disabled = false;
    save.textContent = 'Save my business profile';
  }
});

// Start
try {
  fill(JSON.parse(store.get('wf_profile') || store.get('wf_profile_draft') || '{}'));
} catch {
  /* ignore a broken saved draft */
}
document.querySelector('[data-profile-gate]').hidden = store.get('wf_joined') === '1';
bar.style.width = `${100 / steps.length}%`;
