"""The Spirits List and its standard bottle pages, built from bottles.py.

    python3 tools/art/bottle_pages.py

Writes, for every bottle in bottles.PAGES:
  src/pages/spirits-list/<slug>/  story.html, copy.md, page.json, page.css, scenes/bottle.svg
for every category (bottles.CATEGORIES), a page of its bottles, each card with its parent company up top:
  src/pages/spirits-list/<category slug>/  (the same files; scenes/shelf.svg)
and the Spirits List itself (src/pages/spirits-list/story.html, copy.md, cast.svg, page.css): a door per category
(Philip, Nov 28 2026: a door per category, so 79 bottles don't make one endless page).

A standard bottle page: the parent company over the name, the bottle on the bar, the Cabinet Card, the Bottle's Story,
the Bartender's Perspective (with the drinks on our menu it goes in), and the rest of its family. The fullest stories
(Maker's Mark) keep their own hand-built pages; bottles.HOME says where those live.
"""
import html
import json
import pathlib
import re
import sys
from art import *
from menu_art import at, glass, label_text, bottle, bitters, wheel, TWINKLE_CSS
from front_scenes import backbar, counter, COUNTER, more_bottles
import bottles as B
import menu_drinks as MD

REPO = pathlib.Path(__file__).resolve().parents[2]
SL = REPO / 'src/pages/spirits-list'
sys.path.insert(0, str(REPO / 'tools'))
import build   # page_words: the copy file is the page's own words, one per line

OWNER = {r[1]: r[3] for r in B.ROSTER}
NAME = {r[1]: r[0] for r in B.ROSTER}
CAT = dict(B.CATEGORIES)


def home(slug):
    """Where a written bottle's page is, as an @page slug; None if it isn't written yet."""
    if slug in B.HOME:
        return B.HOME[slug]
    return f'spirits-list/{slug}' if slug in B.PAGES else None


# ---------------------------------------------------------------- the bottles, drawn (base at 0, 0; a word label, never a logo)
SHAPES = {   # outline, label box (y, h, w), cap
    # round shoulders, a longish neck: Jameson's green bottle
    'shoulder': ('M-14 0 L-14 -40 Q-14 -48 -6 -52 L-5 -64 L5 -64 L6 -52 Q14 -48 14 -40 L14 0Z', (-35, 20, 25), 'M-5.6 -71 h11.2 v8 h-11.2Z'),
    # square shoulders, a short neck: Cointreau's square bottle, seen face on
    'square': ('M-16 0 L-16 -40 L-13 -43.5 L-5 -45 L-5 -53 L5 -53 L5 -45 L13 -43.5 L16 -40 L16 0Z', (-33, 20, 28), 'M-6 -60 h12 v8 h-12Z'),
    # a flask: rounded, a little wider in the middle, a stubby neck and a wooden stopper (Woodford Reserve)
    'flask': ('M-14 0 Q-17.5 -20 -15.5 -36 Q-13.5 -46 -5 -49 L-4.5 -58 L4.5 -58 L5 -49 Q13.5 -46 15.5 -36 Q17.5 -20 14 0Z', (-34, 22, 26), 'M-5.2 -66 h10.4 v9 h-10.4Z'),
    # tall and straight, sloped shoulders, a long neck: most whiskey, gin and vodka
    'tall': ('M-13 0 L-13 -50 Q-13 -56 -6 -59 L-5 -72 L5 -72 L6 -59 Q13 -56 13 -50 L13 0Z', (-41, 22, 23), 'M-5.6 -79 h11.2 v8 h-11.2Z'),
    # a wine bottle: narrower, high round shoulders, the longest neck (cognac, vermouth, Lillet)
    'wine': ('M-12 0 L-12 -46 Q-12 -54 -5 -57 L-4.5 -73 L4.5 -73 L5 -57 Q12 -54 12 -46 L12 0Z', (-37, 22, 21), 'M-5 -80 h10 v8 h-10Z'),
    # short and wide, a stubby neck (tequila, Hendrick's, Chartreuse)
    'squat': ('M-17 0 L-17 -30 Q-17 -38 -8 -40 L-6 -46 L6 -46 L8 -40 Q17 -38 17 -30 L17 0Z', (-27, 18, 30), 'M-6.6 -53 h13.2 v8 h-13.2Z'),
    # round-bodied, wider at the hip than the shoulder (Blanton's, Crown Royal, Tanqueray, Baileys)
    'round': ('M-13 0 Q-19 -14 -17 -28 Q-14 -40 -5 -42 L-5 -54 L5 -54 L5 -42 Q14 -40 17 -28 Q19 -14 13 0Z', (-31, 18, 27), 'M-5.6 -61 h11.2 v8 h-11.2Z'),
    # an old medicine bottle: straight sides, round shoulders, a short neck (Absolut)
    'apothecary': ('M-15 0 L-15 -44 Q-15 -52 -5 -53 L-5 -60 L5 -60 L5 -53 Q15 -52 15 -44 L15 0Z', (-37, 22, 27), 'M-5.6 -66 h11.2 v7 h-11.2Z'),
}
GROW = {'bitters': 1.3}   # a dasher bottle is little: drawn a bit bigger, so it doesn't vanish on the bar


