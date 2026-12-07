#!/usr/bin/env python3
"""Bake Bambu Studio slicer settings (X2D 0.4 mm PETG) into geometry-only or existing 3MF files.

Converts SolidCraft (or previously baked) 3MF files into native Bambu Studio project 3MFs with:
  - Bambu Studio production-extension layout (/3D/Objects/object_N.model + /3D/3dmodel.model)
  - Objects centered on the 256x256 X2D build plate with every part resting flush at Z = 0
  - Full Metadata/project_settings.config for Bambu Lab X2D (0.4 mm nozzle, PETG)
  - Metadata/model_settings.config with plate assembly and per-object slicer overrides
  - Metadata/slice_info.config and Metadata/plate_1.json

Usage:
    python3 scripts/bake_bambu_3mf.py --all
    python3 scripts/bake_bambu_3mf.py parts/radio-mount/radio_mount.3mf --infill 25% --walls 4
"""

from __future__ import annotations

import argparse
import datetime
import json
import uuid
import xml.etree.ElementTree as ET
import zipfile
from dataclasses import dataclass
from pathlib import Path
from xml.sax.saxutils import escape

CORE_NS = "http://schemas.microsoft.com/3dmanufacturing/core/2015/02"
PROD_NS = "http://schemas.microsoft.com/3dmanufacturing/production/2015/06"
BAMBU_NS = "http://schemas.bambulab.com/package/2021"
NS = {"m": CORE_NS, "p": PROD_NS}

BAMBU_VERSION = "02.08.02.61"
DEFAULT_CONFIG = Path(__file__).resolve().parent / "print_profiles.json"
DEFAULT_PROFILE = Path(__file__).resolve().parent / "profiles" / "bambu_x2d_04_petg.json"


@dataclass
class MeshObject:
    name: str
    vertices: list[tuple[float, float, float]]  # world coordinates (already transformed)
    triangles: list[tuple[int, int, int]]


def parse_transform(tstr: str | None) -> tuple[float, ...]:
    if not tstr:
        return (1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0)
    vals = [float(x) for x in tstr.strip().split()]
    if len(vals) != 12:
        raise ValueError(f"Expected 12-float 3MF transform, got {len(vals)}: {tstr!r}")
    return tuple(vals)


def apply_transform(v: tuple[float, float, float], m: tuple[float, ...]) -> tuple[float, float, float]:
    x, y, z = v
    return (
        m[0] * x + m[3] * y + m[6] * z + m[9],
        m[1] * x + m[4] * y + m[7] * z + m[10],
        m[2] * x + m[5] * y + m[8] * z + m[11],
    )


def compose_transform(a: tuple[float, ...], b: tuple[float, ...]) -> tuple[float, ...]:
    """Return transform applying a first, then b (row-vector 3MF convention: p' = p * A * B)."""
    # Matrix rows for A (4x3 with implicit [0,0,0,1] column):
    # row0=(a0,a1,a2), row1=(a3,a4,a5), row2=(a6,a7,a8), row3=(a9,a10,a11)
    out = []
    for r in range(3):
        ar0, ar1, ar2 = a[3 * r], a[3 * r + 1], a[3 * r + 2]
        for c in range(3):
            out.append(ar0 * b[c] + ar1 * b[3 + c] + ar2 * b[6 + c])
    # translation row
    tx, ty, tz = a[9], a[10], a[11]
    for c in range(3):
        out.append(tx * b[c] + ty * b[3 + c] + tz * b[6 + c] + b[9 + c])
    return tuple(out)


def read_mesh_from_object_elem(obj_elem: ET.Element) -> tuple[list[tuple[float, float, float]], list[tuple[int, int, int]]]:
    verts = [
        (float(v.attrib["x"]), float(v.attrib["y"]), float(v.attrib["z"]))
        for v in obj_elem.findall("./m:mesh/m:vertices/m:vertex", NS)
    ]
    tris = [
        (int(t.attrib["v1"]), int(t.attrib["v2"]), int(t.attrib["v3"]))
        for t in obj_elem.findall("./m:mesh/m:triangles/m:triangle", NS)
    ]
    return verts, tris


