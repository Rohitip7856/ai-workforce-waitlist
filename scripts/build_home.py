# -*- coding: utf-8 -*-
"""Build the homepage story sections (hero -> trust) into index.html.

The sections live between <!-- HOME:START --> and <!-- HOME:END -->. Everything outside the markers
(head, nav, FAQ, final CTA, footer, search menu) is edited in index.html directly.
The sample-workflow demo markup is copied from ai-workforce.html, so run build_workforce.py first.

Usage: python scripts/build_home.py .
"""
import html
import os
import re
import sys

ROOT = sys.argv[1]
e = lambda s: html.escape(str(s), quote=True)  # noqa: E731
slug = lambda s: re.sub(r'[^a-z0-9]+', '-', s.lower().replace('&', ' ')).strip('-')  # noqa: E731
MARK = {'mkt': '/brand/marketing-ai.svg', 'sales': '/brand/sales-ai.svg', 'ops': '/brand/business-ai.svg'}


def mark(k, size, cls=''):
    return f'<img class="mark {cls}" src="{MARK[k]}" alt="" width="{size}" height="{size}" decoding="async" />'


def caps(names):
    return ''.join(f'<a href="/ai-workforce/{slug(n)}">{e(n)}</a>' for n in names)


def label(text='Illustrative interface — sample data, not a live product screen.'):
    return f'<p class="illus">{e(text)}</p>'


WIN = '<div class="win-bar"><i></i><i></i><i></i><span>{}</span></div>'

# ---------------- 1. HERO ----------------
hero = f'''
      <!-- 1. HERO -->
      <section class="hx" id="top" aria-labelledby="hero-title">
        <div class="hx-copy">
          <p class="eyebrow"><span class="live-dot" aria-hidden="true"></span>Early access opening soon</p>
          <h1 class="hx-title" id="hero-title">Your business, powered by <span class="hx-grad">three AI employees.</span></h1>
          <p class="hx-sub">Bring your Marketing, Sales and Business Management together with three specialised AI employees — without juggling disconnected tools.</p>
          <div class="signup signup--hero" data-signup></div>
          <p class="founder-line">
            <span class="founder-badge">Founding 100</span>
            Lifetime founder pricing and free setup<span data-founder-left> for the first 100 businesses</span>
          </p>
          <a class="hx-secondary" href="#workflow">See how the three work together <span aria-hidden="true">↓</span></a>
        </div>
        <div class="hx-stage" role="img" aria-label="Illustration: Marketing AI, Sales AI and Business Management AI reporting into one AI Workforce control centre">
          <div class="hx-nodes">
            <div class="hx-node" style="--c: var(--mkt)">{mark('mkt', 84)}<b>Marketing AI</b><span class="hx-chip">5 posts drafted</span></div>
            <div class="hx-node hx-node--mid" style="--c: var(--sales)">{mark('sales', 96)}<b>Sales AI</b><span class="hx-chip">Lead scored 86</span></div>
            <div class="hx-node" style="--c: var(--ops)">{mark('ops', 84)}<b>Business Management AI</b><span class="hx-chip">5 tasks assigned</span></div>
          </div>
          <svg class="hx-lines" viewBox="0 0 600 70" preserveAspectRatio="none" aria-hidden="true">
            <path d="M100 0 C100 40 250 30 270 70" /><path d="M300 0 V70" /><path d="M500 0 C500 40 350 30 330 70" />
          </svg>
          <div class="hx-console win">
            {WIN.format('AI Workforce · Today')}
            <ul class="hx-feed">
              <li style="--c: var(--mkt)">{mark('mkt', 30)}<div><b>Marketing AI</b><span>Week plan ready — 5 posts and 1 reel</span></div><em class="tag tag--wait">Approve</em></li>
              <li style="--c: var(--sales)">{mark('sales', 30)}<div><b>Sales AI</b><span>WhatsApp enquiry → lead scored 86/100</span></div><em class="tag">Follow-up 4 PM</em></li>
              <li style="--c: var(--ops)">{mark('ops', 30)}<div><b>Business Management AI</b><span>Order confirmed → 5 tasks for your team</span></div><em class="tag tag--ok">On track</em></li>
            </ul>
            <div class="hx-ctx"><span>Shared business context</span><i>Brand</i><i>Customers</i><i>Orders</i><i>Stock</i></div>
          </div>
          {label('Illustrative preview — not live product data.')}
        </div>
      </section>

      <section class="hx-strip" aria-label="At a glance">
        <p><b>3</b><span>AI employees</span></p>
        <p><b>36</b><span>built-in capabilities</span></p>
        <p><b>1</b><span>unified business platform</span></p>
      </section>'''

