# MoGraph ideas in Blender

| Cinema 4D MoGraph | Blender equivalent |
|---|---|
| Cloner (grid/linear/radial) | Geometry Nodes: Mesh Grid/Line/Circle points → Instance on Points |
| Fracture | Separate objects; GN per-piece instances |
| Effector (plain, random, shader) | Field driven by distance to an object, noise texture, or random value → Map Range → scale/rotation/position |
| Falloff (sphere, linear) | Geometry Proximity / distance → Map Range with smoothstep |
| Step effector | Index-based delay (index × offset) on animation, or Repeat zone |
| Text MoGraph | String to Curves (5.1+ font and word outputs) + per-letter instances |
| Tracer | Curve from points over time (simulation zone) |

Animate effectors (empties) rather than every clone; bake heavy systems; use instance attributes to
drive shader colours. `scripts/cloner_effector.py` builds a basic cloner + spherical effector.
