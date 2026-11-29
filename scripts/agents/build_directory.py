# -*- coding: utf-8 -*-
"""Generate agents.html (directory) and agents/<slug>.html (36 detail pages)."""
import html
import os
import re
import sys

ROOT, SP = sys.argv[1], sys.argv[2]
sys.path.insert(0, SP)
from agents_data import A, BY_SLUG, DEPTS  # noqa: E402

src = open(os.path.join(SP, 'build_agents.py'), encoding='utf-8').read()
ns = {}
exec(src[src.index('I = {'):src.index('DEPTS = [')], ns)
ICONS = ns['I']
DEPT = {d['slug']: d for d in DEPTS}
STATUS = {'soon': 'Coming soon', 'dev': 'In development', 'live': 'Available'}
e = lambda s: html.escape(str(s), quote=True)  # noqa: E731


def icon(k):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[k]}</svg>'


# ---------------- Visual renderers (HTML/CSS only) ----------------
def vis(v, size=''):
    t, d = v
    body = R[t](d)
    return (f'<div class="vis vis--{t} {size}" aria-hidden="true"><div class="vis-head"><b>{e(d["title"])}</b>'
            f'<span>{e(d["tag"])}</span></div><div class="vis-body">{body}</div></div>')


def r_bars(d):
    rows = ''.join(f'<div class="vb-row"><span>{e(l)}</span><i style="--w:{w}%"></i><b>{e(v)}</b></div>' for l, w, v in d['items'])
    return rows + (f'<p class="vis-foot">{e(d["foot"])}</p>' if d.get('foot') else '')


def r_cal(d):
    return '<div class="vc">' + ''.join(
        f'<div><small>{e(day)}</small>' + ''.join(f'<i class="k-{k}">{e(p)}</i>' for p, k in items) + '</div>' for day, items in d['days']) + '</div>'


def r_doc(d):
    return ('<div class="vd">' + ''.join(f'<p><i></i>{e(l)}</p>' for l in d['lines']) + '</div><div class="vchips">'
            + ''.join(f'<span>{e(c)}</span>' for c in d['chips']) + '</div>')


def r_tiles(d):
    return '<div class="vt">' + ''.join(f'<span class="t-{k}">{e(x)}</span>' for x, k in d['tiles']) + '</div>'


def r_table(d):
    head = ''.join(f'<th>{e(h)}</th>' for h in d['head'])
    rows = ''.join('<tr>' + ''.join(f'<td>{e(c)}</td>' for c in r) + '</tr>' for r in d['rows'])
    return f'<table class="vtab"><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table>'


def r_kpis(d):
    k = ''.join(f'<div><small>{e(a)}</small><b>{e(b)}</b></div>' for a, b in d['kpis'])
    c = ''.join(f'<i style="--h:{h}%"></i>' for h in d['cols'])
    return f'<div class="vk">{k}</div><div class="vcols">{c}</div>'


def r_funnel(d):
    return '<div class="vf">' + ''.join(f'<div style="--w:{w}%"><span>{e(l)}</span><b>{e(v)}</b></div>' for l, v, w in d['stages']) + '</div>'


def r_rows(d):
    return '<ul class="vr">' + ''.join(
        f'<li><div><b>{e(a)}</b><small>{e(b)}</small></div><em class="s-{k}">{e(t)}</em></li>' for a, b, t, k in d['rows']) + '</ul>'


def r_chat(d):
    return '<div class="vchat">' + ''.join(f'<p class="m-{s}">{e(t)}</p>' for s, t in d['msgs']) + '</div>'


def r_swatches(d):
    return ('<div class="vsw">' + ''.join(f'<i style="background:{c}"></i>' for c in d['colors']) + '</div><p class="vsw-type">Aa <span>Plus Jakarta Sans</span></p><div class="vchips">'
            + ''.join(f'<span>✓ {e(c)}</span>' for c in d['chips']) + '</div>')


def r_pipeline(d):
    return '<div class="vp">' + ''.join(
        f'<div><small>{e(n)}</small>' + ''.join(f'<span>{e(c)}</span>' for c in cards) + '</div>' for n, cards in d['cols']) + '</div>'


def r_scores(d):
    out = []
    for n, s, band in d['rows']:
        k = 'g' if s >= 80 else ('w' if s >= 60 else '')
        out.append(f'<li><span class="vring" style="--v:{s}">{s}</span><b>{e(n)}</b><em class="s-{k}">{e(band)}</em></li>')
    return '<ul class="vs">' + ''.join(out) + '</ul>'


