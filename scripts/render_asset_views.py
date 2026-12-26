"""Neutral four-view contact renders of one isolated asset in Blender 4.5.

blender -b --factory-startup --disable-autoexec --python-exit-code 1 \
  --python render_asset_views.py -- asset.glb --out review --front=-Y

Use trusted local assets. Takes a static snapshot of the current pose and
viewport modifiers in the active view layer. The source file is never saved.
"""
import argparse
import math
import sys
from pathlib import Path

import bpy
import numpy as np
from mathutils import Matrix, Vector


FRONTS = {"+X": (1, 0, 0), "-X": (-1, 0, 0), "+Y": (0, 1, 0), "-Y": (0, -1, 0)}
UP = Vector((0, 0, 1))


def arguments():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("asset", type=Path)
    parser.add_argument("--out", type=Path, required=True, help="Fresh or empty directory")
    parser.add_argument("--size", type=int, default=640, help="Side in pixels, 64 to 8192")
    parser.add_argument("--samples", type=int, default=16, help="Cycles samples per pixel")
    parser.add_argument("--front", choices=FRONTS, default="-Y",
                        help="World axis pointing toward the front camera, e.g. --front=-Y")
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    for i, arg in enumerate(argv[:-1]):
        if arg == "--front" and argv[i + 1] in FRONTS:
            argv[i:i + 2] = ["--front=" + argv[i + 1]]
    args = parser.parse_args(argv)
    args.asset = args.asset.resolve(strict=True)
    args.out = args.out.resolve()
    if not 64 <= args.size <= 8192 or args.samples < 1:
        parser.error("Use --size 64..8192 and --samples >= 1")
    if args.out.exists() and (not args.out.is_dir() or any(args.out.iterdir())):
        parser.error("Choose a new or empty --out directory to preserve existing files")
    return args


def load_asset(path):
    suffix = path.suffix.lower()
    if suffix == ".blend":
        result = bpy.ops.wm.open_mainfile(filepath=str(path), load_ui=False, use_scripts=False)
    else:
        bpy.ops.wm.read_factory_settings(use_empty=True)
        if suffix in {".glb", ".gltf"}:
            result = bpy.ops.import_scene.gltf(filepath=str(path), import_pack_images=False)
        elif suffix == ".fbx":
            result = bpy.ops.import_scene.fbx(filepath=str(path), use_image_search=False)
        else:
            raise ValueError("Supported formats: .blend, .gltf, .glb, .fbx")
    if "FINISHED" not in result:
        raise RuntimeError(f"Import failed for {path}")


def renderable_objects(collection):
    """The viewport dependency graph also includes render-disabled collections."""
    if not collection.hide_render:
        yield from collection.objects
        for child in collection.children:
            yield from renderable_objects(child)


def snapshot():
    """Keep posed surfaces and material overrides, discarding source scene settings."""
    graph = bpy.context.evaluated_depsgraph_get()
    visible = set(renderable_objects(bpy.context.scene.collection))
    items, points = [], []
    for inst in graph.object_instances:
        obj = inst.object
        if obj.type not in {"MESH", "SURFACE", "CURVE", "FONT", "META"}:
            continue
        source = inst.parent or obj
        if not inst.show_self or obj.hide_render or source.hide_render or source.original not in visible:
            continue
        # A converted text/curve can also appear as its own generated mesh.
        if (inst.parent and obj.type == "MESH" and obj.original == inst.parent.original
                and obj.original.type != "MESH"):
            continue
        mesh = bpy.data.meshes.new_from_object(obj, depsgraph=graph)
        if not mesh.polygons:
            continue
        for index, slot in enumerate(obj.material_slots):
            if slot.link == "OBJECT" and index < len(mesh.materials):
                mesh.materials[index] = slot.material
        world = inst.matrix_world.copy()
        coords = np.empty(len(mesh.vertices) * 3, dtype=np.float32)
        mesh.vertices.foreach_get("co", coords)
        transformed = coords.reshape(-1, 3) @ np.asarray(world.to_3x3()).T
        points.append(transformed + world.translation[:])
        items.append((mesh, world, obj.color[:]))
    if not items:
        raise ValueError("No visible surfaces found in active view layer")
    points = np.concatenate(points)
    low, high = points.min(axis=0), points.max(axis=0)
    span = (high - low).max()
    if not math.isfinite(span) or span <= 0:
        raise ValueError("Empty or invalid geometry bounds")
    center, scale = (high + low) / 2, 2 / span
    transform = Matrix.Scale(scale, 4) @ Matrix.Translation(Vector(-center))
    return items, transform, (points - center) * scale


