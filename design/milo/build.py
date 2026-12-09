"""Milo Rift character model sheet — SVG generator.

Run: python3 design/milo/build.py
Writes the SVG parts in design/milo/svg/. Every view is built from the same
palette and shape helpers so the design stays consistent between views.
Light comes from the upper left; cel shadows sit on the right of each form.
"""
from pathlib import Path

OUT = Path(__file__).parent / "svg"

# ---------------------------------------------------------------- palette
P = {
    "line": "#1A1620",
    "skin": "#F2C4A0", "skin_sh": "#D79876", "skin_hi": "#FBDCC2",
    "hair": "#1B1C2A", "hair_hi": "#34374F",
    "streak": "#1E9BFF", "streak_hi": "#7FD3FF",
    "iris": "#6B4423",
    "brass": "#C8922A", "brass_sh": "#8E6418", "brass_hi": "#F2CD6B",
    "glass": "#22414B", "glass_hi": "#3E6A76",
    "glow": "#3FF0FF", "glow_core": "#D8FFFF", "glow_dk": "#0A7C8C",
    "strap": "#3A2A1E",
    "coat": "#E3A62B", "coat_sh": "#B47A12", "coat_hi": "#F6C85A", "lining": "#5E4416",
    "knit": "#33343F", "knit_sh": "#24252E", "knit_rib": "#43465A",
    "glove": "#26272F", "glove_hi": "#3A3C48",
    "pants": "#3B3E4B", "pants_sh": "#2A2C37",
    "boot": "#202128", "boot_hi": "#34363F", "sole": "#111217",
    "belt": "#4A3524", "belt_hi": "#6B4E36",
    "dust": "#A89B86",
}
S = f'stroke="{P["line"]}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"'
S2 = f'stroke="{P["line"]}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"'


def path(d, fill, stroke=S, extra=""):
    return f'<path d="{d}" fill="{fill}" {stroke} {extra}/>'


def shade(d, fill):
    return f'<path d="{d}" fill="{fill}"/>'


def mirror(svg, cx=160):
    return f'<g transform="translate({2*cx},0) scale(-1,1)">{svg}</g>'


def defs():
    return f'''<defs>
<radialGradient id="lensGlow" cx="50%" cy="50%" r="50%">
<stop offset="0" stop-color="{P["glow_core"]}"/><stop offset="0.55" stop-color="{P["glow"]}"/>
<stop offset="1" stop-color="{P["glow_dk"]}"/></radialGradient>
<radialGradient id="halo" cx="50%" cy="50%" r="50%">
<stop offset="0" stop-color="{P["glow"]}" stop-opacity="0.55"/><stop offset="1" stop-color="{P["glow"]}" stop-opacity="0"/></radialGradient>
<radialGradient id="compassFace" cx="45%" cy="40%" r="60%">
<stop offset="0" stop-color="#C9FBFF"/><stop offset="0.5" stop-color="#2FE2F2"/><stop offset="1" stop-color="#0B6F80"/></radialGradient>
<clipPath id="cmpClip"><circle cx="100" cy="100" r="78"/></clipPath>
<radialGradient id="portal" cx="50%" cy="50%" r="50%">
<stop offset="0" stop-color="#E6FFFF"/><stop offset="0.35" stop-color="#3FF0FF"/>
<stop offset="0.75" stop-color="#0E6FA8"/><stop offset="1" stop-color="#0B1530" stop-opacity="0"/></radialGradient>
</defs>'''


# ---------------------------------------------------------------- face parts
EXPR = {
    # name: (brow_l, brow_r, eye_mode, look, mouth)
    "neutral":   ("M124 101 Q137 95 151 99", "M169 99 Q183 95 196 101", "lidded", (0, 1), "M149 151 Q160 153 171 149"),
    "sigh":      ("M124 97 Q137 93 151 99", "M169 99 Q183 93 196 97", "closed", (0, 0), "sigh"),
    "glance_up": ("M124 98 Q137 94 151 98", "M169 98 Q183 94 196 98", "lidded", (2, -4), "M150 151 L170 151"),
    "curious":   ("M124 100 Q137 96 151 100", "M169 92 Q183 84 196 92", "open", (3, 0), "M150 150 Q162 153 171 147"),
    "alarmed":   ("M124 92 Q137 86 151 92", "M169 92 Q183 86 196 92", "wide", (0, 0), "alarm"),
    "smirk":     ("M124 102 Q137 98 151 101", "M169 99 Q183 93 196 98", "lidded", (-2, 1), "M148 151 Q160 152 169 146 Q172 144 174 145"),
    "focused":   ("M124 99 L151 103", "M169 103 L196 99", "lidded", (0, 2), "M151 150 L169 150"),
}


