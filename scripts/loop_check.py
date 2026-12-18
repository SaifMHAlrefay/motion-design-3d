#!/usr/bin/env python3
"""Seamless-loop check: for each animated object, compare its transform at frame_start with
frame_end + 1 (the frame that would follow the last). Reports objects that pop at the seam.

In Blender:  ns = {}; exec(open(PATH).read(), ns); print(ns["loop_check"](tol=1e-3))
Check:       python loop_check.py --selftest
"""
import math
import sys

try:
    import bpy
except ImportError:
    bpy = None


def matrices_close(a, b, tol=1e-3):
    return all(abs(x - y) <= tol for ra, rb in zip(a, b) for x, y in zip(ra, rb))


def loop_check(tol=1e-3, start=None, end=None):
    if bpy is None:
        raise RuntimeError("run inside Blender")
    sc = bpy.context.scene
    s = start or sc.frame_start
    e = end or sc.frame_end
    animated = [o for o in sc.objects if o.animation_data and o.animation_data.action]
    keep = sc.frame_current
    sc.frame_set(s)
    first = {o.name: [list(r) for r in o.matrix_world] for o in animated}
    sc.frame_set(e + 1)
    bad = [o.name for o in animated if not matrices_close(first[o.name], [list(r) for r in o.matrix_world], tol)]
    sc.frame_set(keep)
    return {"checked": len(animated), "pops_at_seam": bad, "seamless": not bad, "range": [s, e]}


def selftest():
    I = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
    assert matrices_close(I, I) and not matrices_close(I, [[1, 0, 0, 0.1]] + I[1:])
    if bpy is None:
        print("selftest ok (pure checks; Blender checks skipped)")
        return
    bpy.ops.wm.read_factory_settings(use_empty=False)
    sc = bpy.context.scene
    sc.frame_start, sc.frame_end = 1, 60
    cube = bpy.data.objects["Cube"]
    cube.rotation_euler.z = 0; cube.keyframe_insert("rotation_euler", index=2, frame=1)
    cube.rotation_euler.z = 2 * math.pi; cube.keyframe_insert("rotation_euler", index=2, frame=61)
    assert loop_check()["seamless"]
    sc.frame_end = 50
    assert not loop_check()["seamless"]
    print("selftest ok: 360 deg over frames 1-61 rendered as 1-60 loops; wrong end frame flagged — blender ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