# ---------------- 2. PROBLEM ----------------
APPS = [('Social scheduler', 'mkt'), ('Email tool', 'mkt'), ('Leads.xlsx', 'sales'), ('CRM', 'sales'),
        ('WhatsApp chats', 'sales'), ('Invoices', 'ops'), ('Stock register', 'ops'), ('Task board', 'ops')]
apps = ''.join(f'<div class="px-app px-app--{i + 1}" style="--c: var(--{c})">{WIN.format(e(n))}<i></i><i></i><i></i></div>'
               for i, (n, c) in enumerate(APPS))
problem = f'''
      <!-- 2. PROBLEM -->
      <section class="px section" id="problem" aria-labelledby="problem-title">
        <div class="px-board" role="img" aria-label="Illustration: eight separate business apps with tangled connections and missed follow-ups">
          <svg class="px-tangle" viewBox="0 0 500 420" preserveAspectRatio="none" aria-hidden="true">
            <path d="M80 70 C220 10 260 220 420 120" /><path d="M90 300 C200 160 320 380 430 260" /><path d="M250 40 C140 200 380 220 260 380" />
          </svg>
          {apps}
          <span class="px-bubble px-bubble--1">Which sheet is latest?</span>
          <span class="px-bubble px-bubble--2">Follow-up missed</span>
          <span class="px-bubble px-bubble--3">Typed in by hand, again</span>
        </div>
        <div class="px-copy">
          <p class="eyebrow">The problem</p>
          <h2 class="h2" id="problem-title">Your business shouldn’t need <span>dozens of disconnected tools.</span></h2>
          <p class="lead">Marketing in one app, leads in a spreadsheet, orders on WhatsApp, invoices somewhere else. Each tool works alone — so your team becomes the glue.</p>
          <ul class="px-pains">
            <li>The same customer typed into three places</li>
            <li>Separate logins, subscriptions and dashboards</li>
            <li>Follow-ups that depend on someone remembering</li>
            <li>No single view of how the business is doing</li>
          </ul>
        </div>
      </section>'''

# ---------------- 3. SOLUTION: MEET THE THREE ----------------
EMPS = [
    ('mkt', '01', 'Marketing AI', 'marketing', 'Your complete marketing department', 'A steady, measurable flow of enquiries',
     [('Week plan · 5 posts, 1 reel', 'For approval'), ('18 enquiries → Sales AI', 'This week')]),
    ('sales', '02', 'Sales AI', 'sales', 'Your complete sales department', 'Faster replies and fewer deals forgotten',
     [('Northwave Electronics · 86', 'Qualified'), ('Quote Q-0142 · 500 units', 'For approval')]),
    ('ops', '03', 'Business Management AI', 'business-management', 'Your complete business management department',
     'Orders delivered with clear ownership', [('Order #1042 → 5 tasks', 'On track'), ('Aluminium sheet · reorder', 'PO draft')]),
]
emp_cards = ''.join(f'''
          <article class="ex-card" style="--c: var(--{k})">
            <div class="ex-top">{mark(k, 92)}<p class="ex-num">AI Employee {n}</p><h3>{e(name)}</h3><p class="ex-role">{e(role)}</p></div>
            <p class="ex-outcome"><span aria-hidden="true">↗</span>{e(out)}</p>
            <div class="ex-ui" aria-hidden="true">{''.join(f'<span><i></i>{e(a)}<em>{e(b)}</em></span>' for a, b in rows)}</div>
            <div class="ex-foot"><span><b>12</b> capabilities built in</span><a href="#{anchor}">Explore {e(name)} <span aria-hidden="true">→</span></a></div>
          </article>''' for k, n, name, anchor, role, out, rows in EMPS)
