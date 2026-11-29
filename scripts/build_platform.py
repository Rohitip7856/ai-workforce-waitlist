# -*- coding: utf-8 -*-
"""Generate /pricing, /integrations and /security.

Honesty rules (product brief, 2026-11-29): no invented prices, limits, features or integration commitments.
Everything not yet decided says "Announced at launch", "Planned" or "Under consideration". When real details
are confirmed, edit the data blocks below (PLANS, PUBLISH_BEFORE_LAUNCH, INTEGRATIONS, CONTROLS) and re-run.

Usage: python scripts/build_platform.py .   (run after scripts/agents/build_workforce.py)
"""
import html
import os
import re
import sys

ROOT = sys.argv[1]
e = lambda s: html.escape(str(s), quote=True)  # noqa: E731
BASE = 'https://ai-workforce-waitlist-seven.vercel.app'
src = open(os.path.join(ROOT, 'ai-employees.html'), encoding='utf-8').read()
HEAD = src[: src.index('<main id="main">')].replace(' class="is-on" aria-current="page"', '')
FOOTER = src[src.index('    <footer class="footer">'):src.index('    </footer>\n') + len('    </footer>\n')]

STATUS = {'live': 'Live', 'beta': 'Beta', 'soon': 'Planned', 'consider': 'Under consideration'}


def head(title, desc, path):
    h = re.sub(r'<title>.*?</title>', f'<title>{e(title)}</title>', HEAD, flags=re.S)
    h = re.sub(r'(<meta\s+name="description"\s+content=")[^"]*(")', lambda m: m.group(1) + e(desc) + m.group(2), h, flags=re.S)
    return h.replace(f'{BASE}/ai-employees"', f'{BASE}{path}"')


def status(k):
    return f'<span class="status status--{k}">{STATUS[k]}</span>'


def legend(keys=('live', 'beta', 'soon'), note=''):
    desc = {'live': 'available now', 'beta': 'early access, may change', 'soon': 'being built for launch',
            'consider': 'being evaluated, not committed'}
    items = ''.join(f'<span>{status(k)}{desc[k]}</span>' for k in keys)
    return f'<p class="maturity"><span class="maturity-key">Status key</span>{items}{f"<b>{e(note)}</b>" if note else ""}</p>'


def hero(eyebrow, title, sub, lead):
    return f'''
      <section class="agents-hero">
        <p class="eyebrow">{e(eyebrow)}</p>
        <h1>{e(title)}<br /><span>{e(sub)}</span></h1>
        <p class="lead">{e(lead)}</p>'''


def final(title, sub, line):
    return f'''
      <section class="final" aria-labelledby="final-title">
        <div class="final-inner">
          <span class="final-mark" aria-hidden="true"><span class="logo-mark"></span></span>
          <h2 class="final-title" id="final-title">{e(title)}<br /><span>{e(sub)}</span></h2>
          <p class="final-sub">{e(line)}</p>
          <a class="btn final-btn" href="/#join">Join the waitlist <span aria-hidden="true">→</span></a>
        </div>
      </section>'''


def page(path, title, desc, body, script='/src/agent-page.js'):
    out = head(title, desc, '/' + path) + f'''<main id="main" class="plat-page">{body}
    </main>

{FOOTER}
    <script type="module" src="{script}"></script>
  </body>
</html>
'''
    open(os.path.join(ROOT, path + '.html'), 'w', encoding='utf-8').write(out)


