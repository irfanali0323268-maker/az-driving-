# -*- coding: utf-8 -*-
"""AZ Driving School - "Your journey to becoming a confident driver" scroll story.

Imported by build.py. Everything visual is hand-made SVG so the car, the instructor (Usama)
and the learner look the same in every chapter. Motion lives in /assets/journey/journey.js,
layout in /assets/journey/journey.css.
"""

# ------------------------------------------------------------------ shared paint
DEFS = '''<svg class="jdefs" width="0" height="0" aria-hidden="true" focusable="false"><defs>
<linearGradient id="jSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbf4e2"/><stop offset=".55" stop-color="#f7e7bd"/><stop offset="1" stop-color="#f3dea6"/></linearGradient>
<radialGradient id="jSun" cx=".72" cy=".22" r=".5"><stop offset="0" stop-color="#ffe7a3" stop-opacity=".95"/><stop offset=".45" stop-color="#ffe3a0" stop-opacity=".35"/><stop offset="1" stop-color="#ffe3a0" stop-opacity="0"/></radialGradient>
<linearGradient id="jHillA" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b9cf8e"/><stop offset="1" stop-color="#9bbb6e"/></linearGradient>
<linearGradient id="jHillB" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#93b763"/><stop offset="1" stop-color="#6f9c4a"/></linearGradient>
<linearGradient id="jGrass" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fb85f"/><stop offset="1" stop-color="#5e8f3f"/></linearGradient>
<linearGradient id="jRoad" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#666c77"/><stop offset="1" stop-color="#474c56"/></linearGradient>
<linearGradient id="jBody" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".55" stop-color="#eef1f6"/><stop offset="1" stop-color="#c9d0dc"/></linearGradient>
<linearGradient id="jGlass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2b4c86"/><stop offset=".5" stop-color="#16305f"/><stop offset="1" stop-color="#0b1f4d"/></linearGradient>
<linearGradient id="jHood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a3142"/><stop offset="1" stop-color="#141925"/></linearGradient>
<linearGradient id="jGreen" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a8f5c"/><stop offset="1" stop-color="#25683f"/></linearGradient>
<linearGradient id="jJeans" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3d5a8c"/><stop offset="1" stop-color="#2a4069"/></linearGradient>
<linearGradient id="jDash" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2d323d"/><stop offset="1" stop-color="#171a21"/></linearGradient>
<linearGradient id="jGold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f6d77a"/><stop offset=".5" stop-color="#e9b93a"/><stop offset="1" stop-color="#b88608"/></linearGradient>
<linearGradient id="jWall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eef1f5"/><stop offset="1" stop-color="#cfd6e0"/></linearGradient>
<radialGradient id="jShadow"><stop offset="0" stop-color="#1b2236" stop-opacity=".38"/><stop offset="1" stop-color="#1b2236" stop-opacity="0"/></radialGradient>
<filter id="jSoft" x="-20%" y="-20%" width="140%" height="160%"><feDropShadow dx="0" dy="10" stdDeviation="10" flood-color="#2b2a1f" flood-opacity=".18"/></filter>
</defs></svg>'''

# ------------------------------------------------------------------ characters
def car_side(cls=''):
    """White AZ learner hatchback, side view, facing right. Box 0..460 x 0..205 (wheels touch y=205)."""
    def wheel(x):
        return (f'<g class="whl" style="transform-origin:{x}px 168px"><circle cx="{x}" cy="168" r="37" fill="#1c2232"/>'
                f'<circle cx="{x}" cy="168" r="23" fill="#d7dde7"/><circle cx="{x}" cy="168" r="7" fill="#8a93a3"/>'
                f'<path d="M{x} 147v42M{x-21} 168h42M{x-15} 153l30 30M{x+15} 153l-30 30" stroke="#9aa3b2" stroke-width="4"/></g>')
    return (f'<g class="car {cls}">'
        '<ellipse cx="232" cy="203" rx="230" ry="16" fill="url(#jShadow)"/>'
        '<path d="M30 150C30 120 42 102 72 96L142 90C170 56 202 40 252 38L322 40C352 42 377 60 397 88L432 98C452 103 458 120 458 140V158C458 166 451 171 443 171H399A46 46 0 0 0 307 171H155A46 46 0 0 0 63 171H42C34 171 30 165 30 157Z" fill="url(#jBody)" stroke="#b8c0cd" stroke-width="2"/>'
        '<path d="M156 92C180 62 206 50 248 49V92Z" fill="url(#jGlass)"/><path d="M262 49H318C343 51 361 66 378 91H262Z" fill="url(#jGlass)"/>'
        '<path d="M170 86C190 64 205 57 232 55" stroke="#fff" stroke-opacity=".45" stroke-width="5" stroke-linecap="round" fill="none"/>'
        '<path d="M255 49V150M152 96L150 150" stroke="#c3cad6" stroke-width="2"/><rect x="214" y="112" width="22" height="5" rx="2.5" fill="#aab3c1"/><rect x="330" y="110" width="22" height="5" rx="2.5" fill="#aab3c1"/>'
        '<path d="M432 103C446 106 452 114 453 124L436 122Z" fill="#fff6d6" stroke="#d8c690"/><path d="M33 118C36 110 42 106 50 104V126H34Z" fill="#d23a3a"/>'
        '<path d="M392 140H456" stroke="#c8cfda" stroke-width="3"/>'
        '<image href="/assets/logo.webp" x="262" y="104" width="82" height="42" preserveAspectRatio="xMidYMid meet"/>'
        '<g class="lplate"><rect x="232" y="24" width="38" height="16" rx="3" fill="#e5e9f0"/><rect x="236" y="2" width="30" height="26" rx="4" fill="#fff" stroke="#d6dbe4"/><path d="M245 7V22H258" stroke="#d62a2a" stroke-width="5" fill="none"/></g>'
        + wheel(109) + wheel(353) + '</g>')