solution = f'''
      <!-- 3. SOLUTION -->
      <section class="ex section" id="employees" aria-labelledby="employees-title">
        <div class="section-head">
          <p class="eyebrow">The solution</p>
          <h2 class="h2" id="employees-title">Meet the three AI employees<br /><span>built around your business.</span></h2>
          <p class="lead">Not 36 separate tools. Three complete, department-level AI employees — each with 12 capabilities built in, all sharing one view of your business.</p>
        </div>
        <div class="ex-grid">{emp_cards}
        </div>
        <p class="ex-note">Capabilities are part of each AI employee — never sold one by one. <a href="/ai-workforce">See all 36 built-in capabilities →</a></p>
      </section>'''

# ---------------- 4. MARKETING AI ----------------
MK_FLOW = [
    ('Plan', 'Strategy, research and brand rules for the month.', ['Marketing Strategy', 'Market & Competitor Intelligence', 'Brand Management']),
    ('Create', 'Posts, reels, designs, blogs and ad copy in your voice.', ['Content Creation', 'Creative & Design', 'SEO']),
    ('Approve', 'You approve — or set rules for routine posts.', []),
    ('Reach', 'Publishes and sends through your channels.', ['Social Media Management', 'Advertising & PPC', 'Email Marketing', 'WhatsApp Marketing']),
    ('Convert & measure', 'Captures enquiries, hands them to Sales AI, learns what works.', ['Lead Generation', 'Marketing Analytics']),
]
DAYS = [('Mon', 'Post', 'ig'), ('Tue', 'Reel', 'ig'), ('Wed', 'WhatsApp', 'wa'), ('Thu', 'Blog', 'web'), ('Fri', 'Ad', 'ad'), ('Sat', 'Post', 'li'), ('Sun', '—', '')]
cal = ''.join(f'<li{" class=is-today" if d == "Wed" else ""}><small>{d}</small>{f"<span class=ch-{c}>{t}</span>" if c else "<span class=ch-off>Rest</span>"}</li>' for d, t, c in DAYS)
mk_steps = ''.join(f'''
            <li><span class="fs-num">{i + 1:02d}</span><div><b>{e(t)}</b><p>{e(d)}</p>{f'<div class="cap-links">{caps(c)}</div>' if c else '<p class="fs-you">Nothing goes out without your rules.</p>'}</div></li>'''
                   for i, (t, d, c) in enumerate(MK_FLOW))
marketing = f'''
      <!-- 4. MARKETING AI -->
      <section class="sx sx--mkt" id="marketing" style="--c: var(--mkt)" aria-labelledby="mkt-title">
        <div class="sx-head">
          {mark('mkt', 64)}
          <p class="eyebrow">AI Employee 01 · Marketing AI</p>
          <h2 class="h2" id="mkt-title">Your entire marketing team.<br /><span>In one AI employee.</span></h2>
          <p class="lead">It plans the month, creates the content, gets your approval, publishes and measures — then passes every enquiry to Sales AI.</p>
        </div>
        <div class="sx-split">
          <div class="mk-app win" aria-hidden="true">
            {WIN.format('Marketing AI · Monsoon campaign')}
            <div class="app-tabs"><span class="is-on">Calendar</span><span>Content</span><span>Results</span></div>
            <ol class="mk-cal">{cal}</ol>
            <div class="mk-row">
              <div class="mk-compose">
                <div class="mk-art"><i></i><i></i><b>500+ units in stock</b></div>
                <p class="mk-cap">How electronics makers in Pune choose the right heat sink — 3 checks before you order.</p>
                <p class="mk-checks"><span>✓ Brand voice</span><span>✓ Approved claims</span></p>
                <div class="mk-btns"><span class="mini-btn mini-btn--dark">Approve</span><span class="mini-btn">Edit</span></div>
              </div>
              <div class="mk-results">
                <p class="mk-k">Enquiries this week</p>
                <p class="mk-big">18</p>
                <svg viewBox="0 0 120 40" class="spark"><path d="M0 34 L17 30 L34 31 L51 22 L68 24 L85 14 L102 12 L120 4" /></svg>
                <p class="mk-hand">→ 18 handed to Sales AI</p>
              </div>
            </div>
            {label()}
          </div>
          <ol class="mk-steps">{mk_steps}
          </ol>
        </div>
        <p class="sx-more"><a class="btn btn--dark" href="/ai-workforce#marketing">All 12 Marketing AI capabilities</a></p>
      </section>'''

