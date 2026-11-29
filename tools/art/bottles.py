"""The Spirits List: every bottle we mean to cover, and the words for the ones that are written.

ROSTER is the first version's 79 bottles (Philip, Nov 28 2026; the doc "The Spirits List: 79 Bottles" tracks their status).
Each is (name, slug, category, parent company, why it's here). Ownership was checked Nov 28 2026.

PAGES holds the bottles that have a page: the cabinet card, the bottle's story, the bartender's perspective and the
drinks on our menu it goes in. bottle_pages.py builds them (python3 tools/art/bottle_pages.py).
Maker's Mark has its own hand-built pages (makers-mark/); it's listed here so it shows on the Spirits List and in its family.

Nov 28 2026: CLAUDE'S DRAFTS, waiting on Philip: everything in PAGES. Jameson, Cointreau and Woodford Reserve (below) were
checked against the sources in each bottle's 'sources' (see its copy.md). The other 75 (bottle_words_whiskey.py and
bottle_words_more.py, merged in at the bottom) were written from memory, and get checked before they go live.
"""

CATEGORIES = [   # the Spirits List's sections, in order: each a door on the Spirits List, with its own page of bottles (Philip, Nov 28)
    ('bourbon', 'Bourbon & American Whiskey'),
    ('scotch', 'Scotch'),
    ('world', 'Irish, Japanese & Canadian Whisky'),
    ('agave', 'Tequila & Mezcal'),
    ('gin', 'Gin & Vodka'),
    ('rum', 'Rum'),
    ('brandy', 'Brandy & Cognac'),
    ('liqueur', 'Liqueurs'),
    ('aperitivo', 'Aperitivo, Amaro & Vermouth'),
    ('bitters', 'Bitters'),
]
CAT_SLUG = {   # where each category's page lives: spirits-list/<slug>/
    'bourbon': 'bourbon-and-american-whiskey', 'scotch': 'scotch', 'world': 'irish-japanese-and-canadian-whisky',
    'agave': 'tequila-and-mezcal', 'gin': 'gin-and-vodka', 'rum': 'rum', 'brandy': 'brandy-and-cognac',
    'liqueur': 'liqueurs', 'aperitivo': 'aperitivo-amaro-and-vermouth', 'bitters': 'bitters',
}

SGS, DIAGEO, PERNOD, SAZERAC, BACARDI, CAMPARI = 'Suntory Global Spirits', 'Diageo', 'Pernod Ricard', 'Sazerac', 'Bacardi', 'Campari Group'
BF, HH, WGS, MH, REMY, BECLE, BRANCA = 'Brown-Forman', 'Heaven Hill', 'William Grant & Sons', 'Moët Hennessy', 'Rémy Cointreau', 'Becle', 'Fratelli Branca'