def car_top(color='#ffffff', learner=False, cls=''):
    """Car seen from above, nose pointing up. Box -32..32 x -58..58 (centre at 0,0)."""
    lp = ('<rect x="-9" y="-2" width="18" height="16" rx="3" fill="#fff" stroke="#d0d6df"/><path d="M-4 1V11H5" stroke="#d62a2a" stroke-width="3.2" fill="none"/>' if learner else '')
    return (f'<g class="ct {cls}"><ellipse cx="3" cy="6" rx="38" ry="62" fill="url(#jShadow)"/>'
        f'<rect x="-31" y="-57" width="62" height="114" rx="20" fill="{color}" stroke="rgba(20,30,50,.25)" stroke-width="2"/>'
        '<path d="M-24 -26C-16 -34 16 -34 24 -26L21 -10H-21Z" fill="#1d3463"/><path d="M-22 30C-14 36 14 36 22 30L20 18H-20Z" fill="#1d3463"/>'
        '<rect x="-21" y="-10" width="42" height="28" rx="6" fill="rgba(255,255,255,.35)"/>' + lp +
        '<rect class="ind il" x="-30" y="-56" width="10" height="6" rx="2" fill="#f2a51f"/><rect class="ind il" x="-30" y="50" width="10" height="6" rx="2" fill="#f2a51f"/>'
        '<rect x="18" y="-56" width="10" height="5" rx="2" fill="#fff3c4"/><rect x="18" y="51" width="10" height="5" rx="2" fill="#d23a3a"/></g>')