# ---------------- 5. SALES AI ----------------
JOURNEY = [('Lead', ['CRM Management', 'Prospecting']), ('Qualify', ['Lead Qualification']),
           ('Outreach', ['Sales Outreach', 'Meetings & Appointments']), ('Follow-up', ['Follow-Ups', 'Sales Assistance']),
           ('Opportunity', ['Proposals & Quotations', 'Sales Forecasting']), ('Sale', ['Negotiation Assistance']),
           ('Order', ['Order Management']), ('Retain', ['Customer Retention'])]
journey = ''.join(f'<li><span>{i + 1}</span><b>{e(t)}</b><div class="cap-links">{caps(c)}</div></li>' for i, (t, c) in enumerate(JOURNEY))
PIPE = [
    ('New', [('Sunrise Packaging', 'From Instagram post', '')]),
    ('Qualified', [('Northwave Electronics', 'Score 86 · fits product, city, quantity', 'hot')]),
    ('Contacted', [('Kiran Industries', 'Call booked Thu 11:00', '')]),
    ('Proposal', [('Voltline Power', 'Quote Q-0142 · waiting for your approval', 'wait')]),
    ('Won', [('Orbit Telecom', 'Order confirmed → Business Management AI', 'ok')]),
]
pipe = ''.join(f'<div class="pl-col"><p>{e(col)}</p>{"".join(f"<div class=\"pl-card {k}\"><b>{e(a)}</b><span>{e(b)}</span></div>" for a, b, k in cards)}</div>' for col, cards in PIPE)
sales = f'''
      <!-- 5. SALES AI -->
      <section class="sx sx--sales sx--dark" id="sales" style="--c: var(--sales)" aria-labelledby="sales-title">
        <div class="sx-head sx-head--center">
          {mark('sales', 64)}
          <p class="eyebrow">AI Employee 02 · Sales AI</p>
          <h2 class="h2" id="sales-title">Turn opportunities<br /><span>into customers.</span></h2>
          <p class="lead">One Sales AI employee takes each enquiry from the first reply to the repeat order — inside its own built-in CRM, within the rules you set.</p>
        </div>
        <ol class="journey">{journey}</ol>
        <div class="pl win" aria-hidden="true">
          {WIN.format('Sales AI · Pipeline')}
          <div class="pl-cols">{pipe}</div>
          {label('Illustrative interface — fictional companies, not real customer data.')}
        </div>
        <p class="sx-more"><a class="btn btn--light" href="#leads">Try the buyer preview</a><a class="btn btn--ghost-light" href="/ai-workforce#sales">All 12 Sales AI capabilities</a></p>
      </section>'''

