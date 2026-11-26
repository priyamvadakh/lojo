"""Drapewell workspace: turn data/drapewell-review.md (the full Review export, as tables) into
assets/drapewell-review.js. Text is kept exactly as written; nothing is shortened or rewritten."""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'data', 'drapewell-review.md')
# optional: draft answers for To review items, same block format as the Approved tab (#### R<n>. …)
ANSWERS = os.path.join(HERE, 'data', 'drapewell-review-answers.md')
OUT = os.path.join(os.path.dirname(HERE), 'assets', 'drapewell-review.js')

TAGS = [
    ('Post-installation', 'After fitting: repairs, warranty, motors and remotes not working, cleaning, complaints and refunds.'),
    ('Pre-installation', 'After paying, before fitting: production, delivery dates, scheduling or moving the installation, changes to the order.'),
    ('Pre-payment', 'Before the customer pays: products, fabrics, prices, quotes, offers, booking a home visit and measuring.'),
]
# The prototype is public: drafts with business details (prices, discounts, codes, bank details,
# addresses, links, names) are left out, and the Review queue keeps the first 1,000 of the rest.
SENSITIVE = re.compile('|'.join([
    r'\b(AED|Dhs?|dirhams?)\s?\d', r'\d[\d,.]*\s?(AED|dhs?|dirhams?)\b',          # prices
    r'\d+\s?%\s?(off|discount)', r'\b(promo|coupon|voucher|discount)\s?code\b',   # offers and codes
    r'\bIBAN\b', r'\bAE\d{2}\s?\d{3}', r'\bbank (account|transfer details)\b',     # bank details
    r'(\+?971|\b05\d)[\s-]?\d{1,3}[\s-]?\d{3}[\s-]?\d{3,4}', r'[\w.+-]+@[\w-]+\.\w+',  # phone, email
    r'https?://', r'www\.', r'\.ae\b', r'\.com\b',                                  # links
    r'\b(warehouse|showroom|office) (is )?(located|at)\b', r'\bAl Quoz\b', r'\bstreet\b', r'\bbuilding\b',  # addresses
    r'\b(Mr|Mrs|Ms)\.? [A-Z]',                                                     # names
]), re.I)
REVIEW_MAX = 1000
# Places and partner brands in the demo are swapped for made-up ones, so the client can't be recognised.
ANON = [
    ('United Arab Emirates', 'Norland'), ('Ras Al Khaimah', 'North Talen'), ('Abu Dhabi', 'Oskvik'), ('Dubai Marina', 'Harbour District'),
    ('Palm Jumeirah', 'Palm Isle'), ('Arabian Ranches', 'Greenfields'), ('Business Bay', 'Canal Quarter'), ('Al Ain', 'Brekka'),
    ('Dubai', 'Vellmar'), ('Sharjah', 'Talen'), ('Fujairah', 'Eastport'), ('Jumeirah', 'Seaview'), ('Mirdif', 'Hillcrest'),
    ('JLT', 'Lakeside'), ('JVC', 'Garden Village'), ('Damac', 'Northline Homes'), ('Emaar', 'Crestway'),
    ('Emiratis', 'Norlanders'), ('Emirati', 'Norlandic'), ('Emirates', 'Norland'), ('UAE', 'Norland'),
    ('Tabby', 'PayLater'), ('Tamara', 'SplitPay'), ('dirhams', 'krona'), ('dirham', 'krona'), ('AED', 'NOK'), ('Eid', 'the holidays'),
]
_ANON_RE = re.compile('|'.join(r'\b' + re.escape(a) + r'\b' for a, _ in ANON), re.I)
_ANON_MAP = {a.lower(): b for a, b in ANON}


def anon(v):
    """Swap place and brand names in every string of a record (recursively)."""
    if isinstance(v, str):
        return _ANON_RE.sub(lambda m: _ANON_MAP[m.group(0).lower()], v)
    if isinstance(v, list):
        return [anon(x) for x in v]
    if isinstance(v, dict):
        return {k: anon(x) for k, x in v.items()}
    return v


def safe(*texts):
    return not any(t and SENSITIVE.search(t) for t in texts)


def safe_row(r):
    cites = r.get('citations') or (r.get('sources') if isinstance(r.get('sources'), list) else []) or []
    return safe(r.get('question'), r.get('answerMd'), *[(c.get('quote') or '') + ' ' + (c.get('title') or '') + ' ' + (c.get('heading') or '') for c in cites])