def r_steps(d):
    return '<ol class="vst">' + ''.join(f'<li><small>{e(a)}</small><b>{e(b)}</b><em>{e(c)}</em></li>' for a, b, c in d['items']) + '</ol>'


def r_timeline(d):
    return '<ol class="vtl">' + ''.join(f'<li class="st-{s}"><time>{e(t)}</time><span>{e(x)}</span></li>' for t, x, s in d['items']) + '</ol>'


def r_quote(d):
    items = ''.join(f'<div class="vq-row"><span>{e(a)}</span><b>{e(b)}</b></div>' for a, b in d['items'])
    return f'<div class="vq"><div class="vq-lines"><i></i><i></i></div>{items}<div class="vq-total"><span>Total</span><b>{e(d["total"])}</b></div></div>'


def r_range(d):
    return (f'<div class="vrg"><div class="vrg-bar"><i class="floor"></i><i class="offer"></i><i class="ask"></i></div>'
            f'<div class="vrg-legend"><span>Floor {e(d["floor"])}</span><span>Buyer asks {e(d["ask"])}</span></div>'
            f'<p class="vrg-offer"><b>Suggested</b>{e(d["offer"])}</p></div>')


def r_slots(d):
    head = ''.join(f'<small>{e(x)}</small>' for x in d['days'])
    rows = ''.join(f'<div class="vsl-row"><time>{e(t)}</time>' + ''.join(
        f'<span class="{"on" if (b and i == j) else ""}">{e(x) if (b and i == j) else ""}</span>' for j in range(3)) + '</div>'
        for i, (t, x, b) in enumerate(d['slots']))
    return f'<div class="vsl"><div class="vsl-head"><span></span>{head}</div>{rows}</div>'


def r_forecast(d):
    cols = ''.join(f'<i style="--h:{h}%"></i>' for h in d['actual']) + ''.join(f'<i class="fc" style="--h:{h}%"></i>' for h in d['forecast'])
    labels = ''.join(f'<small>{e(x)}</small>' for x in d['labels'])
    return f'<div class="vcols vcols--fc">{cols}</div><div class="vlabels">{labels}</div><p class="vis-foot"><i class="lg"></i>Actual <i class="lg fc"></i>Forecast</p>'


def r_stages(d):
    return '<ol class="vstage">' + ''.join(f'<li class="p-{s}"><i></i><span>{e(n)}</span></li>' for n, s in d['stages']) + '</ol>'


def r_tasks(d):
    return '<ul class="vtask">' + ''.join(f'<li><small>{e(a)}</small><b>{e(b)}</b><em class="s-{"g" if c in ("Done", "Accepted") else "w" if c == "Reminder" else ""}">{e(c)}</em></li>' for a, b, c in d['rows']) + '</ul>'


def r_kanban(d):
    return '<div class="vkb">' + ''.join(f'<div><small>{e(n)}</small>' + ''.join(f'<span>{e(c)}</span>' for c in cards) + '</div>' for n, cards in d['cols']) + '</div>'


def r_stock(d):
    return '<div class="vstk">' + ''.join(
        f'<div class="{"low" if k else ""}"><span>{e(n)}</span><i style="--w:{w}%"></i><b>{w}%{" · reorder" if k else ""}</b></div>' for n, w, k in d['items']) + '</div>'


def r_cash(d):
    bars = ''.join(f'<div><i class="in" style="--h:{a}%"></i><i class="out" style="--h:{b}%"></i></div>' for a, b in zip(d['in'], d['out']))
    return f'<div class="vcash">{bars}</div><p class="vis-foot"><i class="lg in"></i>In <i class="lg out"></i>Out <b>Net {e(d["net"])}</b></p>'


def r_shifts(d):
    head = '<div class="vsh-row vsh-head"><span></span>' + ''.join(f'<small>{x}</small>' for x in 'MTWTF') + '</div>'
    rows = ''.join(f'<div class="vsh-row"><span>{e(n)}</span>' + ''.join(f'<i class="{"on" if x else ""}"></i>' for x in days) + '</div>' for n, days in d['people'])
    return f'<div class="vsh">{head}{rows}</div>'


def r_tickets(d):
    return '<ul class="vr">' + ''.join(f'<li><div><b>{e(a)} · {e(b)}</b></div><em class="s-{k}">{e(c)}</em></li>' for a, b, c, k in d['rows']) + '</ul>'


