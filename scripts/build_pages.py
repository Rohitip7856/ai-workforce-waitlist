# -*- coding: utf-8 -*-
"""Generate the company pages: /about, /blog, /help, /terms, /refund-policy.

Pre-launch rules: no invented team members, dates, posts, prices or results. Everything describes the
waitlist as it works today, and labels what is planned. Run after scripts/agents/build_workforce.py.
Usage: python scripts/build_pages.py .
"""
import html
import os
import re
import sys

ROOT = sys.argv[1]
e = lambda s: html.escape(str(s), quote=True)  # noqa: E731
BASE = 'https://joinveltrix.vercel.app'
CONTACT = 'namansatra1016@gmail.com'
UPDATED = '29 November 2026'
src = open(os.path.join(ROOT, 'ai-employees.html'), encoding='utf-8').read()
HEAD = src[: src.index('<main id="main">')].replace(' class="is-on" aria-current="page"', '')
FOOTER = src[src.index('    <footer class="footer">'):src.index('    </footer>\n') + len('    </footer>\n')]
CHAR = {'mkt': '/brand/marketing-ai.svg', 'sales': '/brand/sales-ai.svg', 'ops': '/brand/business-ai.svg'}


def char(k, w):
    return f'<img class="mark" src="{CHAR[k]}" alt="" width="{w}" height="{w}" decoding="async" />'


def head(title, desc, path):
    h = re.sub(r'<title>.*?</title>', f'<title>{e(title)}</title>', HEAD, flags=re.S)
    h = re.sub(r'(<meta\s+name="description"\s+content=")[^"]*(")', lambda m: m.group(1) + e(desc) + m.group(2), h, flags=re.S)
    return h.replace(f'{BASE}/ai-employees"', f'{BASE}{path}"')


def page(path, title, desc, body, script='/src/agent-page.js'):
    out = head(title, desc, '/' + path) + f'''<main id="main" class="plat-page">{body}
    </main>

{FOOTER}
    <script type="module" src="{script}"></script>
  </body>
</html>
'''
    open(os.path.join(ROOT, path + '.html'), 'w', encoding='utf-8').write(out)


def hero(eyebrow, title, sub, lead, extra=''):
    return f'''
      <section class="agents-hero">
        <p class="eyebrow">{e(eyebrow)}</p>
        <h1>{e(title)}<br /><span>{e(sub)}</span></h1>
        <p class="lead">{e(lead)}</p>{extra}
      </section>'''


def final(title, sub, line):
    return f'''
      <section class="final" aria-labelledby="final-title">
        <div class="final-inner">
          <div class="final-trio" aria-hidden="true">{char('mkt', 56)}{char('sales', 68)}{char('ops', 56)}</div>
          <h2 class="final-title" id="final-title">{e(title)}<br /><span>{e(sub)}</span></h2>
          <p class="final-sub">{e(line)}</p>
          <a class="btn final-btn" href="/#join">Join the waitlist <span aria-hidden="true">→</span></a>
        </div>
      </section>'''


def doc(sections):
    """Legal-style document: table of contents + numbered sections. sections = [(title, [html paragraphs])]."""
    toc = ''.join(f'<li><a href="#s{i + 1}">{e(t)}</a></li>' for i, (t, _) in enumerate(sections))
    body = ''.join(f'''
          <section id="s{i + 1}" class="doc-sec"><h2>{i + 1}. {e(t)}</h2>{''.join(ps)}</section>''' for i, (t, ps) in enumerate(sections))
    return f'''
      <div class="doc-wrap">
        <nav class="doc-toc" aria-label="On this page"><p>On this page</p><ol>{toc}</ol></nav>
        <article class="doc">{body}
        </article>
      </div>'''


P = lambda t: f'<p>{t}</p>'  # noqa: E731 (trusted, hand-written HTML)
UL = lambda items: '<ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'  # noqa: E731
MAIL = f'<a href="mailto:{CONTACT}">{CONTACT}</a>'