def eye(cx, mode, look, worn=False):
    lx, ly = look
    out = []
    if mode == "closed":
        out.append(f'<path d="M{cx-13} 115 Q{cx} 122 {cx+13} 115" fill="none" {S}/>')
        out.append(f'<path d="M{cx-8} 125 Q{cx} 128 {cx+8} 125" fill="none" stroke="{P["skin_sh"]}" stroke-width="2"/>')
        return "".join(out)
    h = {"lidded": 7, "open": 9, "wide": 11}[mode]
    out.append(f'<path d="M{cx-13} 116 Q{cx} {116-h*1.5} {cx+13} 116 Q{cx} {116+h*0.9} {cx-13} 116 Z" fill="#FFFFFF" {S2}/>')
    r = 3.2 if mode == "wide" else 5.2
    out.append(f'<circle cx="{cx+lx}" cy="{116+ly}" r="{r}" fill="{P["iris"]}"/>')
    out.append(f'<circle cx="{cx+lx}" cy="{116+ly}" r="{r*0.45}" fill="{P["line"]}"/>')
    out.append(f'<circle cx="{cx+lx-1.6}" cy="{116+ly-1.8}" r="1.3" fill="#FFFFFF"/>')
    if mode == "lidded":  # heavy, tired upper lid
        out.append(f'<path d="M{cx-14} 116 Q{cx} {104} {cx+14} 115 Q{cx} {111} {cx-14} 116 Z" fill="{P["skin_sh"]}"/>')
    out.append(f'<path d="M{cx-14} 116 Q{cx} {116-h*1.55} {cx+14} 115" fill="none" stroke="{P["line"]}" stroke-width="3.6" stroke-linecap="round"/>')
    bag = 2.5 if worn else 1.6
    out.append(f'<path d="M{cx-8} 124 Q{cx} 127.5 {cx+8} 124" fill="none" stroke="{P["skin_sh"]}" stroke-width="{bag}" stroke-linecap="round"/>')
    return "".join(out)


def mouth(m):
    if m == "sigh":
        return f'<ellipse cx="160" cy="151" rx="5" ry="4" fill="#5A2A2A" {S2}/>' \
               f'<path d="M172 146 q8 -2 12 -8 M176 152 q9 0 14 -5" fill="none" stroke="{P["glow_dk"]}" stroke-opacity="0.0"/>'
    if m == "alarm":
        return f'<path d="M153 150 Q160 145 167 150 Q160 157 153 150 Z" fill="#5A2A2A" {S2}/>'
    return f'<path d="{m}" fill="none" {S}/>'


def goggles(tilt=False):
    o = []
    # strap
    o.append(path("M104 66 Q160 44 216 66 L216 76 Q160 56 104 76 Z", P["strap"], S2))
    for cx, cracked in ((136, True), (184, False)):
        if cracked:
            o.append(f'<circle cx="{cx}" cy="58" r="30" fill="url(#halo)"/>')
        o.append(f'<circle cx="{cx}" cy="58" r="20" fill="{P["brass"]}" {S}/>')
        o.append(f'<path d="M{cx+14} 46 A18 18 0 0 1 {cx+6} 76 A20 20 0 0 0 {cx+14} 46 Z" fill="{P["brass_sh"]}"/>')
        o.append(f'<circle cx="{cx}" cy="58" r="13.5" fill="{"url(#lensGlow)" if cracked else P["glass"]}" {S2}/>')
        if cracked:
            o.append(f'<path d="M{cx-9} 50 L{cx-2} 57 L{cx-5} 64 M{cx-2} 57 L{cx+6} 55 L{cx+10} 49 M{cx+6} 55 L{cx+9} 64" '
                     f'fill="none" stroke="{P["glow_dk"]}" stroke-width="1.6" stroke-linecap="round"/>')
        else:
            o.append(f'<path d="M{cx-8} 52 Q{cx-4} 48 {cx+1} 48" fill="none" stroke="{P["glass_hi"]}" stroke-width="3" stroke-linecap="round"/>')
        o.append(f'<path d="M{cx-17} 52 A20 20 0 0 1 {cx-6} 40" fill="none" stroke="{P["brass_hi"]}" stroke-width="2.5" stroke-linecap="round"/>')
        for a in (0, 1, 2, 3):
            bx = cx + [-16, 16, 0, 0][a] * 0.0 + [-14, 14, -10, 10][a]
            by = 58 + [-10, -10, 12, 12][a] * 0.0 + [ -6, -6, 12, 12][a] * 0.0
        # rivets
        o.append(f'<circle cx="{cx-17}" cy="58" r="1.8" fill="{P["brass_hi"]}"/><circle cx="{cx+17}" cy="58" r="1.8" fill="{P["brass_sh"]}"/>')
    o.append(path("M155 56 L165 56 L165 62 L155 62 Z", P["brass_sh"], S2))
    return "".join(o)


