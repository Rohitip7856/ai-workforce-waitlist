/*
 * AI Workforce waitlist — page behaviour.
 * Performance first: no 3D/WebGL, no animation libraries, no scroll hijacking.
 * Everything is event-driven (clicks, IntersectionObserver), so nothing runs while the page is idle.
 */
import { mountSignups, getStats } from './signup.js';
import { mountLeads } from './leads.js';

const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
const scrollBehavior = () => (reduced ? 'auto' : 'smooth');

/* ---------- Waitlist ---------- */
mountSignups();

/* ---------- Top navigation: solid bar once the page scrolls ---------- */
const nav = document.querySelector('[data-nav]');
const syncNav = () => nav.classList.toggle('is-scrolled', window.scrollY > 8);
window.addEventListener('scroll', syncNav, { passive: true });
syncNav();

/* ---------- Mobile menu ---------- */
const menuBtn = document.querySelector('[data-menu-toggle]');
const menu = document.getElementById('mobile-menu');
function setMenu(open) {
  menu.hidden = !open;
  menuBtn.setAttribute('aria-expanded', String(open));
  menuBtn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
  nav.classList.toggle('menu-open', open);
}
menuBtn.addEventListener('click', () => setMenu(menu.hidden));
menu.addEventListener('click', (e) => {
  if (e.target.closest('a')) setMenu(false);
});
document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape' && !menu.hidden) {
    setMenu(false);
    menuBtn.focus();
  }
});

/* ---------- Hero dashboard preview: the sidebar switches the view ---------- */
const app = document.querySelector('[data-app]');
const appTabs = [...app.querySelectorAll('[data-view]')];
const appPanels = [...app.querySelectorAll('[data-panel]')];
let appIndex = 0;
let appTimer = null;
let appVisible = false;
let appTouched = false;

function showView(i, focus = false) {
  appIndex = i;
  appTabs.forEach((t, k) => {
    t.setAttribute('aria-selected', String(k === i));
    t.tabIndex = k === i ? 0 : -1;
    if (k === i && focus) t.focus();
  });
  appPanels.forEach((p) => (p.hidden = p.dataset.panel !== appTabs[i].dataset.view));
}
appTabs.forEach((t, i) => {
  t.addEventListener('click', () => {
    appTouched = true;
    showView(i);
  });
  t.addEventListener('keydown', (e) => {
    const step = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[e.key];
    if (!step) return;
    e.preventDefault();
    appTouched = true;
    showView((i + step + appTabs.length) % appTabs.length, true);
  });
});
showView(0);
// A gentle tour through the views — only while on screen, and only until the visitor clicks.
function tickApp() {
  clearTimeout(appTimer);
  if (reduced || appTouched || !appVisible || document.hidden) return;
  appTimer = setTimeout(() => {
    showView((appIndex + 1) % appTabs.length);
    tickApp();
  }, 4500);
}
new IntersectionObserver(([entry]) => {
  appVisible = entry.isIntersecting;
  tickApp();
}).observe(app);
document.addEventListener('visibilitychange', tickApp);

/* ---------- Feed: one order, Marketing → Sales → Business Management ---------- */
const AGENTS = { mkt: 'Marketing AI', sales: 'Sales AI', ops: 'Business Management AI' };
const head = (agent, time) =>
  `<div class="work-head"><span class="agent-badge"><i></i>${AGENTS[agent]}</span><time>${time}</time></div>`;
const done = (label) =>
  `<span class="work-label"><svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2.5 6.3 5 8.6l4.6-5.2"/></svg>${label}</span>`;
const task = (agent, time, label, inner) =>
  `<div class="work" data-agent="${agent}">${head(agent, time)}<div class="mock">${inner}</div>${done(label)}</div>`;
const photo = (agent, time, label, src, title, sub) =>
  `<div class="work work--photo" data-agent="${agent}"><img src="${src}" alt="" loading="lazy" decoding="async" /><div class="photo-note">${head(
    agent,
    time,
  )}<b>${title}</b><small>${sub}</small></div>${done(label)}</div>`;