def face(cx, cy, skin, hair, beard=False, young=False, glasses=False, happy=False):
    r = 34 if young else 38
    s = (f'<ellipse cx="{cx-r+2}" cy="{cy+4}" rx="7" ry="10" fill="{skin}"/><ellipse cx="{cx+r-2}" cy="{cy+4}" rx="7" ry="10" fill="{skin}"/>'
         f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r+6}" fill="{skin}"/>')
    if young:
        s += f'<path d="M{cx-r-2} {cy-4}C{cx-r-6} {cy-44} {cx+r+8} {cy-58} {cx+r+3} {cy-6}C{cx+16} {cy-26} {cx-6} {cy-24} {cx-r-2} {cy-4}Z" fill="{hair}"/>'
        s += f'<path d="M{cx-20} {cy-34}C{cx-4} {cy-50} {cx+22} {cy-44} {cx+30} {cy-30}" stroke="#8a5a36" stroke-width="5" fill="none" stroke-linecap="round"/>'
    else:
        s += f'<path d="M{cx-r-1} {cy-2}C{cx-r-4} {cy-48} {cx+r+4} {cy-56} {cx+r+1} {cy-4}C{cx+r-8} {cy-26} {cx-r+8} {cy-28} {cx-r-1} {cy-2}Z" fill="{hair}"/>'
    if beard:
        s += (f'<path d="M{cx-r+2} {cy+2}C{cx-r+4} {cy+44} {cx+r-4} {cy+44} {cx+r-2} {cy+2}C{cx+r-8} {cy+30} {cx-r+8} {cy+30} {cx-r+2} {cy+2}Z" fill="{hair}" opacity=".92"/>'
              f'<path d="M{cx-14} {cy+18}C{cx-6} {cy+12} {cx+6} {cy+12} {cx+14} {cy+18}" stroke="{hair}" stroke-width="6" fill="none" stroke-linecap="round"/>')
    ey = cy - 2
    s += (f'<path d="M{cx-22} {ey-12}q8 -6 16 0M{cx+6} {ey-12}q8 -6 16 0" stroke="#3a2a22" stroke-width="3.5" fill="none" stroke-linecap="round"/>')
    if happy:
        s += f'<path d="M{cx-21} {ey+1}q7 -8 14 0M{cx+7} {ey+1}q7 -8 14 0" stroke="#1d1d1d" stroke-width="3.5" fill="none" stroke-linecap="round"/>'
        s += f'<path d="M{cx-15} {cy+16}C{cx-10} {cy+34} {cx+10} {cy+34} {cx+15} {cy+16}Z" fill="#7a2e2e"/><path d="M{cx-10} {cy+18}H{cx+10}" stroke="#fff" stroke-width="4"/>'
    else:
        s += f'<ellipse cx="{cx-14}" cy="{ey}" rx="3.6" ry="4.4" fill="#1d1d1d"/><ellipse cx="{cx+14}" cy="{ey}" rx="3.6" ry="4.4" fill="#1d1d1d"/>'
        smile_c = '#f7f1ea' if beard else '#9b4a3a'
        s += f'<path d="M{cx-12} {cy+17}q12 11 24 0" stroke="{smile_c}" stroke-width="3.5" fill="none" stroke-linecap="round"/>'
    s += f'<path d="M{cx} {ey+4}q3 7 -2 9" stroke="rgba(0,0,0,.18)" stroke-width="3" fill="none" stroke-linecap="round"/>'
    if not beard and not happy:
        s += f'<ellipse cx="{cx-22}" cy="{cy+10}" rx="7" ry="4" fill="#f08a7a" opacity=".25"/><ellipse cx="{cx+22}" cy="{cy+10}" rx="7" ry="4" fill="#f08a7a" opacity=".25"/>'
    if glasses:
        s += (f'<g fill="none" stroke="#2b2b2b" stroke-width="3"><rect x="{cx-26}" y="{ey-9}" width="20" height="15" rx="5"/><rect x="{cx+6}" y="{ey-9}" width="20" height="15" rx="5"/><path d="M{cx-6} {ey-2}H{cx+6}"/></g>')
    return s

SKIN_U, HAIR_U = '#c98a5e', '#2a1c15'      # Usama, the instructor
SKIN_L, HAIR_L = '#f1c9a3', '#6b4226'      # the learner

def instructor(cls='', arm='ins-arm'):
    """Usama standing. Box 0..200 x 0..440, feet at y=440."""
    return (f'<g class="ins {cls}"><ellipse cx="100" cy="440" rx="80" ry="10" fill="url(#jShadow)"/>'
        '<path d="M64 290H96L94 428H66Z" fill="#262b36"/><path d="M104 290H136L134 428H106Z" fill="#222733"/>'
        '<ellipse cx="78" cy="432" rx="22" ry="9" fill="#111"/><ellipse cx="124" cy="432" rx="22" ry="9" fill="#111"/>'
        '<path d="M44 168C44 150 60 142 100 142C140 142 156 150 156 168L150 302H50Z" fill="url(#jHood)"/>'
        '<path d="M86 142L100 170L114 142Z" fill="#f4f1ea"/><path d="M100 170V300" stroke="#5b6274" stroke-width="2.5"/>'
        '<image href="/assets/logo.webp" x="112" y="186" width="34" height="18"/>'
        '<path d="M46 170C34 196 34 240 40 280" stroke="#1b2130" stroke-width="28" stroke-linecap="round" fill="none"/><circle cx="41" cy="290" r="13" fill="' + SKIN_U + '"/>'
        f'<g class="{arm}" style="transform-origin:150px 168px"><path d="M152 170C170 196 178 222 176 248" stroke="#1b2130" stroke-width="28" stroke-linecap="round" fill="none"/>'
        f'<circle cx="176" cy="258" r="13" fill="{SKIN_U}"/></g>'
        '<rect x="88" y="120" width="24" height="26" rx="8" fill="' + SKIN_U + '"/>'
        + face(100, 88, SKIN_U, HAIR_U, beard=True) + '</g>')

