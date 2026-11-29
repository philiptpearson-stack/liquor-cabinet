// The Bottle and the Bartender: page extras. Everything here is optional polish.
// The pages animate on CSS alone; this file only adds the Pause button,
// the reading bar, and pausing scenes while they're off screen.
(() => {
  const root = document.documentElement;
  root.classList.add('js');
  const btn = document.getElementById('motion');
  const defs = document.getElementById('defs');
  const fill = document.getElementById('fill');

  // Reading progress
  function progress() {
    const max = document.documentElement.scrollHeight - window.innerHeight;
    fill.style.transform = 'scaleX(' + (max > 0 ? Math.min(1, window.scrollY / max) : 1) + ')';
  }
  window.addEventListener('scroll', progress, { passive: true });
  window.addEventListener('resize', progress);
  progress();

  // Scenes only move while they're on screen, so each one starts fresh when you arrive
  const figs = [...document.querySelectorAll('.fig')];
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver(entries => entries.forEach(e => e.target.classList.toggle('on', e.isIntersecting)), { threshold: 0.35 });
    figs.forEach(f => io.observe(f));
  } else {
    figs.forEach(f => f.classList.add('on'));
  }

  // Doors you've opened get a crayon check mark (remembered on this device only)
  try {
    const key = 'lc:visited', clean = p => p.replace(/index\.html$/, '');
    const seen = new Set(JSON.parse(localStorage.getItem(key) || '[]'));
    seen.add(clean(location.pathname));
    localStorage.setItem(key, JSON.stringify([...seen]));
    document.querySelectorAll('a.door:not([href^="#"]):not([data-deal])').forEach(a => {
      if (seen.has(clean(new URL(a.getAttribute('href'), location.href).pathname))) a.classList.add('visited');
    });
  } catch (e) {}

  // Dealer's Choice: the bartender picks a page for you. Never the one you're on, and nothing you've
  // already been dealt until you've seen them all.
  document.querySelectorAll('a[data-deal]').forEach(a => a.addEventListener('click', e => {
    try {
      const all = a.dataset.deal.split(' '), at = h => new URL(h, location.href).pathname.replace(/index\.html$/, '');
      const here = at(location.href), dealt = JSON.parse(sessionStorage.getItem('lc:dealt') || '[]');
      let pool = all.filter(h => at(h) !== here && !dealt.includes(at(h)));
      if (!pool.length) pool = all.filter(h => at(h) !== here);
      const pick = pool[Math.floor(Math.random() * pool.length)];
      sessionStorage.setItem('lc:dealt', JSON.stringify(dealt.concat(at(pick)).slice(-(all.length - 1))));
      sessionStorage.setItem('lc:fresh', new URL(pick, location.href).pathname);   // start the dealt page at the top, like any other link
      e.preventDefault();
      location.href = pick;
    } catch (err) {}
  }));

  // Search (the Cocktail Menu): type a drink, or what's in it, and the list narrows as you go.
  // Accents don't matter (vieux carre finds Vieux Carré) and every word has to match (gin lime).
  // Whole words count, so gin isn't ginger beer; the word still being typed can be a start (neg finds Negroni).
  // People type the way they talk (Philip, Nov 16): plurals match (limes finds lime juice, eggs finds egg white)
  // and filler is ignored ("a bottle of bourbon and a bottle of Campari" is just bourbon, Campari).
  document.querySelectorAll('form[data-search]').forEach(form => {
    try {
      const norm = t => t.normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/['’]/g, '').toLowerCase();
      // one form for singular and plural, used on both the menu's words and the typed ones
      const stem = w => w.length < 4 || w === 'bitters' ? w : w.replace(/ies$/, 'y').replace(/(s|x|z|ch|sh|o)es$/, '$1').replace(/([^s])s$/, '$1');
      const split = t => norm(t).split(/[^a-z0-9%]+/).filter(Boolean).map(stem);
      const skip = new Set(['and', 'or', 'with', 'a', 'an', 'the', 'of', 'some', 'any', 'bottle', 'got', 'have', 'i', 'ive', 'my', 'drink', 'cocktail', 'fresh',
        'something', 'anything', 'what', 'can', 'make', 'me', 'for', 'to', 'in', 'want', 'like', 'need', 'is', 'there', 'do', 'you', 'that', 'has', 'using', 'use', 'just', 'only', 'on', 'hand', 'also', 'plus', 'few', 'lot', 'lots'].map(stem));
      const items = JSON.parse(form.dataset.search).map(it => Object.assign(it, { name: split(it.n), all: split([it.n, it.i, it.k].join(' ')) }));
      const input = form.querySelector('input'), list = form.querySelector('.search-results'), count = form.querySelector('.search-count');
      const esc = t => String(t).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
      const has = (ws, w, start) => ws.some(x => start ? x.startsWith(w) : x === w);
      // halfway through typing a plural, the word is the start of neither form (cherri, tomatoe), so the word
      // being typed also counts as the start of its singular: cherri(es) → cherry, tomatoe(s) → tomato
      const partly = w => w.length < 4 ? [w] : [w, w.replace(/ie?$/, 'y'), w.replace(/e$/, '')];
      const hasStart = (ws, w) => partly(w).some(p => has(ws, p, true));
      // A typo still finds its drink (old fashoned, margarta, negorni): longer words may be a letter or two off,
      // and two letters swapped counts as one slip.
      const near = (a, b) => {
        const max = a.length >= 8 ? 2 : a.length >= 5 ? 1 : 0;
        if (!max || Math.abs(a.length - b.length) > max) return false;
        let prev = null, row = Array.from({ length: b.length + 1 }, (_, j) => j);
        for (let i = 1; i <= a.length; i++) {
          const next = [i];
          for (let j = 1; j <= b.length; j++) {
            next[j] = Math.min(row[j] + 1, next[j - 1] + 1, row[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
            if (prev && i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) next[j] = Math.min(next[j], prev[j - 2] + 1);
          }
          prev = row; row = next;
        }
        return row[b.length] <= max;
      };
      // "What I've got on hand" (Philip's promise under the search box): when no one drink has everything typed,
      // the words are a shelf, and the answer is every drink that shelf can make, then the ones a single ingredient away.
      // An ingredient counts as on hand when its main words were typed (rum covers white rum, vermouth covers sweet vermouth,
      // limes covers lime juice); water, ice, salt and sugar are always on hand.
      const optional = new Set(['juice', 'fresh', 'cooled', 'hot', 'prepared', 'homemade', 'heavy', 'lightly', 'whipped', 'leave', 'leaf', 'wedge', 'cube', 'white', 'dark',
        'aged', 'blended', 'overproof', 'sweet', 'dry', 'green', 'yellow', 'black', 'seal', 'gosling', 'islay', 'citrus', 'syrup', 'of', 'and', 'blanc', 'lillet'].map(stem));
      const free = new Set(['water', 'ice', 'salt', 'pepper', 'sugar'].map(stem));
      const foods = new Set(['orange', 'cherry', 'coffee', 'espresso'].map(stem));
      // what a typed word also brings along: sugar makes simple syrup, "whiskey" is any of them, a brand is its kind of bottle
      const brings = { sugar: ['simple', 'demerara'], simple: ['demerara'], whiskey: ['bourbon', 'rye', 'scotch', 'irish'], whisky: ['bourbon', 'rye', 'scotch', 'irish'],
        angostura: ['bitters'], peychaud: ['bitters'], club: ['soda'], seltzer: ['soda'], sparkling: ['soda'], coffee: ['espresso'],
        brandy: ['cognac'], champagne: ['prosecco'], prosecco: ['champagne'], sprite: ['7up'], cointreau: ['orange liqueur'], curacao: ['orange liqueur'],
        triple: ['orange liqueur'], kahlua: ['coffee liqueur'], squirt: ['grapefruit soda'], lillet: ['lillet'] };
      const needs = text => text.split(' · ').map(ing => ({ label: ing.split(',')[0], ways: ing.split(',')[0].split(/ or /).map(alt => {
        const all = split(alt);
        let must = all.filter(w => !optional.has(w));
        if (must.includes(stem('liqueur')) && must.length > 1 && !must.some(w => foods.has(w))) must = must.filter(w => w !== stem('liqueur'));   // maraschino covers maraschino liqueur; an orange doesn't cover orange liqueur
        if (!must.length) must = all;
        if (must.includes('bitters')) must = ['bitters'];   // any bitters will do: bourbon, sugar and bitters make an Old Fashioned
        if (must.every(w => free.has(w))) return null;   // always on hand
        const less = must.filter(w => w !== 'water');
        return less.length ? less : must;
      }) }));
      items.forEach(it => { it.needs = needs(it.i); });
      const shelf = words => {
        const have = new Set(words), whole = new Set();
        words.forEach(w => (brings[w] || []).forEach(x => x.includes(' ') ? whole.add(split(x).sort().join(' ')) : have.add(stem(x))));
        const got = way => way === null || way.every(w => have.has(w)) || whole.has(way.slice().sort().join(' '));
        return items.map(it => {
          const missing = it.needs.filter(n => !n.ways.some(got)), used = it.needs.filter(n => n.ways.some(w => w !== null && got(w))).length;
          return { it, missing, used };
        }).filter(r => r.used && r.missing.length <= 1).sort((a, b) => (a.missing.length - b.missing.length) || (b.used - a.used) || a.it.n.localeCompare(b.it.n));
      };
      const row = (it, need) => '<li><a class="result" href="' + esc(it.h) + '"><svg class="result-icon" aria-hidden="true"><use href="#' + esc(it.s) + '-icon"/></svg>'
        + '<span><b>' + esc(it.n) + '</b><small>' + esc(it.i) + '</small>' + (need ? '<small class="result-need">' + esc((form.dataset.need || "You'd need:") + ' ' + need) + '</small>' : '') + '</span></a></li>';
      const showShelf = (words, onlyIfMakes) => {   // a shelf, not a drink: what it makes, then what's one ingredient away
        const made = shelf(words), can = made.filter(r => !r.missing.length).length, close = made.length - can;
        if (!made.length || (onlyIfMakes && !can)) return false;
        const n = k => k + (k === 1 ? ' drink' : ' drinks');
        count.textContent = can ? 'You can make ' + n(can) + (close ? ', and ' + (close === 1 ? '1 more is' : close + ' more are') + ' one ingredient away.' : '.')
          : n(close) + (close === 1 ? ' is' : ' are') + ' one ingredient away.';
        list.innerHTML = made.map(r => row(r.it, r.missing.length ? r.missing[0].label : '')).join('');
        return true;
      };
      const run = () => {
        const words = split(input.value).filter(w => !skip.has(w));
        if (!words.length) { list.innerHTML = ''; count.textContent = ''; return; }
        const done = words.slice(0, -1), last = words[words.length - 1];
        const named = it => words.every((w, i) => i === words.length - 1 ? hasStart(it.name, w) : has(it.name, w, false));
        // Three or more things that aren't a drink's name, and make at least one drink, are a shelf ("rye, simple syrup,
        // angostura" makes an Old Fashioned; the Toronto has all three but needs Fernet too). Otherwise words find every
        // drink that has them all (gin lime; tequila lime grapefruit finds the Paloma), and a shelf is the fallback.
        if (words.length >= 3 && !items.some(named) && showShelf(words, true)) return;
        const find = start => items.filter(it => done.every(w => has(it.all, w, false)) && (start ? hasStart(it.all, last) : has(it.all, last, false)));
        let hits = find(false);
        if (!hits.length) hits = find(true);
        if (!hits.length) hits = items.filter(it => words.every(w => it.all.some(x => x === w || near(w, x))));
        if (!hits.length && words.length > 1 && showShelf(words)) return;
        hits.sort((a, b) => (named(b) - named(a)) || a.n.localeCompare(b.n));
        count.textContent = hits.length ? hits.length + (hits.length === 1 ? ' drink' : ' drinks') : (form.dataset.none || '');
        list.innerHTML = hits.map(it => row(it, '')).join('');
      };
      input.addEventListener('input', run);
      form.addEventListener('submit', e => { e.preventDefault(); const first = list.querySelector('a'); if (first) first.click(); });
      run();
    } catch (e) {}
  });

  // Every page notes its own name for this visit, so a shared page's Back link can say where it goes.
  const cleanPath = p => p.replace(/index\.html$/, '');
  let names = {};
  try {
    names = JSON.parse(sessionStorage.getItem('lc:names') || '{}');
    const me = document.querySelector('.mark span');
    if (me && me.textContent.trim()) { names[cleanPath(location.pathname)] = me.textContent.trim(); sessionStorage.setItem('lc:names', JSON.stringify(names)); }
  } catch (e) {}

  // The Back link on a shared page (like Fermentation) returns to whichever page sent you, to the spot
  // you left (like the back button), and says so: "Back to The Founder's Gamble". Without a referrer
  // it keeps its own default ("Back to the bottle").
  try {
    const from = document.referrer && new URL(document.referrer);
    if (from && from.origin === location.origin && from.pathname !== location.pathname) {
      const name = names[cleanPath(from.pathname)], label = name ? 'Back to ' + name : 'Back';
      document.querySelectorAll('a[data-back]').forEach(a => {
        a.href = from.href;
        if (a.classList.contains('bar-back')) { a.setAttribute('aria-label', label); a.title = label; }
        else a.textContent = '← ' + label;
        a.addEventListener('click', e => { if (history.length > 1) { e.preventDefault(); history.back(); } });
      });
    }
  } catch (e) {}

  // A "Back" link (at the end of the story, or up in the bar) that points at the page you just came
  // from works like the back button: you land where you left off, not at the top.
  try {
    const from = document.referrer && new URL(document.referrer), clean = p => p.replace(/index\.html$/, '');
    if (from && from.origin === location.origin)
      document.querySelectorAll('.back a:not([data-back]), a.bar-back:not([data-back])').forEach(a => {
        if (clean(new URL(a.href, location.href).pathname) === clean(from.pathname))
          a.addEventListener('click', e => { if (history.length > 1) { e.preventDefault(); history.back(); } });
      });
  } catch (e) {}

  // Following a link into another page starts you at the top of it. Some viewers (the private
  // preview, for one) carry the last page's scroll position over, which dropped readers mid-story.
  // The back button and "Back to the bottle" still return you to where you were.
  const FRESH = 'lc:fresh';
  document.addEventListener('click', e => {
    const a = e.target.closest && e.target.closest('a[href]');
    if (!a || e.defaultPrevented || a.hasAttribute('data-back') || a.target === '_blank' || a.getAttribute('href').startsWith('#')) return;
    try {
      const to = new URL(a.href, location.href);
      if (to.origin === location.origin && to.pathname !== location.pathname) sessionStorage.setItem(FRESH, to.pathname);
    } catch (err) {}
  });
  try {
    if (sessionStorage.getItem(FRESH) === location.pathname) {
      sessionStorage.removeItem(FRESH);
      let hold = true;
      const top = () => { if (hold) window.scrollTo(0, 0); };
      ['wheel', 'touchstart', 'keydown'].forEach(t => window.addEventListener(t, () => { hold = false; }, { once: true, passive: true }));
      top();
      requestAnimationFrame(top);
      window.addEventListener('load', top, { once: true });
      [100, 300, 700].forEach(ms => setTimeout(top, ms));
    }
  } catch (e) {}

  // A door that points at a tucked-away card (like the Cabinet Card) opens it
  document.querySelectorAll('a.door[href^="#"]').forEach(a => a.addEventListener('click', () => {
    const t = document.querySelector(a.getAttribute('href'));
    if (t && t.tagName === 'DETAILS') t.open = true;
  }));

  // Recipe cards: change how many drinks and every amount follows (amounts in quarter ounces)
  const quarters = q => {
    const t = Math.round(q * 4), w = Math.floor(t / 4), r = ['', '¼', '½', '¾'][t % 4];
    return w && r ? w + ' ' + r : (w ? String(w) : r || '0');
  };
  // A drink page shows its card twice (the shortcut up top, and again by the step-by-step), so cards for the same
  // recipe share one count: change either and both follow (Philip, Nov 19). Cards are matched by their label.
  const counts = {};
  document.querySelectorAll('.recipe-card').forEach(card => {
    const n = card.querySelector('.rc-n'), unit = card.querySelector('.rc-unit');
    const less = card.querySelector('.rc-step[data-d="-1"]'), more = card.querySelector('.rc-step[data-d="1"]');
    if (!n || !less || !more) return;
    const set = k => {
      n.textContent = k;
      unit.textContent = k === 1 ? 'drink' : 'drinks';
      less.disabled = k <= 1; more.disabled = k >= 12;
      card.querySelectorAll('.amt').forEach(a => {
        const q = parseFloat(a.dataset.q) * k, u = a.dataset.u || '';
        a.textContent = u === 'oz' ? quarters(q) + ' oz' : u === 'dash' ? q + (q === 1 ? ' dash' : ' dashes')
          : u ? q + ' ' + (q === 1 ? u : (a.dataset.us || u + 's')) : String(q);   // "1 egg white", "2 egg whites"
      });
    };
    const g = counts[card.getAttribute('aria-label') || ''] || (counts[card.getAttribute('aria-label') || ''] = { k: 1, cards: [] });
    g.cards.push(set);
    [less, more].forEach(b => b.addEventListener('click', () => {
      g.k = Math.min(12, Math.max(1, g.k + Number(b.dataset.d)));
      g.cards.forEach(s => s(g.k));
    }));
    set(g.k);
  });

  // Pause / play everything, including the crayon line boil
  function setStill(v) {
    root.classList.toggle('still', v);
    btn.innerHTML = (v ? 'Play' : 'Pause') + '<span class="long"> motion</span>';
    btn.setAttribute('aria-label', v ? 'Play motion' : 'Pause motion');
    btn.setAttribute('aria-pressed', String(v));
    try { v ? defs.pauseAnimations() : defs.unpauseAnimations(); } catch (e) {}
  }
  btn.addEventListener('click', () => setStill(!root.classList.contains('still')));
  if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) setStill(true);
})();