def head(expr="neutral", worn=False, turn=0):
    bl, br, mode, look, m = EXPR[expr]
    o = []
    # back hair mass
    o.append(path("M106 112 Q94 64 118 44 Q160 18 202 44 Q226 64 214 112 L206 126 L114 126 Z", P["hair"]))
    # ears
    o.append(f'<ellipse cx="112" cy="119" rx="7.5" ry="12" fill="{P["skin"]}" {S}/>')
    if not turn:
        o.append(f'<ellipse cx="208" cy="119" rx="7.5" ry="12" fill="{P["skin_sh"]}" {S}/>')
    # face
    o.append(path("M113 92 C113 64 134 50 160 50 C186 50 207 64 207 92 L205 122 C203 146 188 166 160 173 C132 166 117 146 115 122 Z", P["skin"]))
    o.append(shade("M193 80 C202 88 205 100 204 122 C202 144 189 162 168 171 C186 154 194 136 194 112 Z", P["skin_sh"]))
    o.append(shade("M124 132 Q130 138 138 137 Q131 142 124 132 Z", "#F0A88E"))  # cheek warmth
    if worn:
        o.append(f'<path d="M124 150 Q140 170 160 172 Q182 170 196 150 Q186 166 160 170 Q134 166 124 150 Z" fill="{P["hair_hi"]}" opacity="0.35"/>')
    # fringe + spikes
    o.append(path("M108 96 L104 70 L114 74 L110 48 L128 56 L132 34 L148 46 L160 26 L170 44 L186 32 L190 54 L208 48 "
                  "L206 72 L216 70 L212 96 L204 78 L198 92 L188 72 L178 90 L170 70 L160 90 L150 70 L140 90 L132 72 L122 94 L116 78 Z",
                  P["hair"]))
    o.append(shade("M170 44 L186 32 L184 50 Z M132 34 L148 46 L138 48 Z", P["hair_hi"]))
    # electric-blue front streak (falls over the character's right brow)
    o.append(path("M134 54 L120 108 L132 90 L138 104 L146 70 L152 56 Z", P["streak"]))
    o.append(shade("M140 58 L128 96 L136 82 Z", P["streak_hi"]))
    if turn:  # 3/4: larger shadow plane on the far side of the face
        o.append(shade("M184 70 C200 84 205 100 204 122 C202 144 189 162 166 172 C182 152 188 130 184 70 Z", P["skin_sh"]))
    o.append(f'<g transform="translate({turn} 0)">')
    # brows
    for b in (bl, br):
        o.append(f'<path d="{b}" fill="none" stroke="{P["hair"]}" stroke-width="5.5" stroke-linecap="round"/>')
    o.append(eye(138, mode, look, worn))
    far = eye(182, mode, look, worn)
    if turn:
        far = f'<g transform="translate(182 0) scale(0.8 1) translate(-182 0)">{far}</g>'
    o.append(far)
    # nose
    o.append(f'<path d="M161 116 L156 136 Q160 139 165 137" fill="none" {S2}/>')
    o.append(mouth(m))
    o.append("</g>")
    o.append(f'<g transform="translate({turn} 0)">{goggles()}</g>')
    return "".join(o)


