/*
 * Sample end-to-end workflow on /ai-employees#demo.
 * Everything here is generated in the browser from fixed templates: it is not AI output and not real data.
 * Marketing AI -> (lead + campaign context) -> Sales AI -> (approved quote, confirmed order) -> Business Management AI.
 */
const form = document.querySelector('[data-demo-form]');
const flow = document.querySelector('[data-demo-flow]');

if (form && flow) {
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const esc = (v) => String(v).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
  const stage = (k) => flow.querySelector(`[data-stage="${k}"]`);
  const body = (k) => stage(k).querySelector('[data-body]');
  const hand = (n) => flow.querySelector(`[data-hand="${n}"]`);
  const month = new Date().toLocaleString('en-IN', { month: 'long' });
  const LEAD = 'Northwave Electronics';
  let log = [];
  let v = {};

  const list = (items) => `<ul class="demo-list">${items.map((x) => `<li>${x}</li>`).join('')}</ul>`;
  const show = (el) => {
    el.hidden = false;
    el.classList.add('is-on');
    el.scrollIntoView({ behavior: reduced ? 'auto' : 'smooth', block: 'nearest' });
  };
  const note = (who, what) => log.push({ who, what });
  const packet = (title, rows) => `
    <p class="demo-hand-title">${title}</p>
    <dl class="demo-packet">${rows.map(([k, val]) => `<div><dt>${k}</dt><dd>${val}</dd></div>`).join('')}</dl>`;

  function marketing() {
    const posts = [
      ['Mon', 'LinkedIn post', `How ${v.buyer.toLowerCase()} in ${v.city} choose the right ${v.p}`],
      ['Tue', 'Reel script', `60 seconds inside our ${v.p} quality check`],
      ['Wed', 'WhatsApp broadcast', `New stock of ${v.p} — reply for a quote <small>(opted-in contacts only)</small>`],
      ['Thu', 'Blog', `A buyer's checklist for ${v.p}`],
      ['Fri', 'Instagram post', 'Customer question of the week'],
    ];
    note('Marketing AI', `Drafted the ${month} week plan (5 pieces)`);
    note('You', 'Approved the week plan');
    note('Marketing AI', 'Published approved posts and captured 1 enquiry');
    body('mkt').innerHTML = `
      <p class="demo-sub">Campaign: <b>“${v.P} for ${v.buyer}”</b> · ${month}</p>
      <table class="demo-table"><tbody>${posts.map(([d, ch, t]) => `<tr><th>${d}</th><td><span class="demo-ch">${ch}</span>${t}</td><td><span class="demo-tag ok">Approved by you</span></td></tr>`).join('')}</tbody></table>
      <div class="demo-msg">
        <p class="demo-msg-from">New enquiry · reply to Wednesday's WhatsApp broadcast</p>
        <p>“Hi, we need around 500 ${v.p}. Can you share a price and delivery time?”</p>
        <small>Purchase manager, ${LEAD} (fictional), ${v.cityE}</small>
      </div>
      <button class="btn btn--dark btn--sm" type="button" data-next="1">Hand the enquiry to Sales AI →</button>`;
  }

  function toSales() {
    note('Marketing AI', 'Handed the lead and its campaign context to Sales AI');
    const h = hand(1);
    h.innerHTML = packet('Context passed to Sales AI', [
      ['Lead', `Purchase manager, ${LEAD} · ${v.cityE}`],
      ['Source', `WhatsApp broadcast, Wed · campaign “${v.P} for ${v.buyer}”`],
      ['Asked about', 'Price and delivery time for ~500 units'],
      ['Also viewed', `Thursday's blog: “A buyer's checklist for ${v.p}”`],
      ['Consent', 'Opted in to WhatsApp messages'],
    ]);
    show(h);
    note('Sales AI', 'Scored the lead 86/100 and drafted a reply and quotation');
    body('sales').innerHTML = `
      <div class="demo-score"><b>86</b><span>/100 lead score</span></div>
      ${list([
        `<span class="tick ok"></span>Matches your buyer type (${v.buyer})`,
        `<span class="tick ok"></span>In your sales territory (${v.cityE})`,
        '<span class="tick ok"></span>Quantity fits your capacity (500 units)',
        '<span class="tick"></span>Budget not known yet — to ask on the call',
      ])}
      <div class="demo-msg demo-msg--out"><p class="demo-msg-from">Reply drafted · sent within your working hours</p>
        <p>“Thanks for your enquiry about ${v.p}. We'll share a quotation for 500 units today. Could you confirm the specification and delivery location?”</p></div>
      <div class="demo-doc">
        <p><b>Quotation Q-0142</b><span class="demo-tag wait" data-quote-status>Waiting for your approval</span></p>
        ${list([`500 × ${v.p}`, 'Price: from your price list', 'Delivery: 10 working days', 'Payment terms: from your settings'])}
      </div>
      <p class="demo-sub">Follow-up plan, within the hours and channels you allow: day 2 call · day 4 email · day 7 WhatsApp.</p>
      <button class="btn btn--dark btn--sm" type="button" data-next="2">Approve and send the quotation</button>`;
    show(stage('sales'));
  }

  function approve() {
    note('You', 'Approved quotation Q-0142');
    note('Sales AI', `Sent the quotation; ${LEAD} confirmed the order (sample)`);
    const st = body('sales').querySelector('[data-quote-status]');
    st.textContent = 'Approved by you · sent';
    st.className = 'demo-tag ok';
    const btn = body('sales').querySelector('[data-next="2"]');
    btn.insertAdjacentHTML('beforebegin', `<p class="demo-event">✓ ${LEAD} confirmed the order (sample)</p>`);
    btn.textContent = 'Hand the order to Business Management AI →';
    btn.dataset.next = '3';
  }

  function toOps() {
    note('Sales AI', 'Handed the confirmed order to Business Management AI');
    const h = hand(2);
    h.innerHTML = packet('Context passed to Business Management AI', [
      ['Order', `500 × ${v.p}, as per approved quotation Q-0142`],
      ['Customer', `${LEAD} · saved in your built-in CRM`],
      ['Delivery', `${v.cityE}, in 10 working days · packed in cartons of 50`],
      ['Payment terms', 'As quoted'],
      ['History', 'Campaign source, 2 messages, 1 approved quotation'],
    ]);
    show(h);
    const tasks = [
      ['Stores', 'Check raw material and reserve stock', 'Day 1', 'Done', 'ok'],
      ['Production in-charge', `Plan production of 500 × ${v.p}`, 'Day 2', 'Accepted', 'ok'],
      ['Quality', 'Inspect the batch before packing', 'Day 8', 'Scheduled', ''],
      ['Dispatch', `Book transport to ${v.cityE}`, 'Day 9', 'Scheduled', ''],
      ['Accounts', 'Prepare the invoice draft for your approval', 'Day 9', 'Queued', 'wait'],
    ];
    note('Business Management AI', `Assigned ${tasks.length} tasks to your team and set reminders`);
    note('Business Management AI', 'Sent you the evening report');
    body('ops').innerHTML = `
      <p class="demo-sub">Work assigned to your team</p>
      <table class="demo-table"><tbody>${tasks.map(([who, t, d, s, c]) => `<tr><th>${d}</th><td><span class="demo-ch">${who}</span>${t}</td><td><span class="demo-tag ${c}">${s}</span></td></tr>`).join('')}</tbody></table>
      <div class="demo-report"><p class="demo-msg-from">8:00 PM · your daily report</p>
        <p>1 new order from the ${month} campaign · ${tasks.length} tasks on track · 1 approval waiting (invoice draft)</p></div>
      <details class="demo-log" open><summary>Activity record — who did what</summary>
        <ol>${log.map((l) => `<li><b>${esc(l.who)}</b>${esc(l.what)}</li>`).join('')}</ol></details>
      <button class="btn btn--ghost btn--sm" type="button" data-next="0">Run it again</button>`;
    show(stage('ops'));
  }

  function reset() {
    hand(1).hidden = true;
    hand(2).hidden = true;
    body('sales').innerHTML = '<p class="demo-wait">Waiting for a lead from Marketing AI…</p>';
    body('ops').innerHTML = '<p class="demo-wait">Waiting for a confirmed order from Sales AI…</p>';
    flow.querySelectorAll('.is-on').forEach((el) => el.classList.remove('is-on'));
  }

  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const f = new FormData(form);
    const clean = (k, d) => String(f.get(k) || '').trim().slice(0, 40) || d;
    const product = clean('product', 'Aluminium heat sinks');
    v = {
      buyer: esc(clean('buyer', 'Electronics manufacturers')),
      P: esc(product),
      p: esc(product.toLowerCase()),
      city: esc(clean('city', 'Pune')),
      cityE: esc(clean('city', 'Pune')),
    };
    log = [];
    reset();
    flow.hidden = false;
    marketing();
    show(stage('mkt'));
  });

  flow.addEventListener('click', (e) => {
    const b = e.target.closest('[data-next]');
    if (!b) return;
    ({ 1: toSales, 2: approve, 3: toOps, 0: () => form.scrollIntoView({ behavior: reduced ? 'auto' : 'smooth' }) })[b.dataset.next]();
  });
}
