"""Cocktail Basics and How-To's / Which Glass Is Which?: every glass on our menu, what it's for, and the drinks that go in it.

    python3 tools/art/glasses_scenes.py

Writes src/pages/cocktails-how-to/glasses/: story.html, copy.md, page.json, page.css, cast.svg (each glass, with a drink
from the menu in it, for its card) and scenes/lineup.svg (the hero: the glasses lined up on the bar).
The lists of drinks come straight from menu_drinks.py, so they stay true as the menu changes. The hub's door icon
(glasses-icon) is drawn in howto_scenes.py.

Nov 29 2026: CLAUDE'S DRAFT, waiting on Philip (his idea: "we should have a glasses page explaining all the different
types of cocktail glasses"). The few history facts are from Claude's memory, not yet checked.
"""
import html
import json
import pathlib
import sys
from art import *
from menu_art import at, glass, countertop, TWINKLE_CSS
import menu_drinks as MD
from menu_pages import icon as drink_icon, iced

REPO = pathlib.Path(__file__).resolve().parents[2]
D = REPO / 'src/pages/cocktails-how-to/glasses'
sys.path.insert(0, str(REPO / 'tools'))
import build   # page_words: the copy file is the page's own words, one per line

BY_GLASS = {}
for d in MD.DRINKS:
    BY_GLASS.setdefault(d['glass'], []).append(d)

# each glass: its name, the drink drawn in it, and its card's words (Also called / Use it for / Why this shape / a note)
GLASSES = [
    ('rocks', dict(name='The Rocks Glass', drink='old-fashioned',
        aka='an Old Fashioned glass, or a lowball.',
        use='drinks served over ice, and a spirit neat or on the rocks.',
        why='short and sturdy, with a heavy bottom and room for one big cube.')),
    ('coupe', dict(name='The Coupe', drink='daiquiri',
        use='drinks served “up”: shaken or stirred with ice, then strained into the glass with no ice at all.',
        why='the stem keeps your warm hand off a cold drink, and the wide, shallow bowl is hard to spill.',
        note='Chill it first. Fill it with ice water while you make the drink, or keep a couple in the freezer.')),
    ('highball', dict(name='The Highball', drink='tom-collins',
        aka='a Collins glass. (A Collins is a little taller and skinnier, but they do the same job.)',
        use='tall drinks, with lots of ice and something bubbly.',
        why='tall and narrow, so the ice keeps it cold and the bubbles last.')),
    ('martini', dict(name='The Martini Glass', drink='martini',
        aka='a cocktail glass.',
        use='drinks served up, just like a coupe.',
        why='that V looks great. It also spills easily.',
        note='No martini glass? Every one of these is just as good in a coupe.')),
    ('flute', dict(name='The Champagne Flute', drink='french-75',
        use='drinks topped with Champagne or sparkling wine.',
        why='tall and narrow, so the bubbles last.')),
    ('wine', dict(name='The Wine Glass', drink='aperol-spritz',
        use='spritzes.',
        why='a big bowl, with room for ice, wine and a splash of soda.')),
    ('copper-mug', dict(name='The Copper Mug', drink='moscow-mule',
        use='the Moscow Mule.',
        why='copper gets frosty cold, fast. And it\'s been the Mule\'s signature since the drink was invented, back in the 1940s.')),
    ('julep-cup', dict(name='The Julep Cup', drink='mint-julep',
        use='the Mint Julep.',
        why='packed with crushed ice, a silver or pewter cup frosts over on the outside.',
        note='Hold it by the rim or the bottom, so you don\'t melt the frost.')),
    ('hurricane', dict(name='The Hurricane Glass', drink='hurricane',
        use='the Hurricane, and other big, fruity tropical drinks.',
        why='it\'s shaped like an old hurricane lamp. That\'s where the drink got its name.')),
    ('buena-vista', dict(name='The Irish Coffee Glass', drink='irish-coffee',
        aka='a Buena Vista glass, after the San Francisco bar that made the Irish Coffee famous in America.',
        use='hot coffee drinks.',
        why='a little stemmed glass that can take the heat, so you can see the coffee and the cream on top.')),
    ('mug', dict(name='The Mug', drink='hot-toddy',
        use='warm drinks.',
        why='a handle, so you don\'t burn your hands.',
        note='Any coffee mug works.')),
]
BIG = ['rocks', 'coupe', 'highball']
assert {k for k, _ in GLASSES} == set(BY_GLASS), set(BY_GLASS) ^ {k for k, _ in GLASSES}