def load_3mf_objects(path: Path) -> tuple[list[MeshObject], bytes | None]:
    """Load world-space MeshObjects and optional thumbnail bytes from either a plain or Bambu 3MF."""
    with zipfile.ZipFile(path, "r") as z:
        names = set(z.namelist())
        thumb = None
        for candidate in ("Metadata/thumbnail.png", "Auxiliaries/.thumbnails/thumbnail_3mf.png"):
            if candidate in names:
                thumb = z.read(candidate)
                break

        # Optional Bambu model_settings.config name lookup (wrapper object id -> name)
        obj_name_map: dict[str, str] = {}
        if "Metadata/model_settings.config" in names:
            ms_root = ET.fromstring(z.read("Metadata/model_settings.config"))
            for o in ms_root.findall("./object"):
                oid = o.attrib.get("id")
                for md in o.findall("./metadata"):
                    if md.attrib.get("key") == "name" and oid:
                        obj_name_map[oid] = md.attrib["value"]

        root = ET.fromstring(z.read("3D/3dmodel.model"))
        res_objs = {o.attrib["id"]: o for o in root.findall("./m:resources/m:object", NS)}
        external_models: dict[str, dict[str, ET.Element]] = {}

        def get_ext_obj(rel_path: str, oid: str) -> ET.Element:
            key = rel_path.lstrip("/")
            if key not in external_models:
                eroot = ET.fromstring(z.read(key))
                external_models[key] = {o.attrib["id"]: o for o in eroot.findall("./m:resources/m:object", NS)}
            return external_models[key][oid]

        items = root.findall("./m:build/m:item", NS)
        if not items:
            # Fallback: iterate resources directly
            items_specs = [(oid, parse_transform(None)) for oid in res_objs]
        else:
            items_specs = [(it.attrib["objectid"], parse_transform(it.attrib.get("transform"))) for it in items]

        results: list[MeshObject] = []
        for idx, (oid, item_tf) in enumerate(items_specs, start=1):
            obj_elem = res_objs[oid]
            name = obj_name_map.get(oid) or obj_elem.attrib.get("name") or f"Object_{idx}"

            verts: list[tuple[float, float, float]] = []
            tris: list[tuple[int, int, int]] = []

            mesh = obj_elem.find("./m:mesh", NS)
            if mesh is not None:
                v_raw, t_raw = read_mesh_from_object_elem(obj_elem)
                verts = [apply_transform(v, item_tf) for v in v_raw]
                tris = t_raw
            else:
                comps = obj_elem.findall("./m:components/m:component", NS)
                for comp in comps:
                    comp_tf = compose_transform(parse_transform(comp.attrib.get("transform")), item_tf)
                    ext_path = comp.attrib.get(f"{{{PROD_NS}}}path")
                    sub_oid = comp.attrib["objectid"]
                    sub_elem = get_ext_obj(ext_path, sub_oid) if ext_path else res_objs[sub_oid]
                    v_sub, t_sub = read_mesh_from_object_elem(sub_elem)
                    base = len(verts)
                    verts.extend(apply_transform(v, comp_tf) for v in v_sub)
                    tris.extend((a + base, b + base, c + base) for a, b, c in t_sub)

            if not verts or not tris:
                raise ValueError(f"Object {name!r} (id={oid}) in {path} has empty mesh")
            results.append(MeshObject(name=name, vertices=verts, triangles=tris))

    return results, thumb


def format_num(x: float) -> str:
    s = f"{x:.6f}".rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s


def build_object_model_xml(mesh_id: int, mesh_uuid: str, verts: list[tuple[float, float, float]], tris: list[tuple[int, int, int]]) -> bytes:
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<model unit="millimeter" xml:lang="en-US" xmlns="{CORE_NS}" xmlns:BambuStudio="{BAMBU_NS}" xmlns:p="{PROD_NS}" requiredextensions="p">',
        ' <metadata name="BambuStudio:3mfVersion">1</metadata>',
        ' <resources>',
        f'  <object id="{mesh_id}" p:UUID="{mesh_uuid}" type="model">',
        '   <mesh>',
        '    <vertices>',
    ]
    lines.extend(
        f'     <vertex x="{format_num(x)}" y="{format_num(y)}" z="{format_num(z)}"/>'
        for x, y, z in verts
    )
    lines.append('    </vertices>')
    lines.append('    <triangles>')
    lines.extend(
        f'     <triangle v1="{a}" v2="{b}" v3="{c}"/>'
        for a, b, c in tris
    )
    lines.extend([
        '    </triangles>',
        '   </mesh>',
        '  </object>',
        ' </resources>',
        '</model>',
    ])
    return ("\n".join(lines) + "\n").encode("utf-8")