// The brief's cross-department example: Marketing AI captures the enquiry → Sales AI wins the order →
// Business Management AI gets the company's team to deliver it.
const LANES = {
  mkt: [
    task(
      'mkt',
      '10:30 AM',
      'Campaign planned',
      `<div class="mock-card"><small>This week</small><b>Heat sinks for 5G routers</b>
       <div class="tags"><span class="tag">3 posts</span><span class="tag">1 reel</span><span class="tag">Ads</span></div></div>
       <div class="mock-card"><div class="mock-top"><b>Approved by you</b><span class="tag tag--green">Live</span></div></div>`,
    ),
    photo('mkt', '11:00 AM', 'Reel and ad live', '/img/photo-content.webp', 'Factory reel is live', 'Instagram, LinkedIn and a ₹2,000 ad'),
    task(
      'mkt',
      '12:30 PM',
      'Comments answered',
      `<div class="mock-card"><small>Comments and DMs today</small><b class="big-num">46</b>
       <small>All answered · average reply in 4 min</small></div>
       <div class="mock-card"><div class="mock-top"><b>Reach today</b><span class="tag tag--green">+38%</span></div></div>`,
    ),
    photo('mkt', '1:15 PM', 'Enquiry captured', '/img/lane-insta.webp', '“Do you make custom heat sinks?”', 'Northwave Telecom · sent to Sales AI'),
  ],
  sales: [
    task(
      'sales',
      '1:20 PM',
      'Lead scored',
      `<div class="mock-card"><div class="mock-top"><div><small>From Marketing AI</small><b>Northwave Telecom</b></div><span class="ring" style="--v:92">92</span></div></div>
       <div class="mock-card"><small>Why it fits</small><b>Buys heat sinks for 4G and 5G radios</b><small>Pune · 200–500 staff</small></div>`,
    ),
    photo('sales', '2:10 PM', 'Call made', '/img/photo-call.webp', 'Interested — wants 500 units', 'Call summary saved in your CRM'),
    task(
      'sales',
      '3:00 PM',
      'Quote sent',
      `<div class="mock-card"><small>Quotation Q-0418</small><b>Northwave Telecom</b>
       <div class="lines"><span style="width:90%"></span><span style="width:70%"></span></div>
       <div class="mock-top"><small>500 × HS-40</small><b>₹3,40,000</b></div></div>
       <div class="mock-card"><div class="mock-top"><b>You approved it</b><span class="tag tag--green">Sent</span></div></div>`,
    ),
    photo('sales', '6:05 PM', 'Order won', '/img/lane-signing.webp', 'Purchase order signed', '₹3,40,000 · sent to Business Management AI'),
  ],
  ops: [
    task(
      'ops',
      '6:10 PM',
      'Order created',
      `<div class="mock-card"><small>From Sales AI</small><b>Northwave · 500 × HS-40</b></div>
       <div class="mock-card"><small>Tasks for your team</small><b>Material · Production · Dispatch · Invoice</b></div>`,
    ),
    task(
      'ops',
      '6:12 PM',
      'Stock checked',
      `<div class="mock-card"><small>Aluminium 6063 sheet</small><b>Enough for this order</b>
       <div class="meter"><i style="--w:64%"></i></div><small>64% left after this order</small></div>
       <div class="mock-card"><div class="mock-top"><b>Reorder drafted</b><span class="tag">Next month</span></div></div>`,
    ),
    photo('ops', 'Mon 9:00 AM', 'In production', '/img/photo-cnc.webp', '500 heat sinks on the line', 'Production team · ready by Thursday'),
    photo('ops', 'Thu 4:00 PM', 'Delivered', '/img/lane-van.webp', 'Order dispatched to Northwave', 'Dispatch team · invoice ₹3,40,000 sent'),
  ],
};
document.querySelectorAll('[data-lane-track]').forEach((grid) => {
  grid.innerHTML = LANES[grid.dataset.laneTrack].join('');
});

// Suspense: the last two Business Management steps stay locked until the visitor joins.
const LOCK_SVG =
  '<svg viewBox="0 0 16 16" aria-hidden="true"><rect x="3.5" y="7" width="9" height="6.5" rx="1.6" /><path d="M5.5 7V5.2a2.5 2.5 0 0 1 5 0V7" /></svg>';
[...document.querySelectorAll('[data-lane-track="ops"] .work')].slice(2).forEach((card) => {
  card.classList.add('is-locked');
  card.insertAdjacentHTML(
    'beforeend',
    `<a class="lock-veil" href="#join">${LOCK_SVG}<b>Members only</b><small>Join to see how your team delivers</small></a>`,
  );
});