# ---------------------------------------------------------------- hands: fingerless gloves
def _hand(skin):
    return (path("M71 420 L101 422 Q103 438 95 445 Q82 449 74 441 Q68 432 71 420 Z", skin) +
            f'<path d="M80 426 L79 442 M88 427 L88 446 M95 426 L95 441" stroke="{P["line"]}" stroke-width="1.6" stroke-linecap="round"/>' +
            path("M70 394 L100 398 L101 426 Q86 430 71 424 Z", P["glove"]) +
            f'<path d="M76 404 L94 406" stroke="{P["glove_hi"]}" stroke-width="2.5" stroke-linecap="round"/>')


HAND = None  # filled below
HAND_SH = None


# ---------------------------------------------------------------- body (front)
def body_front(worn=False, compass_on_belt=True, turn=0):
    o = []
    # boots
    boot = (path("M98 726 L100 688 Q102 664 126 662 L146 662 Q156 664 156 680 L158 726 Z", P["boot"]) +
            shade("M104 690 Q106 672 122 670 L126 670 Q112 676 110 694 Z", P["boot_hi"]) +
            path("M94 718 L162 718 L162 730 Q128 734 94 730 Z", P["sole"], S2) +
            f'<path d="M116 676 L140 676 M114 686 L142 686 M114 696 L144 696" stroke="{P["boot_hi"]}" stroke-width="2"/>')
    o.append(boot)
    o.append(mirror(boot))
    # coat back / lining between the open fronts
    o.append(path("M100 208 L220 208 L240 260 L252 604 Q160 620 68 604 L80 260 Z", P["lining"]))
    # pants
    o.append(path("M116 420 L106 674 L154 674 L160 520 L166 674 L214 674 L204 420 Z", P["pants"]))
    o.append(shade("M186 430 L204 420 L214 674 L196 674 Z", P["pants_sh"]))
    o.append(path("M106 560 L128 560 L128 600 L106 600 Z", P["pants_sh"], S2))  # cargo pocket
    o.append(path("M192 560 L214 560 L214 600 L192 600 Z", P["pants_sh"], S2))
    o.append(f'<g transform="translate({turn} 0)">')
    # turtleneck torso
    o.append(path("M124 196 L196 196 L202 330 L198 424 L122 424 L118 330 Z", P["knit"]))
    for x in range(132, 196, 9):
        o.append(f'<path d="M{x} 210 L{x} 396" stroke="{P["knit_rib"]}" stroke-width="2"/>')
    o.append(shade("M184 196 L196 196 L202 330 L198 424 L186 424 Z", P["knit_sh"]))
    # belt + pouch + compass
    o.append(path("M118 394 L202 394 L202 412 L118 412 Z", P["belt"], S2))
    o.append(path("M152 392 L168 392 L168 414 L152 414 Z", P["brass"], S2))
    o.append(path("M122 410 L144 410 L146 438 L124 440 Z", P["belt_hi"], S2))
    if compass_on_belt:
        o.append(f'<path d="M168 412 Q172 420 174 427" fill="none" stroke="{P["brass"]}" stroke-width="2" stroke-dasharray="3 2"/>')
        o.append(f'<circle cx="174" cy="440" r="13" fill="{P["brass"]}" {S}/><circle cx="174" cy="440" r="8.5" fill="url(#compassFace)" {S2}/>')
        o.append(f'<path d="M174 433 L176 440 L174 447 L172 440 Z" fill="{P["line"]}"/>')
    o.append("</g>")
    # coat front panels
    left = ("M100 206 Q116 200 134 196 L146 250 L136 330 L130 604 Q98 606 68 602 L80 262 Q84 222 100 206 Z")
    o.append(path(left, P["coat"]))
    o.append(path("M220 206 Q204 200 186 196 L174 250 L184 330 L190 604 Q222 606 252 602 L240 262 Q236 222 220 206 Z", P["coat"]))
    o.append(shade("M226 230 Q238 246 240 262 L252 602 Q240 604 230 604 L222 330 Z", P["coat_sh"]))
    o.append(shade("M184 330 L190 604 L204 604 L196 340 Z", P["coat_sh"]))
    o.append(shade("M86 250 Q88 226 100 212 L96 300 L84 560 L78 560 Z", P["coat_hi"]))
    # lapels
    o.append(path("M134 196 L148 252 L126 268 L116 216 Z", P["coat_hi"]))
    o.append(path("M186 196 L172 252 L194 268 L204 216 Z", P["coat_sh"]))
    # pocket flaps + seams
    o.append(path("M88 470 L124 472 L124 486 L88 484 Z", P["coat_sh"], S2))
    o.append(path("M196 472 L232 470 L232 484 L196 486 Z", P["coat_sh"], S2))
    o.append(f'<path d="M112 330 L114 380 M206 330 L204 380" stroke="{P["coat_sh"]}" stroke-width="2.5" stroke-linecap="round"/>')
    if worn:
        o.append(path("M68 602 L76 612 L84 602 L92 614 L100 604 L112 612 L130 604", "none", S2))
        o.append(path("M190 604 L206 614 L214 604 L226 616 L236 604 L246 612 L252 602", "none", S2))
        for x, y, r in ((96, 560, 9), (110, 590, 6), (226, 548, 8), (214, 586, 10), (90, 420, 6), (238, 380, 5)):
            o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{P["dust"]}" opacity="0.45"/>')
        o.append(f'<path d="M100 640 L104 650 M138 650 L142 660 M180 646 L186 652 M200 660 L206 668" stroke="{P["dust"]}" stroke-width="3" stroke-linecap="round"/>')
    # popped collar
    o.append(path("M112 210 L102 168 L136 190 Z", P["coat_hi"]))
    o.append(path("M208 210 L218 168 L184 190 Z", P["coat_sh"]))
    o.append(f'<g transform="translate({turn*0.8} 0)">')
    # turtleneck collar
    o.append(path("M138 152 L182 152 L184 200 L136 200 Z", P["knit"]))
    for x in range(142, 182, 7):
        o.append(f'<path d="M{x} 160 L{x} 196" stroke="{P["knit_rib"]}" stroke-width="2"/>')
    o.append(shade("M138 154 L182 154 L182 164 Q160 176 138 164 Z", P["knit_sh"]))
    o.append("</g>")
    # sleeves + cuffs + gloves
    sleeve = (path("M102 208 Q80 212 78 250 L70 384 L98 388 L108 262 Z", P["coat"]) +
              shade("M84 250 Q86 224 100 212 L90 300 L80 380 L74 380 Z", P["coat_hi"]) +
              path("M68 376 L100 380 L100 400 L66 396 Z", P["coat_hi"]) +
              HAND +
              "")
    o.append(sleeve)
    o.append(mirror(path("M102 208 Q80 212 78 250 L70 384 L98 388 L108 262 Z", P["coat"]) +
                    shade("M102 210 Q86 220 84 250 L78 384 L70 384 L78 250 Q80 214 102 208 Z", P["coat_sh"]) +
                    path("M68 376 L100 380 L100 400 L66 396 Z", P["coat"]) +
                    HAND_SH))
    return "".join(o)