def r_files(d):
    files = ''.join(f'<li class="{"hit" if h else ""}"><i></i><b>{e(n)}</b><small>{e(s)}</small></li>' for n, s, h in d['files'])
    return f'<p class="vq-search">⌕ {e(d["query"])}</p><ul class="vfiles">{files}</ul>'


def r_nodes(d):
    n = d['nodes']
    return ('<div class="vn"><span class="hub">AI Workforce</span>' + ''.join(f'<span class="node n{i}">{e(x)}</span>' for i, x in enumerate(n))
            + '<svg viewBox="0 0 200 120" preserveAspectRatio="none"><path d="M100 60 30 20M100 60 170 20M100 60 30 100M100 60 170 100M100 60 100 110"/></svg></div>')


R = {k[2:]: v for k, v in globals().items() if k.startswith('r_')}

# ---------------- Shared page parts ----------------
index = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
FOOTER = index[index.index('    <footer class="footer">'):index.index('    </footer>\n') + len('    </footer>\n')]
HEAD = index[: index.index('  <body>')]
BASE = 'https://ai-workforce-waitlist-seven.vercel.app'


def head(title, desc, path):
    h = re.sub(r'<title>.*?</title>', f'<title>{e(title)}</title>', HEAD, flags=re.S)
    h = re.sub(r'(<meta\s+name="description"\s+content=")[^"]*(")', lambda m: m.group(1) + e(desc) + m.group(2), h, flags=re.S)
    h = h.replace(f'<link rel="canonical" href="{BASE}/" />', f'<link rel="canonical" href="{BASE}{path}" />')
    h = h.replace(f'<meta property="og:url" content="{BASE}/" />', f'<meta property="og:url" content="{BASE}{path}" />')
    return h


def nav(current=''):
    def a(href, label, key):
        cur = ' class="is-on" aria-current="page"' if key == current else ''
        return f'<a href="{href}"{cur}>{label}</a>'
    return f'''  <body class="page-agents">
    <a class="skip-link" href="#main">Skip to content</a>
    <header class="nav" data-nav>
      <div class="nav-inner">
        <a class="logo" href="/" aria-label="AI Workforce home"><span class="logo-mark" aria-hidden="true"></span>AI Workforce</a>
        <nav class="nav-links" aria-label="Main">
          {a('/', 'Home', 'home')}
          {a('/agents#marketing', 'Marketing', 'marketing')}
          {a('/agents#sales', 'Sales', 'sales')}
          {a('/agents#business-management', 'Business Management', 'business-management')}
          {a('/agents', 'AI Agents', 'agents')}
        </nav>
        <a class="btn btn--dark btn--sm nav-cta" href="/#join">Join waitlist</a>
        <button type="button" class="nav-burger" data-menu-toggle aria-expanded="false" aria-controls="mobile-menu" aria-label="Open menu"><span></span><span></span></button>
      </div>
      <div class="mobile-menu" id="mobile-menu" hidden>
        <a href="/">Home</a>
        <a href="/agents#marketing"><b>01</b>Marketing AI</a>
        <a href="/agents#sales"><b>02</b>Sales AI</a>
        <a href="/agents#business-management"><b>03</b>Business Management AI</a>
        <a href="/agents">All 36 AI agents</a>
        <a class="btn btn--dark" href="/#join">Join the waitlist</a>
      </div>
    </header>
'''


def chips(items):
    return ''.join(f'<span>{e(x)}</span>' for x in items)


def card(a):
    d = DEPT[a['dept']]
    return f'''
            <li class="agent-card" style="--c: var(--{d['var']})">
              <a class="agent-card-link" href="/agents/{a['slug']}" aria-label="Explore {e(a['name'])}"></a>
              <div class="agent-vis">{vis(a['vis'])}</div>
              <div class="agent-card-body">
                <div class="agent-card-top"><span class="agent-icon" aria-hidden="true">{icon(a['icon'])}</span><span class="status status--{a['status']}">{STATUS[a['status']]}</span></div>
                <h3>{e(a['name'])}</h3>
                <p>{e(a['what'])}</p>
                <p class="agent-solves"><b>Solves</b>{e(a['solves'])}</p>
                <div class="agent-tasks">{chips(a['tasks'])}</div>
                <span class="agent-more">Explore agent <span aria-hidden="true">→</span></span>
              </div>
            </li>'''


