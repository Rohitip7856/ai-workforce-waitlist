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
src = open(os.path.join(ROOT, 'ai-workforce.html'), encoding='utf-8').read()
HEAD = src[: src.index('<main id="main">')].replace(' class="is-on" aria-current="page"', '')
FOOTER = src[src.index('    <footer class="footer">'):src.index('    </footer>\n') + len('    </footer>\n')]

STATUS = {'live': 'Live', 'beta': 'Beta', 'soon': 'Planned', 'consider': 'Under consideration'}


def head(title, desc, path):
    h = re.sub(r'<title>.*?</title>', f'<title>{e(title)}</title>', HEAD, flags=re.S)
    h = re.sub(r'(<meta\s+name="description"\s+content=")[^"]*(")', lambda m: m.group(1) + e(desc) + m.group(2), h, flags=re.S)
    return h.replace(f'{BASE}/ai-workforce"', f'{BASE}{path}"')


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
    {'key': 'business-management', 'name': 'Business Management AI', 'var': 'ops', 'mark': 'business-ai', 'for': 'Your complete business management department',
     'caps': CAPS['business-management'], 'price': None, 'limits': None},
]
PUBLISH_BEFORE_LAUNCH = [
    'The price of each AI employee and of All-in-One',
    'Usage limits — for example contacts, messages, team members and connected accounts',
    'Which integrations each plan includes',
    'Setup, onboarding and support included',
    'Billing terms: monthly or yearly, cancellation and refunds',
    'Founder pricing for the first 100 businesses on the waitlist',
]


def plan_card(p):
    caps = ''.join(f'<li>{e(c)}</li>' for c in p['caps'])
    return f'''
          <article class="plan" style="--c: var(--{p['var']})">
            <img class="mark plan-mark" src="/brand/{p['mark']}.svg" alt="" width="52" height="52" />
            <p class="plan-kicker"><i></i>One AI employee</p>
            <h3>{e(p['name'])}</h3>
            <p class="plan-for">{e(p['for'])}</p>
            <p class="plan-price">{e(p['price']) if p['price'] else 'Price announced at launch'}</p>
            <dl class="plan-facts">
              <div><dt>Built-in capabilities</dt><dd>All 12</dd></div>
              <div><dt>Usage limits</dt><dd>{e(p['limits']) if p['limits'] else 'Published with pricing'}</dd></div>
              <div><dt>Integrations</dt><dd><a href="/integrations">See integrations</a></dd></div>
              <div><dt>Status</dt><dd>{status('soon')}</dd></div>
            </dl>
            <details class="plan-caps"><summary>The 12 capabilities</summary><ul>{caps}</ul></details>
            <a class="btn btn--ghost" href="/ai-workforce#{p['key']}">How {e(p['name'])} works</a>
          </article>'''


all_in_one = f'''
          <article class="plan plan--all">
            <div class="plan-trio"><img class="mark" src="/brand/marketing-ai.svg" alt="" width="40" height="40" /><img class="mark" src="/brand/sales-ai.svg" alt="" width="40" height="40" /><img class="mark" src="/brand/business-ai.svg" alt="" width="40" height="40" /></div>
            <p class="plan-kicker"><i></i>All three AI employees</p>
            <h3>All-in-One</h3>
            <p class="plan-for">Marketing AI, Sales AI and Business Management AI working as one connected business</p>
            <p class="plan-price">Price announced at launch</p>
            <dl class="plan-facts">
              <div><dt>Built-in capabilities</dt><dd>All 36</dd></div>
              <div><dt>Shared business context</dt><dd>Across all three departments</dd></div>
              <div><dt>Handoffs</dt><dd>Leads and campaign context → Sales AI → orders and tasks → Business Management AI</dd></div>
              <div><dt>Usage limits</dt><dd>Published with pricing</dd></div>
              <div><dt>Status</dt><dd>{status('soon')}</dd></div>
            </dl>
            <a class="btn btn--dark" href="/#join">Join the waitlist</a>
          </article>'''

page('pricing', 'Pricing — AI Workforce', 'How AI Workforce will be packaged: one AI employee with 12 built-in capabilities, or All-in-One with all 36. Prices are announced at launch.',
     hero('Pricing', 'Choose one AI employee,', 'or all three together.',
          'Each AI employee comes with all 12 of its capabilities built in — you never buy capabilities one by one. Prices and limits will be published before launch; we won’t show numbers until they’re final.') + f'''
        {legend(note='Today, every plan is Planned — nothing is on sale yet.')}
      </section>

      <section class="section plat-section" aria-labelledby="plans-title">
        <h2 class="sr-only" id="plans-title">Plans</h2>
        <div class="plans">{''.join(plan_card(p) for p in PLANS)}{all_in_one}
        </div>
        <p class="plat-note">Capabilities are not sold separately. Each one is part of an AI employee.</p>
      </section>

      <section class="section plat-section" aria-labelledby="publish-title">
        <div class="section-head">
          <p class="eyebrow">Transparent by default</p>
          <h2 class="h2" id="publish-title">What we’ll publish<br /><span>before anyone pays.</span></h2>
        </div>
        <ul class="plat-checklist">{''.join(f'<li>{e(x)}</li>' for x in PUBLISH_BEFORE_LAUNCH)}</ul>
        <p class="plat-note">The first 100 businesses on the waitlist get lifetime founder pricing and free setup. Founder prices will be shown next to the regular prices when they are published.</p>
      </section>
''' + final('Be first to see the prices.', 'Join the waitlist.', 'We’ll email you when plans and prices are published.'))

# ================= INTEGRATIONS =================
# who: m = Marketing AI, s = Sales AI, o = Business Management AI
INTEGRATIONS = [
    ('Built in — nothing to connect', [
        ('CRM', 'mso', 'live-plan', 'Every lead, call, quote and order is kept in AI Workforce’s own CRM, shared by all three AI employees.'),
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

page('integrations', 'Integrations — AI Workforce', 'Which tools AI Workforce plans to connect at launch, which are built in, and which are still under consideration.',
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

page('security', 'Security and control — AI Workforce', 'How AI Workforce is designed to keep you in control: approvals, permissions, audit history and human oversight — and how your waitlist data is protected today.',
     hero('Security and control', 'You stay in control', 'of what your AI employees do.',
          'AI Workforce is being designed so sensitive actions wait for a person, every action is recorded, and each AI employee sees only what its work needs. These controls are planned for launch — here is how they are meant to work.') + f'''
        {legend(note='Controls for the product are Planned. Protection of your waitlist data is Live today.')}
      </section>

      <section class="section plat-section" aria-labelledby="ctrl-title">
        <div class="section-head">
          <p class="eyebrow">Planned for launch</p>
          <h2 class="h2" id="ctrl-title">Four controls<br /><span>built into every AI employee.</span></h2>
        </div>
        <div class="ctrl-grid">{pillars}
        </div>
        <p class="plat-note">See approvals and the activity record in action in the <a href="/ai-workforce#demo">sample workflow</a> — a template-based demonstration, not the live product.</p>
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
