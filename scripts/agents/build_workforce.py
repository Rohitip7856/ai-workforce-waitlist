# -*- coding: utf-8 -*-
"""Generate the AI Employees page (/ai-employees) and 36 capability pages (/ai-employees/<slug>).

Product model: THREE AI employees (Marketing AI, Sales AI, Business Management AI), each with 12 built-in
capabilities. Capabilities are not sold separately. Usage: python scripts/agents/build_workforce.py . scripts/agents
"""
import html
import json
import os
import re
import sys

ROOT, HERE = sys.argv[1], sys.argv[2]
sys.path.insert(0, HERE)
from agents_data import A, DEPTS  # noqa: E402

e = lambda s: html.escape(str(s), quote=True)  # noqa: E731

# Icons + visual renderers are shared with the earlier generator.
_src = open(os.path.join(HERE, 'build_agents.py'), encoding='utf-8').read()
_ns = {}
exec(_src[_src.index('I = {'):_src.index('DEPTS = [')], _ns)
ICONS = _ns['I']
_src = open(os.path.join(HERE, 'build_directory.py'), encoding='utf-8').read()
_vns = {'e': e, 'html': html}
exec(_src[_src.index('# ---------------- Visual renderers'):_src.index('# ---------------- Shared page parts')], _vns)
vis = _vns['vis']

MARKS = {'marketing': '/brand/marketing-ai.svg', 'sales': '/brand/sales-ai.svg', 'business-management': '/brand/business-ai.svg'}
STATUS = {'soon': 'Planned', 'beta': 'Beta', 'live': 'Live'}
MATURITY = ('<p class="maturity"><span class="maturity-key">Product status</span>'
            '<span><span class="status status--live">Live</span>available now</span>'
            '<span><span class="status status--beta">Beta</span>early access, may change</span>'
            '<span><span class="status status--soon">Planned</span>being built for launch</span>'
            '<b>Today, all three AI employees and all 36 capabilities are Planned — nothing is live yet.</b></p>')
OUTCOMES = {
    'marketing': ['More of the right people hearing about your business', 'A steady, measurable flow of enquiries for Sales AI',
                  'One consistent brand voice on every channel'],
    'sales': ['Faster replies and consistent follow-ups on each enquiry', 'A clear view of which deals are likely to close',
              'Quotes out sooner, with fewer deals forgotten'],
    'business-management': ['Clear ownership of each task and deadline', 'Stock, purchases and payments kept in view',
                            'A daily picture of how the business is doing'],
}
EMPLOYEE = {
    'marketing': ('One AI employee. Your complete marketing department.', 'Instead of separate tools for social media, SEO, content, ads, email and analytics, Marketing AI brings all 12 marketing capabilities together.'),
    'sales': ('One AI employee. Your complete sales department.', 'Instead of separate tools for CRM, prospecting, calling, quotations and forecasting, Sales AI handles the complete sales journey with 12 built-in capabilities.'),
    'business-management': ('One AI employee. Your complete business management department.', 'Instead of separate apps for projects, inventory, purchasing, accounts, HR and support, Business Management AI coordinates them all with 12 built-in capabilities.'),
}