HAND = _hand(P["skin"])
HAND_SH = _hand(P["skin_sh"])


def milo_front(expr="neutral", worn=False):
    return body_front(worn) + head(expr, worn)


# ---------------------------------------------------------------- back view
def milo_back(worn=False):
    o = []
    boot = path("M98 726 L100 688 Q102 664 126 662 L146 662 Q156 664 156 680 L158 726 Z", P["boot"]) + \
        path("M94 718 L162 718 L162 730 Q128 734 94 730 Z", P["sole"], S2)
    o += [boot, mirror(boot)]
    o.append(path("M116 520 L106 674 L154 674 L160 560 L166 674 L214 674 L204 520 Z", P["pants"]))
    o.append(shade("M186 530 L204 520 L214 674 L196 674 Z", P["pants_sh"]))
    # coat back: one panel, centre vent, half-belt
    o.append(path("M100 204 Q160 190 220 204 Q238 222 240 262 L252 604 Q160 618 68 604 L80 262 Q82 222 100 204 Z", P["coat"]))
    o.append(shade("M200 206 Q234 214 240 262 L252 604 Q232 608 214 610 L206 330 Z", P["coat_sh"]))
    o.append(path("M160 470 L160 612", "none", S))
    o.append(path("M160 470 L170 612 L160 612 Z", P["lining"], S2))
    o.append(path("M112 380 L208 380 L208 398 L112 398 Z", P["coat_sh"], S2))
    o.append(f'<circle cx="118" cy="389" r="3.5" fill="{P["brass"]}"/><circle cx="202" cy="389" r="3.5" fill="{P["brass"]}"/>')
    o.append(f'<path d="M120 230 Q160 244 200 230" fill="none" stroke="{P["coat_sh"]}" stroke-width="2.5"/>')
    sleeve = path("M102 208 Q80 212 78 250 L70 384 L98 388 L108 262 Z", P["coat"]) + \
        path("M68 376 L100 380 L100 400 L66 396 Z", P["coat_hi"]) + \
        HAND
    o += [sleeve, mirror(sleeve)]
    o.append(path("M102 210 L106 172 L160 186 L214 172 L218 210 Q160 196 102 210 Z", P["coat_hi"]))
    o.append(path("M138 160 L182 160 L184 196 L136 196 Z", P["knit"]))
    # head from behind
    o.append(f'<ellipse cx="112" cy="119" rx="7.5" ry="12" fill="{P["skin"]}" {S}/>')
    o.append(f'<ellipse cx="208" cy="119" rx="7.5" ry="12" fill="{P["skin_sh"]}" {S}/>')
    o.append(path("M108 120 Q98 60 128 40 L132 28 L146 38 L160 22 L172 36 L190 28 L192 44 Q222 64 212 120 "
                  "L204 132 L196 150 L186 140 L176 160 L166 146 L156 162 L148 144 L138 156 L132 138 L122 148 L118 130 Z", P["hair"]))
    o.append(shade("M180 60 Q206 76 206 110 L198 130 Q200 96 180 60 Z", P["hair_hi"]))
    o.append(path("M104 72 Q160 92 216 72 L216 84 Q160 104 104 84 Z", P["strap"], S2))
    o.append(path("M150 80 L170 80 L170 98 L150 98 Z", P["brass"], S2))  # strap buckle
    return "".join(o)