# ---------------- 6. BUSINESS MANAGEMENT AI ----------------
bm = f'''
      <!-- 6. BUSINESS MANAGEMENT AI -->
      <section class="sx sx--ops" id="business-management" style="--c: var(--ops)" aria-labelledby="ops-title">
        <div class="sx-head">
          {mark('ops', 64)}
          <p class="eyebrow">AI Employee 03 · Business Management AI</p>
          <h2 class="h2" id="ops-title">Keep your business moving.<br /><span>Without managing everything manually.</span></h2>
          <p class="lead">It turns each confirmed order into work for the right people, keeps stock, purchases and money in view, answers routine questions and reports back to you every evening.</p>
        </div>
        <div class="bm-grid" aria-hidden="true">
          <div class="bm-tile bm-tile--wide win">
            {WIN.format('Order #1042 · 500 heat sinks')}
            <ul class="bm-tasks">
              <li><b>Stores</b>Reserve raw material<em class="tag tag--ok">Done</em><i style="--p:100%"></i></li>
              <li><b>Production</b>Run 500 units<em class="tag tag--ok">Accepted</em><i style="--p:45%"></i></li>
              <li><b>Quality</b>Inspect batch<em class="tag">Day 8</em><i style="--p:0%"></i></li>
              <li><b>Dispatch</b>Book transport<em class="tag">Day 9</em><i style="--p:0%"></i></li>
            </ul>
            <div class="cap-links">{caps(['Task & Workflow Management', 'Project Management', 'HR & Workforce Management'])}</div>
          </div>
          <div class="bm-tile win">
            {WIN.format('Stock')}
            <p class="bm-k">Aluminium sheet</p>
            <div class="bm-meter"><i style="--p:28%"></i></div>
            <p class="bm-alert">Below reorder point → PO draft for your approval</p>
            <div class="cap-links">{caps(['Inventory Management', 'Procurement & Purchasing', 'Supplier & Vendor Management'])}</div>
          </div>
          <div class="bm-tile win">
            {WIN.format('Money')}
            <div class="bm-bars"><i style="--h:60%"></i><i style="--h:42%"></i><i style="--h:75%"></i><i style="--h:55%"></i><i style="--h:88%"></i></div>
            <p class="bm-line"><span>INV-1184 draft</span><em class="tag tag--wait">Approve</em></p>
            <p class="bm-line"><span>2 payments due this week</span><em class="tag">Reminded</em></p>
            <div class="cap-links">{caps(['Finance Management', 'Invoice & Payment Management'])}</div>
          </div>
          <div class="bm-tile win">
            {WIN.format('Support')}
            <p class="bm-q">“When will order #1042 be delivered?”</p>
            <p class="bm-a">Answered from the order record: dispatch on day 9. <small>Source: Orders</small></p>
            <div class="cap-links">{caps(['Customer Support', 'Document & Knowledge Management'])}</div>
          </div>
          <div class="bm-tile bm-tile--wide bm-tile--dark win">
            {WIN.format('8:00 PM · Your daily report')}
            <div class="bm-report"><p><b>2</b>new orders</p><p><b>11</b>tasks on track</p><p><b>1</b>running late</p><p><b>3</b>approvals waiting</p></div>
            <div class="cap-links">{caps(['Business Intelligence', 'Automation & Integrations'])}</div>
          </div>
        </div>
        {label()}
        <p class="sx-more"><a class="btn btn--dark" href="/ai-workforce#business-management">All 12 Business Management AI capabilities</a></p>
      </section>'''