# ---------------- Directory page ----------------
groups = []
for d in DEPTS:
    ags = [a for a in A if a['dept'] == d['slug']]
    collage = ''.join(f'<div class="collage-item c{i}">{vis(BY_SLUG[s]["vis"])}</div>' for i, s in enumerate(d['collage']))
    groups.append(f'''
        <section class="agent-group" id="{d['slug']}" data-group="{d['slug']}" style="--c: var(--{d['var']})" aria-labelledby="{d['slug']}-title">
          <div class="dept-banner">
            <div class="dept-banner-copy">
              <p class="eyebrow">{d['num']} · {e(d['name'])} · 12 agents</p>
              <h2 id="{d['slug']}-title">{e(d['motto'])}</h2>
              <p>{e(d['intro'])}</p>
              <ul class="dept-does">{''.join(f'<li>{e(x)}</li>' for x in d['does'])}</ul>
            </div>
            <div class="dept-collage" aria-hidden="true">{collage}</div>
          </div>
          <ul class="agent-grid">{''.join(card(a) for a in ags)}
          </ul>
        </section>''')
    if d['slug'] == 'sales':
        groups.append('''
        <aside class="mid-cta">
          <div><b>See it working for your business.</b><span>Join the waitlist — the first 100 businesses get lifetime founder pricing and free setup.</span></div>
          <a class="btn btn--dark" href="/#join">Join the waitlist <span aria-hidden="true">→</span></a>
        </aside>''')

connect = '''
      <section class="connect section" id="connect" aria-labelledby="connect-title">
        <div class="section-head">
          <p class="eyebrow">One connected ecosystem</p>
          <h2 class="h2" id="connect-title">Not 36 separate tools.<br /><span>One workflow, from first click to final invoice.</span></h2>
          <p class="lead">Each department hands its work to the next — the customer, the history and the next step travel together, so nothing is lost between teams.</p>
        </div>
        <div class="eco">
          <div class="eco-col" style="--c: var(--mkt)">
            <p class="eco-num">01</p><h3>Marketing AI</h3><p class="eco-motto">Attract. Engage. Grow.</p>
            <ul><li>Identifies opportunities</li><li>Creates campaigns</li><li>Attracts potential customers</li><li>Generates leads</li></ul>
            <p class="eco-hand"><b>Hands off</b>Lead Generation → Lead Qualification</p>
          </div>
          <span class="eco-arrow" aria-hidden="true"><i></i></span>
          <div class="eco-col" style="--c: var(--sales)">
            <p class="eco-num">02</p><h3>Sales AI</h3><p class="eco-motto">Discover. Convert. Retain.</p>
            <ul><li>Receives marketing-generated leads</li><li>Qualifies prospects</li><li>Manages customer communication</li><li>Converts opportunities into customers</li><li>Manages sales orders</li></ul>
            <p class="eco-hand"><b>Hands off</b>Order Management → Task &amp; Workflow</p>
          </div>
          <span class="eco-arrow" aria-hidden="true"><i></i></span>
          <div class="eco-col" style="--c: var(--ops)">
            <p class="eco-num">03</p><h3>Business Management AI</h3><p class="eco-motto">Organize. Execute. Optimize.</p>
            <ul><li>Coordinates business execution</li><li>Manages tasks and workflows</li><li>Handles inventory and suppliers</li><li>Supports financial and internal processes</li><li>Monitors business performance</li></ul>
            <p class="eco-hand"><b>Reports back</b>Business Intelligence → you</p>
          </div>
        </div>
        <div class="eco-layer">
          <p class="eco-layer-title"><span class="logo-mark" aria-hidden="true"></span>One shared intelligence layer</p>
          <p>Every department reads from and writes to the same business memory, so context moves with the work.</p>
          <ul><li>Business knowledge and company profile</li><li>Customer database and CRM</li><li>Communication history</li><li>Scheduling and automation engine</li><li>Performance analytics</li><li>Human approval and escalation</li></ul>
        </div>
        <div class="eco-loop"><b>The loop closes:</b> the Customer Retention Agent sends repeat-order chances back to Sales, and Marketing Analytics feeds results back into strategy.</div>
      </section>'''