def size(a, s):
    """Scale s for a bottle the height of Jameson's (71 to the top of the cap); a taller bottle is drawn a little smaller, so it fits."""
    if a['shape'] in GROW:
        return s * GROW[a['shape']]
    top = -float(SHAPES[a['shape']][2].split()[1])
    return s * min(1, 71 / top)

# the drink poured beside the bottle: a drink on our menu, by its slug (drawn as the menu draws it), or one of these
SIDES = {
    'neat': dict(kind='rocks', color='#c98a3c', level=-22),
    'rocks': dict(kind='rocks', color='#d9a65a', iced=True),
    'highball': dict(kind='highball', color='#ecd9a0', garnish=['lemon-twist'], iced=True),
    'shot': dict(kind='rocks', color='#a8521e', level=-20),
    'cream': dict(kind='rocks', color='#d9c2a0', iced=True),
    'collins': 'tom-collins', 'mule': 'moscow-mule', 'stormy': 'dark-and-stormy', 'spritz': 'aperol-spritz', 'espresso': 'espresso-martini',
}


def bottle_art(a):
    if a['shape'] == 'bitters':   # a dasher bottle (menu_art's), its foot moved up to 0
        return at(0, -18, bitters('', a['glass'])) + label_text(a['label'], 20, -19.5, 13)
    d, (ly, lh, lw), cap = SHAPES[a['shape']]
    label = f'<rect x="{-lw / 2:g}" y="{ly}" width="{lw}" height="{lh}" rx="1.6"'
    return (wash(f'<path d="{d}" fill="{a["glass"]}"/>{label} fill="#fbf3e3"/><path d="{cap}" fill="{a["cap"]}"/>')
            + lines(f'<path d="{d}" stroke-width="2"/>{label} stroke-width="1.5"/><path d="{cap}" stroke-width="1.5"/>', boil=False)
            + lines(f'<path d="M-10 {ly - 6} Q-11 -14 -9.5 -6" stroke="#ffffff" stroke-width="2.2" opacity=".55"/>', boil=False)
            + label_text(a['label'], lw, ly, lh))


def side(s):
    """The side drink as a glass spec: kind, color, garnish, iced, crushed, level (and foam, layers, for a drink off the menu)."""
    s = SIDES.get(s, s) if isinstance(s, str) else s
    s = SIDES.get(s, s) if isinstance(s, str) else s
    if isinstance(s, dict):
        return s
    d = MD.BY_SLUG[s]
    served_iced = any((a[0] == 'ice' and a[1] == 'glass') or a[0] == 'dump' for _, acts in d['steps'] for a in acts)   # as menu_pages.iced
    layers = [(.68, 1, '#5a2e14')] if s == 'dark-and-stormy' else d.get('layers')
    return dict(kind=d['glass'], color=d['color'], garnish=d['garnish'], iced=served_iced, crushed=bool(d.get('ice') or d.get('crushed')),
                level=d.get('level'), foam=d.get('foam', False), layers=layers)


