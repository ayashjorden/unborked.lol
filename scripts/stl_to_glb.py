#!/usr/bin/env python3
"""Convert one or more ASCII/binary STL files into a single GLB (glTF 2.0 binary).

Usage:
  stl_to_glb.py <output.glb> <input.stl[:#rrggbb[:z_offset_mm]]> ...
"""

import json
import math
import struct
import sys
from pathlib import Path


def hex_to_rgba(hex_color: str) -> tuple[float, float, float, float]:
    h = hex_color.lstrip("#")
    r = int(h[0:2], 16) / 255.0
    g = int(h[2:4], 16) / 255.0
    b = int(h[4:6], 16) / 255.0
    return (round(r, 3), round(g, 3), round(b, 3), 1.0)


def parse_ascii_stl(
    text: str, z_offset: float
) -> tuple[list[float], list[float], list[float], list[float]]:
    positions: list[float] = []
    normals: list[float] = []
    min_v = [math.inf, math.inf, math.inf]
    max_v = [-math.inf, -math.inf, -math.inf]

    cur_normal = (0.0, 1.0, 0.0)
    verts: list[tuple[float, float, float]] = []

    for raw in text.splitlines():
        line = raw.strip()
        if line.startswith("facet normal "):
            parts = line.split()
            nx, ny, nz = float(parts[2]), float(parts[3]), float(parts[4])
            gnx, gny, gnz = nx, nz, -ny
            length = math.sqrt(gnx * gnx + gny * gny + gnz * gnz) or 1.0
            cur_normal = (gnx / length, gny / length, gnz / length)
            verts = []
        elif line.startswith("vertex "):
            parts = line.split()
            vx, vy, vz = float(parts[1]), float(parts[2]), float(parts[3]) + z_offset
            gx, gy, gz = vx, vz, -vy
            verts.append((gx, gy, gz))
            min_v[0] = min(min_v[0], gx)
            min_v[1] = min(min_v[1], gy)
            min_v[2] = min(min_v[2], gz)
            max_v[0] = max(max_v[0], gx)
            max_v[1] = max(max_v[1], gy)
            max_v[2] = max(max_v[2], gz)
        elif line.startswith("endfacet") and len(verts) == 3:
            for gx, gy, gz in verts:
                positions.extend((gx, gy, gz))
                normals.extend(cur_normal)

    return positions, normals, min_v, max_v


def parse_binary_stl(
    data: bytes, z_offset: float
) -> tuple[list[float], list[float], list[float], list[float]]:
    tri_count = struct.unpack_from("<I", data, 80)[0]
    expected = 84 + tri_count * 50
    if len(data) < expected:
        raise ValueError(f"Expected {expected} bytes, got {len(data)}")

    positions: list[float] = []
    normals: list[float] = []
    min_v = [math.inf, math.inf, math.inf]
    max_v = [-math.inf, -math.inf, -math.inf]

    offset = 84
    for _ in range(tri_count):
        nx, ny, nz = struct.unpack_from("<3f", data, offset)
        v1 = struct.unpack_from("<3f", data, offset + 12)
        v2 = struct.unpack_from("<3f", data, offset + 24)
        v3 = struct.unpack_from("<3f", data, offset + 36)
        offset += 50

        for vx, vy, vz in (v1, v2, v3):
            gx, gy, gz = vx, vz + z_offset, -vy
            positions.extend((gx, gy, gz))
            min_v[0] = min(min_v[0], gx)
            min_v[1] = min(min_v[1], gy)
            min_v[2] = min(min_v[2], gz)
            max_v[0] = max(max_v[0], gx)
            max_v[1] = max(max_v[1], gy)
            max_v[2] = max(max_v[2], gz)

        gnx, gny, gnz = nx, nz, -ny
        length = math.sqrt(gnx * gnx + gny * gny + gnz * gnz) or 1.0
        gnx, gny, gnz = gnx / length, gny / length, gnz / length
        normals.extend((gnx, gny, gnz) * 3)

    return positions, normals, min_v, max_v


