# -*- coding: utf-8 -*-
"""Generate profile.html (/profile): the pre-launch business profile that briefs the three AI employees.

Reuses the head, nav and footer of ai-workforce.html so the page matches the site.
Usage: python scripts/build_profile.py .   (run after scripts/agents/build_workforce.py)
"""
import html
import os
import re
import sys

ROOT = sys.argv[1]
e = lambda s: html.escape(str(s), quote=True)  # noqa: E731
src = open(os.path.join(ROOT, 'ai-workforce.html'), encoding='utf-8').read()
head = src[: src.index('<main id="main">')]
footer = src[src.index('    <footer class="footer">'):src.index('    </footer>\n') + len('    </footer>\n')]
BASE = 'https://ai-workforce-waitlist-seven.vercel.app'
head = re.sub(r'<title>.*?</title>', '<title>Business profile — brief your AI employees | AI Workforce</title>', head, flags=re.S)
head = re.sub(r'(<meta\s+name="description"\s+content=")[^"]*(")',
              r'\1Tell us about your business so Marketing AI, Sales AI and Business Management AI can be set up with your context at launch.\2', head, flags=re.S)
head = head.replace(f'{BASE}/ai-workforce"', f'{BASE}/profile"').replace(' class="is-on" aria-current="page"', '')
head = head.replace('<head>', '<head>\n    <meta name="robots" content="noindex" />', 1)


def text(name, label, ph='', area=False, maxlen=120):
    tag = (f'<textarea name="{name}" rows="3" maxlength="{maxlen}" placeholder="{e(ph)}"></textarea>' if area
           else f'<input name="{name}" maxlength="{maxlen}" placeholder="{e(ph)}" />')
    return f'<label class="pf-field"><span>{e(label)}</span>{tag}</label>'


def select(name, label, opts):
    o = ''.join(f'<option>{e(x)}</option>' for x in opts)
    return f'<label class="pf-field"><span>{e(label)}</span><select name="{name}"><option value="">Choose…</option>{o}</select></label>'


def choices(name, label, opts, kind='checkbox', hint=''):
    o = ''.join(f'<label class="pf-chip"><input type="{kind}" name="{name}" value="{e(x)}" /><span>{e(x)}</span></label>' for x in opts)
    h = f'<small>{e(hint)}</small>' if hint else ''
    return f'<fieldset class="pf-choices"><legend>{e(label)} {h}</legend><div>{o}</div></fieldset>'


STEPS = [
    ('Your business', 'The basics every AI employee starts from.', [
        text('business_name', 'Business name', 'e.g. Kaveri Thermal Pvt Ltd', maxlen=80),
        select('industry', 'Industry', ['Manufacturing', 'Trading or distribution', 'Services', 'Retail', 'Other']),
        text('city', 'City or region', 'e.g. Pune', maxlen=60),
        select('team_size', 'Team size', ['Just me', '2–10', '11–50', '51–200', '200+']),
    ]),
    ('What you sell, and to whom', 'Marketing AI and Sales AI use this to find and speak to the right buyers.', [
        text('sells', 'Your main products or services', 'e.g. Aluminium heat sinks and extrusion profiles', area=True, maxlen=300),
        text('customers', 'Who your best customers are', 'e.g. Electronics and telecom manufacturers', area=True, maxlen=300),
        text('territory', 'Where you sell', 'e.g. Maharashtra, Gujarat and Karnataka', maxlen=120),
    ]),
    ('Your goals', 'What should your AI employees focus on first?', [
        choices('goals', 'Pick up to 3', ['More enquiries', 'Better lead follow-up', 'Faster quotations', 'More repeat orders',
                                          'On-time delivery', 'Control of stock and purchases', 'A clear view of the business', 'Less admin work'],
                hint='(up to 3)'),
    ]),
    ('Your brand', 'How Marketing AI and Sales AI should sound when they speak for you.', [
        choices('tone', 'Tone of voice', ['Professional', 'Friendly', 'Technical', 'Premium'], kind='radio'),
        text('brand_notes', 'Anything to always say or never say', 'e.g. Always mention ISO 9001. Never promise delivery under 7 days.', area=True, maxlen=400),
        choices('languages', 'Languages your customers use', ['English', 'Hindi', 'Marathi', 'Gujarati', 'Tamil', 'Other']),
    ]),
    ('Your tools and preferences', 'So the AI employees fit around how you already work.', [
        choices('tools', 'Tools you use today', ['Excel or Google Sheets', 'Tally', 'Zoho', 'WhatsApp Business', 'Gmail or Outlook',
                                                 'IndiaMART or TradeIndia', 'Instagram or Facebook', 'LinkedIn', 'An ERP', 'None yet']),
        choices('approval', 'Before anything goes out to customers', ['I approve everything first', 'Routine messages can go; I approve the rest',
                                                                      'Decide later'], kind='radio'),
        text('hours', 'When customers may be contacted', 'e.g. Mon–Sat, 10 AM – 7 PM', maxlen=80),
    ]),
]
steps = ''.join(f'''
          <fieldset class="pf-step" data-step="{i + 1}"{'' if i == 0 else ' hidden'}>
            <legend class="pf-step-title"><span>Step {i + 1} of {len(STEPS) + 1}</span>{e(t)}</legend>
            <p class="pf-step-sub">{e(sub)}</p>
            {''.join(fields)}
          </fieldset>''' for i, (t, sub, fields) in enumerate(STEPS))

page = head + f'''<main id="main" class="profile-page">
      <section class="pf-hero">
        <p class="eyebrow">Business profile · pre-launch</p>
        <h1>Brief your AI employees.</h1>
        <p class="lead">Tell us about your business so Marketing AI, Sales AI and Business Management AI can be set up with your context at launch. It takes about two minutes, and every question is optional.</p>
      </section>

      <div class="pf-wrap">
        <p class="pf-gate" data-profile-gate hidden>Join the waitlist first, so this profile is linked to your place in line. <a href="/#join">Join the waitlist →</a></p>
        <p class="pf-safe">Please don't enter passwords, bank or card details, or your customers' personal information.</p>
        <div class="pf-progress" aria-hidden="true"><i data-profile-bar></i></div>
        <form class="pf-form" data-profile-form novalidate>{steps}
          <section class="pf-step" data-step="{len(STEPS) + 1}" hidden aria-labelledby="pf-review-title">
            <h2 class="pf-step-title" id="pf-review-title"><span>Step {len(STEPS) + 1} of {len(STEPS) + 1}</span>Review and save</h2>
            <div class="pf-summary" data-profile-summary></div>
            <h3 class="pf-access-title">Who would use what <span class="status status--soon">Planned</span></h3>
            <p class="pf-step-sub">Your profile becomes shared business context. Each AI employee would get only the parts its work needs.</p>
            <div class="table-wrap"><table class="pf-access" data-profile-access></table></div>
          </section>
          <p class="pf-status" role="status" data-profile-status></p>
          <div class="pf-nav">
            <button type="button" class="btn btn--ghost" data-profile-back hidden>Back</button>
            <button type="button" class="btn btn--dark" data-profile-next>Next</button>
            <button type="submit" class="btn btn--dark" data-profile-save hidden>Save my business profile</button>
          </div>
        </form>
      </div>
    </main>

{footer}
    <script type="module" src="/src/profile.js"></script>
  </body>
</html>
'''
open(os.path.join(ROOT, 'profile.html'), 'w', encoding='utf-8').write(page)
print('profile.html written')
