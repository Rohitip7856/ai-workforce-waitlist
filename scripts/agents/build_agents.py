"""Generate agents.html (static, SEO-friendly) and the shared footer, and inject the footer into index.html."""
import html
import re
import sys

ROOT = sys.argv[1]
CONTACT = 'namansatra1016@gmail.com'

# Simple line icons (24x24, stroke). Reused across agents.
I = {
    'target': '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="4"/><circle cx="12" cy="12" r=".6"/>',
    'chat': '<path d="M5 6h14v9H9l-4 3z"/>',
    'pen': '<path d="M4 20l4-1 10-10-3-3L5 16z"/><path d="M13 7l3 3"/>',
    'palette': '<path d="M12 4a8 8 0 1 0 0 16c1 0 1.5-.8 1.2-1.6-.4-1 .3-2 1.4-2H17a3 3 0 0 0 3-3c0-5-3.6-9.4-8-9.4z"/><circle cx="8" cy="11" r="1"/><circle cx="12" cy="8" r="1"/><circle cx="16" cy="11" r="1"/>',
    'search': '<circle cx="11" cy="11" r="6"/><path d="m16 16 4 4"/>',
    'megaphone': '<path d="M4 10v4h3l8 4V6L7 10z"/><path d="M18 9a4 4 0 0 1 0 6"/>',
    'magnet': '<path d="M6 4v8a6 6 0 0 0 12 0V4h-4v8a2 2 0 0 1-4 0V4z"/><path d="M6 8h4M14 8h4"/>',
    'mail': '<rect x="4" y="6" width="16" height="12" rx="2"/><path d="m4 8 8 5 8-5"/>',
    'phone': '<rect x="7" y="3" width="10" height="18" rx="2"/><path d="M11 18h2"/>',
    'radar': '<circle cx="12" cy="12" r="8"/><path d="M12 12 17 7"/><path d="M12 4v4"/>',
    'star': '<path d="m12 4 2.4 5 5.6.6-4.2 3.8 1.2 5.6L12 16l-5 3 1.2-5.6L4 9.6 9.6 9z"/>',
    'chart': '<path d="M5 19V9M10 19V5M15 19v-7M20 19v-4"/>',
    'users': '<circle cx="9" cy="9" r="3"/><path d="M4 19a5 5 0 0 1 10 0"/><circle cx="17" cy="10" r="2.4"/><path d="M15 19a4 4 0 0 1 6-3"/>',
    'filter': '<path d="M4 5h16l-6 8v6l-4-2v-4z"/>',
    'compass': '<circle cx="12" cy="12" r="8"/><path d="m15 9-2 5-4 1 2-5z"/>',
    'send': '<path d="M4 12 20 4l-6 16-3-7z"/>',
    'repeat': '<path d="M5 9a6 6 0 0 1 11-2l2 2"/><path d="M18 5v4h-4"/><path d="M19 15a6 6 0 0 1-11 2l-2-2"/><path d="M6 19v-4h4"/>',
    'doc': '<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4M10 12h5M10 16h5"/>',
    'handshake': '<path d="M3 11 7 7l4 3 3-2 7 4-4 4-3-1-3 3-4-3z"/>',
    'calendar': '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4"/>',
    'trend': '<path d="M4 17 10 11l4 4 6-7"/><path d="M15 8h5v5"/>',
    'spark': '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M6 18l2.5-2.5M15.5 8.5 18 6"/>',
    'box': '<path d="M4 8 12 4l8 4v8l-8 4-8-4z"/><path d="m4 8 8 4 8-4M12 12v8"/>',
    'heart': '<path d="M12 19s-7-4.4-7-9.5A4 4 0 0 1 12 7a4 4 0 0 1 7 2.5C19 14.6 12 19 12 19z"/>',
    'check': '<rect x="4" y="4" width="16" height="16" rx="3"/><path d="m8 12 3 3 5-6"/>',
    'kanban': '<rect x="4" y="4" width="16" height="16" rx="2"/><path d="M9 4v16M15 4v10"/>',
    'cart': '<path d="M4 5h2l2 10h10l2-7H7"/><circle cx="10" cy="19" r="1.3"/><circle cx="17" cy="19" r="1.3"/>',
    'truck': '<path d="M3 7h11v9H3zM14 10h4l3 3v3h-7"/><circle cx="7" cy="17.5" r="1.6"/><circle cx="17" cy="17.5" r="1.6"/>',
    'wallet': '<rect x="4" y="6" width="16" height="13" rx="2"/><path d="M16 12h4v3h-4z"/><path d="M4 9h16"/>',
    'receipt': '<path d="M6 3h12v18l-3-2-3 2-3-2-3 2z"/><path d="M9 8h6M9 12h6"/>',
    'id': '<rect x="4" y="5" width="16" height="14" rx="2"/><circle cx="9" cy="11" r="2"/><path d="M6 16a3 3 0 0 1 6 0M14 10h4M14 13h3"/>',
    'headset': '<path d="M5 14v-2a7 7 0 0 1 14 0v2"/><rect x="4" y="13" width="3.5" height="5" rx="1"/><rect x="16.5" y="13" width="3.5" height="5" rx="1"/><path d="M18 18a3 3 0 0 1-3 3h-2"/>',
    'book': '<path d="M5 4h6a2 2 0 0 1 2 2v14a2 2 0 0 0-2-2H5zM19 4h-6"/><path d="M13 6a2 2 0 0 1 2-2h4v14h-4a2 2 0 0 0-2 2"/>',
    'pie': '<path d="M12 4v8h8a8 8 0 1 1-8-8z"/><path d="M15 3.5A8 8 0 0 1 20.5 9H15z"/>',
    'plug': '<path d="M9 4v4M15 4v4M7 8h10v3a5 5 0 0 1-10 0zM12 16v4"/>',
}