# ================= ABOUT =================
PRINCIPLES = [
    ('People stay in charge', 'Sensitive actions — posts, quotations, prices, invoices, purchase orders — wait for a person. You decide what can run on its own.'),
    ('Honest by default', 'No invented leads, results or claims. Every preview on this site is labelled, and every feature shows whether it is live, in beta or planned.'),
    ('One connected business', 'Marketing, sales and business management share one context, so work moves between them without retyping or lost details.'),
    ('Built with real businesses', 'Manufacturers, traders, service firms and retailers on the waitlist shape what we build first — through their business profiles and feedback.'),
]
TIMELINE = [('Now', 'live', 'Waitlist open', 'We are building the product, and businesses are joining the waitlist and sharing their business profiles.'),
            ('Spring 2027', 'soon', 'Early access for founding members', 'Founding businesses from the waitlist get early access and help us shape each AI employee.'),
            ('Launch', 'soon', 'Plans published', 'Prices, limits and full terms are published before anyone is asked to pay.')]
STATUS = {'live': 'Live', 'soon': 'Planned'}
team = ''.join(f'''
          <a class="ab-emp" href="/ai-employees#{a}" style="--c: var(--{k})">{char(k, 110)}<b>{e(n)}</b><span>{e(r)}</span></a>'''
               for k, a, n, r in [('mkt', 'marketing', 'Marketing AI', 'Attracts the right customers and brings in enquiries'),
                                  ('sales', 'sales', 'Sales AI', 'Turns enquiries into orders and keeps customers coming back'),
                                  ('ops', 'business-management', 'Business Management AI', 'Gets your team to deliver and keeps the business in view')])
page('about', 'About Veltrix', 'Veltrix gives growing businesses three AI employees — for marketing, sales and business management — working together on one platform.',
     hero('About Veltrix', 'Every business deserves', 'a complete team.',
          'Veltrix gives growing businesses three AI employees — for marketing, sales and business management — working together on one platform.',
          f'<div class="final-trio ab-trio" aria-hidden="true">{char("mkt", 110)}{char("sales", 132)}{char("ops", 110)}</div>') + f'''

      <section class="section ab-story" aria-labelledby="why-title">
        <div>
          <p class="eyebrow">Why we’re building Veltrix</p>
          <h2 class="h2" id="why-title">Big companies have departments.<br /><span>Growing businesses have a few people doing everything.</span></h2>
        </div>
        <div class="ab-text">
          <p>Most growing businesses run on a patchwork: a social media app, a spreadsheet of leads, WhatsApp groups for orders, a separate billing tool — and the owner holding it all together.</p>
          <p>We think AI should close that gap. Not as dozens of disconnected tools, but as a small, dependable team that knows your business: one AI employee for marketing, one for sales and one for business management, working in order and sharing what they know.</p>
        </div>
      </section>

      <section class="section" aria-labelledby="team-title">
        <div class="section-head">
          <p class="eyebrow">What we’re building</p>
          <h2 class="h2" id="team-title">Three AI employees.<br /><span>36 capabilities. One platform.</span></h2>
        </div>
        <div class="ab-team">{team}
        </div>
      </section>

      <section class="section" aria-labelledby="beliefs-title">
        <div class="section-head">
          <p class="eyebrow">What we believe</p>
          <h2 class="h2" id="beliefs-title">The principles behind Veltrix</h2>
        </div>
        <div class="ab-principles">{''.join(f'<article><span>{i + 1:02d}</span><h3>{e(t)}</h3><p>{e(d)}</p></article>' for i, (t, d) in enumerate(PRINCIPLES))}</div>
      </section>

      <section class="section" aria-labelledby="now-title">
        <div class="section-head">
          <p class="eyebrow">Where we are</p>
          <h2 class="h2" id="now-title">Building in the open</h2>
        </div>
        <ol class="ab-timeline">{''.join(f'<li class="is-{k}"><p class="ab-when">{e(w)} <span class="status status--{k}">{STATUS[k]}</span></p><h3>{e(t)}</h3><p>{e(d)}</p></li>' for w, k, t, d in TIMELINE)}</ol>
        <p class="plat-note">Questions, ideas or partnership enquiries? Write to us at {MAIL}.</p>
      </section>
''' + final('Help us build it.', 'Join the waitlist.', 'Founding businesses shape what each AI employee does first.'))