SIDE_SCALE = {'coupe': 1.8, 'martini': 1.55, 'rocks': 1.45, 'highball': 1.3, 'flute': 1.25, 'copper-mug': 1.3, 'wine': 1.15, 'mug': 1.35, 'julep-cup': 1.4,
              'hurricane': 1.25, 'buena-vista': 1.15}   # menu_pages.HERO_SCALE: so every glass sits beside the bottle at about the same size


def side_glass(slug, s):
    s = side(s)
    g = glass(s['kind'], f'{slug}-side', s['color'], s.get('garnish', ()), iced=s.get('iced', False), crushed=s.get('crushed', False),
              top=s.get('level'), foam=s.get('foam', False), layers=s.get('layers'))
    return g, .74 * SIDE_SCALE[s['kind']] / SIDE_SCALE['rocks']


def icon(slug, a):
    halo = wash('<ellipse cx="60" cy="72" rx="34" ry="44" fill="#f6e3a8" opacity=".6"/>')
    return halo + at(60, 114, bottle_art(a), size(a, 1.42)) + sparkle(98, 28, 6) + sparkle(22, 48, 4.5)


def hero(slug, a):
    glow = wash(f'<ellipse cx="196" cy="{COUNTER - 34}" rx="40" ry="56" fill="#f6e3a8" opacity=".6"/>')
    sp = sparkle(150, 54, 5.5, 'twinkle') + sparkle(248, 50, 5, 'twinkle d2') + sparkle(262, 108, 4, 'twinkle d3')
    g, gs = side_glass(slug, a['side'])
    return svg_view(backbar + counter + glow + at(192, COUNTER, bottle_art(a), size(a, 1.5)) + at(240, COUNTER, g, gs) + sp,
                    f'A bottle of {NAME[slug]} on the bar in a little pool of light, a drink poured beside it, the back bar behind', '84 24 232 150')


# ---------------------------------------------------------------- words
def esc(t):
    return html.escape(t, quote=False).replace('&amp;amp;', '&amp;')


def line(t):
    if isinstance(t, tuple) and t[0] == 'punch':
        return f'  <p class="punch">{t[1]}</p>'
    if isinstance(t, tuple) and t[0] == 'quote':
        return f'  <figure class="quote"><blockquote><p>{t[1]}</p></blockquote></figure>'
    return f'  <p class="t">{t}</p>'


def name_list(items):
    return items[0] if len(items) == 1 else ', '.join(items[:-1]) + ' and ' + items[-1]


def h1(slug):
    *first, last = NAME[slug].split(' ')
    pre = (' '.join(first) + ' ') if first else ''
    return f'<h1><small class="h1-kicker">{esc(OWNER[slug])}</small><br>{esc(pre)}<span>{esc(last)}.</span></h1>'


def drink_doors(slug, drinks):
    doors = []
    for i, d in enumerate(drinks):
        name = MD.BY_SLUG[d]['name']
        last_odd = i == len(drinks) - 1 and len(drinks) % 2
        if last_odd:
            doors.append(f'    <a class="door wide" href="@page:cocktail-menu/{d}"><svg class="door-icon" aria-hidden="true"><use href="#{d}-icon"/></svg>'
                         f'<span class="door-text"><span class="door-label">{esc(name)}</span></span></a>')
        else:
            doors.append(f'    <a class="door" href="@page:cocktail-menu/{d}"><svg class="door-icon" aria-hidden="true"><use href="#{d}-icon"/></svg>'
                         f'<span class="door-label">{esc(name)}</span></a>')
    return [f'  <nav class="doors" aria-label="Drinks with {esc(NAME[slug])}">'] + doors + ['  </nav>']


def family(slug):
    owner = OWNER[slug]
    kin = sorted((r for r in B.ROSTER if r[3] == owner and r[1] != slug), key=lambda r: r[0].lower().removeprefix('the '))
    if not kin:
        return []
    names = [f'<a class="inline-go in-sentence" href="@page:{home(r[1])}">{esc(r[0])}</a>' if home(r[1]) else esc(r[0]) for r in kin]
    return [f'  <h2>More from {esc(owner)}</h2>',
            f'  <p class="t">{esc(owner)} also owns {name_list(names)}.</p>']


