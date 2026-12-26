"""Inspect a single prepared asset in a fresh Blender 4.5+ background process.

blender -b --factory-startup --disable-autoexec --python-exit-code 1 \
  --python validate_asset.py -- asset.glb --out checks.json [--require-uv]

Scope: visible, render-enabled surfaces in the active view layer. Evaluate
viewport modifiers and count each instance at the saved frame. Split LOD
variants to measure each budget independently. Bounds and object origins use
world XYZ in meters. Unitless scenes assume one meter per Blender unit.
"""
import argparse
import json
from pathlib import Path
import sys

import bpy
import numpy as np


def arguments():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="BLEND, GLB, glTF, or FBX")
    parser.add_argument("--out", required=True, type=Path, help="New JSON report")
    for budget in ("tris", "materials", "texture-size"):
        parser.add_argument("--max-" + budget, type=int)
    parser.add_argument("--require-uv", action="store_true", help="Require a usable active UV layer per mesh")
    parser.add_argument("--require-rig", action="store_true", help="Require a mesh with deform-bone weights")
    parser.add_argument("--expect-height-m", type=float, help="Expected world Z extent in meters at the saved pose")
    parser.add_argument("--height-tolerance-m", type=float, help="Absolute tolerance in meters (default 1%% of expected height)")
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
    for key, value in vars(args).items():
        if key.startswith("max_") and value is not None and value < 0:
            parser.error("Budgets must be nonnegative.")
    if args.expect_height_m is not None:
        if not np.isfinite(args.expect_height_m) or args.expect_height_m <= 0:
            parser.error("--expect-height-m must be positive and finite.")
        if args.height_tolerance_m is None:
            args.height_tolerance_m = args.expect_height_m * 0.01
        elif not np.isfinite(args.height_tolerance_m) or args.height_tolerance_m < 0:
            parser.error("--height-tolerance-m must be nonnegative and finite.")
    elif args.height_tolerance_m is not None:
        parser.error("--height-tolerance-m requires --expect-height-m.")
    if args.out.suffix.lower() != ".json" or args.out.exists():
        parser.error("--out must be a new .json file.")
    return args


def open_asset(path):
    if not path.is_file():
        raise FileNotFoundError(path)
    ext = path.suffix.lower()
    if ext == ".blend":
        result = bpy.ops.wm.open_mainfile(filepath=str(path), load_ui=False, use_scripts=False)
    else:
        bpy.ops.wm.read_factory_settings(use_empty=True)
        if ext in {".gltf", ".glb"}:
            result = bpy.ops.import_scene.gltf(filepath=str(path), import_pack_images=False)
        elif ext == ".fbx":
            result = bpy.ops.import_scene.fbx(filepath=str(path), use_image_search=False)
        else:
            raise ValueError(f"Unsupported asset extension {ext}")
    if "FINISHED" not in result:
        raise RuntimeError(f"Import failed: {result}")
    bpy.context.view_layer.update()


def columns(collection, attribute, width=1, dtype=np.float32):
    data = np.empty(len(collection) * width, dtype=dtype)
    collection.foreach_get(attribute, data)
    return data.reshape(-1, width)


def bounds(low, high):
    return dict(min=low.tolist(), max=high.tolist(), size=(high - low).tolist())


def collapsed_uv_count(triangles, values, areas):
    # UVs live on face corners. A nonempty bounding box can still be a line,
    # or span several islands each collapsed to a different point.
    corners = columns(triangles, "loops", 3, np.int32)
    a, b, c = values.astype(np.float64)[corners.T]
    b -= a
    c -= a
    left, right = b[:, 0] * c[:, 1], b[:, 1] * c[:, 0]
    # Relative to the terms, so a tiny valid or mirrored island still counts.
    tolerance = 2 * np.finfo(np.float32).eps * (np.abs(left) + np.abs(right))
    return int(np.count_nonzero((areas[:, 0] > 0) & (np.abs(left - right) <= tolerance)))