# ---------------------------------------------------------------- side view (facing left)
def milo_side(worn=False):
    o = []
    o.append(path("M128 726 L130 686 Q132 664 150 662 L176 662 Q184 666 184 686 L186 726 Z", P["boot"]))
    o.append(path("M100 718 L190 718 L190 730 Q140 734 100 730 Q98 724 100 718 Z", P["sole"], S2))
    o.append(path("M104 706 Q104 690 128 688 L130 718 L100 718 Z", P["boot"], S2))  # toe
    o.append(path("M140 420 L132 676 L184 676 L188 420 Z", P["pants"]))
    o.append(shade("M168 420 L188 420 L184 676 L170 676 Z", P["pants_sh"]))
    o.append(path("M130 560 L148 560 L148 600 L132 600 Z", P["pants_sh"], S2))
    # coat silhouette: flares back
    o.append(path("M128 204 Q120 212 118 260 L112 604 Q160 612 214 600 L200 300 Q196 220 186 204 Z", P["coat"]))
    o.append(shade("M176 220 Q194 230 196 300 L214 600 Q200 604 186 606 L182 300 Z", P["coat_sh"]))
    o.append(path("M118 250 L132 260 L126 330", "none", S2))  # lapel edge
    o.append(path("M132 470 L170 470 L170 484 L132 484 Z", P["coat_sh"], S2))
    # arm
    o.append(path("M138 210 Q166 206 168 236 L170 384 L140 388 L138 260 Z", P["coat"]))
    o.append(shade("M158 214 Q168 222 168 240 L170 384 L160 386 Z", P["coat_sh"]))
    o.append(path("M136 376 L172 376 L172 398 L134 398 Z", P["coat_hi"]))
    o.append(path("M140 422 L170 422 Q171 440 160 446 Q146 446 140 436 Z", P["skin"]))
    o.append(path("M138 396 L170 396 L170 426 L140 426 Z", P["glove"]))
    # collar + neck
    o.append(path("M130 154 L170 154 L172 200 L128 200 Z", P["knit"]))
    o.append(path("M168 204 L186 160 L190 210 Z", P["coat_hi"]))
    # head in profile (faces left, so we see his left side and the uncracked lens)
    o.append(f'<ellipse cx="178" cy="120" rx="7" ry="11" fill="{P["skin_sh"]}" {S}/>')
    o.append(path("M146 50 Q200 44 210 98 Q212 132 198 152 L182 164 Q166 172 146 170 Q134 168 133 160 L131 152 "
                  "L127 149 L130 144 L127 139 L130 134 L117 127 Q115 122 122 112 L124 100 Q124 66 146 50 Z", P["skin"]))
    o.append(shade("M184 126 Q198 132 194 152 L182 164 Q196 152 202 128 Z", P["skin_sh"]))
    o.append(f'<ellipse cx="178" cy="120" rx="7" ry="11" fill="{P["skin_sh"]}" {S}/>')
    o.append(path("M118 98 Q114 56 150 40 L158 28 L170 40 L186 26 L190 44 L208 42 L206 58 L222 64 L212 78 Q220 110 206 140 "
                  "L198 126 L194 110 L186 104 L180 92 Q170 84 158 82 L150 92 L144 80 L134 98 L128 84 Z", P["hair"]))
    o.append(shade("M186 26 L190 44 L180 46 Z", P["hair_hi"]))
    o.append(path("M130 58 L119 104 L131 90 L138 62 Z", P["streak"]))
    o.append(f'<path d="M125 114 L135 114 L132 119 Z" fill="#FFFFFF" {S2}/><circle cx="128.5" cy="115.5" r="2.4" fill="{P["iris"]}"/>')
    o.append(f'<path d="M123 113 Q130 109 137 114" fill="none" stroke="{P["line"]}" stroke-width="3.5" stroke-linecap="round"/>')
    o.append(f'<path d="M122 102 Q130 99 140 101" fill="none" stroke="{P["hair"]}" stroke-width="5" stroke-linecap="round"/>')
    o.append(f'<path d="M129 147 L137 147" {S2}/>')
    # goggles side-on
    o.append(path("M122 68 Q170 54 214 76 L214 86 Q170 64 122 78 Z", P["strap"], S2))
    o.append(path("M121 46 L142 48 L142 84 L121 86 Q115 66 121 46 Z", P["brass"]))
    o.append(shade("M130 47 L142 48 L142 84 L130 85 Z", P["brass_sh"]))
    o.append(f'<ellipse cx="119" cy="66" rx="5" ry="18" fill="{P["glass"]}" {S2}/>')
    return "".join(o)


