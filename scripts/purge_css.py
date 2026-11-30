# -*- coding: utf-8 -*-
"""Remove CSS rules whose class selectors are not used anywhere in the site.

Scans every HTML page, the JS in src/ and the Python generators for class-name tokens, then drops each selector
that references a class never seen. A rule is removed only when all of its selectors are unused. Rules with no
class selectors (elements, ids, attributes, :root, @keyframes, @font-face) are always kept.

Usage: python scripts/purge_css.py .            (dry run: prints what would be removed)
       python scripts/purge_css.py . --write    (rewrites src/style.css)
"""
import glob
import os
import re
import sys

ROOT = sys.argv[1]
WRITE = '--write' in sys.argv
CSS = os.path.join(ROOT, 'src', 'style.css')

sources = (glob.glob(os.path.join(ROOT, '*.html')) + glob.glob(os.path.join(ROOT, 'ai-employees', '*.html')) +
           glob.glob(os.path.join(ROOT, 'public', '*.html')) + glob.glob(os.path.join(ROOT, 'src', '*.js')) +
           glob.glob(os.path.join(ROOT, 'scripts', '*.py')) + glob.glob(os.path.join(ROOT, 'scripts', 'agents', '*.py')))
used = set()
for f in sources:
    if f.endswith('purge_css.py'):
        continue
    used.update(re.findall(r'[A-Za-z][A-Za-z0-9_-]*', open(f, encoding='utf-8').read()))


def selector_used(sel):
    core = re.sub(r':not\([^)]*\)', '', sel)            # classes inside :not() don't decide anything
    core = re.sub(r'::?[a-z-]+(\([^)]*\))?', '', core)  # strip pseudo classes / elements
    classes = re.findall(r'\.([A-Za-z_][A-Za-z0-9_-]*)', core)
    return all(c in used for c in classes)


def strip_comments(css):
    return re.sub(r'/\*.*?\*/', '', css, flags=re.S)


def parse(css, i=0, depth=0):
    """Return list of (prelude, body_or_children) and end index. Children for at-rules with nested blocks."""
    items = []
    n = len(css)
    while i < n:
        j = css.find('{', i)
        k = css.find('}', i)
        if k != -1 and (j == -1 or k < j):     # end of current block
            return items, k + 1
        if j == -1:
            break
        prelude = css[i:j].strip()
        if prelude.startswith('@media') or prelude.startswith('@supports') or prelude.startswith('@container'):
            children, i = parse(css, j + 1, depth + 1)
            items.append((prelude, children))
        else:
            # find matching brace (bodies may contain nested braces only for @keyframes)
            d, m = 1, j + 1
            while d and m < n:
                if css[m] == '{':
                    d += 1
                elif css[m] == '}':
                    d -= 1
                m += 1
            items.append((prelude, css[j + 1:m - 1]))
            i = m
    return items, i


removed = []


def emit(items, indent=''):
    out = []
    for prelude, body in items:
        if isinstance(body, list):
            inner = emit(body, indent + '  ')
            if inner.strip():
                out.append(f'{indent}{prelude} {{\n{inner}{indent}}}\n')
            else:
                removed.append(prelude)
            continue
        if prelude.startswith('@'):
            out.append(f'{indent}{prelude} {{{body}}}\n')
            continue
        sels = [s.strip() for s in prelude.split(',') if s.strip()]
        keep = [s for s in sels if selector_used(s)]
        if not keep:
            removed.append(prelude)
            continue
        if len(keep) < len(sels):
            removed.extend(s for s in sels if s not in keep)
        out.append(f'{indent}{(",\n" + indent).join(keep)} {{{body}}}\n')
    return ''.join(out)


src = open(CSS, encoding='utf-8').read()
items, _ = parse(strip_comments(src))
result = emit(items)
print(f'selectors/rules removed: {len(removed)}')
print(f'size: {len(src) // 1024} KB -> {len(result) // 1024} KB')
if WRITE:
    open(CSS, 'w', encoding='utf-8').write('/* Veltrix styles. Unused rules removed by scripts/purge_css.py. */\n' + result)
    print('written')
else:
    for r in removed[:40]:
        print('  -', r[:90].replace('\n', ' '))
