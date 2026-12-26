"""Offline pixel sprite baker for original, code-authored art. Python 3.10+, stdlib.

Import Pose and bake from a project's art recipe. See references/pixel-rig.md.
The orthographic camera sees +X right, +Y down, and positive Z nearer.
Coordinates are in pixels. The first pixel center is (0, 0).
"""

import base64
import json
import math
from pathlib import Path
import struct
import zlib


# A tolerance far below a pixel prevents sin(pi) residue from flipping depth
# ties or moving a half-pixel joint to the wrong side of the grid.
_EPS = 1e-9


def _snap(value):
    return math.floor(value + .5 + _EPS)


def _rotation(angles):
    x, y, z = map(math.radians, angles)
    a, b, c = math.cos(x), math.cos(y), math.cos(z)
    u, v, w = math.sin(x), math.sin(y), math.sin(z)
    # Local X tilt, then Y turn, then Z roll. Matrix multiplies a column vector.
    return ((b*c, c*v*u-w*a, c*v*a+w*u),
            (b*w, w*v*u+c*a, w*v*a-c*u),
            (-v, b*u, b*a))


def _apply(matrix, point):
    x, y, z = point
    return tuple(a*x + b*y + c*z for a, b, c in matrix)


class Pose:
    """A hierarchy of joints with multiple independently drawn pixel layers."""

    def __init__(self):
        self._joints = {}
        self._layers = []

    def joint(self, name, parent=None, offset=(0, 0, 0), angles=(0, 0, 0)):
        """Add parent before child. Offsets follow the parent's continuous transform."""
        if not isinstance(name, str) or not name or name in self._joints:
            raise ValueError(f"Empty or duplicate joint name: {name!r}")
        if len(offset) != 3 or len(angles) != 3 or not all(map(math.isfinite, (*offset, *angles))):
            raise ValueError(f"{name}: expected finite XYZ offset and angles")
        rotation = _rotation(angles)
        pos = tuple(offset)
        if parent is not None:
            base, basis = self._joints[parent]
            pos = tuple(a + b for a, b in zip(base, _apply(basis, offset)))
            cols = [_apply(basis, column) for column in zip(*rotation)]
            rotation = tuple(zip(*cols))
        self._joints[name] = (pos, rotation)

    def point(self, name):
        """Unrounded XYZ of a joint relative to the pose origin."""
        return self._joints[name][0]

    def paint(self, joint_name, rows, pivot=(0, 0)):
        """Attach an XY drawing at its pivot. Dots are transparent, later layers win ties."""
        if joint_name not in self._joints:
            raise KeyError(joint_name)
        rows = (rows,) if isinstance(rows, str) else tuple(rows)
        if not rows or not rows[0] or any(not isinstance(r, str) or len(r) != len(rows[0]) for r in rows):
            raise ValueError(f"{joint_name}: expected a rectangular grid of characters")
        if len(pivot) != 2 or not all(map(math.isfinite, pivot)):
            raise ValueError(f"{joint_name}: expected a finite XY pivot")
        self._layers.append((joint_name, rows, tuple(pivot)))

    def _draw(self, colors, size, origin):
        width, height = size
        pixels, depth = bytearray(4*width*height), [-math.inf] * (width*height)
        anchors = {name: [_snap(x) + origin[0], _snap(y) + origin[1], z]
                   for name, ((x, y, z), _) in self._joints.items()}
        for name, rows, (px, py) in self._layers:
            missing = set("".join(rows)).difference(colors, ".")
            if missing:
                raise ValueError(f"{name}: missing palette symbols {sorted(missing)}")
            (a, b, _), (c, d, _), (e, f, _) = self._joints[name][1]
            ox, oy, oz = anchors[name]
            det = a*d - b*c
            if abs(det) < 1e-7:
                raise ValueError(f"{name}: edge-on drawing. Use a profile view or change the pose.")
            # Inverse sampling fills rotated parts without holes. Depth varies across each plane.
            corners = [(a*x+b*y, c*x+d*y)
                       for x in (-px-.5, len(rows[0])-px-.5)
                       for y in (-py-.5, len(rows)-py-.5)]
            xs, ys = zip(*corners)
            for dy in range(math.ceil(min(ys)-_EPS), math.floor(max(ys)+_EPS)+1):
                for dx in range(math.ceil(min(xs)-_EPS), math.floor(max(xs)+_EPS)+1):
                    u, v = (d*dx-b*dy)/det, (a*dy-c*dx)/det
                    col, row = _snap(u+px), _snap(v+py)
                    if not (0 <= row < len(rows) and 0 <= col < len(rows[0])):
                        continue
                    symbol = rows[row][col]
                    if symbol == ".":
                        continue
                    x, y = ox + dx, oy + dy
                    if not (0 <= x < width and 0 <= y < height):
                        raise ValueError(f"{name}: clipped pixel at {(x,y)}. Enlarge the cell or move its origin.")
                    index = y*width+x
                    z = oz + e*u + f*v
                    if z >= depth[index] - _EPS:
                        pixels[4*index:4*index+4] = colors[symbol]
                        depth[index] = z
        if not any(pixels[3::4]):
            raise ValueError("No visible pixels")
        return pixels, anchors


