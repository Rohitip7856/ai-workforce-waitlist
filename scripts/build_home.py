# -*- coding: utf-8 -*-
"""Build the homepage story sections (hero -> trust) into index.html.

The sections live between <!-- HOME:START --> and <!-- HOME:END -->. Everything outside the markers
(head, nav, FAQ, final CTA, footer, search menu) is edited in index.html directly.
The sample-workflow demo markup is copied from ai-employees.html, so run build_workforce.py first.

Usage: python scripts/build_home.py .
"""
import html
import os
import re
import sys

ROOT = sys.argv[1]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
e = lambda s: html.escape(str(s), quote=True)  # noqa: E731
slug = lambda s: re.sub(r'[^a-z0-9]+', '-', s.lower().replace('&', ' ')).strip('-')  # noqa: E731
MARK = {'mkt': '/brand/marketing-ai.svg', 'sales': '/brand/sales-ai.svg', 'ops': '/brand/business-ai.svg'}


def mark(k, size, cls=''):
    return f'<img class="mark {cls}" src="{MARK[k]}" alt="" width="{size}" height="{size}" decoding="async" />'


def caps(names):
    return ''.join(f'<a href="/ai-employees/{slug(n)}">{e(n)}</a>' for n in names)


def label(text='Illustrative interface — sample data, not a live product screen.'):
    return f'<p class="illus">{e(text)}</p>'


WIN = '<div class="win-bar"><i></i><i></i><i></i><span>{}</span></div>'