def esc(t):
    return html.escape(t, quote=False)


def card(kind, g):
    s = [f'  <section class="recipe-card tool-card glass-card" id="{kind}" aria-label="Glass: {esc(g["name"])}">',
         '    <p class="rc-kicker">Cocktail Basics · Glasses</p>',
         f'    <p class="rc-name">{esc(g["name"])}</p>',
         f'    <svg class="tool-pic" aria-hidden="true"><use href="#glass-{kind}"/></svg>']
    rows = ([f'<b>Also called:</b> {esc(g["aka"])}'] if 'aka' in g else []) + [f'<b>Use it for:</b> {esc(g["use"])}', f'<b>Why this shape:</b> {esc(g["why"])}']
    s.append('    <p class="rc-glass">' + '<br>'.join(rows) + '</p>')
    if 'note' in g:
        s.append(f'    <p class="rc-note">{esc(g["note"])}</p>')
    drinks = sorted(BY_GLASS[kind], key=lambda d: d['name'])
    s += ['    <p class="rc-glass glass-on"><b>On our menu:</b></p>',
          '    <ul class="glass-drinks">' + ''.join(f'<li><a href="@page:cocktail-menu/{d["slug"]}">{esc(d["name"])}</a></li>' for d in drinks) + '</ul>',
          '  </section>']
    return s


def story():
    total = len(MD.DRINKS)
    big = sum(len(BY_GLASS[k]) for k in BIG)
    s = ['<h1><small class="h1-lead">Cocktail Basics and How-To\'s:</small> Which Glass Is <span>Which?</span></h1>', '',
         '<div class="flow">',
         '  <figure class="fig" id="s-lineup"><div class="sheet"><!--scene:lineup--></div></figure>', '',
         '  <p class="t">Every drink on our menu tells you what glass it goes in.</p>',
         '  <p class="t">Here\'s what each one is, and why the drink goes in it.</p>',
         '  <p class="punch">The good news? You really only need three.</p>',
         f'  <p class="t">Rocks glasses, coupes and highballs cover {big} of the {total} drinks on our menu.</p>',
         '  <p class="t"><strong>Start with these:</strong></p>', '']
    for kind, g in GLASSES:
        if kind == BIG[-1]:
            s += card(kind, g) + ['', '  <p class="t"><strong>And the rest of the cabinet:</strong></p>',
                                  '  <p class="t">Nice to have. A few drinks really want them.</p>', '']
        else:
            s += card(kind, g) + ['']
    s += ['  <p class="punch">Don\'t have the right glass? Use what you\'ve got.</p>',
          '  <p class="t">It\'s your bar!</p>', '',
          '  <aside class="callout">',
          '    <p><strong>Now fill them up with our interactive cocktail menu!</strong></p>',
          '    <p class="go"><a href="@page:cocktail-menu">→ The Cocktail Menu</a></p>',
          '  </aside>', '',
          '  <nav class="end-doors" aria-label="Where next">',
          '    <p class="back"><a href="../index.html">← Back to Cocktail Basics and How-To\'s</a></p>',
          '  </nav>',
          '</div>']
    return '\n'.join(s) + '\n'