# ---------- Capability names (from the product brief) ----------
NAMES = {
    'marketing-strategy-agent': 'Marketing Strategy', 'social-media-agent': 'Social Media Management', 'content-creation-agent': 'Content Creation',
    'creative-design-agent': 'Creative & Design', 'seo-agent': 'SEO', 'advertising-ppc-agent': 'Advertising & PPC',
    'lead-generation-agent': 'Lead Generation', 'email-marketing-agent': 'Email Marketing', 'whatsapp-marketing-agent': 'WhatsApp Marketing',
    'market-competitor-intelligence-agent': 'Market & Competitor Intelligence', 'brand-management-agent': 'Brand Management',
    'marketing-analytics-agent': 'Marketing Analytics',
    'crm-agent': 'CRM Management', 'lead-qualification-agent': 'Lead Qualification', 'prospecting-agent': 'Prospecting',
    'sales-outreach-agent': 'Sales Outreach', 'follow-up-agent': 'Follow-Ups', 'proposal-quotation-agent': 'Proposals & Quotations',
    'negotiation-agent': 'Negotiation Assistance', 'meeting-appointment-agent': 'Meetings & Appointments',
    'sales-forecasting-agent': 'Sales Forecasting', 'sales-assistant-agent': 'Sales Assistance', 'order-management-agent': 'Order Management',
    'customer-retention-agent': 'Customer Retention',
    'task-workflow-agent': 'Task & Workflow Management', 'project-management-agent': 'Project Management',
    'inventory-management-agent': 'Inventory Management', 'procurement-purchasing-agent': 'Procurement & Purchasing',
    'supplier-vendor-management-agent': 'Supplier & Vendor Management', 'finance-management-agent': 'Finance Management',
    'invoice-payment-agent': 'Invoice & Payment Management', 'hr-workforce-agent': 'HR & Workforce Management',
    'customer-support-agent': 'Customer Support', 'document-knowledge-agent': 'Document & Knowledge Management',
    'business-intelligence-agent': 'Business Intelligence', 'automation-integration-agent': 'Automation & Integrations',
}
slugify = lambda s: re.sub(r'[^a-z0-9]+', '-', s.lower().replace('&', ' ')).strip('-')  # noqa: E731
OLD_TO_NEW = {old: slugify(n) for old, n in NAMES.items()}
OLD_NAME = {a['slug']: a['name'] for a in A}

# Text clean-up: capabilities, not agents
PHRASES = [
    ('Social Media and Ads agents', 'Social Media and Advertising'), ('Content and Design agents', 'Content Creation and Creative & Design'),
    ('the Strategy agent', 'Marketing Strategy'), ('Strategy agent', 'Marketing Strategy'), ('the Workflow agent', 'Task & Workflow Management'),
    ('Workflow agent', 'Task & Workflow Management'), ('Inventory agent', 'Inventory Management'), ('Procurement agent', 'Procurement & Purchasing'),
    ('the other agents', 'the other capabilities'), ('Every agent', 'Every capability'), ('every agent', 'every capability'),
    ('people and agents', 'your people and the other capabilities'),
]


def clean(t):
    if isinstance(t, (list, tuple)):
        return type(t)(clean(x) for x in t)
    if not isinstance(t, str):
        return t
    for old, new in sorted(((OLD_NAME[s], NAMES[s]) for s in NAMES), key=lambda x: -len(x[0])):
        t = t.replace(old, new)
    for a, b in PHRASES:
        t = t.replace(a, b)
    t = re.sub(r'\b(Marketing|Sales|Business Management) AI agent', r'\1 AI capability', t)
    t = re.sub(r'\bagents\b', 'capabilities', t)
    t = re.sub(r'\bagent\b', 'capability', t)
    return t


CAPS = []
for a in A:
    c = {k: clean(v) for k, v in a.items() if k not in ('slug', 'related', 'vis', 'icon', 'status', 'dept')}
    c.update(slug=OLD_TO_NEW[a['slug']], old=a['slug'], name=NAMES[a['slug']], dept=a['dept'], icon=a['icon'], status=a['status'],
             vis=a['vis'], related=[OLD_TO_NEW[r] for r in a['related']])
    CAPS.append(c)
BY = {c['slug']: c for c in CAPS}
DEPT = {d['slug']: d for d in DEPTS}
assert len(CAPS) == 36 and not any(re.search(r'\bagents?\b', json.dumps({k: v for k, v in c.items() if k not in ('old', 'vis')}), re.I) for c in CAPS)


def icon(k):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[k]}</svg>'


def chips(items):
    return ''.join(f'<span>{e(x)}</span>' for x in items)


# ---------- Shared parts ----------
index = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
FOOTER = index[index.index('    <footer class="footer">'):index.index('    </footer>\n') + len('    </footer>\n')]
HEAD = index[: index.index('  <body>')]
BASE = 'https://ai-workforce-waitlist-seven.vercel.app'