def _png(w, h, data):
    def chunk(tag, body):
        return (struct.pack(">I", len(body)) + tag + body +
                struct.pack(">I", zlib.crc32(tag + body)))

    header = struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0)
    scanlines = b"".join(b"\x00" + data[i:i+4*w] for i in range(0, len(data), 4*w))
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header)
            + chunk(b"IDAT", zlib.compress(scanlines)) + chunk(b"IEND", b""))


def bake(out, palette, frames, *, size, origin, columns=8, tick_rate=60, preview=False):
    """Write atlas.png, atlas.json and optionally preview.html. Frames are (ticks, Pose) pairs."""
    frames = list(frames)
    w, h = size
    if not frames or any(type(n) is not int or n <= 0 for n in (w, h, columns, tick_rate)):
        raise ValueError("Supply poses, positive integer dimensions, columns and tick rate")
    if len(origin) != 2 or any(type(n) is not int for n in origin):
        raise ValueError("Use an integer XY origin")
    origin = list(origin)
    colors = {}
    for symbol, rgb in palette.items():
        if (not isinstance(symbol, str) or len(symbol) != 1 or symbol == "."
                or not isinstance(rgb, str) or len(rgb) != 7 or not rgb.startswith("#")
                or any(c not in "0123456789abcdefABCDEF" for c in rgb[1:])):
            raise ValueError(f"Expected one character and #RRGGBB, got {symbol!r}, {rgb!r}")
        colors[symbol] = bytes.fromhex(rgb[1:]) + b"\xff"
    columns = min(columns, len(frames))
    width = (w+2) * columns
    height = (h+2) * math.ceil(len(frames)/columns)
    sheet = bytearray(4*width*height)
    timeline, start = [], 0
    for i, frame in enumerate(frames):
        if not isinstance(frame, (tuple, list)) or len(frame) != 2 or not isinstance(frame[1], Pose):
            raise ValueError(f"Frame {i}: expected a (duration, Pose) pair")
        ticks, pose = frame
        if type(ticks) is not int or ticks <= 0:
            raise ValueError(f"Frame {i}: duration must be a positive integer tick count")
        try:
            cell, anchors = pose._draw(colors, size, origin)
        except ValueError as error:
            raise ValueError(f"Frame {i}: {error}") from error
        left, top = 1 + (i % columns)*(w+2), 1 + (i // columns)*(h+2)
        for y in range(h):
            index = 4*((top+y)*width + left)
            sheet[index:index+4*w] = cell[4*y*w:4*(y+1)*w]
        timeline.append(dict(start_tick=start, duration_ticks=ticks,
                             rect=[left, top, w, h], joints=anchors))
        start += ticks
    meta = dict(image="atlas.png", tick_rate=tick_rate, duration_ticks=start, origin=origin,
                frames=timeline)
    png = _png(width, height, sheet)
    metadata = json.dumps(meta, indent=2, allow_nan=False) + "\n"
    if preview:
        template = Path(__file__).resolve().parents[1] / "assets" / "rig_preview.html"
        html = template.read_text(encoding="utf8").replace("__SPRITE_PNG__", base64.b64encode(png).decode("ascii"))
        html = html.replace("__SPRITE_DATA__", metadata.replace("<", "\\u003c"))
    out = Path(out)
    out.mkdir(parents=True, exist_ok=False)
    (out / "atlas.png").write_bytes(png)
    (out / "atlas.json").write_text(metadata, encoding="utf8")
    if preview:
        (out / "preview.html").write_text(html, encoding="utf8")
    return meta