# ================= BLOG =================
POSTS = [('mkt', 'Product', 'Why three AI employees, not thirty tools'),
         ('sales', 'Trust', 'Approvals first: how Veltrix keeps people in control'),
         ('ops', 'Workflow', 'From enquiry to delivery: following one order through Veltrix'),
         ('mkt', 'Marketing', 'What a growing business really needs from its marketing'),
         ('sales', 'Sales', 'Follow-ups that don’t depend on someone remembering'),
         ('ops', 'Company', 'Building in public: what the waitlist is teaching us')]
cards = ''.join(f'''
          <article class="bl-card" style="--c: var(--{k})">
            <div class="bl-art">{char(k, 96)}</div>
            <div class="bl-body"><p class="bl-tag">{e(tag)} <span class="status status--soon">Coming soon</span></p><h3>{e(t)}</h3></div>
          </article>''' for k, tag, t in POSTS)
page('blog', 'Blog — Veltrix', 'Notes from the Veltrix team on building AI employees for real businesses.',
     hero('The Veltrix blog', 'Notes on building', 'AI employees for real businesses.',
          'We haven’t published our first post yet. Here’s what we’re writing — posts will appear here as they’re ready.') + f'''

      <section class="section plat-section" aria-labelledby="posts-title">
        <h2 class="plat-group-title" id="posts-title">Coming soon</h2>
        <div class="bl-grid">{cards}
        </div>
        <p class="plat-note">Have a topic you’d like us to cover? Tell us at {MAIL}.</p>
      </section>
''' + final('Be there from day one.', 'Join the waitlist.', 'Early access, launch news and founder pricing for the first 100 businesses.'))