def head(title, desc, path):
    h = re.sub(r'<title>.*?</title>', f'<title>{e(title)}</title>', HEAD, flags=re.S)
    h = re.sub(r'(<meta\s+name="description"\s+content=")[^"]*(")', lambda m: m.group(1) + e(desc) + m.group(2), h, flags=re.S)
    h = h.replace(f'<link rel="canonical" href="{BASE}/" />', f'<link rel="canonical" href="{BASE}{path}" />')
    return h.replace(f'<meta property="og:url" content="{BASE}/" />', f'<meta property="og:url" content="{BASE}{path}" />')


def nav(current=''):
    def a(href, label, key):
        cur = ' class="is-on" aria-current="page"' if key == current else ''
        return f'<a href="{href}"{cur}>{label}</a>'
    return f'''  <body class="page-agents">
    <a class="skip-link" href="#main">Skip to content</a>
    <header class="nav" data-nav>
      <div class="nav-inner">
        <a class="logo" href="/" aria-label="Veltrix home"><span class="logo-mark" aria-hidden="true"></span>Veltrix</a>
        <nav class="nav-links" aria-label="Main">
          {a('/', 'Home', 'home')}
          {a('/ai-employees#marketing', 'Marketing AI', 'marketing')}
          {a('/ai-employees#sales', 'Sales AI', 'sales')}
          {a('/ai-employees#business-management', 'Business Management AI', 'business-management')}
          {a('/ai-employees', 'AI Employees', 'workforce')}
        </nav>
        <a class="btn btn--dark btn--sm nav-cta" href="/#join">Join waitlist</a>
        <button type="button" class="nav-burger" data-menu-toggle aria-expanded="false" aria-controls="mobile-menu" aria-label="Open menu"><span></span><span></span></button>
      </div>
      <div class="mobile-menu" id="mobile-menu" hidden>
        <a href="/">Home</a>
        <a href="/ai-employees#marketing"><b>01</b>Marketing AI</a>
        <a href="/ai-employees#sales"><b>02</b>Sales AI</a>
        <a href="/ai-employees#business-management"><b>03</b>Business Management AI</a>
        <a href="/ai-employees#compare">Why 3 AI employees</a>
        <a class="btn btn--dark" href="/#join">Join the waitlist</a>
      </div>
    </header>
'''


def cap_card(c):
    d = DEPT[c['dept']]
    return f'''
            <li class="agent-card" style="--c: var(--{d['var']})">
              <a class="agent-card-link" href="/ai-employees/{c['slug']}" aria-label="How {e(c['name'])} works in {e(d['name'])}"></a>
              <div class="agent-vis">{vis(c['vis'])}</div>
              <div class="agent-card-body">
                <div class="agent-card-top"><span class="agent-icon" aria-hidden="true">{icon(c['icon'])}</span><span class="cap-of">Built into {e(d['name'])}</span></div>
                <h3>{e(c['name'])}</h3>
                <p>{e(c['what'])}</p>
                <p class="agent-solves"><b>Solves</b>{e(c['solves'])}</p>
                <div class="agent-tasks">{chips(c['tasks'])}</div>
                <span class="agent-more">See how it works <span aria-hidden="true">→</span></span>
              </div>
            </li>'''


def hub(d, caps):
    tiles = ''.join(f'<a class="hub-tile" href="/ai-employees/{c["slug"]}"><span class="agent-icon" aria-hidden="true">{icon(c["icon"])}</span><span>{e(c["name"])}</span></a>' for c in caps)
    return f'''<div class="emp-hub" aria-label="{e(d['name'])} and its 12 built-in capabilities">
              <div class="emp-core"><img class="mark emp-mark" src="{MARKS[d['slug']]}" alt="" width="64" height="64" /><b>{e(d['name'])}</b><small>1 AI employee · 12 capabilities</small></div>
              {tiles}
            </div>'''


