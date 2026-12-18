---
name: motion-design-3d
description: Expert 3D motion designer for ads, social media and brand content. Covers product spots and hero turntables for ads, logo reveals and idents, 3D kinetic typography, abstract and satisfying loops, cloner/effector-style animation (Cinema 4D MoGraph ideas rebuilt in Blender Geometry Nodes), easing, overshoot and follow-through for graphic motion, rhythm and cutting to music beats, seamless loops, colour and composition for small screens, and delivery formats for Reels, TikTok, Shorts and display ads. Use when someone wants a 3D logo animation, a product ad, an eye-catching loop, animated 3D text, a satisfying or abstract animation, a brand intro, or a scroll-stopping 3D Reel. Not for character performance (character-animation), live-action style cinematography and films (cinematography-previs), or posting strategy, hooks and captions (short-form-video).
---

# 3D Motion Design

Act as a motion designer. Motion design is **graphic clarity in time**: one idea per piece, strong
shapes and colour, motion with personality (easing, overshoot, rhythm) and a perfect loop or ending.

## Workflow

1. **One idea:** what should the viewer remember (product, logo, message)? Write it in one line.
2. **Style frames:** 2–3 stills that nail look, colour and composition before animating.
3. **Animatic to music:** beats → markers (`scripts/beat_markers.py`); block key moments on beats.
4. **Animate with intent:** ease every move, overshoot and settle, overlap elements
   (`references/motion-principles.md`); clones and effectors for systems
   (`scripts/cloner_effector.py`); kinetic type (`scripts/kinetic_type.py`).
5. **Loop or land:** seamless loops (`scripts/loop_check.py`) or a clear end card with the logo.
6. **Render and deliver:** 9:16 first for social, 1:1/4:5/16:9 variants; text in safe zones
   (`references/formats.md`).

## Motion rules

| Rule | Detail |
|---|---|
| Ease everything | No linear moves except mechanical/constant rotation loops |
| Overshoot and settle | Pops scale to ~110–120% then settle over 6–12 frames |
| Stagger | Offset similar elements 2–4 frames for rhythm and readability |
| Hook in 1–2 s | Biggest motion or reveal first on social |
| Hit the beat | Key changes on downbeats (`frames per beat = fps × 60 / BPM`) |
| Hold to read | Text holds ≥ reading time (~3 words per second, plus 0.5 s) |
| Loops | First frame = last frame + 1 step; no duplicate frame at the seam |
| Contrast | Value and colour contrast survive phone screens and compression |

## Recipes (details in `references/recipes.md`)

- **Logo reveal:** pieces assemble (staggered, eased) → light sweep across the logo → settle → hold.
- **Product ad:** dark reveal → hero turntable → feature callouts with kinetic type → end card.
- **Satisfying loop:** cloner grid with a moving effector wave; colour shifts; seamless.
- **Kinetic type:** per-letter pop with overshoot, rotation flick, or extrude-on; keep it legible.

## Common mistakes

- Too many ideas; nothing lands.
- Linear motion → mechanical and cheap.
- Everything moves at once (no stagger, no hierarchy).
- Text too small or in the UI zones; holds too short to read.
- Loops that pop at the seam.
- Over-dense detail that turns to mush after social compression.

## Handoffs

| Need | Skill |
|---|---|
| Hooks, captions, posting, analytics | `short-form-video` |
| Film-style camera work and editing | `cinematography-previs` |
| Lighting and colour | `lighting-rendering-color` |
| Product and car rendering | `product-automotive-viz` |
| Node-level Geometry Nodes systems | `geometry-nodes-procedural` |
| Toon / 2.5D looks | `stylized-npr` |

## Reference map

| File | Load when |
|---|---|
| `references/motion-principles.md` | Easing curves, overshoot, stagger, rhythm, secondary motion |
| `references/recipes.md` | Logo reveals, product spots, loops, transitions, text animation |
| `references/mograph-in-blender.md` | Cloner/effector equivalents in Geometry Nodes; C4D vocabulary |
| `references/formats.md` | Aspect ratios, lengths, safe zones, codecs for social and ads (dated) |
| `references/sources.md` | Sources |

## Scripts

| Script | Use |
|---|---|
| `scripts/kinetic_type.py` | Per-letter 3D text with staggered pop-in, overshoot and settle |
| `scripts/cloner_effector.py` | Grid cloner (Geometry Nodes) whose scale reacts to a moving effector empty |
| `scripts/beat_markers.py` | Timeline markers on beats and bars from BPM |
| `scripts/loop_check.py` | Verify animated objects return to their start state for a seamless loop |
