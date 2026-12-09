# Milo Rift — character design v1

Vector model sheet for Milo, built from the [series guide](../../docs/series-bible.md).

- `build.py` generates every SVG in `svg/` from one shared palette and set of shapes. Run `python3 design/milo/build.py` after changing it.
- `svg/milo-front.svg`, `milo-three-quarter.svg`, `milo-side.svg`, `milo-back.svg`: turnaround.
- `svg/milo-b-loop-worn.svg`: Milo B, the later pass from Episode 2.
- `svg/expr-*.svg`: expression heads.
- `svg/rift-compass*.svg`, `svg/rift-portal.svg`: props and effects.

## Proportions

About 5.5 heads tall. The head is drawn large so the face and goggles read in vertical Shorts framing.

## Palette

| Part | Base | Shadow | Light |
|---|---|---|---|
| Trench coat | `#E3A62B` | `#B47A12` | `#F6C85A` |
| Coat lining | `#5E4416` | | |
| Turtleneck | `#33343F` | `#24252E` | rib `#43465A` |
| Cargo pants | `#3B3E4B` | `#2A2C37` | |
| Gloves | `#26272F` | | `#3A3C48` |
| Boots | `#202128` | sole `#111217` | `#34363F` |
| Hair | `#1B1C2A` | | `#34374F` |
| Blue streak | `#1E9BFF` | | `#7FD3FF` |
| Skin | `#F2C4A0` | `#D79876` | |
| Eyes (iris) | `#6B4423` | | |
| Brass (goggles, compass) | `#C8922A` | `#8E6418` | `#F2CD6B` |
| Rift cyan (cracked lens, compass, portal) | `#3FF0FF` | `#0A7C8C` | core `#D8FFFF` |
| Line | `#1A1620` | | |

## Continuity rules

- **Silhouette:** spiky dark hair, goggles on top, long mustard coat flaring to the knee, heavy boots. It must read as a solid black shape at Shorts size.
- **Cracked lens:** always Milo's right lens (viewer's left when he faces camera). It glows cyan. The left lens is dark glass.
- **Blue streak:** one lock at the front, falling over his right brow.
- **Coat:** worn open over the ribbed charcoal turtleneck, with a popped collar and rolled cuffs in the lighter mustard.
- **Hands:** dark fingerless gloves; fingers always skin tone.
- **Shading:** cel shading with two tones per material. Key light from the upper left; shadow shapes sit on the right of each form.
- **Line:** one ink colour, `#1A1620`. 3px at full-body scale, 2px for inner detail.
- **Face:** default eyelids sit heavy: tired, not sleepy. Brows do most of the acting; the mouth moves last.
- **Cyan means time.** Keep the compass, the cracked lens and the portal in the same cyan.

## Expressions

| Expression | Use |
|---|---|
| Neutral, "Backrooms again" | Default. Heavy lids, flat mouth. |
| Long sigh | Eyes shut, brows lift, small exhale. |
| Unimpressed glance | Eyes up; nothing else moves. |
| Inspecting a clue | One brow up, eyes open. |
| Reading the compass | Brows down and level. Working, not worried. |
| "That's new" | Pupils shrink, brows jump. Hold one beat, then sigh. |
| Dry smirk | One corner of the mouth up, lids stay heavy. Use rarely. |

## Milo B (Episode 2)

Same design as Milo A. Only wear changes: dust on the coat and boots, a frayed coat hem, deeper eye bags and light stubble.

## Renders (Higgsfield, v1)

Polished renders made with Higgsfield (Seedream 5.5), using the vector turnaround and expression heads as reference images.

- `renders/turnaround-v1.jpg`: front, 3/4, side and back.
- `renders/expressions-v1.jpg`: full-body reference and eight expressions.

The renders came out as a stylized 3D look rather than flat cel shading. Known drift: some expression panels lose the crack in his right lens, and the compass in the "reading the compass" panel is plain brass instead of cyan and gold. Treat the vector sheet as the source of truth for those details.