/* ---------- Leads teaser ---------- */
mountLeads();

/* ---------- Departments in detail: Marketing → Sales → Business Management tabs ---------- */
const MODULES = ['marketing', 'sales', 'business-management'];
const modSection = document.getElementById('modules');
const modTabs = [...document.querySelectorAll('.mod-tabs [data-module]')];
const modPanels = MODULES.map((id) => document.getElementById(id));

function openModule(id, { scroll = false, focus = false, instant = false } = {}) {
  if (!MODULES.includes(id)) return;
  modTabs.forEach((t) => {
    const on = t.dataset.module === id;
    t.setAttribute('aria-selected', String(on));
    t.tabIndex = on ? 0 : -1;
    if (on && focus) t.focus();
  });
  modPanels.forEach((panel) => (panel.hidden = panel.id !== id));
  if (location.hash && location.hash !== `#${id}`) history.replaceState(null, '', `#${id}`);
  document.querySelectorAll('.nav-links [data-module-link]').forEach((a) => a.classList.toggle('is-on', a.dataset.moduleLink === id));
  if (scroll) modSection.scrollIntoView({ behavior: instant ? 'auto' : scrollBehavior(), block: 'start' });
}

modTabs.forEach((t, i) => {
  t.addEventListener('click', () => openModule(t.dataset.module));
  t.addEventListener('keydown', (e) => {
    const step = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
    if (!step) return;
    e.preventDefault();
    openModule(MODULES[(i + step + MODULES.length) % MODULES.length], { focus: true });
  });
});
document.querySelectorAll('[data-module-go]').forEach((b) =>
  b.addEventListener('click', () => openModule(b.dataset.moduleGo, { scroll: true })),
);
document.addEventListener('click', (e) => {
  const a = e.target.closest('a[data-module-link]');
  if (!a) return;
  e.preventDefault();
  history.replaceState(null, '', `#${a.dataset.moduleLink}`);
  openModule(a.dataset.moduleLink, { scroll: true });
});
window.addEventListener('hashchange', () => {
  const id = location.hash.slice(1);
  if (MODULES.includes(id)) openModule(id, { scroll: true });
});
if (MODULES.includes(location.hash.slice(1))) {
  // Opening the page on a department link (e.g. /#sales) jumps straight there.
  window.addEventListener('load', () => openModule(location.hash.slice(1), { scroll: true, instant: true }), { once: true });
}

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
  if (li.dataset.module) {
    history.replaceState(null, '', href);
    openModule(li.dataset.module, { scroll: true });
    return;
  }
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

/* ---------- Reveal on scroll: one-time CSS transitions ---------- */
if (!reduced && 'IntersectionObserver' in window) {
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
    .querySelectorAll('.section-head, .promise-list li, .dept, .lane, .arch > *, .intel, .note-card, .morning-card, .step, .tile, .table-wrap')
    .forEach((el) => {
      el.classList.add('reveal');
      io.observe(el);
    });
}

/* ---------- How it works: the robot moves to the step you're reading ---------- */
const steps = [...document.querySelectorAll('.how-steps .step')];
const railSteps = [...document.querySelectorAll('[data-rail]')];
const railRobot = document.querySelector('.rail-robot');
const railCount = document.querySelector('[data-rail-count]');
let railIndex = 0;
function setStep(i) {
  railIndex = i;
  railSteps.forEach((li, k) => {
    li.classList.toggle('is-on', k === i);
    li.classList.toggle('is-done', k < i);
  });
  steps.forEach((s, k) => s.classList.toggle('is-current', k === i));
  if (railRobot && railSteps[i]) railRobot.style.setProperty('--y', `${railSteps[i].offsetTop}px`);
  if (railCount) railCount.textContent = String(i + 1).padStart(2, '0');
}
if (steps.length) {
  setStep(0);
  const stepIO = new IntersectionObserver(
    (entries) =>
      entries.forEach((en) => {
        if (en.isIntersecting) setStep(steps.indexOf(en.target));
      }),
    { rootMargin: '-45% 0px -45% 0px' },
  );
  steps.forEach((s) => stepIO.observe(s));
  window.addEventListener('resize', () => setStep(railIndex));
}