# ---------------------------------------------------------------- 3/4 view (turned to his left / viewer right)
def milo_three_quarter(worn=False):
    """Turned toward his left (viewer right): the open front and face features
    shift to the turn side, the far side of the body narrows."""
    body = body_front(worn, turn=12)
    face = head("neutral", worn, turn=10)
    return (f'<g transform="translate(160 0) scale(0.9 1) translate(-160 0)">{body}</g>'
            f'<g transform="translate(4 0)">{face}</g>')


# ---------------------------------------------------------------- props
def compass(state="idle"):
    o = [f'<circle cx="100" cy="100" r="78" fill="{P["brass"]}" {S}/>',
         f'<path d="M22 100 A78 78 0 1 0 178 100 A78 78 0 1 0 22 100 Z M10 88 A80 80 0 1 0 170 88 A80 80 0 1 0 10 88 Z" fill="{P["brass_sh"]}" fill-rule="evenodd" clip-path="url(#cmpClip)"/>',
         f'<circle cx="100" cy="100" r="78" fill="none" {S}/>',
         f'<path d="M36 80 A70 70 0 0 1 80 32" fill="none" stroke="{P["brass_hi"]}" stroke-width="5" stroke-linecap="round"/>',
         f'<path d="M88 14 L112 14 L108 26 L92 26 Z" fill="{P["brass"]}" {S2}/>',
         f'<circle cx="100" cy="10" r="7" fill="none" stroke="{P["brass_sh"]}" stroke-width="4"/>',
         f'<circle cx="100" cy="100" r="58" fill="url(#compassFace)" {S}/>']
    for i in range(12):
        import math
        a = math.radians(i * 30)
        r1, r2 = (44, 54) if i % 3 == 0 else (48, 54)
        o.append(f'<line x1="{100+r1*math.sin(a):.1f}" y1="{100-r1*math.cos(a):.1f}" x2="{100+r2*math.sin(a):.1f}" '
                 f'y2="{100-r2*math.cos(a):.1f}" stroke="#0A4C58" stroke-width="{3 if i%3==0 else 1.6}" stroke-linecap="round"/>')
    o.append(f'<circle cx="100" cy="100" r="30" fill="none" stroke="#0A4C58" stroke-width="1.4" stroke-dasharray="2 4"/>')
    rot = {"idle": 20, "jerk": -140, "loop": 20, "sync": 90}[state]
    o.append(f'<g transform="rotate({rot} 100 100)"><path d="M100 54 L108 100 L100 146 L92 100 Z" fill="{P["line"]}"/>'
             f'<path d="M100 54 L108 100 L92 100 Z" fill="{P["glow_core"]}" stroke="{P["line"]}" stroke-width="2"/></g>')
    o.append(f'<circle cx="100" cy="100" r="6" fill="{P["brass"]}" {S2}/>')
    if state == "jerk":
        o.append(f'<path d="M150 40 A70 70 0 0 1 176 92" fill="none" stroke="{P["glow"]}" stroke-width="4" stroke-linecap="round" stroke-dasharray="10 7"/>'
                 f'<path d="M164 34 l14 4 l-6 12" fill="none" stroke="{P["glow"]}" stroke-width="4" stroke-linecap="round"/>')
    if state == "loop":
        o.append(f'<path d="M100 100 C140 60 190 70 186 110 C182 150 120 150 112 116 C106 90 140 84 150 104" '
                 f'fill="none" stroke="{P["glow"]}" stroke-width="4" stroke-linecap="round" opacity="0.9"/>')
    return "".join(o)


