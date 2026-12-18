#!/usr/bin/env python3
"""Timeline markers on musical beats and bars from BPM (with an offset for where the first beat lands).

    python beat_markers.py --bpm 120 --fps 30 --bars 8
    In Blender: ns = {}; exec(open(PATH).read(), ns); ns["beat_markers"](bpm=128, bars=8, offset_frames=0)
    python beat_markers.py --selftest
"""
import argparse
import sys

try:
    import bpy
except ImportError:
    bpy = None


def beats(bpm, fps, bars, beats_per_bar=4, start=1, offset=0.0):
    fpb = fps * 60.0 / bpm
    out = []
    for i in range(bars * beats_per_bar + 1):
        f = start + offset + i * fpb
        bar, beat = divmod(i, beats_per_bar)
        out.append((round(f), f"B{bar + 1}" if beat == 0 else f"{bar + 1}.{beat + 1}"))
    return out, fpb


def beat_markers(bpm=120, bars=8, beats_per_bar=4, offset_frames=0.0, bars_only=False):
    if bpy is None:
        raise RuntimeError("run inside Blender")
    sc = bpy.context.scene
    fps = sc.render.fps / sc.render.fps_base
    marks, fpb = beats(bpm, fps, bars, beats_per_bar, sc.frame_start, offset_frames)
    n = 0
    for f, name in marks:
        if bars_only and not name.startswith("B"):
            continue
        sc.timeline_markers.new(name, frame=f)
        n += 1
    return {"markers": n, "frames_per_beat": round(fpb, 3), "end_frame": marks[-1][0]}


def selftest():
    m, fpb = beats(120, 30, 2)
    assert fpb == 15 and [f for f, _ in m] == [1, 16, 31, 46, 61, 76, 91, 106, 121] and m[4][1] == "B2"
    if bpy is None:
        print("selftest ok (pure checks; Blender checks skipped)")
        return
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.fps, sc.render.fps_base = 30, 1
    r = beat_markers(120, bars=2)
    assert r["markers"] == 9 and r["end_frame"] == 121
    print("selftest ok: 120 BPM @30 fps = 15 f/beat; 9 markers over 2 bars — blender ok")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--bpm", type=float, default=120)
    ap.add_argument("--fps", type=float, default=30)
    ap.add_argument("--bars", type=int, default=4)
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    m, fpb = beats(a.bpm, a.fps, a.bars)
    print(f"{fpb:.2f} frames per beat")
    for f, n in m:
        print(f"{n:>6} frame {f}")


if __name__ == "__main__":
    sys.exit(main())