def bottle_page(slug):
    p = B.PAGES[slug]
    quick = ' '.join(f'<span>{"· " if i else ""}{esc(q)}</span>' for i, q in enumerate(p['quick']))
    s = [h1(slug), '', '<div class="flow">']
    s += [line(t) for t in p['opener']]
    s += ['', '  <figure class="fig" id="s-bottle"><div class="sheet"><!--scene:bottle--></div></figure>', '',
          '  <details class="cabinet-card" id="cabinet">',
          f'    <summary><span class="cc-head"><span class="cc-name">Cabinet Card</span><br><span class="cc-quick">{quick}</span></span></summary>',
          '    <dl>'] + [f'      <dt>{esc(k)}</dt><dd>{esc(v)}</dd>' for k, v in p['card']] + ['    </dl>', '  </details>', '']
    s += ["  <h2>The Bottle's Story</h2>"] + [line(t) for t in p['story']] + ['']
    s += ["  <h2>The Bartender's Perspective</h2>"] + [line(t) for t in p['bartender']]
    if p.get('drinks'):
        s += [f'  <p class="t"><strong>Make it with {esc(NAME[slug])}:</strong></p>'] + drink_doors(slug, p['drinks'])
    s += [''] + family(slug)
    cat = B.BY_SLUG[slug][2]
    s += ['', '  <nav class="end-doors" aria-label="Where next">', f'    <p class="back"><a href="@page:spirits-list/{B.CAT_SLUG[cat]}">← Back to {esc(CAT[cat])}</a></p>', '  </nav>', '</div>']
    return '\n'.join(s) + '\n'


def copy_md(story, head):
    words = build.page_words(story)
    return '\n'.join(head + [''] + words) + '\n'


def write_bottle(slug):
    p = B.PAGES[slug]
    d = SL / slug
    (d / 'scenes').mkdir(parents=True, exist_ok=True)
    story = bottle_page(slug)
    (d / 'story.html').write_text(story)
    (d / 'scenes' / 'bottle.svg').write_text(hero(slug, p['art']) + '\n')
    (d / 'page.css').write_text(f'/* The Spirits List / {NAME[slug]}. Written by tools/art/bottle_pages.py; edit it there. */\n' + TWINKLE_CSS + '\n')
    (d / 'page.json').write_text(json.dumps({
        'title': f'{NAME[slug]} · The Spirits List · The Bottle and the Bartender',
        'description': f'{NAME[slug]}: the bottle\'s story, and the bartender\'s perspective.',
        'label': f'The Spirits List / {NAME[slug]}'}, indent=2, ensure_ascii=False) + '\n')
    head = [f'# The Spirits List / {NAME[slug]}: copy', '',
            '# One line per line of text on the page, in order. Illustrations are not included.',
            '# Written by tools/art/bottle_pages.py from tools/art/bottles.py; edit the words there.',
            "# Nov 28 2026: CLAUDE'S DRAFT, waiting on Philip. " + ('Facts checked against:' if p['sources'] else
                                                                  "Facts from Claude's memory, NOT yet checked: check them before this goes live.")
            ] + [f'#   {t}: {u}' for t, u in p['sources']]
    (d / 'copy.md').write_text(copy_md(story, head))