directory = head('AI Agents — 36 capabilities across Marketing, Sales and Business Management | AI Workforce',
                 'Explore all 36 AI agents in AI Workforce — Marketing, Sales and Business Management working together as one unified business platform.',
                 '/agents') + nav('agents') + f'''
    <main id="main">
      <section class="agents-hero">
        <p class="eyebrow">AI Agents directory</p>
        <h1>36 specialized capabilities.<br /><span>3 AI departments. 1 unified business platform.</span></h1>
        <p class="lead">From attracting customers to closing sales and managing business operations, bring your essential business workflows together with one AI-powered platform.</p>
        <ol class="flow-pills" aria-label="The order of work">
          <li style="--c: var(--mkt)"><i aria-hidden="true"></i>Marketing AI · 12</li>
          <li style="--c: var(--sales)"><i aria-hidden="true"></i>Sales AI · 12</li>
          <li style="--c: var(--ops)"><i aria-hidden="true"></i>Business Management AI · 12</li>
        </ol>
        <div class="agents-hero-cta"><a class="btn btn--dark" href="/#join">Join the waitlist</a><a class="btn btn--ghost" href="#connect">See how they connect</a></div>
        <p class="agents-note"><span class="status status--soon">Coming soon</span> All 36 agents are being built for launch. Previews on this page are illustrative designs, not live product screenshots.</p>
      </section>

      <div class="agents-tools" data-agent-tools>
        <div class="agent-tabs" role="tablist" aria-label="Filter by department">
          <button role="tab" aria-selected="true" data-filter="all">All <b>36</b></button>
          <button role="tab" aria-selected="false" data-filter="marketing" style="--c: var(--mkt)"><i></i>Marketing <b>12</b></button>
          <button role="tab" aria-selected="false" data-filter="sales" style="--c: var(--sales)"><i></i>Sales <b>12</b></button>
          <button role="tab" aria-selected="false" data-filter="business-management" style="--c: var(--ops)"><i></i>Business Management <b>12</b></button>
        </div>
        <label class="agent-search">
          <span class="sr-only">Search agents</span>
          <svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="9" cy="9" r="5.5" /><path d="m13.2 13.2 3.3 3.3" /></svg>
          <input type="search" placeholder="Search agents, e.g. invoice" data-agent-search />
        </label>
      </div>
      <p class="agents-count" aria-live="polite" data-agent-count>Showing all 36 agents</p>
      <p class="agents-empty" data-agent-empty hidden>No agents match that search. Try “lead”, “invoice” or “social”.</p>

      <div class="agent-groups">{''.join(groups)}
      </div>
{connect}

      <section class="final" aria-labelledby="final-title">
        <div class="final-inner">
          <span class="final-mark" aria-hidden="true"><span class="logo-mark"></span></span>
          <h2 class="final-title" id="final-title">Put 36 agents to work<br /><span>before launch day.</span></h2>
          <p class="final-sub">Join the waitlist — the first 100 businesses get lifetime founder pricing and free setup.</p>
          <a class="btn final-btn" href="/#join">Join the waitlist <span aria-hidden="true">→</span></a>
        </div>
      </section>
    </main>

{FOOTER}
    <script type="module" src="/src/agents.js"></script>
  </body>
</html>
'''
open(os.path.join(ROOT, 'agents.html'), 'w', encoding='utf-8').write(directory)