ROSTER = [
    # Bourbon & American Whiskey
    ("Basil Hayden", 'basil-hayden', 'bourbon', SGS, "The light, high-rye one, named for an 18th-century distiller"),
    ("Blanton's", 'blantons', 'bourbon', 'Age International', "The first single-barrel bourbon; the horse stoppers spell its name"),
    ("Booker's", 'bookers', 'bourbon', SGS, "Booker Noe's uncut barrel-proof, first given away as gifts"),
    ("Buffalo Trace", 'buffalo-trace', 'bourbon', SAZERAC, "Kept distilling through Prohibition, \"for medicinal purposes\""),
    ("Bulleit", 'bulleit', 'bourbon', DIAGEO, "The frontier bottle on almost every bar rail"),
    ("Eagle Rare", 'eagle-rare', 'bourbon', SAZERAC, "Buffalo Trace's 10-year-old"),
    ("Elijah Craig", 'elijah-craig', 'bourbon', HH, "The charred-barrel legend"),
    ("Evan Williams", 'evan-williams', 'bourbon', HH, "Named for one of Kentucky's first distillers"),
    ("Four Roses", 'four-roses', 'bourbon', 'E. & J. Gallo', "The rose-corsage legend; decades sold only overseas"),
    ("Jack Daniel's", 'jack-daniels', 'bourbon', BF, "Tennessee whiskey; Nearest Green, the enslaved man who taught Jack to distill"),
    ("Jim Beam", 'jim-beam', 'bourbon', SGS, "The world's best-selling bourbon; seven generations of Beams"),
    ("Knob Creek", 'knob-creek', 'bourbon', SGS, "Booker Noe's pre-Prohibition-style small batch"),
    ("Larceny", 'larceny', 'bourbon', HH, "Wheated; named for a treasury agent who swiped the best barrels"),
    ("Maker's Mark", 'makers-mark', 'bourbon', SGS, "The wheated bourbon that bet on \"tastes expensive\""),
    ("Old Forester", 'old-forester', 'bourbon', BF, "The first bourbon sold only in sealed bottles (1870)"),
    ("Old Overholt", 'old-overholt', 'bourbon', SGS, "Rye; says it's America's oldest whiskey brand (1810)"),
    ("Pappy Van Winkle", 'pappy-van-winkle', 'bourbon', SAZERAC, "The most hunted bourbon there is"),
    ("Rittenhouse", 'rittenhouse', 'bourbon', HH, "The bartender's rye"),
    ("Sazerac Rye", 'sazerac-rye', 'bourbon', SAZERAC, "Rye; the Sazerac cocktail's namesake"),
    ("W.L. Weller", 'weller', 'bourbon', SAZERAC, "Wheated, like Maker's"),
    ("Wild Turkey", 'wild-turkey', 'bourbon', CAMPARI, "Named for a 1940 turkey hunt; Jimmy Russell's 50-plus years"),
    ("Woodford Reserve", 'woodford-reserve', 'bourbon', BF, "The Kentucky Derby's bourbon, and its Mint Julep"),
    # Scotch
    ("Chivas Regal", 'chivas-regal', 'scotch', PERNOD, "The original luxury blend"),
    ("Dewar's", 'dewars', 'scotch', BACARDI, "The original Scotch highball"),
    ("Glenfiddich", 'glenfiddich', 'scotch', WGS, "Still family-owned, built by hand; among the first single malts sold abroad"),
    ("Glenmorangie", 'glenmorangie', 'scotch', MH, "The tallest stills in Scotland"),
    ("Johnnie Walker", 'johnnie-walker', 'scotch', DIAGEO, "A grocer's blend; the square bottle, the slanted label, the Striding Man"),
    ("Lagavulin", 'lagavulin', 'scotch', DIAGEO, "Ron Swanson's whisky"),
    ("Laphroaig", 'laphroaig', 'scotch', SGS, "The smoky Islay one, with King Charles's royal warrant; the Penicillin's float"),
    ("Monkey Shoulder", 'monkey-shoulder', 'scotch', WGS, "A blended malt made for mixing"),
    ("The Balvenie", 'the-balvenie', 'scotch', WGS, "Still malts some of its own barley and keeps its own coopers"),
    ("The Glenlivet", 'the-glenlivet', 'scotch', PERNOD, "The first licensed distillery in a glen full of smugglers"),
    # Irish, Japanese & Canadian
    ("Bushmills", 'bushmills', 'world', BECLE, "Irish; claims a license to distill from 1608"),
    ("Canadian Club", 'canadian-club', 'world', SGS, "Canadian; Prohibition's favorite smuggle across the Detroit River"),
    ("Crown Royal", 'crown-royal', 'world', DIAGEO, "Canadian; made for the 1939 royal visit, the purple bag"),
    ("Hibiki", 'hibiki', 'world', SGS, "Japanese; \"For relaxing times, make it Suntory time\""),
    ("Jameson", 'jameson', 'world', PERNOD, "Irish, founded by a Scotsman in 1780; the Irish Coffee bottle"),
    ("Redbreast", 'redbreast', 'world', PERNOD, "Irish; the bartender's Irish whiskey"),
    ("Yamazaki", 'yamazaki', 'world', SGS, "Japanese; the country's first whisky distillery (1923)"),
    # Tequila & Mezcal
    ("Casamigos", 'casamigos', 'agave', DIAGEO, "George Clooney's house tequila, sold for up to $1 billion"),
    ("Del Maguey Vida", 'del-maguey-vida', 'agave', PERNOD, "Mezcal; an artist brought village mezcal to the US"),
    ("Don Julio", 'don-julio', 'agave', DIAGEO, "The short bottle, so it wouldn't block anyone's view across the table"),
    ("Espolòn", 'espolon', 'agave', CAMPARI, "The Day of the Dead labels"),
    ("Jose Cuervo", 'jose-cuervo', 'agave', BECLE, "The first license to sell tequila, from the King of Spain (1795)"),
    ("Patrón", 'patron', 'agave', BACARDI, "Put sipping tequila on the map"),
    # Gin & Vodka
    ("Absolut", 'absolut', 'gin', PERNOD, "Vodka; the medicine-bottle shape and 25 years of ads"),
    ("Beefeater", 'beefeater', 'gin', PERNOD, "Gin; the Negroni's, still made in London"),
    ("Bombay Sapphire", 'bombay-sapphire', 'gin', BACARDI, "Gin; the blue bottle with the botanicals printed on it"),
    ("Grey Goose", 'grey-goose', 'gin', BACARDI, "Vodka; invented as a luxury brand, then sold for $2 billion"),
    ("Hendrick's", 'hendricks', 'gin', WGS, "Gin; cucumber and rose, and the quirky-gin boom"),
    ("Ketel One", 'ketel-one', 'gin', DIAGEO, "Vodka; the Nolet family, distilling since 1691"),
    ("Smirnoff", 'smirnoff', 'gin', DIAGEO, "Vodka; the Moscow Mule was invented to sell it"),
    ("Tanqueray", 'tanqueray', 'gin', DIAGEO, "Gin; 1830 London, the green bottle said to be shaped like a shaker"),
    ("Tito's", 'titos', 'gin', "Tito's (independent)", "Vodka; Texas's first legal distillery, from a homemade pot still"),
    # Rum
    ("Appleton Estate", 'appleton-estate', 'rum', CAMPARI, "The Mai Tai's Jamaican rum"),
    ("Bacardí", 'bacardi', 'rum', BACARDI, "The fruit bats in the first distillery's rafters, and the family's exile from Cuba"),
    ("Captain Morgan", 'captain-morgan', 'rum', DIAGEO, "Named for a real privateer"),
    ("Goslings", 'goslings', 'rum', PERNOD, "They own the name \"Dark 'n Stormy\""),
    ("Malibu", 'malibu', 'rum', PERNOD, "The coconut rum everyone has"),
    ("Mount Gay", 'mount-gay', 'rum', REMY, "The oldest rum brand still going (1703)"),
    # Brandy & Cognac
    ("Hennessy", 'hennessy', 'brandy', MH, "An Irish soldier in France, 1765; the best-selling cognac in the world"),
    ("Laird's Applejack", 'lairds-applejack', 'brandy', "Laird & Company", "America's oldest licensed distillery; the Jack Rose's"),
    # Liqueurs
    ("Baileys", 'baileys', 'liqueur', DIAGEO, "The first Irish cream"),
    ("Cointreau", 'cointreau', 'liqueur', REMY, "The orange liqueur in the Margarita, Sidecar, Cosmo and Corpse Reviver"),
    ("Fireball", 'fireball', 'liqueur', SAZERAC, "The shot"),
    ("Grand Marnier", 'grand-marnier', 'liqueur', CAMPARI, "Cognac and orange"),
    ("Green Chartreuse", 'green-chartreuse', 'liqueur', "Chartreuse (the Carthusian monks)", "Made by monks from a 1605 recipe only two of them know"),
    ("Grind", 'grind', 'liqueur', SAZERAC, "The coffee liqueur in our Espressotini"),
    ("Kahlúa", 'kahlua', 'liqueur', PERNOD, "The coffee liqueur everyone has"),
    ("Luxardo Maraschino", 'luxardo-maraschino', 'liqueur', "Luxardo", "The straw-wrapped bottle in the Aviation and Last Word"),
    ("St-Germain", 'st-germain', 'liqueur', BACARDI, "Elderflower, in an Art Deco perfume bottle"),
    # Aperitivo, Amaro & Vermouth
    ("Aperol", 'aperol', 'aperitivo', CAMPARI, "The Spritz"),
    ("Campari", 'campari', 'aperitivo', CAMPARI, "Red from crushed insects until 2006; the Negroni, Boulevardier and Americano"),
    ("Carpano Antica", 'carpano-antica', 'aperitivo', BRANCA, "From the man who invented vermouth in Turin (1786)"),
    ("Fernet-Branca", 'fernet-branca', 'aperitivo', BRANCA, "The bartender's handshake; the Toronto's"),
    ("Lillet Blanc", 'lillet-blanc', 'aperitivo', PERNOD, "The Vesper and the Corpse Reviver"),
    ("Martini & Rossi", 'martini-and-rossi', 'aperitivo', BACARDI, "The sweet vermouth in the Manhattan and Negroni"),
    # Bitters
    ("Angostura", 'angostura', 'bitters', "House of Angostura", "The label's too big for the bottle; in more of our drinks than anything else"),
    ("Peychaud's", 'peychauds', 'bitters', SAZERAC, "The Sazerac's bitters, from a New Orleans apothecary"),
]
BY_SLUG = {r[1]: r for r in ROSTER}
assert len(ROSTER) == 79, len(ROSTER)