DEPTS = [
    ('marketing', 'mkt', '01', 'Marketing AI', 'Brings customers in',
     'Plans, creates and runs your marketing — then hands every enquiry it captures to Sales AI.', [
        ('Marketing Strategy Agent', 'compass', 'Builds your monthly marketing plan from your goals, audience and budget.', 'No more guessing what to post or promote next.'),
        ('Social Media Agent', 'chat', 'Schedules and publishes posts across your connected social accounts.', 'Keeps your channels active without daily effort.'),
        ('Content Creation Agent', 'pen', 'Writes captions, reel scripts, blogs and product descriptions in your brand voice.', 'Removes the blank-page problem every week.'),
        ('Creative & Design Agent', 'palette', 'Creates banners, post visuals and marketing material on brand.', 'No waiting on a designer for everyday creatives.'),
        ('SEO Agent', 'search', 'Finds the key phrases buyers search for and improves your pages for them.', 'Helps customers find you on search engines.'),
        ('Advertising & PPC Agent', 'megaphone', 'Designs ad strategies and recommends budget and targeting changes.', 'Stops ad spend leaking on campaigns that don’t work.'),
        ('Lead Generation Agent', 'magnet', 'Captures enquiries from posts, ads and messages and passes them to Sales AI.', 'No enquiry gets lost in comments or DMs.'),
        ('Email Marketing Agent', 'mail', 'Drafts newsletters and campaigns and sends them to the right customer lists.', 'Keeps past customers and prospects warm.'),
        ('WhatsApp Marketing Agent', 'phone', 'Prepares WhatsApp campaigns and replies for opted-in customers.', 'Reaches buyers on the channel they actually use.'),
        ('Market & Competitor Intelligence Agent', 'radar', 'Tracks competitors, trends and industry events for content and campaign ideas.', 'Know what rivals are doing without manual research.'),
        ('Brand Management Agent', 'star', 'Keeps tone, visuals and messaging consistent with your brand guidelines.', 'Every post looks and sounds like your business.'),
        ('Marketing Analytics Agent', 'chart', 'Measures reach, engagement, leads, conversion and cost per lead.', 'Shows which marketing actually brings customers.'),
    ]),
    ('sales', 'sales', '02', 'Sales AI', 'Turns leads into orders',
     'Takes Marketing’s leads and finds its own — then contacts, qualifies and follows up until the order is won and handed to Business Management AI.', [
        ('CRM Agent', 'users', 'Keeps every lead, conversation and deal up to date in your built-in CRM.', 'No more scattered customer details in notebooks and chats.'),
        ('Lead Qualification Agent', 'filter', 'Scores every lead out of 100 and explains why it fits.', 'Your time goes to the buyers most likely to order.'),
        ('Prospecting Agent', 'compass', 'Finds new potential customers from permitted business sources.', 'No manually searching for hundreds of prospects.'),
        ('Sales Outreach Agent', 'send', 'Prepares the pitch, calling script and emails and makes approved outreach.', 'Prospects hear from you quickly and consistently.'),
        ('Follow-Up Agent', 'repeat', 'Schedules the next permitted follow-up based on every response.', 'No forgotten follow-ups, ever.'),
        ('Proposal & Quotation Agent', 'doc', 'Drafts quotations and proposals from your approved price lists.', 'Quotes go out the same day, ready for your approval.'),
        ('Negotiation Agent', 'handshake', 'Prepares objection-handling notes and escalates negotiation to your salesperson.', 'Your team walks into every negotiation prepared.'),
        ('Meeting & Appointment Agent', 'calendar', 'Books meetings and sales calls at times that suit both sides.', 'No back-and-forth to fix a meeting time.'),
        ('Sales Forecasting Agent', 'trend', 'Projects revenue from your pipeline and win rates.', 'Plan production and cash with real numbers.'),
        ('Sales Assistant Agent', 'spark', 'Answers product questions and prepares daily sales reports.', 'Your salespeople spend time selling, not on admin.'),
        ('Order Management Agent', 'box', 'Records won orders and hands them to Business Management AI.', 'Nothing falls through between “deal won” and delivery.'),
        ('Customer Retention Agent', 'heart', 'Spots repeat-order chances and customers who have gone quiet.', 'More repeat business from customers you already have.'),
    ]),
    ('business-management', 'ops', '03', 'Business Management AI', 'Gets the work delivered',
     'Takes every won order, assigns the work to the right person in your team, tracks it to delivery and reports back to you.', [
        ('Task & Workflow Agent', 'check', 'Turns orders into tasks, assigns them to your team and tracks deadlines.', 'Everyone knows what to do and by when.'),
        ('Project Management Agent', 'kanban', 'Plans multi-step jobs, milestones and dependencies.', 'Bigger orders stay on schedule.'),
        ('Inventory Management Agent', 'box', 'Monitors stock and raises reorder alerts before you run out.', 'No surprise stock-outs that delay orders.'),
        ('Procurement & Purchasing Agent', 'cart', 'Drafts purchase orders for the materials an order needs.', 'Materials are ordered on time, every time.'),
        ('Supplier & Vendor Management Agent', 'truck', 'Tracks suppliers, quotes and delivery commitments.', 'Fewer delays from late or missed supplies.'),
        ('Finance Management Agent', 'wallet', 'Tracks receivables, payables and cash flow across orders.', 'See where your money is at any time.'),
        ('Invoice & Payment Agent', 'receipt', 'Prepares invoice drafts, checks missing details and tracks payments.', 'Invoices go out complete and payments get chased.'),
        ('HR & Workforce Agent', 'id', 'Keeps team schedules, roles and workloads organised.', 'Work is shared fairly across your people.'),
        ('Customer Support Agent', 'headset', 'Handles routine customer queries and escalates problems.', 'Customers get answers fast, even after hours.'),
        ('Document & Knowledge Agent', 'book', 'Organises documents, price lists and company knowledge in one place.', 'No more hunting for the latest file.'),
        ('Business Intelligence Agent', 'pie', 'Builds daily, weekly and monthly reports for you.', 'One clear view of the whole business.'),
        ('Automation & Integration Agent', 'plug', 'Connects email, calendar, telephony, ERP and your other tools.', 'No disconnected tools and spreadsheets.'),
    ]),
]