# ================= HELP CENTRE =================
HELP = [
    ('waitlist', 'The waitlist', [
        ('How do I join the waitlist?', 'Enter your work email on the <a href="/#join">homepage</a> and select <b>Join the waitlist</b>. It’s free, and we don’t ask for payment details.'),
        ('What does my place in line mean?', 'Businesses are ordered by when they joined. Every business that joins through your invite link moves you up 25 places.'),
        ('How do I invite another business?', 'After you join, use <b>Invite on WhatsApp</b> or <b>Copy invite link</b> in the confirmation box and share it.'),
        ('What is the Founding 100?', 'The first 100 businesses on the waitlist get lifetime founder pricing and free setup. Founder prices will be shown next to the regular prices when they are published.'),
        ('I joined on another device and don’t see my place.', 'Your browser remembers that you joined so it can show your place in line. On another device or browser the page doesn’t know yet — you don’t need to join again.'),
        ('How do I change my email or leave the waitlist?', f'Email us at {MAIL} from the address you signed up with, and we’ll update or remove it.'),
    ]),
    ('profile', 'Business profile', [
        ('What is the business profile?', 'An optional two-minute form at <a href="/profile">/profile</a>. It tells us about your business, goals, brand and tools, so your AI employees can be set up with your context at launch.'),
        ('Can I change my answers?', 'Yes. Open <a href="/profile">/profile</a> in the browser you joined from, change your answers and save again.'),
        ('What should I not enter?', 'Passwords, bank or card details, or your customers’ personal information. Every question is optional.'),
    ]),
    ('product', 'The product', [
        ('What is Veltrix?', 'Three AI employees — Marketing AI, Sales AI and Business Management AI — with 36 built-in capabilities, working together on one platform. See <a href="/ai-employees">AI Employees</a>.'),
        ('Can I use it today?', 'Not yet. Veltrix is being built for launch. The previews and the sample workflow on this site are illustrative and use sample data.'),
        ('Will it do things without my approval?', 'Sensitive actions are designed to wait for a person, and you choose which routine messages can go out automatically. See <a href="/security">Security and control</a>.'),
        ('Which tools will it work with?', 'The CRM is built in. Other integrations are planned or under consideration — see <a href="/integrations">Integrations</a>.'),
    ]),
    ('pricing', 'Pricing', [
        ('How much will it cost?', 'Prices are announced at launch. You can choose one AI employee or All-in-One — see <a href="/pricing">Pricing</a>.'),
        ('Will I be charged for joining?', 'No. There is nothing to pay while Veltrix is on the waitlist.'),
    ]),
    ('privacy', 'Privacy and data', [
        ('Where is my information stored?', 'Waitlist and business-profile data is stored with Supabase on servers in Mumbai, India. Read the <a href="/privacy">privacy policy</a>.'),
        ('Do you use tracking cookies?', 'No advertising or tracking cookies. Your browser stores that you joined and your profile draft, so the pages can show them.'),
        ('How do I delete my data?', f'Email us at {MAIL} and we’ll delete your waitlist and profile data.'),
    ]),
]
cats = ''.join(f'<a href="#{k}"><b>{e(t)}</b><span>{len(qs)} answers</span></a>' for k, t, qs in HELP)
groups = ''.join(f'''
        <section class="hp-group" id="{k}" data-help-group aria-labelledby="{k}-t">
          <h2 class="plat-group-title" id="{k}-t">{e(t)}</h2>
          <div class="faq-list">{''.join(f'<details data-help-q><summary>{e(q)}</summary><p>{a}</p></details>' for q, a in qs)}</div>
        </section>''' for k, t, qs in HELP)
search = '''
        <label class="agent-search hp-search">
          <span class="sr-only">Search help</span>
          <svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="9" cy="9" r="5.5" /><path d="m13.2 13.2 3.3 3.3" /></svg>
          <input type="search" placeholder="Search help, e.g. referral" data-help-search />
        </label>'''
page('help', 'Help centre — Veltrix', 'Answers about the Veltrix waitlist, your business profile, the product, pricing and your data.',
     hero('Help centre', 'How can we help?', 'Answers about the waitlist and what’s coming.',
          'Everything about joining, your place in line, your business profile, and how Veltrix will work.', search) + f'''

      <div class="section plat-section">
        <nav class="hp-cats" aria-label="Help topics">{cats}</nav>
        <p class="hp-empty" data-help-empty hidden>No answers match that search. Try “invite”, “profile” or “price”, or email us.</p>{groups}
        <aside class="plat-callout">
          <div><b>Still need help?</b><span>Write to us at {CONTACT} — we read every message.</span></div>
          <a class="btn btn--dark" href="mailto:{CONTACT}">Email us</a>
        </aside>
      </div>
''', script='/src/help.js')