# ---------------------------------------------------------------- the Spirits List: a door per category
def cat_icons():
    """Door icons for the categories: the Spirits 101 lesson icons where one fits, drawn here where none does."""
    s101 = (REPO / 'src/pages/spirits-101/cast.svg').read_text()
    borrow = {'bourbon': 'bourbon-icon', 'scotch': 'scotch-icon', 'agave': 'tequila-icon', 'rum': 'rum-icon', 'brandy': 'brandy-icon', 'liqueur': 'liqueur-icon'}
    out = {}
    for key, sym in borrow.items():
        inner = re.search(rf'<symbol id="{sym}" viewBox="0 0 120 120">(.*?)</symbol>', s101, flags=re.S).group(1)
        out[key] = inner.replace(f'id="s101-', f'id="sl-{key}-').replace('url(#s101-', f'url(#sl-{key}-')
    out['world'] = (at(28, 112, bottle('spirit', '#5e8a4a', 'Irish'), 1.02) + at(60, 112, bottle('liqueur', '#c98a3c', 'Japan'), 1.02, 0)
                    + at(93, 112, bottle('tall', '#b9792c', 'Canada'), 1.0) + sparkle(104, 24, 5))
    out['gin'] = at(40, 112, bottle('spirit', '#d9ece9', 'Gin'), 1.3) + at(84, 112, bottle('tall', '#eef4f6', 'Vodka'), 1.3) + sparkle(16, 28, 5)
    out['aperitivo'] = (at(38, 112, bottle('liqueur', '#c0262d', 'Bitter'), 1.2) + at(82, 112, bottle('wine', '#6e2a24', 'Vermouth'), 1.12)
                        + at(100, 104, wheel('orange', 9), 1) + sparkle(18, 26, 5))
    out['bitters'] = at(42, 96, bitters('bitters', '#7d2f2a'), 1.45) + at(82, 100, bitters('bitters', '#b3202a'), 1.3) + sparkle(104, 24, 5) + sparkle(16, 34, 4)
    return out


def written(key):
    return [r for r in B.ROSTER if r[2] == key and home(r[1])]


def card(r):
    name, slug, _, owner, _ = r
    pic = '<!--scene:makers-door-->' if slug == 'makers-mark' else f'<svg class="door-icon" aria-hidden="true"><use href="#{slug}-bottle"/></svg>'
    return (f'    <a class="door wide" href="@page:{home(slug)}">{pic}<span class="door-text"><span class="door-kicker">{esc(owner)}</span><br>'
            f'<span class="door-label">{esc(name)}</span></span></a>')


SHELF = {   # the bottles standing on each category's shelf (at most six; the rest are a door away)
    'bourbon': ['blantons', 'buffalo-trace', 'makers-mark', 'woodford-reserve', 'wild-turkey', 'bulleit'],
    'scotch': ['the-glenlivet', 'glenfiddich', 'johnnie-walker', 'lagavulin', 'laphroaig', 'monkey-shoulder'],
    'world': ['bushmills', 'redbreast', 'jameson', 'crown-royal', 'hibiki', 'yamazaki'],
    'agave': ['espolon', 'don-julio', 'patron', 'casamigos', 'del-maguey-vida', 'jose-cuervo'],
    'gin': ['beefeater', 'bombay-sapphire', 'tanqueray', 'hendricks', 'titos', 'absolut'],
    'rum': ['captain-morgan', 'appleton-estate', 'bacardi', 'goslings', 'mount-gay', 'malibu'],
    'brandy': ['hennessy', 'lairds-applejack'],
    'liqueur': ['luxardo-maraschino', 'grand-marnier', 'cointreau', 'green-chartreuse', 'st-germain', 'kahlua'],
    'aperitivo': ['carpano-antica', 'campari', 'aperol', 'lillet-blanc', 'fernet-branca', 'martini-and-rossi'],
    'bitters': ['angostura', 'peychauds'],
}


FRONT = ['campari', 'jameson', 'johnnie-walker', 'makers-mark', 'patron', 'tanqueray', 'hennessy']   # the Spirits List's own shelf: a bottle from all over