# ---------------- 1. HERO ----------------
hero = f'''
      <!-- 1. HERO -->
      <section class="hx" id="top" aria-labelledby="hero-title">
        <div class="hx-copy">
          <p class="eyebrow"><span class="live-dot" aria-hidden="true"></span>Early access for founding members: spring 2027</p>
          <h1 class="hx-title" id="hero-title">Stop doing everything yourself. <span class="hx-grad">Meet your AI team.</span></h1>
          <p class="hx-sub">Three AI employees — Marketing, Sales and Business Management — working together on one platform. Built for growing businesses of every kind, because every business needs customers, sales and smooth operations.</p>
          <div class="signup signup--hero" data-signup></div>
          <p class="founder-line">
            <span class="founder-badge">Founding 100</span>
            Lifetime founder pricing and free setup<span data-founder-left> for the first 100 businesses</span>
          </p>
          <a class="hx-secondary" href="#workflow">See how the three work together <span aria-hidden="true">↓</span></a>
        </div>
        <div class="hx-stage" role="img" aria-label="Illustration: Marketing AI, Sales AI and Business Management AI reporting into one Veltrix control centre">
          <div class="hx-photo">
            <img class="hx-team" src="/img/ai/team.webp" alt="Marketing AI, Sales AI and Business Management AI standing together" width="1600" height="1195" decoding="async" fetchpriority="high" />
            <span class="hx-chip hx-chip--mkt" style="--c: var(--mkt)">Marketing AI · 5 posts drafted</span>
            <span class="hx-chip hx-chip--sales" style="--c: var(--sales)">Sales AI · lead scored 86</span>
            <span class="hx-chip hx-chip--ops" style="--c: var(--ops)">Business Management AI · 5 tasks assigned</span>
          </div>
          <div class="hx-console win">
            {WIN.format('Veltrix · Today')}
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


# ---------------- 2b. EVERY KIND OF BUSINESS ----------------
INDUSTRIES = [
    ('manufacturing', 'Manufacturing', 'Posts product catalogues and spec sheets where your buyers look.',
     'Answers bulk enquiries and drafts quotations for your approval.', 'Turns each order into production, stock and dispatch tasks.'),
    ('retail', 'Retail & stores', 'Announces new stock and offers on Instagram and WhatsApp.',
     'Replies to product questions and follows up on enquiries.', 'Watches stock levels and drafts reorders before you run out.'),
    ('trading', 'Trading & distribution', 'Keeps dealers and retailers updated on new products and schemes.',
     'Tracks dealer orders, payments due and reorder dates.', 'Coordinates suppliers, purchase orders and dispatch.'),
    ('clinics', 'Clinics & healthcare', 'Shares health tips and appointment availability with your community.',
     'Answers enquiries and books appointments into your calendar.', 'Sends reminders and keeps staff schedules and supplies in order.'),
    ('education', 'Education & coaching', 'Promotes new batches and shares student success stories.',
     'Follows up on admission enquiries and schedules demo classes.', 'Tracks fees, timetables and teacher schedules.'),
    ('realestate', 'Real estate', 'Publishes listings and site-visit offers across your channels.',
     'Qualifies buyers by budget and location and books site visits.', 'Tracks documents, payments and handover tasks.'),
    ('food', 'Restaurants & food', 'Posts daily specials and offers, and replies to reviews.',
     'Handles catering and bulk-order enquiries with quotes.', 'Keeps ingredients stocked and staff shifts planned.'),
    ('services', 'Agencies & services', 'Shares case studies and expertise to attract new clients.',
     'Qualifies leads, sends proposals and follows up.', 'Turns signed work into projects, tasks and invoices.'),
]
ind_tabs = ''.join(f'<button type="button" role="tab" id="ind-tab-{k}" aria-controls="ind-panel" aria-selected="{str(i == 0).lower()}" data-ind="{k}">{e(n)}</button>'
                   for i, (k, n, *_) in enumerate(INDUSTRIES))
ind_data = ''.join(f'<template data-ind-panel="{k}"><li style="--c: var(--mkt)"><img src="/brand/marketing-ai.svg" alt="" width="40" height="40" /><div><b>Marketing AI</b><span>{e(m)}</span></div></li>'
                   f'<li style="--c: var(--sales)"><img src="/brand/sales-ai.svg" alt="" width="40" height="40" /><div><b>Sales AI</b><span>{e(sl)}</span></div></li>'
                   f'<li style="--c: var(--ops)"><img src="/brand/business-ai.svg" alt="" width="40" height="40" /><div><b>Business Management AI</b><span>{e(o)}</span></div></li></template>'
                   for k, n, m, sl, o in INDUSTRIES)
first = INDUSTRIES[0]
industries = f'''
      <!-- 2b. EVERY KIND OF BUSINESS -->
      <section class="in section" id="industries" aria-labelledby="in-title">
        <div class="section-head">
          <p class="eyebrow">Built for every kind of business</p>
          <h2 class="h2" id="in-title">Whatever you sell,<br /><span>you need these three.</span></h2>
          <p class="lead">Every business — a factory, a clinic, a shop or an agency — needs to find customers, win sales and run smoothly. That is why Veltrix gives you one AI employee for each.</p>
        </div>
        <div class="in-tabs" role="tablist" aria-label="Choose your industry">{ind_tabs}</div>
        <ul class="in-panel" id="ind-panel" role="tabpanel" aria-labelledby="ind-tab-{first[0]}" data-ind-out>
          <li style="--c: var(--mkt)"><img src="/brand/marketing-ai.svg" alt="" width="40" height="40" /><div><b>Marketing AI</b><span>{e(first[2])}</span></div></li>
          <li style="--c: var(--sales)"><img src="/brand/sales-ai.svg" alt="" width="40" height="40" /><div><b>Sales AI</b><span>{e(first[3])}</span></div></li>
          <li style="--c: var(--ops)"><img src="/brand/business-ai.svg" alt="" width="40" height="40" /><div><b>Business Management AI</b><span>{e(first[4])}</span></div></li>
        </ul>
        {ind_data}
        <p class="in-note">Examples of how your AI employees could work in each industry — not customer stories.</p>
      </section>'''

# ---------------- 3. SOLUTION: MEET THE THREE (character cards in their own scenes) ----------------
SCENES = {
    'mkt': '<i class="sc-window"></i><i class="sc-board"><b></b><b></b><b></b><b></b><b></b><b></b></i><i class="sc-plant"></i>',
    'sales': '<i class="sc-kanban"><b></b><b></b><b></b></i><i class="sc-desk"><b></b></i><i class="sc-lamp"></i>',
    'ops': '<i class="sc-shelves"></i><i class="sc-frame"><svg viewBox="0 0 60 40"><path d="M6 32 L20 22 L30 27 L52 8" /></svg></i><i class="sc-boxes"><b></b><b></b><b></b></i>',
}
PHOTO = {'mkt': 'marketing-ai-scene', 'sales': 'sales-ai-scene', 'ops': 'business-ai-scene'}
PUNCH = {'mkt': 'Never wonder what to post again.', 'sales': 'Every enquiry answered. Every follow-up on time.', 'ops': 'Orders in. Work assigned. You informed.'}
PLACE = {'mkt': 'marketing studio', 'sales': 'sales office', 'ops': 'operations office'}
EMPS = [
    ('mkt', '01', 'Marketing AI', 'marketing', 'Your marketing department',
     'Plans the month, creates posts, reels, blogs and ads in your brand’s voice, runs your channels and brings in enquiries — then hands every one to Sales AI.'),
    ('sales', '02', 'Sales AI', 'sales', 'Your sales team',
     'Replies to enquiries, qualifies and scores leads, follows up within your rules, drafts quotations for your approval and turns opportunities into orders.'),
    ('ops', '03', 'Business Management AI', 'business-management', 'Your operations manager',
     'Turns orders into tasks for your team, keeps stock, purchases, invoices and payments in view, answers routine questions and reports back every evening.'),
]
emp_cards = ''.join(f'''
          <article class="ex-card" style="--c: var(--{k})">
            <div class="ex-photo"><img src="/img/ai/{PHOTO[k]}.webp" alt="{e(name)} — 3D character in its {e(PLACE[k])}" width="840" height="1125" loading="lazy" decoding="async" /></div>
            <div class="ex-body">
              <p class="ex-num">AI Employee {n} · {e(role)}</p>
              <h3>{e(name)}</h3>
              <p class="ex-punch">{e(PUNCH[k])}</p>
              <p class="ex-desc">{e(desc)}</p>
              <div class="ex-foot"><span><b>12</b> capabilities built in</span><a href="#{anchor}">See {e(name)} at work <span aria-hidden="true">→</span></a></div>
            </div>
          </article>''' for k, n, name, anchor, role, desc in EMPS)
solution = f'''
      <!-- 3. SOLUTION -->
      <section class="dk ex ex--dark" id="employees" aria-labelledby="employees-title">
        <div class="section-head">
          <p class="eyebrow">The solution</p>
          <h2 class="h2" id="employees-title">The right AI employee<br /><span>for every part of your business.</span></h2>
          <p class="lead">Every business needs marketing, sales and someone keeping it all running. Veltrix gives you one AI employee for each — built for real business roles, with 12 capabilities each, all sharing one view of your business.</p>
        </div>
        <div class="ex-grid">{emp_cards}
        </div>
        <p class="ex-note"><a class="btn btn--dark" href="#join">Get early access</a><a class="btn btn--ghost" href="/ai-employees">See all 36 capabilities</a></p>
      </section>'''

# ---------------- 3b. WORKSPACE (laptop) ----------------
ws_emps = ''.join(f'<div class="lt-emp" style="--c: var(--{k})"><b>{e(n)}</b><small>{e(r)}</small>{mark(k, 74)}</div>'
                  for k, n, r in [('mkt', 'Marketing AI', 'Marketing'), ('sales', 'Sales AI', 'Sales'), ('ops', 'Business Management AI', 'Operations')])
workspace = f'''
      <!-- 3b. WORKSPACE -->
      <section class="dk ws" id="workspace" aria-labelledby="ws-title">
        <div class="ws-copy">
          <p class="eyebrow">Your workspace</p>
          <h2 class="h2" id="ws-title">One workspace.<br /><span>Your whole AI team.</span></h2>
          <p class="lead">Everything your three AI employees do lives in one place — the plan, the leads, the orders and the approvals. Ask for something in plain words and the right AI employee picks it up.</p>
          <div class="ws-points">
            <div><b>Your business profile <span class="status status--live">Live</span></b><p>Tell Veltrix about your business once. Every AI employee starts from the same brief. <a href="/profile">Fill it in now →</a></p></div>
            <div><b>Bring your team in <span class="status status--soon">Planned</span></b><p>Invite your people and decide who can see, approve and assign what.</p></div>
          </div>
        </div>
        <figure class="ws-photo">
          <img class="ws-img" src="/img/ai/workspace-laptop.webp" alt="A laptop showing the Veltrix Workspace with Marketing AI, Sales AI and Business Management AI" width="1600" height="893" decoding="async" loading="lazy" />
          <figcaption class="illus">Illustrative interface — sample data.</figcaption>
        </figure>
      </section>'''

# ---------------- 7b. THEY LEARN YOUR BUSINESS ----------------
IC = {
    'web': '<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.5 2.6 2.5 14.4 0 17M12 3.5c-2.5 2.6-2.5 14.4 0 17"/>',
    'doc': '<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4M10 12h5M10 16h5"/>',
    'sheet': '<rect x="4" y="4" width="16" height="16" rx="2.5"/><path d="M4 10h16M4 15h16M10 4v16"/>',
    'crm': '<circle cx="12" cy="9" r="3.5"/><path d="M5 20a7 7 0 0 1 14 0"/>',
    'brand': '<path d="M12 3l2.6 5.6 6 .7-4.5 4.1 1.2 6L12 16.4 6.7 19.4l1.2-6L3.4 9.3l6-.7z"/>',
    'chat': '<path d="M5 18.5 6 15a7.5 7.5 0 1 1 3 3z"/><path d="M9 11h6M9 14h3"/>',
    'book': '<path d="M5 4.5h9a3 3 0 0 1 3 3V20H8a3 3 0 0 1-3-3z"/><path d="M17 7.5h2V20h-2M8 9h6"/>',
    'mail': '<rect x="3" y="5" width="18" height="14" rx="3"/><path d="m4 7 8 6 8-6"/>',
    'cal': '<rect x="3.5" y="5" width="17" height="15" rx="3"/><path d="M3.5 10h17M8 3v4M16 3v4"/>',
    'social': '<circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="18" cy="18" r="2.5"/><path d="m8.2 10.8 7.6-3.6M8.2 13.2l7.6 3.6"/>',
    'store': '<path d="M4 10h16l-1.5-5h-13z"/><path d="M5 10v9h14v-9M10 19v-5h4v5"/>',
    'phone': '<path d="M6.5 3.5h3l1.5 4-2 1.5a11 11 0 0 0 5 5l1.5-2 4 1.5v3a2 2 0 0 1-2 2A16 16 0 0 1 4.5 5.5a2 2 0 0 1 2-2z"/>',
    'erp': '<path d="m12 3 8 4.5v9L12 21l-8-4.5v-9z"/><path d="m4 7.5 8 4.5 8-4.5M12 12v9"/>',
    'ledger': '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 11h8M8 15h5"/>',
}


def ico(k):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true">{IC[k]}</svg>'


SRC = {
    'top': [('web', 'Your website', 'Products, about page, contact')],
    'left': [('doc', 'Product catalogue', 'PDF · specifications'), ('sheet', 'Price list', 'Spreadsheet · your rates'), ('crm', 'Customer list', 'Past buyers and enquiries')],
    'right': [('brand', 'Brand rules', 'Tone, claims, do’s and don’ts'), ('chat', 'WhatsApp conversations', 'Enquiries and orders'), ('book', 'How you work', 'SOPs, roles and approvals')],
}


def src_card(k, t, m, side):
    return f'<div class="lr-src lr-src--{side}">{ico(k)}<div><b>{e(t)}</b><small>{e(m)}</small></div></div>'


learns = f'''
      <!-- 7b. THEY LEARN YOUR BUSINESS -->
      <section class="dk lr" id="learns" aria-labelledby="lr-title">
        <div class="section-head">
          <p class="eyebrow">Business context</p>
          <h2 class="h2" id="lr-title">They learn your business.<br /><span>Just like a real team.</span></h2>
          <p class="lead">Brief your AI employees once — your products, prices, customers, brand voice and the way you work. Every task adds to what they know, so their work stays on-brand and fits how your business actually runs.</p>
        </div>
        <div class="lr-map" role="img" aria-label="Illustration: your website, catalogue, price list, customer list, brand rules, WhatsApp conversations and ways of working all feeding the three AI employees">
          <div class="lr-top">{''.join(src_card(*s, 'top') for s in SRC['top'])}</div>
          <div class="lr-col lr-col--left">{''.join(src_card(*s, 'left') for s in SRC['left'])}</div>
          <div class="lr-core"><img class="lr-team" src="/img/ai/team-dark.webp" alt="" width="900" height="900" decoding="async" loading="lazy" /></div>
          <div class="lr-col lr-col--right">{''.join(src_card(*s, 'right') for s in SRC['right'])}</div>
        </div>
        <p class="lr-note"><span class="status status--live">Live</span> Start today with your business profile. <span class="status status--soon">Planned</span> Documents and connected sources at launch.</p>
        <p class="lr-cta"><a class="btn btn--light" href="/profile">Brief your AI employees</a></p>
      </section>'''

# ---------------- 7c. INTEGRATIONS (app logos + phone, like the reference layout) ----------------
from brand_icons import PATHS  # noqa: E402

# (key, name, tile background, glyph colour)
APPS = [
    ('whatsapp', 'WhatsApp', '#25D366', '#fff'),
    ('gmail', 'Gmail', '#fff', '#EA4335'),
    ('googlecalendar', 'Google Calendar', '#fff', '#4285F4'),
    ('instagram', 'Instagram', 'linear-gradient(45deg, #feda75, #fa7e1e 30%, #d62976 60%, #962fbf 80%, #4f5bd5)', '#fff'),
    ('facebook', 'Facebook', '#fff', '#0866FF'),
    ('linkedin', 'LinkedIn', '#fff', '#0A66C2'),
    ('googlesheets', 'Google Sheets', '#fff', '#34A853'),
    ('zoho', 'Zoho', '#fff', '#E42527'),
]
APP = {k: (n, bg, fg) for k, n, bg, fg in APPS}


def logo(k, cls='app'):
    n, bg, fg = APP[k]
    return (f'<span class="{cls}" style="--bg: {bg}; --fg: {fg}" title="{e(n)}">'
            f'<svg viewBox="0 0 24 24" role="img" aria-label="{e(n)}"><path d="{PATHS[k]}" /></svg></span>')


PHONE_CARDS = [('whatsapp', 'WhatsApp', 'Business number', True), ('instagram', 'Instagram', '', False),
               ('gmail', 'Gmail', 'hello@yourbrand.com', True), ('googlecalendar', 'Google Calendar', 'Team calendar', True),
               ('facebook', 'Facebook', 'Your business page', True), ('googlesheets', 'Google Sheets', '', False)]
cards = ''.join(f'''
                <div class="igp-card">
                  <div class="igp-top">{logo(k, 'app app--sm')}{'<span class="igp-added">Connected</span>' if on else ''}</div>
                  <b>{e(n)}</b>
                  {f'<small>{e(sub)}<i>›</i></small>' if on else '<span class="igp-add">Connect</span>'}
                </div>''' for k, n, sub, on in PHONE_CARDS)

integ = f'''
      <!-- 7c. INTEGRATIONS -->
      <section class="dk ig2" id="tools" aria-labelledby="ig-title">
        <div class="ig2-copy">
          <h2 class="ig2-title" id="ig-title">Works with the tools<br />you already use.</h2>
          <p class="ig2-lead">Your AI employees don’t live in a silo. Veltrix is designed to work inside the tools your business already relies on — WhatsApp, email and calendars, your social accounts and your spreadsheets and accounting software. By connecting your existing stack, your AI employees get the context they need to follow your workflows and keep work moving without manual handoffs.</p>
          <div class="ig2-apps">{''.join(logo(k) for k, *_ in APPS)}</div>
          <p class="ig2-note">Integrations are planned for launch. <a href="/integrations">See each one’s status →</a></p>
        </div>
        <div class="igp-wrap" aria-hidden="true">
          <div class="igp">
            <div class="igp-screen">
              <div class="igp-bar"><b>9:41</b><i class="igp-island"></i><span class="igp-icons"><i></i><i></i><i></i><i></i><svg viewBox="0 0 16 12"><path d="M8 11.5 5.6 9a3.4 3.4 0 0 1 4.8 0zM3.4 6.8a6.6 6.6 0 0 1 9.2 0l-1.2 1.2a4.9 4.9 0 0 0-6.8 0zM1.2 4.6a9.7 9.7 0 0 1 13.6 0l-1.2 1.2a8 8 0 0 0-11.2 0z"/></svg><u></u></span></div>
              <div class="igp-head"><span class="igp-avatar"><img src="/brand/sales-ai.svg" alt="" width="34" height="34" /></span><p>Veltrix AI</p></div>
              <p class="igp-title">Integrations</p>
              <div class="igp-grid">{cards}
              </div>
            </div>
          </div>
        </div>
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
        <p class="sx-more"><a class="btn btn--dark" href="/ai-employees#marketing">All 12 Marketing AI capabilities</a></p>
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
        <p class="sx-more"><a class="btn btn--light" href="#leads">Try the buyer preview</a><a class="btn btn--ghost-light" href="/ai-employees#sales">All 12 Sales AI capabilities</a></p>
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
        <p class="sx-more"><a class="btn btn--dark" href="/ai-employees#business-management">All 12 Business Management AI capabilities</a></p>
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