# Where each written bottle's page lives (Maker's Mark has its own section of the site)
HOME = {'makers-mark': 'makers-mark'}

PAGES = {
    # ------------------------------------------------------------------ Jameson
    'jameson': dict(
        art=dict(shape='shoulder', glass='#4f7a3f', cap='#2f3a2c', label='Jameson', side=dict(kind='rocks', color='#d9a65a', iced=True)),
        quick=['Irish whiskey', '80 proof', 'Midleton, Ireland'],
        card=[('Style', 'Blended Irish whiskey: pot still and grain whiskey, distilled three times. 80 proof.'),
              ('Founded', 'By John Jameson, a Scotsman, at Bow Street in Dublin, 1780.'),
              ('Made', 'At the Midleton Distillery in County Cork, since Dublin\'s distilleries closed in the 1970s.'),
              ('Ownership', 'The Jameson family, until it joined Powers and Cork Distillers to form Irish Distillers (1966). Pernod Ricard since 1988.')],
        opener=['Oh, the green bottle!', ('punch', 'The best-selling Irish whiskey in the world.'),
                'By a mile. It sold over 8 million cases in 2019.'],
        story=['Funny thing about the most famous Irish whiskey: it was started by a Scotsman.',
               'John Jameson was born in Alloa, Scotland, in 1740. By 1780, he was running a distillery on Bow Street, in Dublin.',
               'And it grew. By the 1880s, Bow Street covered almost six acres of the city, and hundreds of people worked there.',
               ('punch', 'People called it a city within a city.'),
               'The Jamesons made whiskey there for almost 200 years.',
               'Then, in 1966, Jameson teamed up with its old rivals, Powers and Cork Distillers, to form Irish Distillers. In the 1970s, the Dublin distilleries closed, and everything moved to a brand-new distillery in Midleton, County Cork.',
               'Every bottle of Jameson in the world still comes from there.',
               'One more thing: the radio pioneer Guglielmo Marconi was a Jameson on his mother\'s side. His mother, Annie Jameson, was born into the whiskey family.'],
        bartender=['Jameson is about as easygoing as whiskey gets: light, a little sweet, a little fruity, and no smoke at all.',
                   'It\'s distilled three times, which is a big part of why it\'s so smooth.',
                   'That makes it a great first whiskey. And a great shot.',
                   'But my favorite way to drink it? Over ice, with ginger ale and a squeeze of lime.',
                   'And of course, it\'s the whiskey for an Irish Coffee.'],
        drinks=['irish-coffee'],
        sources=[('Jameson: Our story', 'https://www.jamesonwhiskey.com/en-US/our-story'),
                 ('Jameson Irish Whiskey (Wikipedia)', 'https://en.wikipedia.org/wiki/Jameson_Irish_Whiskey'),
                 ('Making waves: Guglielmo Marconi and three generations of Irish-Italian women (The Irish Times)',
                  'https://www.irishtimes.com/opinion/an-irish-diary/2024/07/23/making-waves-guglielmo-marconi-and-three-generations-of-irish-italian-women')],
    ),
    # ------------------------------------------------------------------ Cointreau
    'cointreau': dict(
        art=dict(shape='square', glass='#d4782a', cap='#8a3a1e', label='Cointreau', side=dict(kind='rocks', color='#e9e4b0', garnish=['salt-rim', 'lime-wheel'], iced=True)),
        quick=['Orange liqueur', '80 proof', 'Angers, France'],
        card=[('Style', 'Orange liqueur (a triple sec), made from sweet and bitter orange peels. Crystal clear, and 80 proof.'),
              ('Founded', 'By the Cointreau family, candy makers in Angers, France. Adolphe Cointreau started making liqueurs in 1849; his nephew Édouard perfected this one in 1885.'),
              ('Made', 'In Saint-Barthélemy-d\'Anjou, just outside Angers.'),
              ('Ownership', 'Merged with the cognac house Rémy Martin in 1990, to form Rémy Cointreau.')],
        opener=['Oh, the square orange bottle!', ('punch', 'It\'s in more of our cocktails than almost anything else.'),
                'And fun fact: Cointreau is actually clear. It\'s the bottle that\'s orange.'],
        story=['In 1849, Adolphe Cointreau was a candy maker in Angers, France, who started making liqueurs on the side.',
               'His brother, Édouard-Jean, joined him. Then, in 1875, Édouard-Jean\'s son, Édouard, took over. And he got a little obsessed with oranges.',
               'Back then, most orange liqueurs were heavy and sweet. Édouard wanted the opposite:',
               ('punch', 'Crystal clear. Less sweet. More orange.'),
               'He got there in 1885, with a blend of sweet and bitter orange peels. That same year, he registered the square bottle.',
               'Then he started advertising. A lot. In 1898, Cointreau made what it calls the first film commercial ever, starring a clown named Pierrot.',
               'Today, about 13 million bottles sell every year, in more than 150 countries.'],
        bartender=['Cointreau is the orange liqueur bartenders reach for. It\'s cleaner, drier and stronger than most triple secs: a full 80 proof, where a lot of cheap ones are much weaker.',
                   'That matters, because it\'s doing two jobs in a drink: the sweet, <em>and</em> the orange.',
                   'Everybody claims to have invented the Margarita, by the way. Cointreau\'s favorite story says a woman named Margaret Sames mixed one up in Acapulco in 1948.',
                   'Pro tip: use it anywhere a recipe says orange liqueur or triple sec.'],
        drinks=['margarita', 'sidecar', 'cosmopolitan', 'corpse-reviver-no-2'],
        sources=[('Cointreau: History', 'https://www.cointreau.com/us/en/la-maison/history'),
                 ('Cointreau (Wikiwand)', 'https://wikiwand.com/en/articles/Cointreau')],
    ),
    # ------------------------------------------------------------------ Woodford Reserve
    'woodford-reserve': dict(
        art=dict(shape='flask', glass='#b5651d', cap='#6b4a36', label='Woodford Reserve', side=dict(kind='julep-cup', color='#e0b062', garnish=['mint', 'straw'], iced=True, crushed=True)),
        quick=['Kentucky bourbon', '90.4 proof', 'Versailles, KY'],
        card=[('Style', 'Kentucky straight bourbon, 90.4 proof: copper pot-still whiskey, distilled three times, blended with column-still bourbon.'),
              ('Founded', 'Distilling started on the site in 1812, with Elijah Pepper. The Woodford Reserve brand came along in 1996.'),
              ('Made', 'At the Woodford Reserve Distillery near Versailles, Kentucky: a National Historic Landmark.'),
              ('Ownership', 'Brown-Forman, which bought the distillery in 1941, sold it, then bought it back in 1993.')],
        opener=['Oh, the Derby bourbon!', ('punch', 'Since 1999, Woodford has been the official bourbon of the Kentucky Derby.'),
                'That\'s a <em>lot</em> of Mint Juleps. (Including a few $1,000 ones, served in solid silver cups.)'],
        story=['The whiskey\'s young. But the distillery isn\'t.',
               'People have been making whiskey on this spot since 1812, when Elijah Pepper started a farm distillery here.',
               'His son, Oscar, took over in the 1830s. He built the stone still house that\'s still standing.',
               'And he hired a Scottish-born doctor and chemist named James Crow.',
               'From 1833 to 1855, Crow brought science to bourbon: thermometers, careful measurements, and the sour mash method that\'s still a cornerstone of how bourbon gets made.',
               ('punch', 'His whiskey, Old Crow, got famous.'),
               'In 1878, the distillery became Labrot & Graham. Brown-Forman bought it in 1941, sold it a few decades later, then bought it back in 1993 and brought it back to life.',
               'The first Woodford Reserve came out in 1996.',
               'And the old stone distillery is a National Historic Landmark now.'],
        bartender=['Woodford is a bartender favorite: rich and smooth, with lots of caramel and vanilla, and enough spice to stand up in a cocktail.',
                   'It makes a great Old Fashioned. And it\'s what the Derby pours in its Mint Juleps.',
                   'Try it neat first, though. It\'s built for sipping.'],
        drinks=['mint-julep', 'old-fashioned', 'whiskey-sour', 'gold-rush'],
        sources=[('Woodford Reserve (Wikipedia)', 'https://en.wikipedia.org/wiki/Woodford_Reserve'),
                 ("Labrot & Graham's Old Oscar Pepper Distillery: National Historic Landmark nomination (National Park Service)",
                  'https://npgallery.nps.gov/NRHP/GetAsset/NHLS/95001272_text'),
                 ('Woodford Reserve (VinePair)', 'https://vinepair.com/articles/woodford-reserve-kentucky-bourbon/')],
    ),
}


# ---------------------------------------------------------------------- the rest of the list (Claude's drafts from memory, Nov 28)
import bottle_words_whiskey as _whiskey, bottle_words_more as _more
for _words in (_whiskey.PAGES, _more.PAGES):
    for _slug, _page in _words.items():
        assert _slug in BY_SLUG and _slug not in PAGES and _slug not in HOME, _slug
        PAGES[_slug] = _page
assert set(PAGES) | set(HOME) == set(BY_SLUG), sorted(set(BY_SLUG) - set(PAGES) - set(HOME))