def instructor_wave(cls=''):
    """Usama with a raised, waving hand (thumbs-up pose). Same body as instructor()."""
    return (f'<g class="ins {cls}"><ellipse cx="100" cy="440" rx="80" ry="10" fill="url(#jShadow)"/>'
        '<path d="M64 290H96L94 428H66Z" fill="#262b36"/><path d="M104 290H136L134 428H106Z" fill="#222733"/>'
        '<ellipse cx="78" cy="432" rx="22" ry="9" fill="#111"/><ellipse cx="124" cy="432" rx="22" ry="9" fill="#111"/>'
        '<path d="M44 168C44 150 60 142 100 142C140 142 156 150 156 168L150 302H50Z" fill="url(#jHood)"/>'
        '<path d="M86 142L100 170L114 142Z" fill="#f4f1ea"/><path d="M100 170V300" stroke="#5b6274" stroke-width="2.5"/>'
        '<image href="/assets/logo.webp" x="112" y="186" width="34" height="18"/>'
        '<path d="M46 170C34 196 34 240 40 280" stroke="#1b2130" stroke-width="28" stroke-linecap="round" fill="none"/><circle cx="41" cy="290" r="13" fill="' + SKIN_U + '"/>'
        '<g class="wave" style="transform-origin:150px 170px"><path d="M152 172C178 168 196 140 198 110" stroke="#1b2130" stroke-width="28" stroke-linecap="round" fill="none"/>'
        f'<circle cx="199" cy="98" r="15" fill="{SKIN_U}"/><rect x="194" y="70" width="10" height="22" rx="5" fill="{SKIN_U}"/></g>'
        '<rect x="88" y="120" width="24" height="26" rx="8" fill="' + SKIN_U + '"/>'
        + face(100, 88, SKIN_U, HAIR_U, beard=True) + '</g>')

def learner(cls='', happy=False, arms_up=False):
    """The learner. Box 0..180 x 0..420, feet at y=420."""
    if arms_up:
        arms = ('<g class="armL" style="transform-origin:46px 160px"><path d="M46 164C30 140 24 108 26 76" stroke="#2c7a4b" stroke-width="26" stroke-linecap="round" fill="none"/>'
                f'<circle cx="26" cy="64" r="14" fill="{SKIN_L}"/></g>'
                '<g class="armR" style="transform-origin:134px 160px"><path d="M134 164C152 140 160 110 160 80" stroke="#2c7a4b" stroke-width="26" stroke-linecap="round" fill="none"/>'
                f'<circle cx="160" cy="68" r="14" fill="{SKIN_L}"/>'
                '<g transform="translate(150 6) rotate(10)"><rect width="96" height="62" rx="8" fill="#fbfcff" stroke="#c9d2e0" stroke-width="2"/><rect x="6" y="6" width="84" height="12" rx="3" fill="#1f4fb5"/>'
                '<text x="48" y="15.5" font-size="8" font-weight="700" fill="#fff" text-anchor="middle" font-family="Arial,sans-serif">FULL LICENCE</text>'
                '<rect x="8" y="24" width="22" height="28" rx="3" fill="#dfe5ee"/><circle cx="19" cy="33" r="6" fill="#b9a089"/><path d="M11 50C12 42 26 42 27 50Z" fill="#b9a089"/>'
                '<path d="M36 28H82M36 36H76M36 44H70" stroke="#b7c2d3" stroke-width="3" stroke-linecap="round"/><circle cx="80" cy="50" r="6" fill="url(#jGold)"/></g></g>')
    else:
        arms = ('<path d="M44 166C32 192 32 236 38 270" stroke="#2c7a4b" stroke-width="26" stroke-linecap="round" fill="none"/><circle cx="39" cy="280" r="12" fill="' + SKIN_L + '"/>'
                '<path d="M136 166C148 192 148 236 142 270" stroke="#2c7a4b" stroke-width="26" stroke-linecap="round" fill="none"/><circle cx="141" cy="280" r="12" fill="' + SKIN_L + '"/>')
    return (f'<g class="lrn {cls}"><ellipse cx="90" cy="420" rx="70" ry="9" fill="url(#jShadow)"/>'
        '<path d="M58 280H88L86 410H60Z" fill="url(#jJeans)"/><path d="M94 280H122L120 410H96Z" fill="url(#jJeans)"/>'
        '<ellipse cx="72" cy="414" rx="20" ry="8" fill="#f4f4f4" stroke="#cfcfcf"/><ellipse cx="110" cy="414" rx="20" ry="8" fill="#f4f4f4" stroke="#cfcfcf"/>'
        '<path d="M42 166C42 150 56 140 90 140C124 140 138 150 138 166L132 292H48Z" fill="url(#jGreen)"/>'
        '<path d="M66 142C70 160 110 160 114 142" stroke="#1f5a37" stroke-width="5" fill="none"/><path d="M80 150V178M100 150V178" stroke="#e9efe9" stroke-width="2.5"/>'
        '<path d="M58 238H122V262C108 270 72 270 58 262Z" fill="#2a7347" opacity=".7"/>'
        + arms + f'<rect x="80" y="118" width="20" height="26" rx="8" fill="{SKIN_L}"/>' + face(90, 86, SKIN_L, HAIR_L, young=True, happy=happy) + '</g>')