# ---------- AI Employees page ----------
sections = []
for d in DEPTS:
    caps = [c for c in CAPS if c['dept'] == d['slug']]
    pos, sub = EMPLOYEE[d['slug']]
    sections.append(f'''
        <section class="agent-group emp" id="{d['slug']}" data-group="{d['slug']}" style="--c: var(--{d['var']})" aria-labelledby="{d['slug']}-title">
          <div class="emp-banner">
            <div class="emp-copy">
              <p class="eyebrow">AI Employee {d['num']} · {e(d['motto'])}</p>
              <h2 id="{d['slug']}-title">{e(d['name'])}</h2>
              <p class="emp-pos">{e(pos)}</p>
              <p>{e(sub)}</p>
              <div class="emp-outcomes"><p>Outcomes it works towards</p><ul>{''.join(f'<li>{e(x)}</li>' for x in OUTCOMES[d['slug']])}</ul></div>
              <p class="emp-does-label">What it does</p>
              <ul class="dept-does">{''.join(f'<li>{e(x)}</li>' for x in d['does'])}</ul>
              <p class="emp-outcome-note">Outcomes we design for — actual results depend on your business, market and team.</p>
              <div class="emp-cta"><a class="btn btn--dark" href="/#join">Get early access to {e(d['name'])}</a><span class="status status--soon">Planned</span></div>
            </div>
            {hub(d, caps)}
          </div>
          <p class="emp-hint">Tap any capability to see how {e(d['name'])} handles it — all 12 are built in, never sold separately.</p>
        </section>''')
    if d['slug'] == 'sales':
        sections.append('''
        <aside class="mid-cta">
          <div><b>Three AI employees. One platform.</b><span>Join the waitlist — the first 100 businesses get lifetime founder pricing and free setup.</span></div>
          <a class="btn btn--dark" href="/#join">Join the waitlist <span aria-hidden="true">→</span></a>
        </aside>''')

TOOLS = ['Social scheduler', 'SEO tool', 'Email platform', 'Ads manager', 'Design app', 'CRM', 'Calling app', 'Quote templates',
         'Inventory app', 'Accounting app', 'HR app', 'Helpdesk', 'Project board', 'Spreadsheets']
lock = '<svg viewBox="0 0 16 16" aria-hidden="true"><rect x="3.5" y="7" width="9" height="6.5" rx="1.6"/><path d="M5.5 7V5.2a2.5 2.5 0 0 1 5 0V7"/></svg>'
compare = f'''
      <section class="consol section" id="compare" aria-labelledby="compare-title">
        <div class="section-head">
          <p class="eyebrow">Why three, not thirty</p>
          <h2 class="h2" id="compare-title">Stop managing dozens of disconnected tools.</h2>
          <p class="lead">Bring your Marketing, Sales and Business Management capabilities together with three specialised AI employees — all within one unified platform.</p>
        </div>
        <div class="consol-grid">
          <div class="consol-col consol-old">
            <p class="consol-label">The usual setup</p>
            <div class="tool-cloud" aria-hidden="true">{''.join(f'<span style="--r:{(i * 37) % 9 - 4}deg">{lock}{e(t)}</span>' for i, t in enumerate(TOOLS))}</div>
            <ul>
              <li>Multiple disconnected platforms</li><li>Separate subscriptions and logins</li><li>Different dashboards to check</li>
              <li>Repeated manual work between tools</li><li>Business information scattered everywhere</li><li>Complex integrations and workflows</li>
            </ul>
          </div>
          <span class="consol-arrow" aria-hidden="true">→</span>
          <div class="consol-col consol-new">
            <p class="consol-label">With Veltrix</p>
            <div class="emp-stack" aria-hidden="true">
              <span style="--c: var(--mkt)"><i></i>Marketing AI<b>12 capabilities</b></span>
              <span style="--c: var(--sales)"><i></i>Sales AI<b>12 capabilities</b></span>
              <span style="--c: var(--ops)"><i></i>Business Management AI<b>12 capabilities</b></span>
              <em>One shared intelligence layer</em>
            </div>
            <ul>
              <li>Three specialised AI employees</li><li>36 integrated capabilities</li><li>One connected business ecosystem</li>
              <li>Coordinated departmental workflows</li><li>Shared business context between departments</li><li>A simpler way to manage business activities</li>
            </ul>
          </div>
        </div>
        <p class="consol-note">We don’t publish price comparisons — pricing and packaging for each AI employee will be announced at launch.</p>
      </section>'''