SRC_RE = re.compile(r'^\[(\d+)\] (.+?) \(([a-z_]+)\)(?: — (.+?))? — "(.*)"$')


def tag(v):
    v = v.strip()
    return None if v == 'No tag' else v


def blocks(part, letter):
    """#### A1. Question / Tag: … · Sources: N[ · Approved: date] / answer / Sources: / [n] Title (origin) — heading — "quote" """
    out = []
    for block in re.split(r'\n(?=#### %s\d+\. )' % letter, '\n' + part)[1:]:
        lines = block.strip('\n').split('\n')
        m = re.match(r'^#### %s(\d+)\. (.*)$' % letter, lines[0])
        meta = re.match(r'^Tag: (.+?) · Sources: (\d+)(?: · Approved: (\S+))?$', lines[1])
        if not m or not meta:
            raise ValueError('Drapewell: cannot read block header: ' + lines[0][:80])
        cut = lines.index('Sources:') if 'Sources:' in lines else len(lines)
        sources = []
        for l in lines[cut + 1:]:
            if not l.strip():
                continue
            s = SRC_RE.match(l)
            if not s:
                raise ValueError('Drapewell: cannot read source line: ' + l[:80])
            sources.append({'n': int(s[1]), 'title': s[2], 'origin': s[3], 'heading': s[4], 'quote': s[5]})
        if len(sources) != int(meta[2]):
            raise ValueError('Drapewell %s%s: %d sources, expected %s' % (letter, m[1], len(sources), meta[2]))
        out.append({'n': m[1], 'question': m[2], 'tag': tag(meta[1]), 'sources': sources, 'approvedAt': meta[3],
                    'answerMd': '\n'.join(lines[2:cut]).strip('\n')})
    return out


def build():
    text = open(SRC, encoding='utf-8').read()
    data = text.split('\n# DATA\n', 1)[1]
    rev_part, rest = data.split('### Tab: Approved', 1)
    ap_part, hu_part = rest.split('### Tab: Human', 1)

    rows = lambda part: [l.split(' | ') for l in part.splitlines() if re.match(r'^\d+ \| ', l)]
    review = [{'id': 'rv-' + r[0], 'n': int(r[0]), 'question': r[1], 'sources': int(r[2]), 'tag': tag(r[3]), 'state': 'to_review'} for r in rows(rev_part)]
    human = [{'id': 'hu-' + r[0], 'n': int(r[0]), 'question': r[1], 'asked': int(r[2]), 'tag': tag(r[3]), 'state': 'human'} for r in rows(hu_part)]

    approved = [{'id': 'ap-' + b['n'], 'question': b['question'], 'tag': b['tag'], 'sources': b['sources'],
                 'approvedAt': b['approvedAt'], 'answerMd': b['answerMd'], 'state': 'approved'} for b in blocks(ap_part, 'A')]

    # draft answers for To review items, when that file exists
    drafts = 0
    if os.path.exists(ANSWERS):
        key = lambda v: re.sub(r'\s+', ' ', v.replace('\u2019', "'")).strip().lower()
        by_q = {}
        for r in review:
            by_q.setdefault(key(r['question']), []).append(r)
        unmatched = []
        for b in blocks(open(ANSWERS, encoding='utf-8').read(), 'R'):
            # same question twice in the queue: fill the first one still empty
            r = next((x for x in by_q.get(key(b['question']), []) if 'answerMd' not in x), None)
            if not r:
                unmatched.append(b['question'])
                continue
            r['answerMd'], r['citations'] = b['answerMd'], b['sources']
            drafts += 1
        if unmatched:
            print('  %d answers match no To review row, e.g. %r' % (len(unmatched), unmatched[0][:70]))

    # checks from the prompt
    per_tag = {}
    for r in review:
        per_tag[r['tag'] or 'No tag'] = per_tag.get(r['tag'] or 'No tag', 0) + 1
    want = {'Post-installation': 326, 'Pre-installation': 744, 'Pre-payment': 988, 'No tag': 141}
    assert (len(review), len(approved), len(human)) == (2199, 6, 113), (len(review), len(approved), len(human))
    assert per_tag == want, per_tag
    n0 = len(review)
    review = [r for r in review if safe_row(r)][:REVIEW_MAX]
    approved = [r for r in approved if safe_row(r)]
    human = [r for r in human if safe_row(r)]
    print('  kept %d of %d drafts (no business details, first %d)' % (len(review), n0, REVIEW_MAX))
    global KEPT_Q
    KEPT_Q = {re.sub(r'\s+', ' ', r['question'].replace('\u2019', "'")).strip().lower() for r in review}

    out = anon({'tags': [{'name': n, 'description': d} for n, d in TAGS], 'review': review, 'approved': approved, 'human': human})
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write('// Generated by _src/drapewell.py from _src/data/drapewell-review.md. Do not edit by hand.\n')
        f.write('window.DRAPEWELL_REVIEW = ' + json.dumps(out, ensure_ascii=False, separators=(',', ':')) + ';\n')
    print('wrote assets/drapewell-review.js', len(review), 'to review (%d with a draft answer),' % drafts, len(approved), 'approved,', len(human), 'human')