def examiner(cls=''):
    """Driving examiner with clipboard. Box 0..190 x 0..440."""
    return (f'<g class="exm {cls}"><ellipse cx="95" cy="440" rx="74" ry="9" fill="url(#jShadow)"/>'
        '<path d="M62 290H92L90 428H64Z" fill="#3a3f4a"/><path d="M100 290H130L128 428H102Z" fill="#353a45"/>'
        '<ellipse cx="76" cy="432" rx="20" ry="8" fill="#2a1d14"/><ellipse cx="116" cy="432" rx="20" ry="8" fill="#2a1d14"/>'
        '<path d="M42 166C42 150 58 142 95 142C132 142 148 150 148 166L142 300H48Z" fill="#7d8796"/>'
        '<path d="M82 142L95 182L108 142Z" fill="#dbe7f5"/><path d="M95 150L90 196L95 206L100 196Z" fill="#2f4a7a"/>'
        '<path d="M44 168C34 196 36 236 46 262" stroke="#727c8b" stroke-width="26" stroke-linecap="round" fill="none"/>'
        '<path d="M146 168C156 190 150 218 128 232" stroke="#727c8b" stroke-width="26" stroke-linecap="round" fill="none"/>'
        '<g transform="translate(72 206) rotate(-8)"><rect width="62" height="80" rx="6" fill="#8a5a2b"/><rect x="6" y="10" width="50" height="64" rx="3" fill="#fff"/><rect x="22" y="-4" width="18" height="10" rx="3" fill="#b8bec8"/>'
        '<path d="M12 24H48M12 34H44M12 44H48M12 54H38" stroke="#c4cbd6" stroke-width="3" stroke-linecap="round"/><path class="tick" d="M14 62l5 5 9-10" stroke="#2a9d5c" stroke-width="3.5" fill="none" stroke-linecap="round"/></g>'
        '<circle cx="128" cy="236" r="12" fill="#e7b99a"/>'
        '<rect x="84" y="120" width="22" height="26" rx="8" fill="#e7b99a"/>' + face(95, 88, '#e7b99a', '#a9adb5', glasses=True) + '</g>')

def tree(x, y, s=1.0, c1='#5e9a45', c2='#4a8238'):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-7" y="-10" width="14" height="60" rx="5" fill="#7a5a3a"/>'
            f'<circle cx="0" cy="-48" r="46" fill="{c2}"/><circle cx="-30" cy="-24" r="34" fill="{c1}"/><circle cx="30" cy="-26" r="36" fill="{c1}"/>'
            f'<circle cx="-6" cy="-70" r="30" fill="{c1}"/><circle cx="-14" cy="-62" r="12" fill="#fff" opacity=".12"/></g>')

def bush(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="60" ry="26" fill="#4f8a3c"/><ellipse cx="-30" cy="-10" rx="30" ry="22" fill="#62a04a"/>'
            f'<ellipse cx="22" cy="-14" rx="34" ry="24" fill="#6aa850"/></g>')

def skyline(y=560, op=.32):
    # soft Gloucester silhouette: cathedral tower with pinnacles + houses
    return (f'<g fill="#7d8aa6" opacity="{op}"><path d="M120 {y}V{y-90}H150V{y-140}H160V{y-200}H168V{y-230}L174 {y-250}L180 {y-230}V{y-200}H198V{y-230}L204 {y-250}L210 {y-230}V{y-200}H218V{y-140}H228V{y-90}H258V{y}Z"/>'
            f'<path d="M258 {y}V{y-70}H320V{y-96}L340 {y-116}L360 {y-96}V{y}Z"/><path d="M40 {y}V{y-60}L70 {y-84}L100 {y-60}V{y}Z"/>'
            f'<path d="M370 {y}V{y-52}H430V{y-74}H470V{y}Z"/><path d="M1180 {y}V{y-60}H1230V{y-110}L1250 {y-128}L1270 {y-110}V{y}Z"/><path d="M1290 {y}V{y-50}H1380V{y}Z"/></g>')

# ------------------------------------------------------------------ scenes (all 1600 x 900)
IMG = '/assets/journey/img/'