def icon(key):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true">{I[key]}</svg>'


def esc(s):
    return html.escape(s, quote=True)


# ---------- Footer (shared) ----------
def col(title, items):
    lis = []
    for label, href in items:
        if href is None:
            lis.append(f'<li><span class="foot-soon">{esc(label)}<em>At launch</em></span></li>')
        else:
            lis.append(f'<li><a href="{href}">{esc(label)}</a></li>')
    return f'''        <details class="foot-col" open>
          <summary>{esc(title)}</summary>
          <ul>{''.join(lis)}</ul>
        </details>'''


FOOTER = f'''    <footer class="footer">
      <div class="footer-top">
        <div class="footer-brand">
          <a class="logo" href="/"><span class="logo-mark" aria-hidden="true"></span>AI Workforce</a>
          <p>36 specialized capabilities. 3 AI departments. 1 unified business platform.</p>
          <a class="btn btn--dark btn--sm" href="/#join">Join the waitlist</a>
        </div>
        <nav class="footer-cols" aria-label="Footer">
{col('Product', [('Platform overview', '/#platform'), ('Founder pricing', '/#join'), ('Book a demo', f'mailto:{CONTACT}?subject=Demo%20request'), ('Login', None)])}
{col('AI Departments', [('Marketing AI', '/agents#marketing'), ('Sales AI', '/agents#sales'), ('Business Management AI', '/agents#business-management'), ('Explore all AI agents', '/agents')])}
{col('Features', [('Shared intelligence layer', '/#platform'), ('Built-in CRM & integrations', '/#agents'), ('Owner dashboard', '/#platform'), ('Human approval', '/#agents'), ('Lead preview', '/#leads')])}
{col('Solutions', [('AI Marketing', '/agents#marketing'), ('AI Sales', '/agents#sales'), ('AI Business Management', '/agents#business-management'), ('AI Workflow Automation', '/#workflow')])}
{col('Resources', [('How it works', '/#how'), ('FAQ', '/#faq'), ('Blog', None), ('Help centre', None)])}
{col('Company', [('Contact', f'mailto:{CONTACT}'), ('Join the waitlist', '/#join'), ('About us', None)])}
{col('Legal', [('Privacy policy', '/privacy'), ('Cookie & storage notice', '/privacy#storage'), ('Terms & conditions', None), ('Refund policy', None)])}
        </nav>
      </div>
      <div class="footer-bottom">
        <span>© 2026 AI Workforce. All rights reserved.</span>
        <span>Photos from Unsplash · Examples on this site are illustrative</span>
      </div>
    </footer>
'''

