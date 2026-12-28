#!/usr/bin/env python3
"""Write a before/after log of content changes, taken from git.

Usage, from the repository root:
  python3 notes/before-after.py BASE HEAD notes/changes/NAME.md "Title"

Refuses to overwrite, so that ticked boxes are not lost. Review frontmatter is left out.
Reasons come from the findings tables in notes/model-review.md.
"""
import difflib, os, re, subprocess, sys

ALIAS = {
    'RC & RL Filters': 'rc-and-rl-filters', 'Temperature & Drift': 'temperature-and-drift',
    'Decoupling & Bypassing': 'decoupling-and-bypassing', 'Formula Reference': 'formulas',
    'Antenna Tuning & Trimming': 'antenna-tuning-and-trimming', 'Clocking & Jitter': 'clocking-and-jitter',
    'Thévenin & Norton': 'thevenin-norton', 'Energy, Fields & Loads': 'energy-and-loads',
    "Kirchhoff's Laws": 'kirchhoffs-laws', 'Notation & Schematics': 'notation-schematics',
    'SI Units & Prefixes': 'si-units-prefixes', 'Watchdogs & Recovery': 'watchdogs-and-recovery',
    'Is My Instrument Rated': 'instrument-ratings', 'Isolation or Differential': 'isolation-differential',
    'Automotive': 'automotive-power-domain',
    'Class AB Output Stage': 'class-ab-output-stage', 'The Complete Linear Architecture': 'complete-linear-architecture',
    'THD & Noise Floor': 'thd-noise-floor', 'Calibration & Compensation': 'calibration-compensation',
    'ESR, Leakage & Gain': 'esr-leakage-gain', 'Short Between Nets': 'short-between-nets',
    'Conducted or Radiated': 'conducted-radiated', 'Voltage Under Load': 'voltage-correct-under-load',
    'Digital Multimeter': 'dmm', 'Bulk Cap & Battery': 'bulk-cap-battery',
    'Shielding & Rerouting': 'shielding-rerouting', 'Distortion & Clipping': 'distortion-clipping',
    'Rise & Fall Time': 'rise-fall-time',
    'Field Failure Modes': 'component-field-failures', 'Common Failure Modes': 'failure-modes-and-patterns',
    'Breakout & Adapter Cables': 'breakout-adapter-cables', 'Tools & Fixtures': 'tools-and-fixtures',
    'ESD & Transients': 'esd-transient-protection',
    'RF Connectors and Transitions': 'rf-connectors-and-transitions',
}
ORDER = {'Unsafe': 0, 'Wrong': 1, 'Misleading': 2, 'Imprecise': 3}


def git(*a):
    return subprocess.run(['git', *a], check=True, capture_output=True, text=True).stdout


def slug(name):
    return ALIAS.get(name) or re.sub(r'[^a-z0-9]+', '-', name.lower().replace('&', 'and')).strip('-')


def reasons():
    """slug -> [(severity, claim, problem, evidence)]"""
    out = {}
    for line in open('notes/model-review.md'):
        c = [x.strip() for x in re.split(r'(?<!\\)\|', line)[1:-1]]
        if len(c) == 7 and c[0].startswith('20'):
            pages, row = c[1], (c[5], c[2], c[3], c[4])
        elif len(c) == 4 and c[2] in ORDER:
            pages, row = c[0], (c[2], '', c[1], '')
        else:
            continue
        names = re.findall(r'\*([^*]+)\*', pages) + (['glossary'] if 'glossary' in pages else [])
        for n in names:
            out.setdefault(slug(n), []).append(row)
    return out


def body(rev, path):
    try:
        t = git('show', f'{rev}:{path}')
    except subprocess.CalledProcessError:
        return []
    if path.endswith('.md'):
        t = re.sub(r'\A(---\n.*?)review:\n(?:  [^\n]*\n)+', r'\1', t, flags=re.S)
    return t.split('\n')


def trim(a, b):
    """Drop sentences that a changed line shares with its replacement."""
    if a.lstrip().startswith('|') or b.lstrip().startswith('|'):
        return a, b
    A, B = (re.split(r'(?<=[.!?:]) (?=\S)', x) for x in (a, b))
    x, y = [], []
    for op, i, j, k, l in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
        if op != 'equal':
            x.append(' '.join(A[i:j])); y.append(' '.join(B[k:l]))
    return ' […] '.join(filter(None, x)), ' […] '.join(filter(None, y))


def quote(lines):
    lines = [re.sub(r'^> ?', '', l).replace('[!WARNING]', '**Warning**') for l in lines if l.strip() not in ('', '>')]
    return '\n>\n'.join('> ' + l.strip().replace('|', '\\|') for l in lines) if lines else '> *(nothing)*'


def main():
    base, head, out, title = sys.argv[1:5]
    if os.path.exists(out):
        sys.exit(f'{out} exists. Move it away first; it may hold review ticks.')
    why, pages = reasons(), []
    for path in git('diff', '--name-only', base, head, '--', 'content', 'data').split():
        a, b = body(base, path), body(head, path)
        blocks = []
        for op, i, j, k, l in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
            if op == 'equal':
                continue
            old, new = [x for x in a[i:j] if x.strip()], [x for x in b[k:l] if x.strip()]
            pairs = [([o], [n]) for o, n in zip(old, new)] if len(old) == len(new) else [(old, new)]
            for o, n in pairs:
                if len(o) == len(n) == 1:
                    s, t = trim(o[0], n[0]); o, n = [s] if s else [], [t] if t else []
                if o or n:
                    head_ = next((x.lstrip('# ') for x in reversed(b[:k + 1]) if x.startswith('#')), '')
                    blocks.append((head_, o, n))
        if not blocks:
            continue
        m = re.search(r'^title: "?(.*?)"?$', git('show', f'{head}:{path}'), re.M) if path.endswith('.md') else None
        name = os.path.splitext(os.path.basename(path))[0]
        if name == '_index':
            name = os.path.basename(os.path.dirname(path))
        names = dict.fromkeys([name] + ([slug(m.group(1))] if m else []))  # filename, then title
        rows = sorted([r for n_ in names for r in why.get(n_, [])] if path.startswith('content') else [], key=lambda r: ORDER[r[0]])
        pages.append((path, m.group(1) if m else path, rows, blocks))
    pages.sort(key=lambda p: (min([ORDER[r[0]] for r in p[2]] or [9]), p[0]))
    n = sum(len(p[3]) for p in pages)
    w = [f'# {title}\n', f'{n} changes on {len(pages)} pages, taken from git (`{git("rev-parse", "--short", base).strip()}` to '
         f'`{git("rev-parse", "--short", head).strip()}`). Pages with an unsafe finding come first. '
         'Only the sentences that changed are shown; […] marks text left out. Tick a page once you have checked it.\n',
         '**Why** lists the findings logged for the page in [model-review.md](../model-review.md), all sessions included.\n']
    for path, t, rows, blocks in pages:
        w.append(f'## {t}\n\n- [ ] Checked · [`{path}`](../../{path})\n')
        if rows:
            w.append('**Why**\n\n' + '\n'.join(f'- **{s}:** ' + (f'"{c}" → ' if c else '') + p + (f' *({e})*' if e else '')
                                              for s, c, p, e in rows) + '\n')
        for i, (h, o, nn) in enumerate(blocks, 1):
            w.append(f'### {i}. {h}\n\n**Before**\n\n{quote(o)}\n\n**After**\n\n{quote(nn)}\n')
    open(out, 'w').write('\n'.join(w))
    print(out, n, 'changes', len(pages), 'pages; without a logged reason:', [p[0] for p in pages if not p[2]])


main()