def im(name, x, y, w, h, extra=''):
    return (f'<image href="{IMG}{name}.webp" x="{x}" y="{y}" width="{w}" height="{h}" '
            f'preserveAspectRatio="xMidYMid meet"{extra}/>')

def svg_open(m, cls='art'):
    return (f'<svg class="{cls}" viewBox="0 0 1600 900" data-m="{m}" preserveAspectRatio="xMidYMid slice" '
            'aria-hidden="true" focusable="false">')

def scene_intro():
    return (svg_open('80 90 880 880')
        + '<g class="px" data-d=".3">' + im('ch1', -40, -12, 1680, 945, ' preserveAspectRatio="none"') + '</g>'
        + '<g class="i-car">' + im('car-side', 60, 622, 540, 238) + '</g>'
        + '<g class="i-ins">' + im('usama-thumbsup', 680, 245, 268, 640) + '</g>'
        '<g class="i-bub" filter="url(#jSoft)"><path d="M320 150H620Q640 150 640 170V236L704 300L606 274H320Q300 274 300 254V170Q300 150 320 150Z" fill="#fffdf7"/>'
        '<text x="324" y="204" font-size="33" font-weight="800" fill="#0b1f4d" font-family="Georgia,serif">Hi, I’m M. Irfan.</text>'
        '<text class="bt" x="324" y="244" font-size="21" fill="#46526f" font-family="Arial,sans-serif">I’ll guide you every step.</text></g>'
        '</svg>')

def scene_basics():
    return (svg_open('330 0 900 900')
        + '<g class="kb">' + im('ch2', 0, 0, 1600, 900, ' preserveAspectRatio="none"') + '</g>'
        '<g class="hud" transform="translate(780 600)"><rect x="-110" y="-40" width="220" height="80" rx="40" fill="#0b1f4d" fill-opacity=".86" stroke="#e9b93a" stroke-width="3"/>'
        '<text class="spd" x="0" y="13" text-anchor="middle" font-size="36" font-weight="800" fill="#fff" font-family="Arial,sans-serif">0 mph</text></g>'
        '</svg>')

RPATH = 'M472 990L472 735Q472 690 425 655A257 257 0 0 1 425 173Q472 138 472 93L472 -100'

def scene_roundabout():
    return (svg_open('136 34 760 760', 'art rbt')
        + im('ch3', 0, 0, 1600, 900, ' preserveAspectRatio="none"')
        + f'<path class="rpath" d="{RPATH}" fill="none" stroke="none"/>'
        f'<path class="rtrail" d="{RPATH}" fill="none" stroke="#e9b93a" stroke-width="10" stroke-linecap="round" stroke-dasharray="2 22" opacity=".95"/>'
        '<g class="ocar oA">' + im('car-top-blue', -30, -62, 60, 124) + '</g>'
        '<g class="ocar oB">' + im('car-top-red', -30, -62, 60, 124) + '</g>'
        '<g class="mycar">' + im('car-top-learner', -32, -65, 64, 130) + '</g>'
        '<g class="rlabel"><rect x="0" y="0" width="260" height="52" rx="26" fill="#0b1f4d"/><text x="130" y="34" text-anchor="middle" font-size="24" font-weight="700" fill="#fff" font-family="Arial,sans-serif">Look</text></g>'
        '</svg>')

def scene_together():
    return (svg_open('220 60 840 840')
        + '<g class="kb">' + im('ch4', 0, 0, 1600, 900, ' preserveAspectRatio="none"') + '</g>'
        '</svg>')

def scene_test():
    return (svg_open('100 100 800 800')
        + '<g class="px" data-d=".25">' + im('ch5', -30, 0, 1660, 934, ' preserveAspectRatio="none"') + '</g>'
        + '<g class="t-lrn">' + im('learner-standing', 650, 372, 91, 300) + '</g>'
        + '<g class="t-exm">' + im('examiner', 752, 368, 107, 304) + '</g>'
        + '<g class="t-car">' + im('car-side', 110, 622, 520, 229) + '</g>'
        '<g class="stamp" transform="translate(560 150)"><g class="stamp-in"><rect x="-250" y="-50" width="500" height="100" rx="50" fill="#fffdf6" stroke="url(#jGold)" stroke-width="7"/>'
        '<circle cx="-194" cy="0" r="30" fill="#2a9d5c"/><path d="M-209 0l10 10 21-23" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
        '<text x="32" y="13" text-anchor="middle" font-size="36" font-weight="800" fill="#0b1f4d" font-family="Arial,sans-serif" letter-spacing="1.5">TEST COMPLETED</text></g></g>'
        '</svg>')