QSRC = os.path.join(HERE, 'data', 'drapewell-questions-gaps.md')
QOUT = os.path.join(os.path.dirname(HERE), 'assets', 'drapewell-questions.js')
QSTATES = ['Draft in review', 'Drafting', 'Nothing answers it yet', 'Failed', 'Answered', 'Left out']


def build_questions():
    """data/drapewell-questions-gaps.md (Questions & gaps, as tables) -> assets/drapewell-questions.js"""
    text = open(QSRC, encoding='utf-8').read().split('\n# DATA\n', 1)[1]
    qpart, gpart = text.split('\n## Gaps', 1)
    questions, gaps = [], []
    for line in qpart.splitlines():
        if not re.match(r'^\d+ \| ', line):
            continue
        f = line.split(' | ')
        # a question or a source name can contain " | ": find the State column by its value
        si = next((i for i in range(2, len(f)) if f[i] in QSTATES), None)
        if si is None or len(f) < si + 4:
            raise ValueError('Drapewell question %s: cannot find its state' % f[0])
        state, asked, tg, srcs = f[si], f[si + 1], f[si + 2], ' | '.join(f[si + 3:])
        sources = []
        for x in srcs.split(' ;; '):
            x = x.strip()
            if not x or x in ('—', '-'):
                continue
            origin, _, name = x.partition(' · ')
            sources.append({'origin': origin, 'name': name})
        questions.append({'id': 'q-' + f[0], 'n': int(f[0]), 'text': ' | '.join(f[1:si]), 'state': state,
                          'asked': int(asked), 'tag': tag(tg), 'sources': sources})
    for line in gpart.splitlines():
        if not re.match(r'^\d+ \| ', line):
            continue
        f = line.split(' | ')
        if len(f) != 5:
            raise ValueError('Drapewell gap %s: expected 5 columns, got %d' % (f[0], len(f)))
        gaps.append({'id': 'g-' + f[0], 'n': int(f[0]), 'topic': f[1], 'why': f[2], 'mentions': int(f[3]), 'state': f[4].strip()})

    by_state = {}
    for q in questions:
        by_state[q['state']] = by_state.get(q['state'], 0) + 1
    assert len(questions) == 2972, len(questions)
    assert by_state == {'Drafting': 706, 'Draft in review': 2208, 'Failed': 50, 'Left out': 2, 'Answered': 6}, by_state
    assert len(gaps) == 100 and sum(g['state'] == 'open' for g in gaps) == 99, len(gaps)
    # same rule as the drafts; a question "in review" stays only if its draft stayed
    key = lambda v: re.sub(r'\s+', ' ', v.replace('\u2019', "'")).strip().lower()
    questions = [q for q in questions if safe(q['text']) and (q['state'] != 'Draft in review' or key(q['text']) in KEPT_Q)]
    gaps = [g for g in gaps if safe(g['topic'], g['why'])]

    with open(QOUT, 'w', encoding='utf-8') as f:
        f.write('// Generated by _src/drapewell.py from _src/data/drapewell-questions-gaps.md. Do not edit by hand.\n')
        f.write('window.DRAPEWELL_QUESTIONS = ' + json.dumps(anon({'questions': questions, 'gaps': gaps}), ensure_ascii=False, separators=(',', ':')) + ';\n')
    print('wrote assets/drapewell-questions.js', len(questions), 'questions,', len(gaps), 'gaps')


KEPT_Q = set()

if __name__ == '__main__':
    build()
    build_questions()