def shelf_scene(key):
    """The category's shelf (or, key None, the Spirits List's): up to seven written bottles in a pool of light on the bar,
    and while some are still to come, a few bottles with question marks beside them."""
    if key is None:
        here = [B.BY_SLUG[s] for s in FRONT if home(s)]
        pick = here
    else:
        here = written(key)
        pick = [B.BY_SLUG[s] for s in SHELF.get(key, []) if home(s)] or here[:6]
    n = len(pick)
    gap, sc = (36, .95) if n <= 4 else (30, .82) if n <= 6 else (27, .76)
    xs = [200 + gap * (i - (n - 1) / 2) for i in range(n)]
    shown = ''
    for x, r in zip(xs, pick):
        if r[1] == 'makers-mark':
            shown += generic_bottle(x, COUNTER, sc, swap='makers-bottle-sm')
        else:
            a = B.PAGES[r[1]]['art']
            shown += at(x, COUNTER, bottle_art(a), size(a, sc))
    more = len([r for r in B.ROSTER if key in (None, r[2]) and home(r[1])]) < len([r for r in B.ROSTER if key in (None, r[2])])
    waiting = ''.join(at(x, COUNTER, bottle(shape, color, '?'), s) for x, shape, color, s in
                      ((112, 'wine', '#6b3326', .7), (138, 'tall', '#cfe6df', .72), (276, 'spirit', '#c98a3c', .7), (302, 'liqueur', '#b8621f', .74))) if more and n <= 4 else ''
    glow = wash(f'<ellipse cx="200" cy="{COUNTER - 30}" rx="{40 + gap * (n - 1) / 2:g}" ry="48" fill="#f6e3a8" opacity=".6"/>')
    sp = sparkle(150, 64, 5.5, 'twinkle') + sparkle(250, 56, 5, 'twinkle d2') + sparkle(232, 112, 4, 'twinkle d3')
    names = name_list([r[0] for r in pick])
    rest = ', more bottles with question marks on their labels beside them' if waiting else ''
    where = f'The {CAT[key]} shelf' if key else "The back bar's shelves of bottles. On the bar in front"
    return svg_view(backbar + counter + glow + waiting + shown + sp, f'{where}: {names} in a pool of light{rest}', '84 24 232 150')


def write_category(key):
    title, slug = CAT[key], B.CAT_SLUG[key]
    here = written(key)
    more = len([r for r in B.ROSTER if r[2] == key]) - len(here)
    d = SL / slug
    (d / 'scenes').mkdir(parents=True, exist_ok=True)
    *first, last = title.split(' ')
    pre = (' '.join(first) + ' ') if first else ''
    s = [f'<h1><small class="h1-lead">The Spirits List:</small> {esc(pre)}<span>{esc(last)}.</span></h1>', '', '<div class="flow">',
         '  <figure class="fig" id="s-shelf"><div class="sheet"><!--scene:shelf--></div></figure>',
         f'  <p class="t">These are the <em>{esc(title)}</em> bottles.</p>',
         '  <p class="t">Pick one, and I\'ll tell you its story.</p>', '',
         f'  <nav class="doors bottles" aria-label="{esc(title)}">'] + [card(r) for r in here] + ['  </nav>']
    if more:
        s += ['  <nav class="doors" aria-label="Still to come">',
              '    <div class="door soon wide" aria-disabled="true"><svg class="door-icon" aria-hidden="true"><use href="#more-bottles-icon"/></svg>'
              f'<span class="door-text"><span class="door-label">{more} more {"bottle" if more == 1 else "bottles"}</span><span class="stamp">Coming soon</span></span></div>',
              '  </nav>']
    s += ['', '  <nav class="end-doors" aria-label="Where next">', '    <p class="back"><a href="@page:spirits-list">← Back to the Spirits List</a></p>', '  </nav>', '</div>']
    story = '\n'.join(s) + '\n'
    (d / 'story.html').write_text(story)
    (d / 'scenes' / 'shelf.svg').write_text(shelf_scene(key) + '\n')
    if any(r[1] == 'makers-mark' for r in here):   # Maker's Mark's card shows the bottle itself (drawn by front_scenes.py)
        (d / 'scenes' / 'makers-door.svg').write_text((SL / 'scenes' / 'makers-door.svg').read_text())
    (d / 'page.css').write_text(f'/* The Spirits List / {title}. Written by tools/art/bottle_pages.py; edit it there. */\n' + TWINKLE_CSS + '\n'
                                '.flow .doors .door-icon{width:96px;height:96px}.flow .doors .door.wide .door-icon{width:96px;height:96px}\n')
    (d / 'page.json').write_text(json.dumps({'title': f'{title} · The Spirits List · The Bottle and the Bartender',
                                             'description': f'The {title} on the Spirits List: pick a bottle, and hear its story.',
                                             'label': f'The Spirits List / {title}'}, indent=2, ensure_ascii=False) + '\n')
    head = [f'# The Spirits List / {title}: copy', '',
            '# One line per line of text on the page, in order. Illustrations are not included.',
            '# Written by tools/art/bottle_pages.py from tools/art/bottles.py.',
            "# Nov 28 2026: CLAUDE'S DRAFT, waiting on Philip (\"These are the...\" follows the Cocktail Menu's sections)."]
    (d / 'copy.md').write_text(copy_md(story, head))