# ================= PRICING =================
CAPS = {
    'marketing': ['Marketing Strategy', 'Social Media Management', 'Content Creation', 'Creative & Design', 'SEO', 'Advertising & PPC',
                  'Lead Generation', 'Email Marketing', 'WhatsApp Marketing', 'Market & Competitor Intelligence', 'Brand Management',
                  'Marketing Analytics'],
    'sales': ['CRM Management', 'Lead Qualification', 'Prospecting', 'Sales Outreach', 'Follow-Ups', 'Proposals & Quotations',
              'Negotiation Assistance', 'Meetings & Appointments', 'Sales Forecasting', 'Sales Assistance', 'Order Management',
              'Customer Retention'],
    'business-management': ['Task & Workflow Management', 'Project Management', 'Inventory Management', 'Procurement & Purchasing',
                            'Supplier & Vendor Management', 'Finance Management', 'Invoice & Payment Management',
                            'HR & Workforce Management', 'Customer Support', 'Document & Knowledge Management',
                            'Business Intelligence', 'Automation & Integrations'],
}
# price/limits stay None until confirmed -> shown as "Announced at launch" / "Published with pricing".
PLANS = [
    {'key': 'marketing', 'name': 'Marketing AI', 'var': 'mkt', 'mark': 'marketing-ai', 'for': 'Your complete marketing department',
     'caps': CAPS['marketing'], 'price': None, 'limits': None},
    {'key': 'sales', 'name': 'Sales AI', 'var': 'sales', 'mark': 'sales-ai', 'for': 'Your complete sales department',
     'caps': CAPS['sales'], 'price': None, 'limits': None},
    {'key': 'business-management', 'name': 'Business Management AI', 'var': 'ops', 'mark': 'business-ai',
     'for': 'Your complete business management department', 'caps': CAPS['business-management'], 'price': None, 'limits': None},
]
PUBLISH_BEFORE_LAUNCH = [
    'The price of each AI employee and of All-in-One',
    'Usage limits — for example contacts, messages, team members and connected accounts',
    'Which integrations each plan includes',
    'Setup, onboarding and support included',
    'Billing terms: monthly or yearly, cancellation and refunds',
    'Founder pricing for the first 100 businesses on the waitlist',
]
PRICING_FAQ = [
    ('Does it cost anything to join the waitlist?', 'No. Joining the waitlist is free, and we don’t ask for any payment details.'),
    ('Can I buy a single capability, like SEO or invoicing?', 'No. Capabilities are built into the AI employees. You choose an AI employee — with all 12 of its capabilities — or All-in-One with all three.'),
    ('When will prices be published?', 'Before launch. People on the waitlist hear first, and nobody is asked to pay before plans, limits and terms are published.'),
    ('What is founder pricing?', 'The first 100 businesses on the waitlist get lifetime founder pricing and free setup. Founder prices will be shown next to the regular prices when they are published.'),
]


def check(text):
    return f'<li>{e(text)}</li>'


def plan_card(p):
    caps = ''.join(f'<li>{e(c)}</li>' for c in p['caps'])
    return f'''
          <article class="pc" style="--c: var(--{p['var']})">
            <div class="pc-top">
              <img class="mark pc-char" src="/brand/{p['mark']}.svg" alt="" width="112" height="112" />
              <p class="pc-kicker">One AI employee</p>
              <h3>{e(p['name'])}</h3>
              <p class="pc-for">{e(p['for'])}</p>
            </div>
            <div class="pc-price"><b>{e(p['price']) if p['price'] else 'Price at launch'}</b><span>Founder pricing for the first 100 businesses</span></div>
            <ul class="pc-list">
              {check(f"All 12 {p['name']} capabilities")}
              {check('Shared business context for its department')}
              {check('Your approval on sensitive actions')}
              <li class="pc-tbd">Usage limits — {e(p['limits']) if p['limits'] else 'published with pricing'}</li>
              <li class="pc-tbd">Integrations — published with pricing</li>
            </ul>
            <details class="pc-caps"><summary>See the 12 capabilities</summary><ul>{caps}</ul></details>
            <div class="pc-cta"><a class="btn btn--dark" href="/#join">Join the waitlist</a><a class="pc-link" href="/ai-employees#{p['key']}">How {e(p['name'])} works →</a></div>
          </article>'''


all_in_one = f'''
        <article class="pc-all">
          <div class="pc-all-copy">
            <p class="pc-kicker">All three AI employees</p>
            <h3>All-in-One</h3>
            <p class="pc-for">Marketing AI, Sales AI and Business Management AI working as one connected business — leads, orders and tasks move between them with the context attached.</p>
            <ul class="pc-list pc-list--two">
              {check('All 36 capabilities')}
              {check('Handoffs between all three AI employees')}
              {check('One shared business context, by role')}
              {check('One place to approve and review')}
              <li class="pc-tbd">Usage limits — published with pricing</li>
              <li class="pc-tbd">Integrations — published with pricing</li>
            </ul>
          </div>
          <div class="pc-all-side">
            <div class="pc-trio" aria-hidden="true"><img class="mark" src="/brand/marketing-ai.svg" alt="" width="84" height="84" /><img class="mark" src="/brand/sales-ai.svg" alt="" width="100" height="100" /><img class="mark" src="/brand/business-ai.svg" alt="" width="84" height="84" /></div>
            <div class="pc-price pc-price--dark"><b>Price at launch</b><span>Founder pricing for the first 100 businesses</span></div>
            <a class="btn btn--light" href="/#join">Join the waitlist</a>
          </div>
        </article>'''

ROWS = [('Marketing AI — 12 capabilities', 'yes', '', '', 'yes'), ('Sales AI — 12 capabilities', '', 'yes', '', 'yes'),
        ('Business Management AI — 12 capabilities', '', '', 'yes', 'yes'),
        ('Handoffs between AI employees', '', '', '', 'yes'), ('Shared context across departments', '', '', '', 'yes'),
        ('Approvals and activity record', 'yes', 'yes', 'yes', 'yes'),
        ('Usage limits', 'tbd', 'tbd', 'tbd', 'tbd'), ('Price', 'tbd', 'tbd', 'tbd', 'tbd')]