def scene_passed():
    import math
    rays = ''.join(f'<path d="M0 0L{int(1100*math.cos(a*0.2618))} {int(1100*math.sin(a*0.2618))}L{int(1100*math.cos(a*0.2618+0.12))} {int(1100*math.sin(a*0.2618+0.12))}Z" fill="#fff1c4"/>' for a in range(24))
    return (svg_open('330 140 740 740')
        + im('ch6', 0, 0, 1600, 900, ' preserveAspectRatio="none"')
        + f'<g transform="translate(560 460)" opacity=".16" style="mix-blend-mode:screen"><g class="rays">{rays}</g></g>'
        + '<g class="p-lrn">' + im('learner-celebrating', 690, 330, 269, 560) + '</g>'
        '</svg>')

# ------------------------------------------------------------------ page body
def body_journey(PHONE, PHONE_D, WA, quote):
    wa = f'{WA}?text={quote("Hi AZ Driving School, I would like to book my first driving lesson.")}'
    steps = ['Start', 'Basics', 'Roundabout', 'Instructor', 'Test', 'Passed']
    rail = ('<nav class="jrail" aria-label="Journey progress"><div class="jroad"><i class="jfill"></i></div>'
            '<img class="jcar" src="/assets/car-cursor.webp" alt="" width="30" height="57">'
            + ''.join(f'<a class="jstop" href="#j{i+1}" style="--y:{i*20}%"><b>{i+1}</b><span>{s}</span></a>' for i, s in enumerate(steps)) + '</nav>')
    def ticks(items):
        return '<ul class="jlist">' + ''.join(f'<li><i aria-hidden="true"></i><span>{x}</span></li>' for x in items) + '</ul>'
    def chap(n, art, inner, cls=''):
        return (f'<section class="jsc {cls}" id="j{n}" data-n="{n}"><div class="jst"><div class="jart">{art}</div>'
                f'<div class="jcard"><span class="jnum">{n}</span>{inner}</div></div></section>')
    skills = [('Road awareness', '<path d="M8 21L11 3h2l3 18M12 6v2M12 11v2M12 16v2"/>'), ('Junctions', '<path d="M4 20V10h10M14 6l4 4-4 4M4 10a6 6 0 0 1 6-6"/>'),
              ('Parking', '<rect x="4" y="3" width="16" height="18" rx="3"/><path d="M10 17V7h3a3 3 0 0 1 0 6h-3"/>'), ('Manoeuvres', '<path d="M4 12a8 8 0 1 0 3-6.2M4 4v4h4"/>'),
              ('Independent driving', '<circle cx="12" cy="10" r="3"/><path d="M12 21s-7-6-7-11a7 7 0 0 1 14 0c0 5-7 11-7 11z"/>'), ('Safe decisions', '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="m9 12 2 2 4-4"/>')]
    sk = '<div class="jskills">' + ''.join(f'<div class="jsk" data-k="{i}"><svg viewBox="0 0 24 24" aria-hidden="true">{p}</svg><span>{t}</span></div>' for i, (t, p) in enumerate(skills)) + '</div>'
    body = (DEFS + rail + '<div class="jmob" aria-hidden="true"><i></i></div><div class="journey">'
        + chap(1, scene_intro(),
            '<img class="jlogo" src="/assets/logo.webp" alt="AZ Driving School" width="150" height="76"><span class="eyebrow">Your journey to becoming a confident driver</span>'
            '<h1>Every Great Driver Starts Somewhere.</h1><p class="jsub">Your journey to becoming a confident driver starts with AZ Driving School.</p>'
            '<div class="jfacts"><span><b>15+</b> years of experience</span><span><b>3,000+</b> students trained</span></div>'
            '<p class="jmeet"><b>Meet your instructor.</b> Get to know M. Irfan and ask anything before you start.</p><span class="jhint" aria-hidden="true">Scroll to start the journey</span>', 'first')
        + chap(2, scene_basics(), '<span class="eyebrow">Your first lessons</span><h2>First, Let’s Learn the Basics.</h2>'
            + ticks(['Understanding the controls', 'Steering and positioning', 'Mirrors and observations', 'Starting and stopping safely']))
        + chap(3, scene_roundabout(), '<span class="eyebrow">Confidence on real roads</span><h2>Master the Roundabout.</h2><p class="jmotto">Look. Signal. Position. Give Way.</p>'
            + ticks(['Check your mirrors', 'Choose the correct lane', 'Observe approaching traffic', 'Enter when it is safe', 'Signal left before your exit', 'Exit safely']))
        + chap(4, scene_together(), '<span class="eyebrow">Learning with your instructor</span><h2>You’re Never Learning Alone.</h2>'
            '<p class="jquote">“In every lesson, I’ll help you understand the road, improve your skills and build confidence.” <span>M. Irfan</span></p>' + sk)
        + chap(5, scene_test(), '<span class="eyebrow">Test day</span><h2>Now It’s Time to Show What You’ve Learned.</h2>'
            '<div class="jtest"><div class="jring" role="img" aria-label="Journey progress"><svg viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="60" r="50"/><circle class="jr" cx="60" cy="60" r="50"/></svg><b><span class="jpct">0</span>%</b></div>'
            + ticks(['Prepare for your theory test', 'Practise your driving skills', 'Build confidence', 'Take your practical test']) + '</div>'
            '<p class="fine">We help you prepare as well as possible. Every result is decided by the examiner on the day.</p>')
        + chap(6, scene_passed(), '<span class="eyebrow">The moment you have worked for</span><h2 class="jwow">YOU DID IT!</h2>'
            '<p class="jsub">From your first lesson to passing your test. Your journey starts here.</p><p class="jtag">Learn to Drive. Drive with Confidence. <span>AZ Driving School</span></p>'
            '<div class="row"><a class="btn p gold" href="/contact/">Book Your First Lesson</a><a class="btn" href="/driving-courses/">Explore Our Courses</a></div>', 'last')
        + '</div><canvas class="jconf" aria-hidden="true"></canvas>'
        '<section class="w jbook" id="book-journey"><div class="jbk"><img src="/assets/logo.webp" alt="AZ Driving School" width="160" height="81" loading="lazy">'
        '<div><h2>Ready to Start Your Driving Journey?</h2><p>Whether you’re a complete beginner or looking to improve your driving, AZ Driving School is here to help. '
        'Manual and automatic lessons in Gloucester, Stroud, Tewkesbury and Cheltenham, from beginner and intensive courses to refresher, Pass Plus, motorway and eco driving.</p>'
        f'<div class="row"><a class="btn p gold" href="/contact/">Book Your First Lesson</a><a class="btn jwa" href="{wa}" target="_blank" rel="noopener">WhatsApp Us</a>'
        f'<a class="btn" href="/driving-courses/">View Driving Courses</a></div><p class="fine">Prefer to talk? Call <a href="tel:{PHONE_D}">{PHONE}</a> or email <a href="mailto:info@azdriving.co.uk">info@azdriving.co.uk</a>. See current lesson prices on our <a href="/pricing/">pricing page</a>.</p></div></div></section>'
        '<link rel="stylesheet" href="/assets/journey/journey.css"><script src="/assets/journey/journey.js" defer></script>')
    return body