# ================= TERMS =================
TERMS = [
    ('About these terms', [P('These terms cover your use of the Veltrix website and waitlist while Veltrix is in its pre-launch stage. By using the website or joining the waitlist, you agree to them.'),
                           P('The Veltrix product will have its own terms of service. They will be published before launch, and you will be asked to accept them before you use the product or pay for anything.')]),
    ('Who we are', [P(f'“Veltrix”, “we” and “us” mean the team building Veltrix. You can reach us at {MAIL}.')]),
    ('Using the website', [P('Please use the website lawfully and fairly. You must not:'),
                           UL(['interfere with the website or try to access data that isn’t yours', 'create signups with fake, automated or other people’s email addresses',
                               'copy, scrape or resell the website’s content', 'use the website to send spam or harmful content'])]),
    ('The waitlist', [P('Joining the waitlist is free. It lets us tell you about early access and the launch — launch news only.'),
                      P('Joining does not create a contract to provide the product, and it does not guarantee access or a launch date. You can leave the waitlist at any time by emailing us.')]),
    ('Places in line and referrals', [P('Your place in line is based on when you joined. Each business that joins through your invite link moves you up 25 places.'),
                                      P('Places are indicative. We may remove duplicate, fake or automated signups and adjust places when that happens. Referrals have no cash value and can’t be transferred or exchanged.')]),
    ('The Founding 100 offer', [P('The first 100 businesses on the waitlist get lifetime founder pricing and free setup. The founder prices and the full conditions of the offer will be published before any payment is taken. There is nothing to pay now.')]),
    ('Previews and demonstrations', [P('Interfaces, examples and the sample workflow on this website are illustrative. They use sample data and are not live product screens or real customer results.'),
                                     P('Features are labelled Live, Beta or Planned. Planned features may change before launch.')]),
    ('Information you give us', [P('Please make sure the information you give us — including your business profile — is accurate and that you are allowed to share it. Don’t enter passwords, bank or card details, or your customers’ personal information.'),
                                 P('How we handle your information is explained in our <a href="/privacy">privacy policy</a>.')]),
    ('Our content and brand', [P('The website’s text, design, illustrations, the AI employee characters and the Veltrix name belong to us. Please don’t copy or reuse them without our permission.')]),
    ('No guarantees', [P('We work hard to keep the website accurate and available, but it is provided “as is” during the pre-launch stage. We don’t promise that it will always be available or error-free, or that the product will launch with every feature described.')]),
    ('Limits on our liability', [P('To the extent the law allows, we are not responsible for indirect or consequential losses arising from your use of the website or the waitlist. Nothing in these terms limits any liability that cannot be limited by law.')]),
    ('Changes to these terms', [P('We may update these terms as Veltrix develops. The date at the top of this page shows when they last changed.')]),
    ('Contact', [P(f'Questions about these terms? Email us at {MAIL}.')]),
]
page('terms', 'Terms and conditions — Veltrix', 'The terms for using the Veltrix website and waitlist during the pre-launch stage.',
     hero('Terms and conditions', 'Terms for the website', 'and the waitlist.',
          f'Plain-language terms for using Veltrix before launch. Last updated {UPDATED}.') + doc(TERMS))

# ================= REFUND POLICY =================
REFUND = [
    ('Today: nothing to refund', [P('Veltrix is on a waitlist and we do not take any payments. Joining the waitlist and filling in your business profile are free.'),
                                  P(f'If anyone asks you to pay for Veltrix, early access or a place in line, it isn’t us. Please tell us at {MAIL}.')]),
    ('At launch', [P('We will publish our full refund and cancellation policy together with our prices, before anyone is asked to pay. It will explain:'),
                   UL(['how to cancel a plan', 'whether and how unused periods are refunded', 'how setup fees and founder pricing are treated',
                       'how to request a refund, and how long it takes'])]),
    ('Our commitments', [UL(['No payment before the policy is published.', 'Plain-language terms, with no hidden conditions.',
                             'If the policy changes, we will show the new date here and tell paying customers before it applies to them.'])]),
    ('Contact', [P(f'Questions about refunds? Email us at {MAIL}.')]),
]
page('refund-policy', 'Refund policy — Veltrix', 'Veltrix takes no payments during the waitlist. Our full refund and cancellation policy will be published with our prices, before anyone pays.',
     hero('Refund policy', 'Nothing to refund yet —', 'and no surprises later.',
          f'Veltrix takes no payments while it is on the waitlist. Last updated {UPDATED}.',
          '<p class="rf-badge"><span class="status status--live">Today</span> Joining the waitlist is free — we never ask for payment details.</p>') + doc(REFUND))
print('about, blog, help, terms, refund-policy written')