connect = '''
      <section class="connect section" id="connect" aria-labelledby="connect-title">
        <div class="section-head">
          <p class="eyebrow">How the three work together</p>
          <h2 class="h2" id="connect-title">Three AI employees.<br /><span>One connected business.</span></h2>
          <p class="lead">They work like departments of the same company — each hands its work to the next, with the customer, the history and the next step attached.</p>
        </div>
        <div class="eco">
          <div class="eco-col" style="--c: var(--mkt)">
            <p class="eco-num">01</p><h3>Marketing AI</h3><p class="eco-motto">Attract. Engage. Grow.</p>
            <ul><li>Identifies opportunities</li><li>Creates campaigns</li><li>Attracts potential customers</li><li>Generates leads</li></ul>
            <div class="eco-hand"><b>Passes to Sales AI</b><ul><li>The lead and how to reach them</li><li>Which campaign and post they came from</li><li>What they asked about or opened</li><li>Their contact consent</li></ul></div>
          </div>
          <span class="eco-arrow" aria-hidden="true"><i></i></span>
          <div class="eco-col" style="--c: var(--sales)">
            <p class="eco-num">02</p><h3>Sales AI</h3><p class="eco-motto">Discover. Convert. Retain.</p>
            <ul><li>Receives marketing-generated leads</li><li>Qualifies prospects</li><li>Manages customer communication</li><li>Converts opportunities into customers</li><li>Coordinates sales orders</li></ul>
            <div class="eco-hand"><b>Passes to Business Management AI</b><ul><li>The confirmed order and approved quote</li><li>Delivery date, place and instructions</li><li>Payment terms</li><li>The customer history from the CRM</li></ul></div>
          </div>
          <span class="eco-arrow" aria-hidden="true"><i></i></span>
          <div class="eco-col" style="--c: var(--ops)">
            <p class="eco-num">03</p><h3>Business Management AI</h3><p class="eco-motto">Organize. Execute. Optimize.</p>
            <ul><li>Coordinates business execution</li><li>Manages tasks and workflows</li><li>Handles inventory and suppliers</li><li>Supports finance and internal processes</li><li>Monitors business performance</li></ul>
            <div class="eco-hand"><b>Reports back to you</b><ul><li>Tasks and who owns them</li><li>What is on track or late</li><li>Approvals waiting for you</li><li>A daily brief on the business</li></ul></div>
          </div>
        </div>
        <div class="eco-layer">
          <p class="eco-layer-title"><span class="logo-mark" aria-hidden="true"></span>One shared intelligence layer</p>
          <p>All three AI employees read from and write to the same business memory, so context moves with the work.</p>
          <ul><li>Business knowledge and company profile</li><li>Customer database and CRM</li><li>Communication history</li><li>Scheduling and automation engine</li><li>Performance analytics</li><li>Human approval and escalation</li></ul>
        </div>
        <div class="eco-loop"><b>The loop closes:</b> Customer Retention sends repeat-order chances back to Sales AI, and Marketing Analytics feeds results back into Marketing Strategy.</div>
      </section>'''