def add_object(scene, data):
    obj = bpy.data.objects.new(data.name, data)
    scene.collection.objects.link(obj)
    return obj


def studio(args, items, transform):
    scene = bpy.data.scenes.new("Asset review")
    bpy.context.window.scene = scene
    for mesh, world, color in items:
        model = add_object(scene, mesh)
        model.matrix_world = transform @ world
        model.color = color
    scene.world = bpy.data.worlds.new("Studio")
    scene.world.color = (0.35, 0.35, 0.35)
    scene.render.engine = "CYCLES"
    scene.cycles.samples = args.samples
    scene.cycles.use_denoising = True
    scene.render.resolution_x = scene.render.resolution_y = args.size
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.use_compositing = scene.render.use_sequencer = False
    scene.camera = add_object(scene, bpy.data.cameras.new("Orthographic"))
    scene.camera.data.type = "ORTHO"
    return scene


def rig(scene, bottom):
    """A seamless sweep, large key, soft fill and rim rotating with the camera."""
    pivot = bpy.data.objects.new("Rig", None)
    scene.collection.objects.link(pivot)
    profile = [(-6, 0)]
    for i in range(25):
        angle = math.pi * i / 48
        profile.append((1.8 + math.sin(angle), 1 - math.cos(angle)))
    profile.append((2.8, 7))
    mesh = bpy.data.meshes.new("Sweep")
    vertices = [(x, y, z + bottom - 0.002) for y, z in profile for x in (-8, 8)]
    quads = [(i, i + 1, i + 3, i + 2) for i in range(0, len(vertices) - 2, 2)]
    mesh.from_pydata(vertices, [], quads)
    for face in mesh.polygons:
        face.use_smooth = True
    mat = bpy.data.materials.new("Slate")
    mat.diffuse_color = (0.14, 0.15, 0.17, 1)
    mesh.materials.append(mat)
    add_object(scene, mesh).parent = pivot
    for name, location, power, size in [
        ("Key", (-3, -3, 4), 520, 3.5),
        ("Fill", (3, -2, 1.5), 130, 3),
        ("Rim", (1, 1.7, 3), 300, 2),
    ]:
        light = add_object(scene, bpy.data.lights.new(name, "AREA"))
        light.parent = pivot
        light.location = location
        light.rotation_euler = (-light.location).to_track_quat("-Z", "Y").to_euler()
        light.data.energy, light.data.size = power, size
    return pivot


def cameras(points, front):
    right = UP.cross(front)
    directions = {"front": front, "rear": -front, "side": right,
                  "three-quarter": front + right * 0.8 + UP * 0.45}
    frames, width = {}, 0
    for name, direction in directions.items():
        basis = direction.to_track_quat("Z", "Y").to_matrix()
        projected = points @ np.asarray(basis)
        low, high = projected.min(axis=0), projected.max(axis=0)
        width = max(width, *(high - low)[:2])
        target = basis @ Vector((low + high) / 2)
        pose = basis.to_4x4()
        pose.translation = target + 8 * direction.normalized()
        frames[name] = pose, math.atan2(direction.x, -direction.y)
    return frames, width * 1.18


def main():
    if not bpy.app.background:
        raise RuntimeError("Use a separate Blender --background process")
    args = arguments()
    load_asset(args.asset)
    items, transform, points = snapshot()
    scene = studio(args, items, transform)
    lights = rig(scene, float(points[:, 2].min()))
    frames, width = cameras(points, Vector(FRONTS[args.front]))
    scene.camera.data.ortho_scale = width
    args.out.mkdir(parents=True, exist_ok=True)
    for name, (pose, yaw) in frames.items():
        scene.camera.matrix_world = pose
        lights.rotation_euler.z = yaw
        scene.render.filepath = str(args.out / (name + ".png"))
        if "FINISHED" not in bpy.ops.render.render(write_still=True, scene=scene.name):
            raise RuntimeError(f"Render failed for {name}")
    print(f"Rendered {len(frames)} views in {args.out}")


if __name__ == "__main__":
    main()