def parse_stl(
    data: bytes, z_offset: float
) -> tuple[list[float], list[float], list[float], list[float]]:
    if data[:5] == b"solid":
        try:
            text = data.decode("utf-8", errors="strict")
            if "facet normal" in text:
                return parse_ascii_stl(text, z_offset)
        except UnicodeDecodeError:
            pass
    return parse_binary_stl(data, z_offset)


def build_glb(parts: list[tuple[Path, str, float]], glb_path: Path) -> None:
    bin_chunk = bytearray()
    buffer_views = []
    accessors = []
    materials = []
    primitives = []

    for idx, (stl_path, color_hex, z_offset) in enumerate(parts):
        positions, normals, min_v, max_v = parse_stl(stl_path.read_bytes(), z_offset)
        vertex_count = len(positions) // 3

        pos_bytes = struct.pack(f"<{len(positions)}f", *positions)
        norm_bytes = struct.pack(f"<{len(normals)}f", *normals)

        pos_offset = len(bin_chunk)
        bin_chunk.extend(pos_bytes)
        norm_offset = len(bin_chunk)
        bin_chunk.extend(norm_bytes)

        pos_bv = len(buffer_views)
        buffer_views.append(
            {"buffer": 0, "byteOffset": pos_offset, "byteLength": len(pos_bytes), "target": 34962}
        )
        norm_bv = len(buffer_views)
        buffer_views.append(
            {"buffer": 0, "byteOffset": norm_offset, "byteLength": len(norm_bytes), "target": 34962}
        )

        pos_acc = len(accessors)
        accessors.append(
            {
                "bufferView": pos_bv,
                "componentType": 5126,
                "count": vertex_count,
                "type": "VEC3",
                "min": min_v,
                "max": max_v,
            }
        )
        norm_acc = len(accessors)
        accessors.append(
            {
                "bufferView": norm_bv,
                "componentType": 5126,
                "count": vertex_count,
                "type": "VEC3",
            }
        )

        materials.append(
            {
                "pbrMetallicRoughness": {
                    "baseColorFactor": list(hex_to_rgba(color_hex)),
                    "metallicFactor": 0.15,
                    "roughnessFactor": 0.65,
                }
            }
        )
        primitives.append(
            {
                "attributes": {"POSITION": pos_acc, "NORMAL": norm_acc},
                "material": idx,
            }
        )

    while len(bin_chunk) % 4 != 0:
        bin_chunk.append(0)

    gltf = {
        "asset": {"version": "2.0", "generator": "unborked-stl-to-glb"},
        "scene": 0,
        "scenes": [{"nodes": [0]}],
        "nodes": [{"mesh": 0}],
        "meshes": [{"primitives": primitives}],
        "materials": materials,
        "buffers": [{"byteLength": len(bin_chunk)}],
        "bufferViews": buffer_views,
        "accessors": accessors,
    }

    json_bytes = json.dumps(gltf, separators=(",", ":")).encode("utf-8")
    while len(json_bytes) % 4 != 0:
        json_bytes += b" "

    total_len = 12 + 8 + len(json_bytes) + 8 + len(bin_chunk)
    glb = (
        struct.pack("<3I", 0x46546C67, 2, total_len)
        + struct.pack("<2I", len(json_bytes), 0x4E4F534A)
        + json_bytes
        + struct.pack("<2I", len(bin_chunk), 0x004E4942)
        + bytes(bin_chunk)
    )
    glb_path.parent.mkdir(parents=True, exist_ok=True)
    glb_path.write_bytes(glb)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(
            "Usage: stl_to_glb.py <output.glb> <input.stl[:#rrggbb[:z_offset_mm]]> ...",
            file=sys.stderr,
        )
        sys.exit(1)

    out_glb = Path(sys.argv[1])
    parsed_parts: list[tuple[Path, str, float]] = []
    for spec in sys.argv[2:]:
        segs = spec.split(":")
        stl = Path(segs[0])
        color = segs[1] if len(segs) > 1 and segs[1] else "#2ca8a0"
        z_off = float(segs[2]) if len(segs) > 2 else 0.0
        parsed_parts.append((stl, color, z_off))

    build_glb(parsed_parts, out_glb)