# ---------- Agents page ----------
cards_html = []
for slug, var, num, name, tagline, intro, agents in DEPTS:
    cards = ''.join(
        f'''
            <li class="agent-card" data-name="{esc(a.lower())}">
              <span class="agent-icon" aria-hidden="true">{icon(ic)}</span>
              <h3>{esc(a)}</h3>
              <p>{esc(what)}</p>
              <p class="agent-solves"><b>Solves</b>{esc(solves)}</p>
            </li>'''
        for a, ic, what, solves in agents
    )
    cards_html.append(f'''
        <section class="agent-group" id="{slug}" data-group="{slug}" style="--c: var(--{var})" aria-labelledby="{slug}-title">
          <div class="agent-group-head">
            <p class="eyebrow">{num} · {esc(tagline)}</p>
            <h2 id="{slug}-title">{esc(name)} <span>· 12 agents</span></h2>
            <p>{esc(intro)}</p>
          </div>
          <ul class="agent-grid">{cards}
          </ul>
        </section>''')

head_src = open(ROOT + '/index.html', encoding='utf-8').read()
head = head_src[: head_src.index('  <body>')]
head = re.sub(r'<title>.*?</title>', '<title>AI Agents — 36 capabilities across Marketing, Sales and Business Management | AI Workforce</title>', head, flags=re.S)
head = re.sub(r'(<meta\s+name="description"\s+content=")[^"]*(")',
              r'\1Explore all 36 AI agents in AI Workforce: 12 for Marketing, 12 for Sales and 12 for Business Management — one unified business platform.\2', head, flags=re.S)
head = head.replace('<link rel="canonical" href="https://ai-workforce-waitlist-seven.vercel.app/" />',
                    '<link rel="canonical" href="https://ai-workforce-waitlist-seven.vercel.app/agents" />')
head = head.replace('<meta property="og:url" content="https://ai-workforce-waitlist-seven.vercel.app/" />',
                    '<meta property="og:url" content="https://ai-workforce-waitlist-seven.vercel.app/agents" />')