def bake_3mf(
    input_path: Path,
    output_path: Path,
    base_profile: dict,
    global_overrides: dict[str, str],
    object_overrides: dict[str, dict[str, str]],
    title: str,
    plate_name: str,
    bed_size: tuple[float, float] = (256.0, 256.0),
) -> dict:
    meshes, thumb = load_3mf_objects(input_path)

    # Compute overall XY bounds of all objects to center the whole plate cleanly on the X2D bed
    all_x = [v[0] for m in meshes for v in m.vertices]
    all_y = [v[1] for m in meshes for v in m.vertices]
    plate_cx = 0.5 * (min(all_x) + max(all_x))
    plate_cy = 0.5 * (min(all_y) + max(all_y))
    shift_x = bed_size[0] / 2.0 - plate_cx
    shift_y = bed_size[1] / 2.0 - plate_cy

    # Prepare per-object centered meshes and plate transforms
    # Assign IDs matching Bambu Studio conventions: mesh_id = 2*i - 1, wrapper_id = 2*i
    prepared = []
    bbox_all = [1e9, 1e9, -1e9, -1e9]

    for idx, m in enumerate(meshes, start=1):
        xs = [v[0] for v in m.vertices]
        ys = [v[1] for v in m.vertices]
        zs = [v[2] for v in m.vertices]
        min_x, max_x = min(xs), max(xs)
        min_y, max_y = min(ys), max(ys)
        min_z, max_z = min(zs), max(zs)

        cx = 0.5 * (min_x + max_x)
        cy = 0.5 * (min_y + max_y)
        cz = 0.5 * (min_z + max_z)
        half_z = 0.5 * (max_z - min_z)

        # Center local mesh at (0, 0, 0)
        local_verts = [(x - cx, y - cy, z - cz) for (x, y, z) in m.vertices]

        # Place on X2D build plate with bottom flush at Z = 0
        tx = cx + shift_x
        ty = cy + shift_y
        tz = half_z

        wx0, wx1 = min_x + shift_x, max_x + shift_x
        wy0, wy1 = min_y + shift_y, max_y + shift_y
        if wx0 < 0 or wx1 > bed_size[0] or wy0 < 0 or wy1 > bed_size[1]:
            raise ValueError(
                f"Object {m.name!r} exceeds {bed_size[0]}x{bed_size[1]} bed: "
                f"X=[{wx0:.2f}, {wx1:.2f}], Y=[{wy0:.2f}, {wy1:.2f}]"
            )

        bbox_all[0] = min(bbox_all[0], wx0)
        bbox_all[1] = min(bbox_all[1], wy0)
        bbox_all[2] = max(bbox_all[2], wx1)
        bbox_all[3] = max(bbox_all[3], wy1)

        mesh_id = 2 * idx - 1
        wrapper_id = 2 * idx
        obj_file = f"/3D/Objects/object_{idx}.model"
        prepared.append({
            "idx": idx,
            "name": m.name,
            "mesh_id": mesh_id,
            "wrapper_id": wrapper_id,
            "obj_file": obj_file,
            "mesh_uuid": str(uuid.uuid4()),
            "wrapper_uuid": str(uuid.uuid4()),
            "comp_uuid": str(uuid.uuid4()),
            "item_uuid": str(uuid.uuid4()),
            "part_uuid": str(uuid.uuid4()),
            "identify_id": 100 + idx * 10,
            "local_verts": local_verts,
            "triangles": m.triangles,
            "tx": tx,
            "ty": ty,
            "tz": tz,
            "bbox_xy": [wx0, wy0, wx1, wy1],
            "height": max_z - min_z,
            "overrides": dict(object_overrides.get(m.name, {})),
        })

    # Merge project_settings.config
    project_settings = dict(base_profile)
    for k, v in global_overrides.items():
        project_settings[k] = str(v)

    # Guard against Bambu Studio warning when 100% infill is paired with gyroid
    # (Bambu Studio's internal enum key for Rectilinear is "zig-zag", not "rectilinear")
    if project_settings.get("sparse_infill_density") == "100%" and project_settings.get("sparse_infill_pattern") == "gyroid":
        project_settings["sparse_infill_pattern"] = "zig-zag"

    # Tell Bambu Studio which global process settings differ from the base system preset;
    # without different_settings_to_system[0], Bambu Studio resets unlisted keys to preset defaults.
    diff_keys = sorted(
        k for k in project_settings
        if k != "different_settings_to_system" and project_settings[k] != base_profile.get(k)
    )
    if diff_keys:
        project_settings["different_settings_to_system"] = [";".join(diff_keys), "", ""]

    # Build [Content_Types].xml
    content_types_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">\n'
        ' <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>\n'
        ' <Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>\n'
        ' <Default Extension="png" ContentType="image/png"/>\n'
        ' <Default Extension="gcode" ContentType="text/x.gcode"/>\n'
        '</Types>\n'
    ).encode("utf-8")

    # Build _rels/.rels
    rels_lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">',
        ' <Relationship Target="/3D/3dmodel.model" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>',
    ]
    if thumb is not None:
        rels_lines.append(
            ' <Relationship Target="/Metadata/thumbnail.png" Id="rel-2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/thumbnail"/>'
        )
    rels_lines.append("</Relationships>")
    root_rels_xml = ("\n".join(rels_lines) + "\n").encode("utf-8")

    # Build 3D/_rels/3dmodel.model.rels
    model_rels_lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">',
    ]
    for p in prepared:
        model_rels_lines.append(
            f' <Relationship Target="{p["obj_file"]}" Id="rel-{p["idx"]}" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>'
        )
    model_rels_lines.append("</Relationships>")
    model_rels_xml = ("\n".join(model_rels_lines) + "\n").encode("utf-8")

    # Build 3D/3dmodel.model
    today = datetime.date.today().isoformat()
    main_model_lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<model xmlns="{CORE_NS}" xmlns:p="{PROD_NS}" unit="millimeter" xml:lang="en-US" requiredextensions="p" xmlns:BambuStudio="{BAMBU_NS}">',
        f' <metadata name="Application">BambuStudio-{BAMBU_VERSION}</metadata>',
        ' <metadata name="BambuStudio:3mfVersion">1</metadata>',
        f' <metadata name="CreationDate">{today}</metadata>',
        f' <metadata name="Title">{escape(title)}</metadata>',
        ' <resources>',
    ]
    for p in prepared:
        main_model_lines.extend([
            f'  <object id="{p["wrapper_id"]}" p:UUID="{p["wrapper_uuid"]}" type="model">',
            '   <components>',
            f'    <component p:path="{p["obj_file"]}" objectid="{p["mesh_id"]}" p:UUID="{p["comp_uuid"]}" transform="1 0 0 0 1 0 0 0 1 0 0 0"/>',
            '   </components>',
            '  </object>',
        ])
    main_model_lines.append(' </resources>')
    main_model_lines.append(f' <build p:UUID="{uuid.uuid4()}">')
    for p in prepared:
        tf = f"1 0 0 0 1 0 0 0 1 {format_num(p['tx'])} {format_num(p['ty'])} {format_num(p['tz'])}"
        main_model_lines.append(
            f'  <item objectid="{p["wrapper_id"]}" p:UUID="{p["item_uuid"]}" transform="{tf}" printable="1"/>'
        )
    main_model_lines.extend([' </build>', '</model>'])
    main_model_xml = ("\n".join(main_model_lines) + "\n").encode("utf-8")

    # Build Metadata/model_settings.config
    ms_lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<config>',
    ]
    for p in prepared:
        tri_count = len(p["triangles"])
        ms_lines.extend([
            f'  <object id="{p["wrapper_id"]}">',
            f'    <metadata key="name" value="{escape(p["name"])}"/>',
            '    <metadata key="extruder" value="1"/>',
            f'    <metadata face_count="{tri_count}"/>',
        ])
        for ok, ov in p["overrides"].items():
            ms_lines.append(f'    <metadata key="{escape(ok)}" value="{escape(str(ov))}"/>')
        ms_lines.extend([
            f'    <part id="{p["mesh_id"]}" subtype="normal_part" uuid="{p["part_uuid"]}">',
            f'      <metadata key="name" value="{escape(p["name"])}"/>',
            '      <metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/>',
            f'      <metadata key="source_object_id" value="{p["idx"] - 1}"/>',
            '      <metadata key="source_volume_id" value="0"/>',
            '      <metadata key="source_offset_x" value="0"/>',
            '      <metadata key="source_offset_y" value="0"/>',
            '      <metadata key="source_offset_z" value="0"/>',
            '      <metadata key="extruder" value="1"/>',
            f'      <mesh_stat face_count="{tri_count}" edges_fixed="0" degenerate_facets="0" facets_removed="0" facets_reversed="0" backwards_edges="0"/>',
            '    </part>',
            '  </object>',
        ])

    ms_lines.extend([
        '  <plate>',
        '    <metadata key="plater_id" value="1"/>',
        f'    <metadata key="plater_name" value="{escape(plate_name)}"/>',
        '    <metadata key="locked" value="false"/>',
        '    <metadata key="filament_map_mode" value="Auto For Flush"/>',
        '    <metadata key="filament_maps" value="1"/>',
        '    <metadata key="filament_volume_maps" value="0"/>',
    ])
    for p in prepared:
        ms_lines.extend([
            '    <model_instance>',
            f'      <metadata key="object_id" value="{p["wrapper_id"]}"/>',
            '      <metadata key="instance_id" value="0"/>',
            f'      <metadata key="identify_id" value="{p["identify_id"]}"/>',
            '    </model_instance>',
        ])
    ms_lines.append('  </plate>')
    ms_lines.append('  <assemble>')
    for p in prepared:
        tf = f"1 0 0 0 1 0 0 0 1 {format_num(p['tx'])} {format_num(p['ty'])} {format_num(p['tz'])}"
        ms_lines.append(
            f'   <assemble_item object_id="{p["wrapper_id"]}" instance_id="0" transform="{tf}" offset="0 0 0"/>'
        )
        ms_lines.append(
            f'   <assemble_item object_id="{p["wrapper_id"]}" volume_id="0" transform="1 0 0 0 1 0 0 0 1 0 0 0" offset="0 0 0"/>'
        )
    ms_lines.extend(['  </assemble>', '</config>'])
    model_settings_xml = ("\n".join(ms_lines) + "\n").encode("utf-8")

    # Build Metadata/slice_info.config
    slice_info_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<config>\n'
        '  <header>\n'
        '    <header_item key="X-BBL-Client-Type" value="slicer"/>\n'
        f'    <header_item key="X-BBL-Client-Version" value="{BAMBU_VERSION}"/>\n'
        '  </header>\n'
        '</config>\n'
    ).encode("utf-8")

    # Build Metadata/plate_1.json
    layer_h = float(project_settings.get("layer_height", "0.2"))
    plate_json = {
        "bbox_all": [round(v, 4) for v in bbox_all],
        "bbox_objects": [
            {
                "area": round((p["bbox_xy"][2] - p["bbox_xy"][0]) * (p["bbox_xy"][3] - p["bbox_xy"][1]), 4),
                "bbox": [round(v, 4) for v in p["bbox_xy"]],
                "id": p["identify_id"],
                "layer_height": layer_h,
                "name": p["name"],
            }
            for p in prepared
        ],
        "bed_type": "textured_plate",
        "filament_colors": [],
        "filament_ids": [],
        "first_extruder": 0,
        "is_seq_print": False,
        "nozzle_diameter": 0.4,
        "version": 2,
    }

    # Write atomically via temporary file next to output_path
    tmp_path = output_path.with_suffix(".3mf.tmp")
    with zipfile.ZipFile(tmp_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zout:
        zout.writestr("[Content_Types].xml", content_types_xml)
        zout.writestr("_rels/.rels", root_rels_xml)
        zout.writestr("3D/3dmodel.model", main_model_xml)
        zout.writestr("3D/_rels/3dmodel.model.rels", model_rels_xml)
        for p in prepared:
            obj_xml = build_object_model_xml(p["mesh_id"], p["mesh_uuid"], p["local_verts"], p["triangles"])
            zout.writestr(p["obj_file"].lstrip("/"), obj_xml)
        zout.writestr("Metadata/project_settings.config", json.dumps(project_settings, indent=4).encode("utf-8"))
        zout.writestr("Metadata/model_settings.config", model_settings_xml)
        zout.writestr("Metadata/slice_info.config", slice_info_xml)
        zout.writestr("Metadata/plate_1.json", json.dumps(plate_json, separators=(",", ":")).encode("utf-8"))
        if thumb is not None:
            zout.writestr("Metadata/thumbnail.png", thumb)
    tmp_path.replace(output_path)

    return {
        "file": str(output_path),
        "objects": [
            {
                "name": p["name"],
                "tris": len(p["triangles"]),
                "bbox_xy": [round(v, 2) for v in p["bbox_xy"]],
                "height": round(p["height"], 2),
                "overrides": p["overrides"],
            }
            for p in prepared
        ],
        "global": {
            "printer": project_settings["printer_settings_id"],
            "filament": project_settings["filament_settings_id"][0],
            "layer_height": project_settings["layer_height"],
            "wall_loops": project_settings["wall_loops"],
            "sparse_infill_density": project_settings["sparse_infill_density"],
            "sparse_infill_pattern": project_settings["sparse_infill_pattern"],
            "enable_support": project_settings["enable_support"],
            "brim_type": project_settings["brim_type"],
        },
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Bake Bambu Studio X2D 0.4 mm PETG slicer settings into 3MF files")
    ap.add_argument("input", nargs="?", type=Path, help="Single input 3MF file (omit when using --all)")
    ap.add_argument("-o", "--output", type=Path, help="Output 3MF path (defaults to overwriting input)")
    ap.add_argument("--all", action="store_true", help="Bake all 3MF files configured in scripts/print_profiles.json")
    ap.add_argument("--config", type=Path, default=DEFAULT_CONFIG, help="Path to print_profiles.json")
    ap.add_argument("--profile", type=Path, default=DEFAULT_PROFILE, help="Base Bambu project_settings JSON")
    ap.add_argument("--infill", help="Override sparse_infill_density (e.g. 25%%)")
    ap.add_argument("--pattern", help="Override sparse_infill_pattern (e.g. gyroid)")
    ap.add_argument("--walls", help="Override wall_loops (e.g. 4)")
    ap.add_argument("--layer-height", help="Override layer_height (e.g. 0.2)")
    ap.add_argument("--title", help="Override 3MF model title")
    ap.add_argument("--plate-name", help="Override Bambu Studio plate name")
    args = ap.parse_args()

    repo_root = Path(__file__).resolve().parent.parent

    if args.all:
        cfg = json.loads(args.config.read_text(encoding="utf-8"))
        base_profile = json.loads((repo_root / cfg["base_profile"]).read_text(encoding="utf-8"))
        bed_size = tuple(float(v) for v in cfg.get("bed_size", [256.0, 256.0]))
        defaults = cfg.get("defaults", {})

        for rel_path, spec in cfg["files"].items():
            fpath = repo_root / rel_path
            if not fpath.is_file():
                print(f"SKIP (not found): {rel_path}")
                continue
            merged_global = dict(defaults)
            merged_global.update(spec.get("global", {}))
            summary = bake_3mf(
                input_path=fpath,
                output_path=fpath,
                base_profile=base_profile,
                global_overrides=merged_global,
                object_overrides=spec.get("objects", {}),
                title=spec.get("title", fpath.stem),
                plate_name=spec.get("plate_name", fpath.stem),
                bed_size=bed_size,
            )
            g = summary["global"]
            print(
                f"OK  {rel_path}: {g['wall_loops']} walls, {g['sparse_infill_density']} {g['sparse_infill_pattern']}, "
                f"LH={g['layer_height']}mm, supports={g['enable_support']}"
            )
            for o in summary["objects"]:
                ov = f"  overrides={o['overrides']}" if o["overrides"] else ""
                print(f"      - {o['name']} (H={o['height']}mm, XY={o['bbox_xy']}){ov}")
        return 0

    if not args.input:
        ap.error("Provide an input 3MF path or pass --all")

    base_profile = json.loads(args.profile.read_text(encoding="utf-8"))
    global_ov = {
        "layer_height": args.layer_height or "0.2",
        "initial_layer_print_height": args.layer_height or "0.2",
        "wall_loops": args.walls or "4",
        "top_shell_layers": "5",
        "bottom_shell_layers": "5",
        "sparse_infill_density": args.infill or "25%",
        "sparse_infill_pattern": args.pattern or "gyroid",
        "enable_support": "0",
        "brim_type": "no_brim",
        "seam_position": "aligned",
    }
    out = args.output or args.input
    summary = bake_3mf(
        input_path=args.input,
        output_path=out,
        base_profile=base_profile,
        global_overrides=global_ov,
        object_overrides={},
        title=args.title or args.input.stem,
        plate_name=args.plate_name or args.input.stem,
    )
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