# ---------------- Detail pages ----------------
os.makedirs(os.path.join(ROOT, 'agents'), exist_ok=True)
for a in A:
    d = DEPT[a['dept']]
    idx = [x['slug'] for x in A if x['dept'] == a['dept']].index(a['slug']) + 1
    biz, inp, outs = a['case']
    related = ''.join(f'''
          <a class="rel-card" href="/agents/{r}" style="--c: var(--{DEPT[BY_SLUG[r]['dept']]['var']})">
            <div class="rel-vis">{vis(BY_SLUG[r]['vis'])}</div>
            <span class="rel-dept">{e(DEPT[BY_SLUG[r]['dept']]['name'])}</span>
            <b>{e(BY_SLUG[r]['name'])}</b>
            <small>{e(BY_SLUG[r]['what'])}</small>
          </a>''' for r in a['related'])
    page = head(f"{a['name']} — {d['name']} | AI Workforce", a['headline'], f"/agents/{a['slug']}") + nav(a['dept']) + f'''
    <main id="main" class="agent-page" style="--c: var(--{d['var']})">
      <nav class="crumbs" aria-label="Breadcrumb"><a href="/agents">AI Agents</a><span aria-hidden="true">/</span><a href="/agents#{d['slug']}">{e(d['name'])}</a><span aria-hidden="true">/</span><span aria-current="page">{e(a['name'])}</span></nav>

      <section class="ag-hero">
        <div class="ag-hero-copy">
          <p class="ag-tags"><span class="ag-dept"><span class="agent-icon" aria-hidden="true">{icon(a['icon'])}</span>{e(d['name'])} · Agent {idx:02d} of 12</span><span class="status status--{a['status']}">{STATUS[a['status']]}</span></p>
          <h1>{e(a['name'])}</h1>
          <p class="ag-headline">{e(a['headline'])}</p>
          <p class="ag-what">{e(a['what'])} <span>{e(a['role'])}</span></p>
          <div class="ag-cta"><a class="btn btn--dark" href="/#join">Join the waitlist</a><a class="btn btn--ghost" href="/agents#{d['slug']}">All {e(d['name'])} agents</a></div>
        </div>
        <figure class="ag-hero-vis">{vis(a['vis'], 'vis--lg')}<figcaption>Illustrative preview — not a live product screenshot.</figcaption></figure>
      </section>

      <section class="ag-section ag-ps" aria-labelledby="ps-title">
        <h2 id="ps-title" class="ag-h2">The problem it solves</h2>
        <div class="ps-grid">
          <div class="ps-col ps-before"><p class="ps-label">Without it</p><ul>{''.join(f'<li>{e(x)}</li>' for x in a['problems'])}</ul></div>
          <span class="ps-arrow" aria-hidden="true">→</span>
          <div class="ps-col ps-after"><p class="ps-label">With the {e(a['name'])}</p><p class="ps-big">{e(a['solves'])}</p><div class="agent-tasks">{chips(a['tasks'])}</div></div>
        </div>
      </section>

      <section class="ag-section" aria-labelledby="how-title">
        <h2 id="how-title" class="ag-h2">How it works</h2>
        <ol class="ag-steps">{''.join(f'<li><span>{i + 1:02d}</span><p>{e(s)}</p></li>' for i, s in enumerate(a['steps']))}</ol>
      </section>

      <section class="ag-section" aria-labelledby="caps-title">
        <h2 id="caps-title" class="ag-h2">Key capabilities</h2>
        <ul class="ag-caps">{''.join(f'<li><span class="tick" aria-hidden="true"></span>{e(x)}</li>' for x in a['caps'])}</ul>
      </section>

      <section class="ag-section" aria-labelledby="case-title">
        <h2 id="case-title" class="ag-h2">Example use case</h2>
        <div class="ag-case">
          <div class="case-in"><p class="ps-label">Example business</p><b>{e(biz)}</b><p class="ps-label">You give it</p><p class="case-input">{e(inp)}</p></div>
          <span class="case-arrow" aria-hidden="true"><span class="agent-icon">{icon(a['icon'])}</span></span>
          <div class="case-out"><p class="ps-label">It produces <em>sample output</em></p><ul>{''.join(f'<li>{e(x)}</li>' for x in outs)}</ul></div>
        </div>
        <p class="case-note">Example scenario for illustration — names, numbers and results are not real customer data.</p>
      </section>

      <section class="ag-section" aria-labelledby="out-title">
        <h2 id="out-title" class="ag-h2">What you get</h2>
        <ul class="ag-outputs">{''.join(f'<li><span class="out-doc" aria-hidden="true"><i></i><i></i><i></i></span>{e(x)}</li>' for x in a['outputs'])}</ul>
      </section>

      <section class="ag-section" aria-labelledby="rel-title">
        <h2 id="rel-title" class="ag-h2">Works alongside</h2>
        <div class="rel-grid">{related}
        </div>
      </section>

      <section class="final" aria-labelledby="final-title">
        <div class="final-inner">
          <span class="final-mark" aria-hidden="true"><span class="logo-mark"></span></span>
          <h2 class="final-title" id="final-title">Get the {e(a['name'])}<br /><span>with your AI workforce.</span></h2>
          <p class="final-sub">It’s coming at launch, together with all 36 agents. Join the waitlist to get early access.</p>
          <a class="btn final-btn" href="/#join">Join the waitlist <span aria-hidden="true">→</span></a>
        </div>
      </section>
    </main>

{FOOTER}
    <script type="module" src="/src/agent-page.js"></script>
  </body>
</html>
'''
    open(os.path.join(ROOT, 'agents', a['slug'] + '.html'), 'w', encoding='utf-8').write(page)

print('directory + detail pages:', len(A), '| vis types used:', len({a['vis'][0] for a in A}))