cell = {'yes': '<td class="y">✓</td>', '': '<td class="n">—</td>', 'tbd': '<td class="t">At launch</td>'}
table = ''.join(f'<tr><th scope="row">{e(r[0])}</th>{"".join(cell[c] for c in r[1:])}</tr>' for r in ROWS)

page('pricing', 'Pricing — Veltrix', 'How Veltrix will be packaged: one AI employee with 12 built-in capabilities, or All-in-One with all 36. Prices are announced at launch.',
     hero('Pricing', 'Hire one AI employee,', 'or the whole team.',
          'Every AI employee comes with all 12 of its capabilities built in — you never buy capabilities one by one. Prices are announced at launch; joining the waitlist is free.') + f'''
        {legend(note='Today, every plan is Planned — nothing is on sale yet.')}
      </section>

      <section class="section plat-section" aria-labelledby="plans-title">
        <h2 class="sr-only" id="plans-title">Plans</h2>
        <div class="pc-grid">{''.join(plan_card(p) for p in PLANS)}
        </div>{all_in_one}
      </section>

      <section class="section plat-section" aria-labelledby="cmp-title">
        <div class="section-head">
          <p class="eyebrow">Compare plans</p>
          <h2 class="h2" id="cmp-title">What’s in each plan</h2>
        </div>
        <div class="table-wrap">
          <table class="pc-table">
            <thead><tr><th scope="col"><span class="sr-only">Feature</span></th><th scope="col">Marketing AI</th><th scope="col">Sales AI</th><th scope="col">Business Management AI</th><th scope="col" class="pc-hl">All-in-One</th></tr></thead>
            <tbody>{table}</tbody>
          </table>
        </div>
      </section>

      <section class="section plat-section pc-bottom" aria-labelledby="publish-title">
        <div>
          <p class="eyebrow">Transparent by default</p>
          <h2 class="h2" id="publish-title">What we’ll publish<br /><span>before anyone pays.</span></h2>
          <ul class="plat-checklist">{''.join(f'<li>{e(x)}</li>' for x in PUBLISH_BEFORE_LAUNCH)}</ul>
        </div>
        <div class="faq-list">
          <p class="eyebrow">Pricing questions</p>
          {''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in PRICING_FAQ)}
        </div>
      </section>
''' + final('Be first to see the prices.', 'Join the waitlist.', 'We’ll email you when plans and prices are published.'))

# ================= INTEGRATIONS =================
# who: m = Marketing AI, s = Sales AI, o = Business Management AI
INTEGRATIONS = [
    ('Built in — nothing to connect', [
        ('CRM', 'mso', 'live-plan', 'Every lead, call, quote and order is kept in Veltrix’s own CRM, shared by all three AI employees.'),
    ]),
    ('Planned for launch', [
        ('WhatsApp', 'ms', 'soon', 'Broadcasts to opted-in contacts, enquiry replies and sales follow-ups.'),
        ('Email', 'mso', 'soon', 'Campaigns, enquiry replies, quotations and reminders from your own address.'),
        ('Social media accounts', 'm', 'soon', 'Publishing approved posts and reading comments through each platform’s official API.'),
        ('Google Business Profile', 'm', 'soon', 'Posts, reviews and enquiries from your Google listing.'),
        ('Calendar', 'so', 'soon', 'Booking meetings and appointments, and scheduling team work.'),
        ('Telephony', 's', 'soon', 'Calls within your contact hours, with notes saved to the CRM.'),
        ('ERP', 'o', 'soon', 'Reading orders, stock and production data you already keep in an ERP.'),
    ]),
    ('Under consideration — tell us what you use', [
        ('Accounting software', 'o', 'consider', 'For example Tally or Zoho Books — invoices, payments and ledgers.'),
        ('B2B marketplaces', 's', 'consider', 'For example IndiaMART or TradeIndia — importing buyer enquiries.'),
        ('Spreadsheets', 'mso', 'consider', 'Importing existing customer, product and stock lists from Excel or Google Sheets.'),
        ('LinkedIn', 'ms', 'consider', 'Company page posts and professional outreach.'),
    ]),
]
WHO = {'m': ('Marketing AI', 'mkt'), 's': ('Sales AI', 'sales'), 'o': ('Business Management AI', 'ops')}


def int_card(name, who, st, what):
    tags = ''.join(f'<span style="--c: var(--{WHO[w][1]})"><i></i>{WHO[w][0]}</span>' for w in who)
    badge = f'<span class="status status--soon">Planned · built in</span>' if st == 'live-plan' else status(st)
    return f'''
            <li class="int-card"><div class="int-top"><h3>{e(name)}</h3>{badge}</div><p>{e(what)}</p><div class="int-who">{tags}</div></li>'''