def rig_check(obj, mesh, report):
    bindings = []
    for mod in obj.modifiers:
        if mod.type != "ARMATURE" or not mod.show_viewport or not mod.show_render:
            continue
        rig = mod.object
        if not rig or rig.type != "ARMATURE" or not rig.data.bones:
            report["errors"].append(f"{obj.name}: {mod.name} has no valid armature")
            continue
        deform = {bone.name for bone in rig.data.bones if bone.use_deform}
        indices = {group.index for group in obj.vertex_groups if group.name in deform}
        weighted = 0
        if mod.use_vertex_groups and indices:
            weighted = sum(any(g.group in indices and g.weight > 0 for g in v.groups)
                           for v in mesh.vertices)
        if weighted != len(mesh.vertices):
            report["warnings"].append(f"{obj.name}: {len(mesh.vertices) - weighted} vertices "
                                      f"without positive deform weights for {rig.name}")
        bindings.append(dict(armature=rig.name, bones=len(rig.data.bones), weighted_vertices=weighted))
    return bindings


def inspect_mesh(instance, mesh, materials, args, report):
    errors, warnings = report["errors"], report["warnings"]
    obj = instance.object
    name = obj.name_full
    if instance.parent:
        name = f"{instance.parent.name_full}/{name}"
    matrix = np.asarray(instance.matrix_world, dtype=np.float64)
    origin = box = None
    if not np.isfinite(matrix).all():
        errors.append(f"{name}: non-finite transform")
    else:
        origin = (matrix[:3, 3] * report["meters_per_unit"]).tolist()
        det = np.linalg.det(matrix[:3, :3])
        if det <= 0:
            errors.append(f"{name}: singular or mirrored world transform (determinant {det:.4g})")
        elif not np.allclose(obj.scale, 1, atol=1e-4):
            warnings.append(f"{name}: unapplied local scale {tuple(obj.scale)}")

    mesh.calc_loop_triangles()
    if not mesh.loop_triangles:
        errors.append(f"{name}: no evaluated triangles")
    coords = columns(mesh.vertices, "co", 3)
    if not np.isfinite(coords).all():
        errors.append(f"{name}: non-finite vertex coordinates")
    elif origin is not None and len(coords):
        world = (coords @ matrix[:3, :3].T + matrix[:3, 3]) * report["meters_per_unit"]
        box = bounds(world.min(axis=0), world.max(axis=0))
    areas = columns(mesh.loop_triangles, "area")
    degenerate = int((areas == 0).sum())
    if degenerate:
        warnings.append(f"{name}: {degenerate} zero-area triangles")

    uv = mesh.uv_layers.active
    checked, collapsed = 0, None
    if uv and len(uv.uv):
        values = columns(uv.uv, "vector", 2)
        if not np.isfinite(values).all():
            errors.append(f"{name}: non-finite UV coordinates")
        elif len(areas):
            checked = int(np.count_nonzero(areas > 0))
            collapsed = collapsed_uv_count(mesh.loop_triangles, values, areas)
            if collapsed and collapsed == checked:
                (errors if args.require_uv else warnings).append(f"{name}: collapsed UV layer {uv.name}")
            elif collapsed:
                warnings.append(f"{name}: {collapsed} of {checked} triangles have collapsed UVs on {uv.name}")
    else:
        (errors if args.require_uv else warnings).append(f"{name}: no active UV layer")

    used = []
    if not obj.material_slots:
        warnings.append(f"{name}: no assigned materials")
    else:
        slots = columns(mesh.polygons, "material_index", dtype=np.int32)
        for index in np.unique(slots).tolist():
            if index >= len(obj.material_slots) or not obj.material_slots[index].material:
                errors.append(f"{name}: faces use empty or invalid material slot {index}")
            else:
                mat = obj.material_slots[index].material
                materials.add(mat)
                used.append(mat.name_full)
    report["meshes"].append(dict(name=name, vertices=len(mesh.vertices), triangles=len(areas),
                                 origin_m=origin, bounds_m=box,
                                 uv_checked_tris=checked, uv_collapsed_tris=collapsed,
                                 materials=used, uv_layers=list(mesh.uv_layers.keys()),
                                 bindings=rig_check(obj, mesh, report)))