# ---------------- 10b. FOUNDER STORY + FOUNDING MEMBERS ----------------
founder = '''
      <!-- 10b. FOUNDER STORY -->
      <section class="fd section" id="story" aria-labelledby="fd-title">
        <div class="fd-card">
          <p class="eyebrow">Why we’re building Veltrix</p>
          <h2 class="fd-title" id="fd-title">Every business deserves<br /><span>a complete team.</span></h2>
          <div class="fd-text">
            <p>Walk into almost any growing business and you will find the same thing: a few capable people doing the work of entire departments. The owner writes the posts, answers the enquiries, chases the payments — and still has to plan tomorrow.</p>
            <p>Large companies solve this with marketing, sales and operations teams. Most businesses can’t. Not because they lack ambition, but because they lack time, people and tools that work together. So they stitch together apps, spreadsheets and WhatsApp groups, and hope nothing falls through the cracks.</p>
            <p>Veltrix exists to close that gap. We are building three AI employees — for marketing, sales and business management — that learn your business, work together and keep you in control of every decision that matters. Not another tool to manage, but a team that works for you.</p>
            <p>We are building it in the open, with the businesses who join us first. If that sounds like the team you have been missing, we would love to have you as a founding member.</p>
          </div>
          <p class="fd-sign"><span class="logo-mark" aria-hidden="true"></span><b>Founder, Veltrix</b></p>
        </div>
      </section>

      <!-- 10c. FOUNDING MEMBERS -->
      <section class="fm section" id="founding" aria-labelledby="fm-title">
        <div class="fm-copy">
          <p class="eyebrow">Founding members</p>
          <h2 class="h2" id="fm-title">Be one of the first<br /><span>100 businesses.</span></h2>
          <p class="lead">Join the waitlist today and help shape Veltrix before anyone else.</p>
          <ul class="fm-perks">
            <li><b>Lifetime founder pricing</b>For the first 100 businesses on the waitlist.</li>
            <li><b>Free setup</b>We help you brief your AI employees for your business.</li>
            <li><b>Early access</b>Use Veltrix before the public launch.</li>
            <li><b>A say in what we build</b>Your business profile and feedback shape our first features.</li>
          </ul>
          <a class="btn btn--dark" href="#join">Become a founding member</a>
        </div>
        <ol class="fm-time">
          <li class="is-now"><span>Now</span><b>Waitlist open</b><p>Join free, invite other businesses and fill in your business profile.</p></li>
          <li><span>Spring 2027</span><b>Early access for founding members</b><p>The first businesses start working with their three AI employees.</p></li>
          <li><span>After early access</span><b>Public launch</b><p>Plans and prices are published before anyone is asked to pay.</p></li>
        </ol>
      </section>'''

