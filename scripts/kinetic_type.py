#!/usr/bin/env python3
"""Kinetic 3D type: one text object per letter (extruded, bevelled), laid out by measured widths,
each popping in with overshoot and settle, staggered by N frames.

In Blender:  ns = {}; exec(open(PATH).read(), ns)
             ns["kinetic_type"]("LAUNCH DAY", start=1, stagger=3, pop=10, size=1.0, extrude=0.08)
Check:       python kinetic_type.py --selftest
"""
import sys

try:
    import bpy
except ImportError:
    bpy = None


def pop_curve(pop_frames, overshoot=1.18, undershoot=0.96):
    """Key (frame_offset, scale) list for a pop: 0 -> overshoot -> undershoot -> 1."""
    a = max(2, round(pop_frames * 0.55))
    b = max(a + 1, round(pop_frames * 0.8))
    return [(0, 0.0), (a, overshoot), (b, undershoot), (pop_frames, 1.0)]


def kinetic_type(text, start=1, stagger=3, pop=10, size=1.0, extrude=0.06, bevel=0.01, tracking=0.08,
                 font=None, name="KT"):
    if bpy is None:
        raise RuntimeError("run inside Blender")
    sc = bpy.context.scene
    col = bpy.data.collections.new(f"{name}_{text[:12]}")
    sc.collection.children.link(col)
    fnt = bpy.data.fonts.load(font) if font else None
    x, letters = 0.0, []
    for ch in text:
        if ch == " ":
            x += size * 0.35
            continue
        cu = bpy.data.curves.new(f"{name}_{ch}", "FONT")
        cu.body, cu.size, cu.extrude, cu.bevel_depth = ch, size, extrude, bevel
        cu.align_x, cu.align_y = "CENTER", "CENTER"
        if fnt:
            cu.font = fnt
        ob = bpy.data.objects.new(cu.name, cu)
        col.objects.link(ob)
        bpy.context.view_layer.update()
        w = ob.dimensions.x or size * 0.5
        ob.location.x = x + w / 2
        x += w + tracking * size
        letters.append(ob)
    shift = x / 2
    for i, ob in enumerate(letters):
        ob.location.x -= shift
        t0 = start + i * stagger
        for off, s in pop_curve(pop):
            ob.scale = (s, s, s)
            ob.keyframe_insert("scale", frame=t0 + off)
    sc.frame_end = max(sc.frame_end, start + (len(letters) - 1) * stagger + pop + 30)
    return {"collection": col.name, "letters": len(letters), "width_m": round(x, 3),
            "last_settle_frame": start + (len(letters) - 1) * stagger + pop}


def selftest():
    k = pop_curve(10)
    assert k[0] == (0, 0.0) and k[-1] == (10, 1.0) and max(s for _, s in k) > 1.1
    if bpy is None:
        print("selftest ok (pure checks; Blender checks skipped)")
        return
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    r = kinetic_type("GO NOW", start=1, stagger=3, pop=10)
    obs = list(bpy.data.collections[r["collection"]].objects)
    assert r["letters"] == 5 and len(obs) == 5
    sc.frame_set(1 + round(10 * 0.55))
    assert obs[0].scale.x > 1.1 and obs[4].scale.x < 0.5, (obs[0].scale.x, obs[4].scale.x)
    xs = sorted(o.location.x for o in obs)
    assert abs(xs[0] + xs[-1]) < r["width_m"] * 0.2
    print(f"selftest ok: 5 letters, staggered pops with overshoot, centred, settle by frame {r['last_settle_frame']} — blender ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