def portal():
    o = [f'<ellipse cx="100" cy="130" rx="92" ry="122" fill="url(#portal)"/>']
    for i, (rx, ry, w, op) in enumerate(((80, 110, 5, 0.9), (62, 88, 4, 0.8), (44, 64, 3, 0.7), (26, 40, 3, 0.6))):
        o.append(f'<ellipse cx="100" cy="130" rx="{rx}" ry="{ry}" fill="none" stroke="#E6FFFF" stroke-width="{w}" '
                 f'stroke-dasharray="{rx*1.2:.0f} {rx*0.5:.0f}" transform="rotate({i*33} 100 130)" opacity="{op}"/>')
    for x, y in ((30, 40), (176, 70), (20, 210), (180, 220), (100, 8)):
        o.append(f'<circle cx="{x}" cy="{y}" r="3" fill="{P["glow"]}"/>')
    return "".join(o)


def svg(inner, vb="0 0 320 760", w=None, h=None, title="Milo Rift"):
    size = f' width="{w}" height="{h}"' if w else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"{size} role="img" aria-label="{title}">'
            f'<title>{title}</title>{defs()}{inner}</svg>')


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    files = {
        "milo-front.svg": svg(milo_front(), title="Milo Rift, front"),
        "milo-three-quarter.svg": svg(milo_three_quarter(), title="Milo Rift, three-quarter"),
        "milo-side.svg": svg(milo_side(), title="Milo Rift, side"),
        "milo-back.svg": svg(milo_back(), title="Milo Rift, back"),
        "milo-b-loop-worn.svg": svg(milo_front("focused", worn=True), title="Milo B, loop-worn pass"),
        "rift-compass.svg": svg(compass(), "0 0 200 200", title="Rift Compass"),
        "rift-compass-jerk.svg": svg(compass("jerk"), "0 0 200 200", title="Rift Compass, needle jerks back"),
        "rift-compass-loop.svg": svg(compass("loop"), "0 0 200 200", title="Rift Compass, looping route"),
        "rift-portal.svg": svg(portal(), "0 0 200 260", title="Rift portal"),
    }
    for e in EXPR:
        files[f"expr-{e}.svg"] = svg(head(e), "96 14 128 168", title=f"Milo expression: {e}")
    files["expr-worn.svg"] = svg(head("focused", worn=True), "96 14 128 168", title="Milo B expression")
    for name, text in files.items():
        (OUT / name).write_text(text)
    return files


if __name__ == "__main__":
    for n in build():
        print(n)