# ---------------- 7. WORKING TOGETHER ----------------
together = f'''
      <!-- 7. HOW THE THREE WORK TOGETHER -->
      <section class="wf section" id="workflow" aria-labelledby="workflow-title">
        <div class="section-head">
          <p class="eyebrow">How they work together</p>
          <h2 class="h2" id="workflow-title">Three AI employees.<br /><span>One connected business.</span></h2>
          <p class="lead">Each one hands its work to the next with the context attached — so nobody retypes, forgets or loses the thread.</p>
        </div>
        <div class="wf-track">
          <div class="wf-node" style="--c: var(--mkt)">{mark('mkt', 72)}<b>Marketing AI</b><ul><li>Attracts the right audience</li><li>Captures enquiries</li></ul></div>
          <div class="wf-link" aria-hidden="true"><span class="wf-packet">Lead + campaign context</span></div>
          <div class="wf-node" style="--c: var(--sales)">{mark('sales', 72)}<b>Sales AI</b><ul><li>Qualifies and follows up</li><li>Wins the order</li></ul></div>
          <div class="wf-link" aria-hidden="true"><span class="wf-packet">Order + delivery details</span></div>
          <div class="wf-node" style="--c: var(--ops)">{mark('ops', 72)}<b>Business Management AI</b><ul><li>Assigns work to your team</li><li>Tracks stock, money, delivery</li></ul></div>
          <div class="wf-link" aria-hidden="true"><span class="wf-packet">Daily report + approvals</span></div>
          <div class="wf-node wf-node--you"><span class="wf-you" aria-hidden="true">You</span><b>Business owner</b><ul><li>Approves what matters</li><li>Sees the whole business</li></ul></div>
        </div>
        <div class="wf-layer">
          <p><span class="logo-mark" aria-hidden="true"></span><b>Shared business context</b> — each AI employee uses only what its role needs</p>
          <ul><li>Company profile</li><li>Customers &amp; CRM</li><li>Conversations</li><li>Orders &amp; stock</li><li>Approvals</li><li>Performance</li></ul>
        </div>
        <p class="wf-note"><span class="status status--soon">Planned</span> This is how the product is designed to work — it is not live yet. <a href="#demo">Run the sample workflow ↓</a></p>
      </section>'''

# ---------------- 9. DEMO (copied from the AI Workforce page) ----------------
aw = open(os.path.join(ROOT, 'ai-workforce.html'), encoding='utf-8').read()
i = aw.index('<section class="demo section" id="demo"')
demo = '\n      <!-- 9. SAMPLE WORKFLOW (interactive) -->\n      ' + aw[i:aw.index('</section>', i) + len('</section>')]

# ---------------- 8. COMPARE ----------------
compare = '''
      <!-- 8. ONE PLATFORM VS MANY TOOLS -->
      <section class="cmp section" id="compare" aria-labelledby="compare-title">
        <div class="section-head">
          <p class="eyebrow">One platform vs many tools</p>
          <h2 class="h2" id="compare-title">Less juggling.<br /><span>More running your business.</span></h2>
        </div>
        <div class="cmp-grid">
          <div class="cmp-col cmp-old">
            <p class="cmp-label">The usual setup</p>
            <div class="cmp-stack" aria-hidden="true"><span>Social app</span><span>Email tool</span><span>Spreadsheet</span><span>CRM</span><span>Billing app</span><span>Stock register</span><span>Chat groups</span></div>
            <ul><li>Multiple disconnected tools</li><li>Separate subscriptions and logins</li><li>Information scattered everywhere</li><li>Repetitive manual work between tools</li><li>Complex integrations</li><li>Many dashboards to check</li></ul>
          </div>
          <div class="cmp-col cmp-new">
            <p class="cmp-label">With AI Workforce</p>
            <div class="cmp-trio" aria-hidden="true">
              <span style="--c: var(--mkt)"><img src="/brand/marketing-ai.svg" alt="" width="40" height="40" />Marketing AI</span>
              <span style="--c: var(--sales)"><img src="/brand/sales-ai.svg" alt="" width="40" height="40" />Sales AI</span>
              <span style="--c: var(--ops)"><img src="/brand/business-ai.svg" alt="" width="40" height="40" />Business Management AI</span>
            </div>
            <ul><li>Three specialised AI employees</li><li>36 built-in capabilities</li><li>One unified platform</li><li>Connected workflows, as designed</li><li>Shared business context, by role</li><li>One place to approve and review</li></ul>
          </div>
        </div>
        <p class="cmp-note">AI Workforce is planned for launch. It works alongside your team and the tools you rely on; we don’t publish savings claims, and pricing is announced at launch. <a href="/pricing">How plans will work</a></p>
      </section>'''