groups = ''.join(f'''
        <section class="plat-group" aria-label="{e(g)}">
          <h2 class="plat-group-title">{e(g)}</h2>
          <ul class="int-grid">{''.join(int_card(*i) for i in items)}
          </ul>
        </section>''' for g, items in INTEGRATIONS)

page('integrations', 'Integrations — Veltrix', 'Which tools Veltrix plans to connect at launch, which are built in, and which are still under consideration.',
     hero('Integrations', 'Works with the tools', 'you already use.',
          'Here’s what we plan to connect at launch and what we’re still evaluating. Nothing is connected yet — every integration on this page is Planned or Under consideration.') + f'''
        {legend(('live', 'beta', 'soon', 'consider'))}
      </section>

      <div class="section plat-section">{groups}
        <aside class="plat-callout">
          <div><b>Which tools matter most to you?</b><span>Your business profile asks which tools you use today. It shapes which integrations we build first.</span></div>
          <a class="btn btn--dark" href="/profile">Fill in your business profile</a>
        </aside>
        <p class="plat-note">Specific providers and versions are confirmed before launch. Each integration depends on the provider’s official API and terms. Which plans include which integrations will be published with <a href="/pricing">pricing</a>.</p>
      </div>
''' + final('Tell us what to connect first.', 'Join the waitlist.', 'Early members help decide the integration order.'))

# ================= SECURITY & CONTROL =================
CONTROLS = [
    ('Approvals for sensitive actions', 'A person decides before anything sensitive happens.', [
        'Publishing posts and campaigns', 'Sending quotations and changing prices or discounts', 'Raising invoices and recording payments',
        'Purchase orders to suppliers', 'You choose which routine messages may go out automatically']),
    ('Permissions', 'Each AI employee — and each person in your team — sees only what their work needs.', [
        'Marketing AI: brand, products, campaigns and the leads it brings in', 'Sales AI: the CRM, quotations and follow-ups',
        'Business Management AI: orders, tasks, stock, suppliers and invoices', 'You decide which team members can view and approve what']),
    ('Audit history', 'A record of every action, kept for you to review.', [
        'What was done, and when', 'Which AI employee or person did it', 'Who approved it', 'The context it used — for example the lead or order']),
    ('Human oversight', 'People stay in charge of judgement calls.', [
        'Complaints, negotiations and anything sensitive go to you or your team', 'Pause an AI employee at any time',
        'Contact only within the hours and channels you allow', 'Opt-outs respected; no invented contact details or buying signals']),
]
LIVE_TODAY = [
    'Waitlist and business-profile data is stored with Supabase on servers in Mumbai, India.',
    'Database tables are locked with row-level security. Visitors can only use specific functions, which never return anyone else’s data.',
    'A business profile can only be saved with a private token issued when you join — not with your public invite code.',
    'The website is hosted on Vercel and uses no advertising or tracking cookies.',
]

pillars = ''.join(f'''
          <article class="ctrl">
            <div class="int-top"><h3>{e(t)}</h3>{status('soon')}</div>
            <p class="ctrl-sub">{e(sub)}</p>
            <ul>{''.join(f'<li>{e(x)}</li>' for x in items)}</ul>
          </article>''' for t, sub, items in CONTROLS)

page('security', 'Security and control — Veltrix', 'How Veltrix is designed to keep you in control: approvals, permissions, audit history and human oversight — and how your waitlist data is protected today.',
     hero('Security and control', 'You stay in control', 'of what your AI employees do.',
          'Veltrix is being designed so sensitive actions wait for a person, every action is recorded, and each AI employee sees only what its work needs. These controls are planned for launch — here is how they are meant to work.') + f'''
        {legend(note='Controls for the product are Planned. Protection of your waitlist data is Live today.')}
      </section>

      <section class="section plat-section" aria-labelledby="ctrl-title">
        <div class="section-head">
          <p class="eyebrow">Planned for launch</p>
          <h2 class="h2" id="ctrl-title">Four controls<br /><span>built into every AI employee.</span></h2>
        </div>
        <div class="ctrl-grid">{pillars}
        </div>
        <p class="plat-note">See approvals and the activity record in action in the <a href="/ai-employees#demo">sample workflow</a> — a template-based demonstration, not the live product.</p>
      </section>

      <section class="section plat-section" aria-labelledby="live-title">
        <div class="plat-live">
          <div class="int-top"><h2 id="live-title">Protecting your data today</h2>{status('live')}</div>
          <ul>{''.join(f'<li>{e(x)}</li>' for x in LIVE_TODAY)}</ul>
          <p class="plat-note">Read the full <a href="/privacy">privacy policy</a>.</p>
        </div>
      </section>
''' + final('Control first.', 'Automation second.', 'Join the waitlist for early access.'))
print('pricing, integrations, security written')
