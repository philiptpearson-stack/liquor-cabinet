"""Distillation (the hub, built like Fermentation's): a copper pot still on a brick firebox, its swan neck running into a
condenser tub, the new spirit dripping into a jar. Also the door icons: the still, an alchemist's alembic, and a barrel
(Barrel Aging's door, in the Spirits 101 hallway).

    python3 tools/art/distillation_scenes.py

Writes src/pages/distillation/scenes/still.svg, its cast.svg and page.css. spirits101_scenes.py imports pot_still() and
barrel() for the Spirits 101 doors.
"""
import pathlib
from art import *
from menu_art import at, TWINKLE_CSS

REPO = pathlib.Path(__file__).resolve().parents[2]
D = REPO / 'src/pages/distillation'

COPPER, COPPER_DARK, BRICK, WOOD, HOOP = '#c8763c', '#9a5a2c', '#a8553a', '#9a6a4c', '#5b4a3e'


# ---------------------------------------------------------------- the still (base at 0, 0; it reads left to right)
def pot_still(fire=True, drips=True):
    """Brick firebox and fire, the copper pot and its helmet, the swan neck to a wooden condenser tub, a spout dripping into a jar."""
    base = 'M-36 -24 H36 V0 H-36Z'
    mouth = 'M-12 0 V-10 Q0 -20 12 -10 V0Z'
    pot = 'M-32 -24 Q-42 -50 -20 -64 Q0 -72 20 -64 Q42 -50 32 -24Z'
    helmet = 'M-11 -66 Q-11 -81 0 -83 Q11 -81 11 -66Z'
    neck = 'M6 -80 Q46 -100 88 -52'
    tub = 'M62 -50 L66 -4 L114 -4 L118 -50Z'
    window = 'M72 -42 L74 -12 L106 -12 L108 -42Z'
    jar = 'M118 0 L118 -22 Q118 -26 122 -26 L138 -26 Q142 -26 142 -22 L142 0Z'
    bricks = ''.join(f'<path d="M-36 {y} H36"/>' for y in (-16, -8)) + ''.join(f'<path d="M{x} {y0} V{y0 + 8}"/>' for x, y0 in
                                                                              ((-24, -24), (0, -24), (24, -24), (-12, -16), (12, -16), (-30, -8), (24, -8)))
    flame = ('<g class="flick">' + wash('<path d="M-8 -2 Q-9 -10 -3 -15 Q-2 -9 0 -8 Q1 -14 5 -17 Q8 -9 8 -2Z" fill="#f2a23c"/>'
                                         '<path d="M-3 -2 Q-4 -7 0 -10 Q3 -6 3 -2Z" fill="#f2d24a"/>') + '</g>') if fire else ''
    drip = ''.join(f'<path class="drip{d}" d="M123 -15 q-2.4 3.6 0 6 q2.4 -2.4 0 -6Z" fill="#cfe7f2" stroke="{INK}" stroke-width=".9"/>' for d in ('', ' d2')) if drips else ''
    return (wash(f'<path d="{base}" fill="{BRICK}"/><path d="{mouth}" fill="#3a2a24"/>')
            + lines(bricks, boil=False, color='#7d3a26', width=1.2)
            + flame
            + lines(f'<path d="{base}" stroke-width="2"/><path d="{mouth}" stroke-width="1.6"/>', boil=False)
            # the swan neck: an ink line under a copper one, so it reads as a pipe
            + lines(f'<path d="{neck}" stroke-width="7.5"/>', boil=False)
            + f'<path d="{neck}" fill="none" stroke="{COPPER}" stroke-width="4.5" stroke-linecap="round"/>'
            + wash(f'<path d="{pot}" fill="{COPPER}"/><path d="{helmet}" fill="{COPPER}"/>')
            + lines(f'<path d="{pot}" stroke-width="2.2"/><path d="{helmet}" stroke-width="2"/><path d="M-22 -58 Q-30 -46 -26 -32" stroke="#f0b27a" stroke-width="2.6"/>'
                    '<path d="M-6 -78 Q-7 -72 -6 -68" stroke="#f0b27a" stroke-width="2"/>', boil=False)
            + lines(f'<path d="M-30 -30 Q0 -26 30 -30" stroke="{COPPER_DARK}" stroke-width="1.4"/>', boil=False)
            + wash(f'<path d="{tub}" fill="{WOOD}"/><path d="{window}" fill="#cfe7f2"/>')
            # the worm: the copper coil inside the cold-water tub, where the vapor turns back into liquid
            + lines(''.join(f'<path d="M76 {y} Q90 {y + 6} 104 {y}"/>' for y in (-38, -30, -22, -14)), boil=False, width=4.4)
            + ''.join(f'<path d="M76 {y} Q90 {y + 6} 104 {y}" fill="none" stroke="{COPPER}" stroke-width="2.4" stroke-linecap="round"/>' for y in (-38, -30, -22, -14))
            + lines(f'<path d="{tub}" stroke-width="2"/><path d="{window}" stroke-width="1.6"/><path d="M63 -40 H117 M65 -14 H115" stroke="{HOOP}" stroke-width="2.4"/>', boil=False)
            + lines('<path d="M114 -16 H122" stroke-width="5"/>', boil=False) + f'<path d="M114 -16 H121" stroke="{COPPER}" stroke-width="2.6" stroke-linecap="round"/>'
            + drip
            + wash(f'<path d="{jar}" fill="#eef6f9" opacity=".85"/><path d="M118.6 0 L118.6 -10 L141.4 -10 L141.4 0Z" fill="#cfe7f2"/>')
            + lines(f'<path d="{jar}" stroke-width="1.8"/><path d="M121.5 -21 V-4" stroke="#ffffff" stroke-width="1.8"/>', boil=False))