# ---------------------------------------------------------------- the hero: the glasses lined up on the bar, a drink in each
def lineup():
    row = [('highball', 'tom-collins', 42), ('flute', 'french-75', 84), ('coupe', 'daiquiri', 128), ('rocks', 'old-fashioned', 182),
           ('martini', 'martini', 240), ('wine', 'aperol-spritz', 294), ('copper-mug', 'moscow-mule', 338)]
    bar = wash('<rect x="0" y="0" width="400" height="236" fill="#efe3d0"/>') + countertop(184)
    out = bar
    for kind, slug, x in row:
        d = MD.BY_SLUG[slug]
        out += at(x, 186, glass(kind, f'lineup-{slug}', d['color'], d['garnish'], iced=iced(d), foam=d.get('foam', False),
                                layers=d.get('layers'), top=d.get('level'), crushed=d.get('ice') or d.get('crushed', False)), .9)
    out += sparkle(112, 70, 6, 'twinkle') + sparkle(216, 78, 5.5, 'twinkle d2') + sparkle(336, 72, 5, 'twinkle d3')
    label = (f'Seven glasses lined up on the bar, a drink in each: a Tom Collins in a highball, a French 75 in a Champagne flute, '
             'a Daiquiri in a coupe, an Old Fashioned in a rocks glass, a Martini in a martini glass, an Aperol Spritz in a wine glass, '
             'and a Moscow Mule in a copper mug.')
    return svg_view(out, label, '12 40 378 180')


def main():
    (D / 'scenes').mkdir(parents=True, exist_ok=True)
    (D / 'scenes' / 'lineup.svg').write_text(lineup() + '\n')
    (D / 'cast.svg').write_text('    <!-- Which Glass Is Which?: each glass with a drink from the menu in it, for its card. Written by tools/art/glasses_scenes.py. -->\n'
                                + ''.join(f'    <symbol id="glass-{kind}" viewBox="0 0 120 120">{drink_icon(MD.BY_SLUG[g["drink"]])}</symbol>\n' for kind, g in GLASSES))
    css = ["/* Cocktail Basics and How-To's / Which Glass Is Which? Written by tools/art/glasses_scenes.py; edit it there. */",
           TWINKLE_CSS,
           '/* a glass card: the recipe card, with the glass drawn in its top corner (as the Tools page) */',
           '.tool-card{display:flow-root;scroll-margin-top:5rem}',
           '.tool-pic{float:right;width:5.4rem;height:5.4rem;margin:.1rem -.2rem .2rem .5rem}',
           '.tool-card .rc-glass{line-height:28px}',
           '/* the drinks on our menu that go in it: little tags, each a link to its recipe */',
           '.glass-card .glass-on{margin-top:.7rem}',
           '.glass-drinks{list-style:none;margin:.35rem 0 0;padding:0;display:flex;flex-wrap:wrap;gap:.4rem .4rem;clear:both}',
           '.glass-drinks a{display:inline-block;font:700 .84rem/1 var(--body);color:#3a2532;background:#f3e4d0;border-radius:999px;padding:.42rem .66rem;text-decoration:none;'
           'box-shadow:inset 0 0 0 1.5px #e2cdb2}',
           '.glass-drinks a:hover,.glass-drinks a:focus-visible{background:#ecd5b8}']
    (D / 'page.css').write_text('\n'.join(css) + '\n')
    (D / 'page.json').write_text(json.dumps({
        'title': "Which Glass Is Which? · Cocktail Basics and How-To's · The Bottle and the Bartender",
        'description': 'Rocks glass, coupe, highball and the rest: what each glass is for, and the drinks on our menu that go in it.',
        'label': "Cocktail Basics and How-To's / Which Glass Is Which?"}, indent=2, ensure_ascii=False) + '\n')
    page = story()
    (D / 'story.html').write_text(page)
    head = ["# Cocktail Basics and How-To's / Which Glass Is Which?: copy", '',
            '# One line per line of text on the page, in order. Illustrations are not included.',
            '# Written by tools/art/glasses_scenes.py; edit the words there. The drinks under each glass come from the menu.',
            '# Nov 29 2026: CLAUDE\'S DRAFT, waiting on Philip (his idea: "we should have a glasses page explaining all the different types of cocktail glasses").',
            '# Facts from Claude\'s memory, NOT yet checked: the Buena Vista and the Irish Coffee, the Mule\'s copper mug in the 1940s, the hurricane lamp.']
    (D / 'copy.md').write_text('\n'.join(head + [''] + build.page_words(page)) + '\n')
    print('wrote', D, ':', len(GLASSES), 'glasses')


if __name__ == '__main__':
    main()
