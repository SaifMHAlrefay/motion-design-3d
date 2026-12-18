# 3D Motion Design

**3D logo reveals, product spots, kinetic type, cloner/effector loops, beat-synced timing and seamless loop checks for social and ads.**

A [Claude Agent Skill](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)
(Motion design). Built from current primary sources — standards bodies, official documentation,
peer-reviewed research and recognised practitioners — and checked in December 2026.
Time-sensitive facts are dated inside the files; re-verify anything you rely on.

Scripts tested against Blender 5.2 LTS. Platform specs dated December 2026.

## What's inside

```
motion-design-3d/
├── SKILL.md        # when to use it, method, rules (loaded first)
├── scripts/        # small standard-library Python calculators (run with --help)
└── references/     # detailed reference files, loaded only when needed
```

| File | Contents |
|---|---|
| `references/formats.md` | Formats (checked December 2026 — platforms change; verify before delivery) |
| `references/mograph-in-blender.md` | MoGraph ideas in Blender |
| `references/motion-principles.md` | Motion principles for design |
| `references/recipes.md` | Recipes |
| `references/sources.md` | Sources |

| Script | What it does |
|---|---|
| `scripts/beat_markers.py` | Timeline markers on musical beats and bars from BPM (with an offset for where the first beat lands). |
| `scripts/cloner_effector.py` | Cloner + effector (MoGraph-style) in Geometry Nodes: a grid of instances whose scale grows with |
| `scripts/kinetic_type.py` | Kinetic 3D type: one text object per letter (extruded, bevelled), laid out by measured widths, |
| `scripts/loop_check.py` | Seamless-loop check: for each animated object, compare its transform at frame_start with |

Every script uses only the Python standard library, makes no network calls and has a `--selftest` flag.

## Install

**Claude Code (all projects)**
```bash
git clone https://github.com/SaifMHAlrefay/motion-design-3d ~/.claude/skills/motion-design-3d
```

**Claude Code (one project)**
```bash
git clone https://github.com/SaifMHAlrefay/motion-design-3d .claude/skills/motion-design-3d
```

**Claude.ai / Claude desktop app**: download [`dist/motion-design-3d.skill`](dist/motion-design-3d.skill) (a ready-made
skill package) and upload it under Settings → Capabilities → Skills (the exact menu may change).

## Example prompts

> Animate this text letter by letter with a pop and overshoot.

> Make a grid of cubes that grows around a moving sphere.

> Put markers on every beat of a 128 BPM track.

> Check my loop has no pop at the seam.

## Sources

Every claim traces to `references/sources.md`. Corrections and updates are welcome via issues
or pull requests.

## License

MIT © 2026 Saif Alrefay
