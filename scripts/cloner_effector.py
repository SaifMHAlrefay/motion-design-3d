#!/usr/bin/env python3
"""Cloner + effector (MoGraph-style) in Geometry Nodes: a grid of instances whose scale grows with
proximity to an effector empty (smooth falloff). Animate the empty for waves and reveals.

In Blender:  ns = {}; exec(open(PATH).read(), ns)
             ns["cloner_effector"]("Cube_small", count=20, spacing=0.5, radius=2.5, min_scale=0.1, max_scale=1.0)
Creates object "Cloner" (GN modifier) and empty "Effector". Check: python cloner_effector.py --selftest
"""
import sys

try:
    import bpy
except ImportError:
    bpy = None


def falloff(dist, radius, lo, hi):
    """Smoothstep falloff: hi at the effector, lo beyond radius."""
    t = max(0.0, min(1.0, 1 - dist / radius))
    t = t * t * (3 - 2 * t)
    return lo + (hi - lo) * t


def _s(node, name, out=False):
    for s in (node.outputs if out else node.inputs):
        if s.name == name and s.enabled:
            return s
    raise KeyError(name)


def _group(name="GN_ClonerEffector"):
    ng = bpy.data.node_groups.get(name)
    if ng:
        return ng
    ng = bpy.data.node_groups.new(name, "GeometryNodeTree")
    I = ng.interface
    I.new_socket("Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
    I.new_socket("Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    for nm, tp, dv in (("Instance", "NodeSocketObject", None), ("Effector", "NodeSocketObject", None),
                       ("Count", "NodeSocketInt", 10), ("Spacing", "NodeSocketFloat", 0.5),
                       ("Radius", "NodeSocketFloat", 2.0), ("Min Scale", "NodeSocketFloat", 0.1),
                       ("Max Scale", "NodeSocketFloat", 1.0)):
        s = I.new_socket(nm, in_out="INPUT", socket_type=tp)
        if dv is not None:
            s.default_value = dv
    N, L = ng.nodes, ng.links
    gi, go = N.new("NodeGroupInput"), N.new("NodeGroupOutput")
    grid = N.new("GeometryNodeMeshGrid")
    size = N.new("ShaderNodeMath"); size.operation = "MULTIPLY"
    m2p = N.new("GeometryNodeMeshToPoints")
    inst = N.new("GeometryNodeInstanceOnPoints")
    oi_i = N.new("GeometryNodeObjectInfo"); _s(oi_i, "As Instance").default_value = True
    oi_e = N.new("GeometryNodeObjectInfo"); oi_e.transform_space = "RELATIVE"
    pos = N.new("GeometryNodeInputPosition")
    dist = N.new("ShaderNodeVectorMath"); dist.operation = "DISTANCE"
    mr = N.new("ShaderNodeMapRange"); mr.interpolation_type = "SMOOTHSTEP"
    L.new(gi.outputs["Count"], _s(grid, "Vertices X")); L.new(gi.outputs["Count"], _s(grid, "Vertices Y"))
    L.new(gi.outputs["Count"], size.inputs[0]); L.new(gi.outputs["Spacing"], size.inputs[1])
    L.new(size.outputs[0], _s(grid, "Size X")); L.new(size.outputs[0], _s(grid, "Size Y"))
    L.new(_s(grid, "Mesh", True), _s(m2p, "Mesh"))
    L.new(_s(m2p, "Points", True), _s(inst, "Points"))
    L.new(gi.outputs["Instance"], _s(oi_i, "Object")); L.new(_s(oi_i, "Geometry", True), _s(inst, "Instance"))
    L.new(gi.outputs["Effector"], _s(oi_e, "Object"))
    L.new(_s(pos, "Position", True), dist.inputs[0]); L.new(_s(oi_e, "Location", True), dist.inputs[1])
    L.new(dist.outputs["Value"], _s(mr, "Value"))
    mr.inputs["From Min"].default_value = 0.0
    L.new(gi.outputs["Radius"], mr.inputs["From Max"])
    L.new(gi.outputs["Max Scale"], mr.inputs["To Min"])
    L.new(gi.outputs["Min Scale"], mr.inputs["To Max"])
    L.new(_s(mr, "Result", True), _s(inst, "Scale"))
    L.new(_s(inst, "Instances", True), go.inputs["Geometry"])
    return ng


def cloner_effector(instance, count=10, spacing=0.5, radius=2.0, min_scale=0.1, max_scale=1.0):
    if bpy is None:
        raise RuntimeError("run inside Blender")
    sc = bpy.context.scene
    host = bpy.data.objects.new("Cloner", bpy.data.meshes.new("Cloner"))
    eff = bpy.data.objects.new("Effector", None)
    eff.empty_display_type, eff.empty_display_size = "SPHERE", radius
    for o in (host, eff):
        sc.collection.objects.link(o)
    mod = host.modifiers.new("GN_Cloner", "NODES")
    ng = _group()
    mod.node_group = ng
    vals = {"Instance": bpy.data.objects[instance], "Effector": eff, "Count": int(count), "Spacing": float(spacing),
            "Radius": float(radius), "Min Scale": float(min_scale), "Max Scale": float(max_scale)}
    for nm, v in vals.items():
        ident = next(i.identifier for i in ng.interface.items_tree
                     if getattr(i, "item_type", "SOCKET") == "SOCKET" and i.in_out == "INPUT" and i.name == nm)
        if bpy.app.version >= (5, 2, 0):
            getattr(mod.properties.inputs, ident).value = v
        else:
            mod[ident] = v
    return {"cloner": host.name, "effector": eff.name, "instances": count * count}


def selftest():
    assert falloff(0, 2, 0.1, 1.0) == 1.0 and falloff(5, 2, 0.1, 1.0) == 0.1
    if bpy is None:
        print("selftest ok (pure checks; Blender checks skipped)")
        return
    bpy.ops.wm.read_factory_settings(use_empty=False)
    bpy.data.objects["Cube"].scale = (0.2, 0.2, 0.2)
    r = cloner_effector("Cube", count=9, spacing=0.5, radius=1.5)
    dg = bpy.context.evaluated_depsgraph_get()
    dg.update()
    scales = [d.matrix_world.to_scale().x for d in dg.object_instances if d.is_instance and d.parent and d.parent.original.name == "Cloner"]
    assert len(scales) == 81 and max(scales) > 4 * min(scales), (len(scales), min(scales), max(scales))
    print(f"selftest ok: 81 clones, scale {min(scales):.3f}..{max(scales):.3f} by effector distance — blender ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