def spirits_list():
    icons = cat_icons()
    s = ['<h1>The Spirits <span>List.</span></h1>', '', '<div class="flow">',
         '  <figure class="fig" id="s-shelf"><div class="sheet"><!--scene:shelf--></div></figure>',
         '  <p class="punch">Here\'s what\'s on the shelf so far.</p>',
         '  <p class="t">Pick a shelf, then a bottle, and I\'ll tell you its story.</p>', '',
         '  <nav class="doors" aria-label="Pick a shelf">']
    for key, title in B.CATEGORIES:
        if written(key):
            s.append(f'    <a class="door" href="@page:spirits-list/{B.CAT_SLUG[key]}"><svg class="door-icon" aria-hidden="true"><use href="#{key}-shelf-icon"/></svg>'
                     f'<span class="door-label">{esc(title)}</span></a>')
        else:
            s.append(f'    <div class="door soon" aria-disabled="true"><svg class="door-icon" aria-hidden="true"><use href="#{key}-shelf-icon"/></svg>'
                     f'<span class="door-label">{esc(title)}</span><span class="stamp">Coming soon</span></div>')
    s += ['  </nav>', '',
          '  <nav class="end-doors" aria-label="Where next">', '    <p class="back"><a href="@home">← Back to The Bar</a></p>', '  </nav>', '</div>']
    story = '\n'.join(s) + '\n'
    (SL / 'story.html').write_text(story)
    (SL / 'scenes' / 'shelf.svg').write_text(shelf_scene(None) + '\n')
    head = ['# The Spirits List: copy', '',
            '# One line per line of text on the page, in order. Illustrations are not included.',
            '# Written by tools/art/bottle_pages.py from tools/art/bottles.py.',
            '# Nov 3 2026: "Spirits List" is Philip\'s (the front page\'s "Peek at the Spirits List"). CLAUDE\'S DRAFT, waiting on Philip: everything else.',
            '# Nov 28 2026: a door per category (Philip: one page of 79 bottles would be WAAAY too long); the category names are the bottle doc\'s.']
    (SL / 'copy.md').write_text(copy_md(story, head))

    # the cast: the category doors, each bottle's card, "More bottles", and the menu's drink icons the bottle pages link to
    menu_cast = (REPO / 'src/pages/cocktail-menu/cast.svg').read_text()
    want = sorted({d for p in B.PAGES.values() for d in p.get('drinks', [])})
    drinks = ''.join('    ' + re.search(rf'<symbol id="{d}-icon".*?</symbol>', menu_cast, flags=re.S).group(0) + '\n' for d in want)
    (SL / 'cast.svg').write_text('    <!-- The Spirits List: door icons (shelves, bottles, and the drinks they go in). Written by tools/art/bottle_pages.py. -->\n'
                                 + f'    <symbol id="more-bottles-icon" viewBox="0 0 120 120">{more_bottles}</symbol>\n'
                                 + ''.join(f'    <symbol id="{key}-shelf-icon" viewBox="0 0 120 120">{v}</symbol>\n' for key, v in icons.items())
                                 + ''.join(f'    <symbol id="{slug}-bottle" viewBox="0 0 120 120">{icon(slug, p["art"])}</symbol>\n' for slug, p in B.PAGES.items())
                                 + drinks)
    (SL / 'page.css').write_text('/* The Spirits List: scene motion and the shelf doors. Written by tools/art/bottle_pages.py; edit it there. */\n' + TWINKLE_CSS + '\n'
                                 '.flow .doors .door-icon{width:96px;height:96px}.flow .doors .door.wide .door-icon{width:96px;height:96px}\n')


if __name__ == '__main__':
    for slug in B.PAGES:
        write_bottle(slug)
    for key, _ in B.CATEGORIES:
        if written(key):
            write_category(key)
    spirits_list()
    print('spirits list,', sum(1 for k, _ in B.CATEGORIES if written(k)), 'shelves and', len(B.PAGES), 'bottle pages written')