def teaser():
    """Small home-page block that sends visitors into the animated journey."""
    return ('<style>.jteaser{display:grid;grid-template-columns:auto 1fr auto;gap:24px;align-items:center;padding:24px 28px;border-radius:28px;text-decoration:none;color:inherit}.jt-road{position:relative;width:44px;height:110px;border-radius:14px;background:#5d636e;box-shadow:inset 0 0 0 3px #e9e2cc;overflow:hidden}.jt-road::before{content:"";position:absolute;left:50%;top:6px;bottom:6px;border-left:2px dashed rgba(255,255,255,.75)}.jt-road img{position:absolute;left:50%;width:22px;height:auto;margin-left:-11px;animation:jdrive 3.2s ease-in-out infinite}@keyframes jdrive{0%{top:110%}100%{top:-50%}}.jt-tx{display:flex;flex-direction:column;gap:4px}.jt-tx b{font:700 1.3rem var(--serif);color:var(--navy)}.jt-tx span:last-child{color:var(--mut)}.jteaser .btn{margin:0;white-space:nowrap}.jteaser:hover .jt-road img{animation-duration:1.6s}@media (max-width:999px){.jteaser{grid-template-columns:auto 1fr;gap:18px}.jteaser .btn{grid-column:1/-1}}@media (prefers-reduced-motion:reduce){.jt-road img{animation:none;top:30%}}</style><section class="w rv"><a class="gl jteaser" href="/your-driving-journey/"><span class="jt-road" aria-hidden="true"><img src="/assets/car-cursor.webp" alt="" width="26" height="50" loading="lazy"></span>'
            '<span class="jt-tx"><span class="eyebrow">New: interactive</span><b>Your Journey to Becoming a Confident Driver</b>'
            '<span>Scroll through six short chapters, from your first lesson and your first roundabout to test day.</span></span>'
            '<span class="btn p gold">Start the journey</span></a></section>')