demo = '''
      <section class="demo section" id="demo" aria-labelledby="demo-title">
        <div class="section-head">
          <p class="eyebrow">Sample workflow · interactive</p>
          <h2 class="h2" id="demo-title">Follow one enquiry<br /><span>from campaign to delivery.</span></h2>
          <p class="lead">Tell us what you sell. See how Marketing AI, Sales AI and Business Management AI would pass the work — and its context — to each other, with you approving the sensitive steps.</p>
        </div>
        <p class="demo-label"><b>Sample demonstration.</b> Generated in your browser from fixed templates — it is not AI output, and the names, numbers and results are not real customer data.</p>
        <form class="demo-form" data-demo-form>
          <label><span>What do you sell?</span><input name="product" maxlength="40" value="Aluminium heat sinks" required /></label>
          <label><span>Who buys it?</span><input name="buyer" maxlength="40" value="Electronics manufacturers" required /></label>
          <label><span>Which city?</span><input name="city" maxlength="30" value="Pune" required /></label>
          <button class="btn btn--dark" type="submit">Run the sample workflow</button>
        </form>
        <ol class="demo-flow" data-demo-flow hidden>
          <li class="demo-stage" style="--c: var(--mkt)" data-stage="mkt"><p class="demo-head"><i></i>01 · Marketing AI</p><div data-body></div></li>
          <li class="demo-hand" data-hand="1" hidden></li>
          <li class="demo-stage" style="--c: var(--sales)" data-stage="sales"><p class="demo-head"><i></i>02 · Sales AI</p><div data-body><p class="demo-wait">Waiting for a lead from Marketing AI…</p></div></li>
          <li class="demo-hand" data-hand="2" hidden></li>
          <li class="demo-stage" style="--c: var(--ops)" data-stage="ops"><p class="demo-head"><i></i>03 · Business Management AI</p><div data-body><p class="demo-wait">Waiting for a confirmed order from Sales AI…</p></div></li>
        </ol>
      </section>'''