page = head + f'''  <body class="page-agents">
    <a class="skip-link" href="#main">Skip to content</a>
    <header class="nav" data-nav>
      <div class="nav-inner">
        <a class="logo" href="/" aria-label="AI Workforce home"><span class="logo-mark" aria-hidden="true"></span>AI Workforce</a>
        <nav class="nav-links" aria-label="Main">
          <a href="/">Home</a>
          <a href="#marketing">Marketing</a>
          <a href="#sales">Sales</a>
          <a href="#business-management">Business Management</a>
          <a href="/agents" class="is-on" aria-current="page">AI Agents</a>
        </nav>
        <a class="btn btn--dark btn--sm nav-cta" href="/#join">Join waitlist</a>
        <button type="button" class="nav-burger" data-menu-toggle aria-expanded="false" aria-controls="mobile-menu" aria-label="Open menu"><span></span><span></span></button>
      </div>
      <div class="mobile-menu" id="mobile-menu" hidden>
        <a href="/">Home</a>
        <a href="#marketing"><b>01</b>Marketing AI</a>
        <a href="#sales"><b>02</b>Sales AI</a>
        <a href="#business-management"><b>03</b>Business Management AI</a>
        <a href="#connect">How they connect</a>
        <a class="btn btn--dark" href="/#join">Join the waitlist</a>
      </div>
    </header>

    <main id="main">
      <section class="agents-hero">
        <p class="eyebrow">AI Agents directory</p>
        <h1>36 specialized capabilities.<br /><span>3 AI departments. 1 unified business platform.</span></h1>
        <p class="lead">
          AI Workforce is one platform made of three AI departments that work in order — Marketing brings customers in, Sales
          turns them into orders and Business Management gets your team to deliver. Inside each department, specialised
          agents handle one job each, all sharing one intelligence layer.
        </p>
        <ol class="flow-pills" aria-label="The order of work">
          <li style="--c: var(--mkt)"><i aria-hidden="true"></i>Marketing AI · 12</li>
          <li style="--c: var(--sales)"><i aria-hidden="true"></i>Sales AI · 12</li>
          <li style="--c: var(--ops)"><i aria-hidden="true"></i>Business Management AI · 12</li>
        </ol>
        <p class="agents-note">Capabilities planned for launch. Early-access members help decide what ships first.</p>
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

      <div class="agent-groups">{''.join(cards_html)}
      </div>

      <section class="connect section" id="connect" aria-labelledby="connect-title">
        <div class="section-head">
          <p class="eyebrow">One ecosystem</p>
          <h2 class="h2" id="connect-title">How the departments connect.</h2>
          <p class="lead">Agents don’t work alone. Each hand-off passes the customer, the history and the next step along — so nothing is lost.</p>
        </div>
        <ol class="connect-flow">
          <li style="--c: var(--mkt)">
            <p class="eyebrow">Marketing → Sales</p>
            <h3>Every enquiry becomes a lead.</h3>
            <p>The <b>Lead Generation Agent</b> captures enquiries from posts, ads and messages and hands them to the <b>Lead Qualification Agent</b>, which scores each one. The <b>Prospecting Agent</b> adds new buyers it finds on its own.</p>
          </li>
          <li style="--c: var(--sales)">
            <p class="eyebrow">Sales → Business Management</p>
            <h3>Every won order becomes work for your team.</h3>
            <p>The <b>Order Management Agent</b> hands won orders to the <b>Task &amp; Workflow Agent</b>, which assigns the work. Inventory, Procurement and Invoice &amp; Payment agents prepare the materials and the bill.</p>
          </li>
          <li style="--c: var(--ops)">
            <p class="eyebrow">Back to you</p>
            <h3>One report, one control centre.</h3>
            <p>The <b>Business Intelligence Agent</b> reports results to you, and the <b>Customer Retention Agent</b> brings repeat orders back to Sales — closing the loop.</p>
          </li>
        </ol>
        <div class="connect-layer">
          <b>One shared intelligence layer</b>
          <span>Business knowledge · Customer database and CRM · Communication history · Scheduling and automation · Performance analytics · Human approval and escalation</span>
          <a href="/#platform">See the platform architecture →</a>
        </div>
      </section>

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
open(ROOT + '/agents.html', 'w', encoding='utf-8').write(page)

# ---------- Inject the footer into the home page ----------
idx = open(ROOT + '/index.html', encoding='utf-8').read()
i = idx.index('    <footer class="foot">')
j = idx.index('    </footer>\n', i) + len('    </footer>\n')
idx = idx[:i] + FOOTER + idx[j:]
open(ROOT + '/index.html', 'w', encoding='utf-8').write(idx)
print('agents:', sum(len(d[6]) for d in DEPTS))