def inspect_textures(materials, report):
    seen, images = set(), set()
    trees = [mat.node_tree for mat in materials if mat.use_nodes]
    while trees:
        tree = trees.pop()
        if not tree or tree in seen:
            continue
        seen.add(tree)
        for node in tree.nodes:
            if node.type == "GROUP":
                trees.append(node.node_tree)
            elif node.type in {"TEX_IMAGE", "TEX_ENVIRONMENT"}:
                if node.image:
                    images.add(node.image)
                elif any(socket.is_linked for socket in node.outputs):
                    report["errors"].append(f"{tree.name}/{node.name}: missing image assignment")
    for image in sorted(images, key=lambda img: img.name_full):
        packed = bool(image.packed_file)
        if image.source == "FILE" and not packed:
            path = bpy.path.abspath(image.filepath, library=image.library)
            if not Path(path).is_file():
                report["errors"].append(f"{image.name}: missing texture {path}")
        elif image.source not in {"FILE", "GENERATED"}:
            report["warnings"].append(f"{image.name}: verify {image.source} texture dependencies manually")
        size = list(image.size)
        if min(size) <= 0:
            report["errors"].append(f"{image.name}: texture has no readable pixels")
        report["textures"].append(dict(name=image.name_full, size=size, packed=packed,
                                       color_space=image.colorspace_settings.name))


def renderable_objects(collection):
    if not collection.hide_render:
        yield from collection.objects
        for child in collection.children:
            yield from renderable_objects(child)


def inspect(args, report):
    units = bpy.context.scene.unit_settings
    report["meters_per_unit"] = units.scale_length if units.system != "NONE" else 1.0
    report["bounds_m"] = None
    graph = bpy.context.evaluated_depsgraph_get()
    visible = set(renderable_objects(bpy.context.scene.collection))
    materials = set()
    for instance in graph.object_instances:
        obj = instance.object
        if obj.type not in {"MESH", "SURFACE", "CURVE", "FONT", "META"}:
            continue
        if not instance.show_self or obj.hide_render or (instance.parent and instance.parent.hide_render):
            continue
        if (instance.parent or obj).original not in visible:
            continue
        # Blender may expose a font and its own tessellated mesh separately.
        if (instance.parent and obj.type == "MESH" and obj.original.type != "MESH"
                and obj.original == instance.parent.original):
            continue
        mesh = obj.to_mesh(preserve_all_data_layers=True, depsgraph=graph)
        try:
            inspect_mesh(instance, mesh, materials, args, report)
        finally:
            obj.to_mesh_clear()
    meshes = report["meshes"]
    if not meshes:
        report["errors"].append("No visible render-enabled mesh objects in the active view layer")
    elif all(m["bounds_m"] for m in meshes):
        low = np.min([m["bounds_m"]["min"] for m in meshes], axis=0)
        high = np.max([m["bounds_m"]["max"] for m in meshes], axis=0)
        report["bounds_m"] = bounds(low, high)
        height = report["bounds_m"]["size"][2]
        if args.expect_height_m is not None and abs(height - args.expect_height_m) > args.height_tolerance_m:
            report["errors"].append(f"World height {height:.7g} m differs from expected "
                                    f"{args.expect_height_m:.7g} +/- {args.height_tolerance_m:.7g} m")
    if args.require_rig and not any(b["weighted_vertices"] for m in meshes for b in m["bindings"]):
        report["errors"].append("No armature modifier with positive deform-bone weights")
    inspect_textures(materials, report)
    totals = dict(tris=sum(m["triangles"] for m in meshes), materials=len(materials),
                  texture_size=max((max(t["size"]) for t in report["textures"]), default=0))
    report["totals"] = totals
    for key, value in totals.items():
        limit = getattr(args, "max_" + key)
        if limit is not None and value > limit:
            report["errors"].append(f"{key}: {value} exceeds budget {limit}")


def main():
    if not bpy.app.background:
        raise RuntimeError("Run in a fresh background process (-b) to protect open scenes")
    args = arguments()
    src = args.input.resolve()
    report = dict(source=str(src), blender=bpy.app.version_string, meshes=[], textures=[],
                  errors=[], warnings=[])
    report["checks"] = {k: v for k, v in vars(args).items() if k not in {"input", "out"}}
    try:
        open_asset(src)
        inspect(args, report)
    except Exception as exc:
        report["errors"].append(f"{type(exc).__name__}: {exc}")
    report["ok"] = not report["errors"]
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("x", encoding="utf-8") as handle:
        json.dump(report, handle, indent=2, allow_nan=False)
    print(f"{args.out}: {len(report['errors'])} errors, {len(report['warnings'])} warnings")
    if not report["ok"]:
        raise RuntimeError("; ".join(report["errors"][:3]))


if __name__ == "__main__":
    main()