# ---------------- 9. DEMO (copied from the AI Employees page) ----------------
aw = open(os.path.join(ROOT, 'ai-employees.html'), encoding='utf-8').read()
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
            <p class="cmp-label">With Veltrix</p>
            <div class="cmp-trio" aria-hidden="true">
              <span style="--c: var(--mkt)"><img src="/brand/marketing-ai.svg" alt="" width="40" height="40" />Marketing AI</span>
              <span style="--c: var(--sales)"><img src="/brand/sales-ai.svg" alt="" width="40" height="40" />Sales AI</span>
              <span style="--c: var(--ops)"><img src="/brand/business-ai.svg" alt="" width="40" height="40" />Business Management AI</span>
            </div>
            <ul><li>Three specialised AI employees</li><li>36 built-in capabilities</li><li>One unified platform</li><li>Connected workflows, as designed</li><li>Shared business context, by role</li><li>One place to approve and review</li></ul>
          </div>
        </div>
        <p class="cmp-note">Veltrix is planned for launch. It works alongside your team and the tools you rely on; we don’t publish savings claims, and pricing is announced at launch. <a href="/pricing">How plans will work</a></p>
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

SECTIONS = hero + industries + problem + solution + workspace + marketing + sales + '\n      <!-- LEADS (Sales AI buyer preview) -->\n{LEADS}' + bm + together + learns + integ + demo + compare + trust + founder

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