# ---------------- 10. TRUST & CONTROL ----------------
trust = '''
      <!-- 10. TRUST & CONTROL -->
      <section class="tr section" id="trust" aria-labelledby="trust-title">
        <div class="tr-visual win" aria-hidden="true">
          <div class="win-bar"><i></i><i></i><i></i><span>Approvals · 3 waiting</span></div>
          <div class="tr-card"><img src="/brand/sales-ai.svg" alt="" width="34" height="34" /><div><b>Quotation Q-0142</b><span>500 units · Voltline Power · from your price list</span></div><p><span class="mini-btn mini-btn--dark">Approve</span><span class="mini-btn">Edit</span></p></div>
          <div class="tr-card"><img src="/brand/marketing-ai.svg" alt="" width="34" height="34" /><div><b>Instagram reel · Wednesday</b><span>Brand voice ✓ · approved claims ✓</span></div><p><span class="mini-btn mini-btn--dark">Approve</span><span class="mini-btn">Edit</span></p></div>
          <div class="tr-card"><img src="/brand/business-ai.svg" alt="" width="34" height="34" /><div><b>Purchase order · aluminium sheet</b><span>Supplier: your preferred vendor</span></div><p><span class="mini-btn mini-btn--dark">Approve</span><span class="mini-btn">Edit</span></p></div>
          <p class="tr-log-title">Activity record</p>
          <ol class="tr-log"><li><b>You</b> approved the week plan · 10:02</li><li><b>Sales AI</b> scored a new lead 86/100 · 11:40</li><li><b>Business Management AI</b> assigned 5 tasks · 16:15</li></ol>
          <p class="illus">Illustrative interface — sample data.</p>
        </div>
        <div class="tr-copy">
          <p class="eyebrow">Trust &amp; control</p>
          <h2 class="h2" id="trust-title">You stay in control.<br /><span>Every step of the way.</span></h2>
          <ul class="tr-points">
            <li><b>Human approvals</b>Posts, quotations, prices, invoices and purchase orders wait for a person.</li>
            <li><b>Permissions by role</b>Each AI employee and team member sees only what their work needs.</li>
            <li><b>Activity history</b>Who did what, when, and who approved it.</li>
            <li><b>Human oversight</b>Complaints and negotiations go to people. Pause any AI employee at any time.</li>
          </ul>
          <p class="tr-status"><span class="status status--soon">Planned</span> These controls are planned for launch. <span class="status status--live">Live</span> Your waitlist data is protected today.</p>
          <a class="btn btn--dark" href="/security">How security and control will work</a>
        </div>
      </section>'''

SECTIONS = hero + problem + solution + marketing + sales + '\n      <!-- LEADS (Sales AI buyer preview) -->\n{LEADS}' + bm + together + demo + compare + trust

# ---------------- splice into index.html ----------------
p = os.path.join(ROOT, 'index.html')
s = open(p, encoding='utf-8').read()
if '<!-- HOME:START -->' not in s:  # first run: replace the old story sections (hero .. compare)
    a = s.index('      <!-- ============ HERO ============ -->')
    b = s.index('      <!-- ============ FAQ ============ -->')
    old = s[a:b]
    li = old.index('<section class="leads section" id="leads"')
    leads = '      ' + old[li:old.index('</section>', li) + len('</section>')] + '\n'
    s = s[:a] + '      <!-- HOME:START -->\n<!-- HOME:END -->\n\n' + s[b:]
else:
    a = s.index('<!-- HOME:START -->')
    old = s[a:s.index('<!-- HOME:END -->')]
    li = old.index('<section class="leads section" id="leads"')
    leads = '      ' + old[li:old.index('</section>', li) + len('</section>')] + '\n'
a = s.index('<!-- HOME:START -->') + len('<!-- HOME:START -->')
b = s.index('<!-- HOME:END -->')
s = s[:a] + SECTIONS.replace('{LEADS}', leads) + '\n      ' + s[b:]
open(p, 'w', encoding='utf-8').write(s)
print('homepage sections built')