page = head('AI Employees — Marketing AI, Sales AI and Business Management AI | Veltrix',
            'Marketing AI, Sales AI and Business Management AI — three AI employees with 36 built-in capabilities in one unified business platform.',
            '/ai-employees') + nav('workforce') + f'''
    <main id="main">
      <section class="agents-hero">
        <p class="eyebrow">Meet your AI employees</p>
        <h1>3 AI employees. 36 built-in capabilities.<br /><span>1 unified business platform.</span></h1>
        <p class="lead">Marketing, Sales and Business Management — bring the essential capabilities of your business together with three specialised AI employees. No need to manage dozens of disconnected tools.</p>
        <div class="emp-pills">
          <a href="#marketing" style="--c: var(--mkt)"><img class="mark" src="/brand/marketing-ai.svg" alt="" width="40" height="40" /><b>Marketing AI</b><small>Your complete marketing department · 12 capabilities</small></a>
          <a href="#sales" style="--c: var(--sales)"><img class="mark" src="/brand/sales-ai.svg" alt="" width="40" height="40" /><b>Sales AI</b><small>Your complete sales department · 12 capabilities</small></a>
          <a href="#business-management" style="--c: var(--ops)"><img class="mark" src="/brand/business-ai.svg" alt="" width="40" height="40" /><b>Business Management AI</b><small>Your complete operations department · 12 capabilities</small></a>
        </div>
        <div class="agents-hero-cta"><a class="btn btn--dark" href="/#join">Join the waitlist</a><a class="btn btn--ghost" href="#demo">Try the sample workflow</a></div>
        {MATURITY}
      </section>
{compare}

      <div class="agents-tools" data-agent-tools>
        <div class="agent-tabs" role="tablist" aria-label="Show an AI employee">
          <button role="tab" aria-selected="true" data-filter="all">All 3 <b>36</b></button>
          <button role="tab" aria-selected="false" data-filter="marketing" style="--c: var(--mkt)"><i></i>Marketing AI <b>12</b></button>
          <button role="tab" aria-selected="false" data-filter="sales" style="--c: var(--sales)"><i></i>Sales AI <b>12</b></button>
          <button role="tab" aria-selected="false" data-filter="business-management" style="--c: var(--ops)"><i></i>Business Management AI <b>12</b></button>
        </div>
        <label class="agent-search">
          <span class="sr-only">Search capabilities</span>
          <svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="9" cy="9" r="5.5" /><path d="m13.2 13.2 3.3 3.3" /></svg>
          <input type="search" placeholder="Search capabilities, e.g. invoice" data-agent-search />
        </label>
      </div>
      <p class="agents-count" aria-live="polite" data-agent-count>Showing all 36 capabilities</p>
      <p class="agents-empty" data-agent-empty hidden>No capabilities match that search. Try “lead”, “invoice” or “social”.</p>

      <div class="agent-groups">{''.join(sections)}
      </div>
{connect}
{demo}

      <section class="final" aria-labelledby="final-title">
        <div class="final-inner">
          <span class="final-mark" aria-hidden="true"><span class="logo-mark"></span></span>
          <h2 class="final-title" id="final-title">Your entire business.<br /><span>Three AI employees. One platform.</span></h2>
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
open(os.path.join(ROOT, 'ai-employees.html'), 'w', encoding='utf-8').write(page)

# ---------- Capability pages ----------
os.makedirs(os.path.join(ROOT, 'ai-employees'), exist_ok=True)
for c in CAPS:
    d = DEPT[c['dept']]
    i = [x['slug'] for x in CAPS if x['dept'] == c['dept']].index(c['slug']) + 1
    biz, inp, outs = c['case']
    rel = ''.join(f'''
          <a class="rel-card" href="/ai-employees/{r}" style="--c: var(--{DEPT[BY[r]['dept']]['var']})">
            <div class="rel-vis">{vis(BY[r]['vis'])}</div>
            <span class="rel-dept">Built into {e(DEPT[BY[r]['dept']]['name'])}</span>
            <b>{e(BY[r]['name'])}</b>
            <small>{e(BY[r]['what'])}</small>
          </a>''' for r in c['related'])
    others = ''.join(f'<a href="/ai-employees/{x["slug"]}"{" aria-current=\"page\"" if x["slug"] == c["slug"] else ""}>{e(x["name"])}</a>'
                     for x in CAPS if x['dept'] == c['dept'])
    out = head(f"{c['name']} — built into {d['name']} | Veltrix", c['headline'], f"/ai-employees/{c['slug']}") + nav(c['dept']) + f'''
    <main id="main" class="agent-page" style="--c: var(--{d['var']})">
      <nav class="crumbs" aria-label="Breadcrumb"><a href="/ai-employees">AI Employees</a><span aria-hidden="true">/</span><a href="/ai-employees#{d['slug']}">{e(d['name'])}</a><span aria-hidden="true">/</span><span aria-current="page">{e(c['name'])}</span></nav>

      <section class="ag-hero">
        <div class="ag-hero-copy">
          <p class="ag-tags"><span class="ag-dept"><span class="agent-icon" aria-hidden="true">{icon(c['icon'])}</span>Built into {e(d['name'])} · Capability {i:02d} of 12</span><span class="status status--{c['status']}">{STATUS[c['status']]}</span></p>
          <h1>{e(c['name'])}</h1>
          <p class="ag-headline">{e(c['headline'])}</p>
          <p class="ag-what">{e(c['what'])} <span>{e(c['role'])}</span></p>
          <p class="cap-included"><b>Included in {e(d['name'])}</b> — one of its 12 built-in capabilities, not a separate product.</p>
          <div class="ag-cta"><a class="btn btn--dark" href="/#join">Get early access to {e(d['name'])}</a><a class="btn btn--ghost" href="/ai-employees#{d['slug']}">All 12 {e(d['name'])} capabilities</a></div>
        </div>
        <figure class="ag-hero-vis">{vis(c['vis'], 'vis--lg')}<figcaption>Illustrative preview — not a live product screenshot.</figcaption></figure>
      </section>

      <section class="ag-section ag-ps" aria-labelledby="ps-title">
        <h2 id="ps-title" class="ag-h2">The problem it solves</h2>
        <div class="ps-grid">
          <div class="ps-col ps-before"><p class="ps-label">Without it</p><ul>{''.join(f'<li>{e(x)}</li>' for x in c['problems'])}</ul></div>
          <span class="ps-arrow" aria-hidden="true">→</span>
          <div class="ps-col ps-after"><p class="ps-label">With {e(d['name'])}</p><p class="ps-big">{e(c['solves'])}</p><div class="agent-tasks">{chips(c['tasks'])}</div></div>
        </div>
      </section>

      <section class="ag-section" aria-labelledby="how-title">
        <h2 id="how-title" class="ag-h2">How {e(d['name'])} handles it</h2>
        <ol class="ag-steps">{''.join(f'<li><span>{n + 1:02d}</span><p>{e(s)}</p></li>' for n, s in enumerate(c['steps']))}</ol>
      </section>

      <section class="ag-section" aria-labelledby="caps-title">
        <h2 id="caps-title" class="ag-h2">What it covers</h2>
        <ul class="ag-caps">{''.join(f'<li><span class="tick" aria-hidden="true"></span>{e(x)}</li>' for x in c['caps'])}</ul>
      </section>

      <section class="ag-section" aria-labelledby="case-title">
        <h2 id="case-title" class="ag-h2">Example use case</h2>
        <div class="ag-case">
          <div class="case-in"><p class="ps-label">Example business</p><b>{e(biz)}</b><p class="ps-label">You give {e(d['name'])}</p><p class="case-input">{e(inp)}</p></div>
          <span class="case-arrow" aria-hidden="true"><span class="agent-icon">{icon(c['icon'])}</span></span>
          <div class="case-out"><p class="ps-label">It produces <em>sample output</em></p><ul>{''.join(f'<li>{e(x)}</li>' for x in outs)}</ul></div>
        </div>
        <p class="case-note">Example scenario for illustration — names, numbers and results are not real customer data.</p>
      </section>

      <section class="ag-section" aria-labelledby="out-title">
        <h2 id="out-title" class="ag-h2">What you get</h2>
        <ul class="ag-outputs">{''.join(f'<li><span class="out-doc" aria-hidden="true"><i></i><i></i><i></i></span>{e(x)}</li>' for x in c['outputs'])}</ul>
      </section>

      <section class="ag-section" aria-labelledby="rel-title">
        <h2 id="rel-title" class="ag-h2">Related capabilities</h2>
        <div class="rel-grid">{rel}
        </div>
      </section>

      {MATURITY}

      <section class="ag-section" aria-labelledby="all-title">
        <h2 id="all-title" class="ag-h2">All 12 capabilities in {e(d['name'])}</h2>
        <nav class="cap-siblings" aria-label="{e(d['name'])} capabilities">{others}</nav>
      </section>

      <section class="final" aria-labelledby="final-title">
        <div class="final-inner">
          <span class="final-mark" aria-hidden="true"><span class="logo-mark"></span></span>
          <h2 class="final-title" id="final-title">Get {e(d['name'])}<br /><span>with all 12 capabilities built in.</span></h2>
          <p class="final-sub">Planned for launch. Join the waitlist to get early access.</p>
          <a class="btn final-btn" href="/#join">Join the waitlist <span aria-hidden="true">→</span></a>
        </div>
      </section>
    </main>

{FOOTER}
    <script type="module" src="/src/agent-page.js"></script>
  </body>
</html>
'''
    open(os.path.join(ROOT, 'ai-employees', c['slug'] + '.html'), 'w', encoding='utf-8').write(out)

# ---------- Redirects from the old /agents URLs ----------
vj = os.path.join(ROOT, 'vercel.json')
cfg = json.load(open(vj, encoding='utf-8'))
cfg['redirects'] = [
    {'source': '/ai-workforce', 'destination': '/ai-employees', 'permanent': True},
    {'source': '/ai-workforce/:slug', 'destination': '/ai-employees/:slug', 'permanent': True},
    {'source': '/agents', 'destination': '/ai-employees', 'permanent': True}] + [
    {'source': f'/agents/{c["old"]}', 'destination': f'/ai-employees/{c["slug"]}', 'permanent': True} for c in CAPS]
json.dump(cfg, open(vj, 'w', encoding='utf-8'), indent=2)
print('ai-employees page + capability pages:', len(CAPS), '| redirects:', len(cfg['redirects']))