def alembic():
    """An alchemist's alembic: a round flask on a stand, a beaked head, and a little receiving flask; base at (0, 0)."""
    flask = 'M-6 -44 L-6 -38 Q-24 -32 -24 -18 Q-24 0 0 0 Q24 0 24 -18 Q24 -32 6 -38 L6 -44Z'
    head = 'M-9 -44 Q-9 -58 0 -60 Q9 -58 9 -44Z'
    beak = 'M6 -54 L52 -26'
    recv = 'M46 0 Q38 0 38 -9 Q38 -18 48 -20 L48 -26 L54 -26 L54 -20 Q64 -18 64 -9 Q64 0 56 0Z'
    return (wash(f'<path d="{flask}" fill="#eef6f9" opacity=".9"/><path d="M-22 -14 Q-21 -2 0 -2 Q21 -2 22 -14Z" fill="#c98a3c"/><path d="{head}" fill="{COPPER}"/>'
                 f'<path d="{recv}" fill="#eef6f9" opacity=".9"/><path d="M40 -6 Q42 -1 51 -1 Q60 -1 62 -6Z" fill="#e7d6a8"/>')
            + lines(f'<path d="{flask}" stroke-width="2"/><path d="{head}" stroke-width="1.8"/><path d="{beak}" stroke-width="3.6"/><path d="{recv}" stroke-width="1.8"/>'
                    '<path d="M-14 -26 Q-17 -18 -14 -10" stroke="#ffffff" stroke-width="2"/>', boil=False)
            + f'<path d="{beak}" stroke="{COPPER}" stroke-width="1.6" stroke-linecap="round"/>')


def barrel():
    """A whiskey barrel standing on end: staves, iron hoops, a bung; base at (0, 0)."""
    body = 'M-26 0 Q-35 -36 -26 -72 L26 -72 Q35 -36 26 0Z'
    hoops = ''.join(f'<path d="M{-26 - w} {y} Q0 {y + 4} {26 + w} {y}"/>' for w, y in ((1.5, -8), (6, -22), (6, -50), (1.5, -64)))
    staves = '<path d="M-13 -71 Q-17 -36 -13 -1 M0 -71 V-1 M13 -71 Q17 -36 13 -1"/>'
    return (wash(f'<path d="{body}" fill="#b08463"/><ellipse cx="0" cy="-72" rx="26" ry="6" fill="#c99b72"/>')
            + lines(staves, boil=False, color='#8a6248', width=1.3)
            + lines(hoops, boil=False, color=HOOP, width=2.6)
            + lines(f'<path d="{body}" stroke-width="2.2"/><ellipse cx="0" cy="-72" rx="26" ry="6" stroke-width="2"/><circle cx="6" cy="-36" r="3.4" fill="#6b4a36"/>', boil=False))


ICONS = {
    'still-icon': lambda: at(25, 104, pot_still(drips=False), .66),
    'alembic-icon': lambda: at(42, 104, alembic(), 1.15),
    'barrel-icon': lambda: at(60, 110, barrel(), 1.15) + sparkle(100, 30, 5.5) + sparkle(18, 40, 4),
}

FLICK_CSS = ('.flick{transform-box:fill-box;transform-origin:50% 100%;animation:flick .45s ease-in-out infinite alternate}\n'
             '@keyframes flick{from{transform:scaleY(.82) scaleX(1.04)}to{transform:scaleY(1.12) scaleX(.96)}}')
DRIP_CSS = ('.drip{animation:drip 1.6s ease-in infinite}.drip.d2{animation-delay:-.8s}\n'
            '@keyframes drip{0%{transform:translateY(-2px);opacity:0}15%{opacity:1}75%{transform:translateY(8px);opacity:1}90%,100%{transform:translateY(9px);opacity:0}}')


def main():
    (D / 'scenes').mkdir(parents=True, exist_ok=True)
    ground = (wash('<rect x="0" y="0" width="400" height="236" fill="#efe3d0"/><rect x="0" y="196" width="400" height="40" fill="#8a6a52"/>')
              + lines('<path d="M0 196 H400"/>', boil=False))
    hero = (ground + at(118, 196, pot_still(), 1.36)
            + sparkle(64, 58, 7, 'twinkle') + sparkle(300, 46, 6, 'twinkle d2') + sparkle(346, 120, 5, 'twinkle d3'))
    label = ('A copper pot still on a brick firebox, a little fire burning underneath. Its swan neck curves over into a wooden condenser tub, '
             'and the new spirit drips from a spout into a glass jar.')
    (D / 'scenes' / 'still.svg').write_text(svg_view(hero, label, '40 30 330 180') + '\n')
    (D / 'cast.svg').write_text('    <!-- Distillation: door icons -->\n'
                                + ''.join(f'    <symbol id="{k}" viewBox="0 0 120 120">{v()}</symbol>\n' for k, v in ICONS.items() if k != 'barrel-icon'))
    (D / 'page.css').write_text("/* Distillation hub. Written by tools/art/distillation_scenes.py; edit it there. */\n"
                                + TWINKLE_CSS + '\n' + FLICK_CSS + '\n' + DRIP_CSS + '\n#short-version{margin-top:-.2rem}\n')
    print('wrote', D / 'scenes' / 'still.svg', 'cast.svg and page.css')


if __name__ == '__main__':
    main()
