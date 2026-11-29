"""The shape of a standard bottle page's words, for bottle_words_whiskey.py and bottle_words_more.py (bottles.py merges them into PAGES).

P(shape, glass, cap, label, side, quick, card, opener, story, bartender, drinks, sources)
  shape, glass, cap, label: the bottle, drawn (bottle_pages.SHAPES; a word on the label, never a logo)
  side: the drink poured beside it: a drink on our menu ('margarita'), or a pour (bottle_pages.SIDES: 'neat', 'rocks', 'highball'...)
  quick: the Cabinet Card's quick line; card: its Style, Founded, Made and Ownership
  opener, story, bartender: lines of the page, in order: a string, ('punch', text), or ('quote', text)
  drinks: the drinks on our menu it goes in; sources: (title, url) the facts were checked against (none yet: from memory)
"""


def P(shape, glass, cap, label, side, quick, card, opener, story, bartender, drinks=(), sources=()):
    return dict(art=dict(shape=shape, glass=glass, cap=cap, label=label, side=side), quick=list(quick),
                card=list(zip(('Style', 'Founded', 'Made', 'Ownership'), card)), opener=list(opener), story=list(story),
                bartender=list(bartender), drinks=list(drinks), sources=list(sources))
