import json
import os
import re

from collections import OrderedDict
from copy import deepcopy

import bpy

from bpy.props import EnumProperty, StringProperty
from bpy.types import Operator
from bpy_extras.io_utils import ExportHelper

from .Comfort.io_utils import save_building_model_payload
from .Comfort.bin_mesh_utils import empty_bin_mesh, validate_bin_mesh
from .Comfort.constants import ALIGN_ANIMATION_TRACKS_PROP, SPHERE_EXPORT_CENTER_PROP, SPHERE_EXPORT_RADIUS_PROP
from .Comfort.geometry_materials import sync_geometry_tool_materials
from .Comfort.geometry_tool_metadata import infer_secondary_texture_type
from .Comfort.mesh_utils import build_geometry_format, collect_texture_coordinates
from .particle_effects_data import PARTICLE_EFFECT_LUT
from .Comfort.transform_utils import (
    bone_name_to_node_id,
    edit_bone_to_matrix,
    get_converter_exe_location,
)
from .Comfort.validation_utils import raise_for_export_preflight


DEFAULT_PARTICLE_TEXTURE_PADDING = {
    "TexPadding": [0],
    "TextureAlphaPadding": [0, 98, 95, 97],
}
DEFAULT_PARTICLE_SIZE_SERI_MISSTAKE = -2130706433
BUILDING_FRAME_EFFECTS_PROP = "s5_building_frame_effects"


def get_building_frame_effects(armature, atomic_material_fx_data, particle_data_map):
    # A repaired armature stores the reindexed payload on the object, so Undo and save/reopen
    # keep the effect data in step with the bone names and the Scene's frame-index fields.
    stored_data = armature.get(BUILDING_FRAME_EFFECTS_PROP)
    if stored_data is None:
        return atomic_material_fx_data, particle_data_map
    atomic_data, particle_data = json.loads(stored_data)
    return (
        {int(index): data for index, data in atomic_data.items()},
        {int(index): data for index, data in particle_data.items()},
    )


def vector_to_js_triplet(vector):
    return OrderedDict((
        ("x", vector[0]),
        ("y", vector[1]),
        ("z", vector[2]),
    ))


def determine_bone_names(armature_object):
    if armature_object is None or armature_object.type != "ARMATURE":
        raise RuntimeError("Building export requires an Armature object.")

    bone_names = [bone.name for bone in armature_object.data.bones]
    if not bone_names:
        raise RuntimeError(f"Armature '{armature_object.name}' has no bones.")
    return bone_names


def determine_bone_names_sorted(armature_object):
    return sorted(determine_bone_names(armature_object))


def get_bone_by_name(bones, bone_name):
    for bone in bones:
        if bone.name == bone_name:
            return bone
    return None


def extract_index_from_frame_name(frame_name):
    try:
        parts = frame_name.split("_")
        if len(parts) == 2 and parts[1].isdigit():
            stripped = parts[1].lstrip("0")
            return int(stripped) if stripped else 0
        if len(parts) >= 3 and parts[1].isdigit():
            stripped = parts[1].lstrip("0")
            return int(stripped) if stripped else 0
    except Exception:
        return -1
    return -1


def _entry_value(entry, key, default=None):
    if isinstance(entry, dict):
        return entry.get(key, default)
    return getattr(entry, key, default)


def _transform_vertices(mesh_object, inverse_rest_matrix):
    vertices = []
    for vertex in mesh_object.data.vertices:
        transformed = (inverse_rest_matrix @ vertex.co.to_4d()).to_3d()
        vertices.append(OrderedDict((
            ("x", transformed[0]),
            ("y", transformed[1]),
            ("z", transformed[2]),
        )))
    return vertices


def _collect_normals(mesh_object):
    normals = []
    for vertex in mesh_object.data.vertices:
        normals.append(OrderedDict((
            ("x", vertex.normal.x),
            ("y", vertex.normal.y),
            ("z", vertex.normal.z),
        )))
    return normals


def _collect_bounding_sphere(mesh_object):
    for child in mesh_object.children:
        if child.type == "MESH" and child.data and child.data.name.startswith("Sphere"):
            sphere = OrderedDict()
            export_center = child.get(SPHERE_EXPORT_CENTER_PROP)
            export_radius = child.get(SPHERE_EXPORT_RADIUS_PROP)
            if export_center is not None and len(export_center) == 3 and export_radius is not None:
                sphere["x"] = export_center[0]
                sphere["y"] = export_center[1]
                sphere["z"] = export_center[2]
                sphere["radius"] = export_radius
            else:
                sphere["x"] = child.location.x
                sphere["y"] = child.location.y
                sphere["z"] = child.location.z
                sphere["radius"] = child.dimensions.x / 2
            return sphere
    return None


def _build_bin_mesh_extension(metadata_entry):
    raw_bin_mesh = metadata_entry.get("bin_mesh_data", "No data") if metadata_entry else "No data"

    if raw_bin_mesh and raw_bin_mesh not in {"No data", "Empty-Geometry"}:
        try:
            parsed = json.loads(raw_bin_mesh)
            return {
                "Flags": parsed.get("Flags", empty_bin_mesh()["Flags"]),
                "Meshes": parsed.get("Meshes", []),
            }
        except json.JSONDecodeError:
            print("[WARN] Invalid bin_mesh_data JSON, using default BinMeshPLG.")

    return empty_bin_mesh()


def _collect_triangles(mesh_object, strict=True):
    triangles = []
    for polygon in mesh_object.data.polygons:
        if strict and len(polygon.vertices) != 3:
            raise ValueError(
                f"Mesh '{mesh_object.name}' is not triangulated; face {polygon.index} has {len(polygon.vertices)} vertices."
            )
        triangle = OrderedDict()
        triangle["v1"] = polygon.vertices[0]
        triangle["v2"] = polygon.vertices[1]
        triangle["v3"] = polygon.vertices[2]
        triangle["materialId"] = int(polygon.material_index)
        triangles.append(triangle)
    return triangles


def _find_geometry_metadata(mesh_object, geometry_metadata):
    if geometry_metadata and mesh_object.name in geometry_metadata:
        return geometry_metadata[mesh_object.name]

    for entry in bpy.context.scene.geometry_tool_items:
        if entry.mesh_name == mesh_object.name:
            return {
                "materials": entry.materials,
                "bin_mesh_data": entry.bin_mesh_data,
            }

    print(f"[WARN] Kein Geometry-Eintrag für Mesh '{mesh_object.name}' gefunden.")
    return None


def _geometry_metadata_from_entry(entry):
    return {
        "materials": getattr(entry, "materials", []),
        "bin_mesh_data": getattr(entry, "bin_mesh_data", "No data"),
    }


def _mesh_belongs_to_armature(mesh_object, armature_object):
    return (
        mesh_object is not None
        and mesh_object.type == "MESH"
        and any(mod.type == "ARMATURE" and mod.object == armature_object for mod in mesh_object.modifiers)
    )


def _resolve_geometry_entry_mesh_object(entry, armature_object=None):
    mesh_object = getattr(entry, "mesh_object", None)
    linked_to_object = bool(getattr(entry, "linked_to_object", False))

    if mesh_object is not None:
        try:
            mesh_object = bpy.data.objects.get(mesh_object.name)
        except ReferenceError:
            mesh_object = None

    if mesh_object is None and not (not linked_to_object and str(_entry_value(entry, "bone_index", "")).strip()):
        mesh_name = _entry_value(entry, "mesh_name", "")
        if mesh_name:
            candidate = bpy.data.objects.get(mesh_name)
            if candidate is not None:
                mesh_object = candidate

    if armature_object is not None and not _mesh_belongs_to_armature(mesh_object, armature_object):
        return None

    return mesh_object


def _dual_texture_blend_modes(material_entry):
    texture_type = _entry_value(material_entry, "secondary_texture_type", "AUTO")
    if texture_type == "AUTO":
        texture_type = infer_secondary_texture_type(_entry_value(material_entry, "snow_texture", ""))
    if texture_type == "SPEC":
        return "rwBLENDONE", "rwBLENDONE"
    if texture_type == "SNOW":
        return "rwBLENDSRCALPHA", "rwBLENDINVSRCALPHA"
    return None


def _build_material_fx_extension(material_entry):
    extension = OrderedDict()

    if _entry_value(material_entry, "uv_trans", False):
        extension["MaterialFXMat"] = {
            "Data1": {
                "Type": "UVTransformMat",
                "Texture1": None,
                "Texture2": None,
                "Coefficient": None,
                "FrameBufferAlpha": None,
                "SrcBlendMode": None,
                "DstBlendMode": None,
            },
            "Data2": {
                "Type": "None",
                "Texture1": None,
                "Texture2": None,
                "Coefficient": None,
                "FrameBufferAlpha": None,
                "SrcBlendMode": None,
                "DstBlendMode": None,
            },
            "Flags": "UVTransform",
        }
        extension["MaterialUVAnim"] = {"Name": ["13 - Default"]}
    elif _entry_value(material_entry, "dual_tex", False):
        src_blend_mode, dst_blend_mode = _dual_texture_blend_modes(material_entry) or (
            "rwBLENDSRCALPHA", "rwBLENDINVSRCALPHA"
        )
        extension["MaterialFXMat"] = {
            "Data1": {
                "Type": "DualTexture",
                "Texture1": {
                    "texture": _entry_value(material_entry, "snow_texture", ""),
                    "TexPadding": [0],
                    "textureAlpha": "",
                    "TextureAlphaPadding": [0, 116, 28, 196],
                    "FilterAddressing": {
                        "FilterMode": "Linear_MipMap_Linear",
                        "AddressModeU": "Wrap",
                        "AddressModeV": "Wrap",
                    },
                    "UnusedInt1": 0,
                    "extension": {},
                },
                "Texture2": None,
                "Coefficient": None,
                "FrameBufferAlpha": None,
                "SrcBlendMode": src_blend_mode,
                "DstBlendMode": dst_blend_mode,
            },
            "Data2": {
                "Type": "None",
                "Texture1": None,
                "Texture2": None,
                "Coefficient": None,
                "FrameBufferAlpha": None,
                "SrcBlendMode": None,
                "DstBlendMode": None,
            },
            "Flags": "DualTexture",
        }

    return extension


def _build_texture_payload(material_entry):
    base_texture_name = re.sub(r"\.\d+$", "", _entry_value(material_entry, "name", ""))
    texture_alpha = _entry_value(material_entry, "texture_alpha", "")
    texture = OrderedDict()
    texture["texture"] = base_texture_name
    texture["textureAlpha"] = texture_alpha
    texture["FilterAddressing"] = {
        "FilterMode": "Linear_MipMap_Linear",
        "AddressModeU": "Wrap",
        "AddressModeV": "Wrap",
    }
    texture["UnusedInt1"] = 0
    texture["extension"] = {}

    if texture_alpha == base_texture_name + "alpha":
        texture["TextureAlphaPadding"] = [0, 0]
        texture["TexPadding"] = [0, 0, 0]
    elif _entry_value(material_entry, "uv_trans", False):
        texture["TextureAlphaPadding"] = [0, 183, 81, 184]
        texture["TexPadding"] = [0, 0]
    else:
        texture["TextureAlphaPadding"] = [0, 7, 46, 196]
        texture["TexPadding"] = [0, 0]

    return texture


def _build_material_payloads(mesh_object, geometry_metadata):
    if geometry_metadata is None:
        return []

    material_entries = geometry_metadata["materials"]
    if any(_entry_value(material, "name", "") == "Empty-Geometry" for material in material_entries):
        return []

    materials = []
    for material_entry in material_entries:
        material = OrderedDict()
        material["color"] = {"alpha": 255, "red": 255, "green": 255, "blue": 255}
        material["UnknownInt1"] = 0
        material["UnknownInt2"] = 237627844
        material["SurfaceProps"] = {
            "ambient": int(_entry_value(material_entry, "ambient", 0)),
            "specular": int(_entry_value(material_entry, "specular", 0)),
            "diffuse": int(_entry_value(material_entry, "diffuse", 0)),
        }
        material["extension"] = _build_material_fx_extension(material_entry)
        material["textures"] = [_build_texture_payload(material_entry)]
        materials.append(material)

    return materials


def build_building_geometry_payload(
    mesh_object,
    inverse_rest_matrix,
    geometry_metadata,
    strict_mesh_triangles=True,
    include_texture_coordinates=True,
):
    vertex_count = len(mesh_object.data.vertices)
    metadata_entry = _find_geometry_metadata(mesh_object, geometry_metadata)

    payload = OrderedDict()
    vertices = _transform_vertices(mesh_object, inverse_rest_matrix)
    normals = _collect_normals(mesh_object)

    morph_target = OrderedDict()
    if vertices and normals:
        morph_target["vertices"] = vertices
        morph_target["normals"] = normals

    sphere = _collect_bounding_sphere(mesh_object)
    if sphere is not None:
        morph_target["sphere"] = sphere

    payload["morphTargets"] = [morph_target]
    if include_texture_coordinates:
        payload["textureCoordinates"] = collect_texture_coordinates(mesh_object, vertex_count)
        payload["format"] = build_geometry_format(mesh_object, payload["textureCoordinates"])
    else:
        payload["textureCoordinates"] = []
        payload["format"] = {
            "TriStrip": True,
            "Positions": True,
            "NumTextureCoordinates": 0,
            "PreLit": False,
            "Normals": True,
            "Light": True,
            "ModulateMaterialColor": False,
            "Native": False,
            "NativeInstance": False,
        }
    payload["triangles"] = _collect_triangles(mesh_object, strict=strict_mesh_triangles)
    payload["materials"] = _build_material_payloads(mesh_object, metadata_entry)
    bin_mesh = _build_bin_mesh_extension(metadata_entry)
    bin_mesh_report = validate_bin_mesh(mesh_object, bin_mesh, len(payload["materials"]))
    if not bin_mesh_report["valid"]:
        stored_bin_mesh = _entry_value(metadata_entry, "bin_mesh_data", "No data")
        if stored_bin_mesh not in {None, "", "No data"}:
            print(
                f"[WARN] BinMesh for '{mesh_object.name}' is invalid and will be regenerated by S5Converter: "
                + "; ".join(bin_mesh_report["errors"][:3])
            )
        bin_mesh = empty_bin_mesh()
    payload["extension"] = {"BinMeshPLG": bin_mesh}
    return payload

def build_empty_building_geometry_payload(geometry_metadata):
    payload = OrderedDict()
    payload["morphTargets"] = [OrderedDict()]
    payload["textureCoordinates"] = []
    payload["format"] = {
        "TriStrip": False,
        "Positions": False,
        "NumTextureCoordinates": 0,
        "PreLit": False,
        "Normals": False,
        "Light": False,
        "ModulateMaterialColor": False,
        "Native": False,
        "NativeInstance": False,
    }
    payload["extension"] = {"BinMeshPLG": _build_bin_mesh_extension(None)}
    payload["triangles"] = []
    payload["materials"] = []
    return payload


def _geometry_payload_has_material_fx(geometry_payload):
    if not isinstance(geometry_payload, dict):
        return False

    for material in geometry_payload.get("materials", []):
        extension = material.get("extension", {})
        if "MaterialFXMat" in extension or "MaterialUVAnim" in extension:
            return True

    return False


def _normalize_particle_standard_payload(payload):
    if not isinstance(payload, dict):
        return {}

    normalized = deepcopy(payload.get("ParticleStandard", payload))
    emitters = normalized.get("Emitters")
    if not isinstance(emitters, list):
        return normalized

    for emitter in emitters:
        if not isinstance(emitter, dict):
            continue

        emitter_standard = emitter.get("EmitterStandard")
        if not isinstance(emitter_standard, dict):
            continue

        legacy_particle_size = emitter_standard.pop("ParticleSize_SeriMisstake", None)
        if legacy_particle_size is not None:
            emitter_standard["ParticleSizeSeriMisstake"] = legacy_particle_size
        elif "ParticleSize" in emitter_standard and "ParticleSizeSeriMisstake" not in emitter_standard:
            emitter_standard["ParticleSizeSeriMisstake"] = DEFAULT_PARTICLE_SIZE_SERI_MISSTAKE

        particle_texture = emitter_standard.get("ParticleTexture")
        if not isinstance(particle_texture, dict):
            continue

        particle_texture.setdefault("TexPadding", list(DEFAULT_PARTICLE_TEXTURE_PADDING["TexPadding"]))
        particle_texture.setdefault(
            "TextureAlphaPadding",
            list(DEFAULT_PARTICLE_TEXTURE_PADDING["TextureAlphaPadding"]),
        )
        particle_texture.setdefault("extension", {})

    return normalized


def build_building_atomic_entry(
    frame_index,
    geometry_index,
    particle_data,
    bone_type_data,
    atomic_material_fx_data,
    particle_data_map,
    geometry_has_material_fx=False,
):
    atomic_entry = OrderedDict()
    atomic_entry["frameIndex"] = frame_index
    atomic_entry["geometryIndex"] = geometry_index
    atomic_entry["Flags"] = {
        "CollisionTest": True,
        "RenderShadow": False,
        "Render": True,
    }
    atomic_entry["UnknownInt1"] = 0
    atomic_entry["extension"] = {}

    if frame_index in atomic_material_fx_data and "MaterialFXAtomic_EffectsEnabled" in atomic_material_fx_data[frame_index]:
        atomic_entry["extension"] = {"MaterialFXAtomic_EffectsEnabled": True}
        return atomic_entry

    if geometry_has_material_fx:
        atomic_entry["extension"] = {"MaterialFXAtomic_EffectsEnabled": True}
        return atomic_entry

    if bone_type_data:
        bone_index_text = str(frame_index)
        for bone_data in bone_type_data:
            if bone_data["index"] != bone_index_text:
                continue

            bone_type = bone_data["type"]
            if bone_type == "DECAL":
                atomic_entry["extension"] = {
                    "MaterialFXAtomic_EffectsEnabled": True,
                }
            elif bone_type == "BUILDING":
                atomic_entry["extension"] = {}
            break

    if particle_data:
        for effect_entry in particle_data:
            if effect_entry["name"] != str(frame_index):
                continue

            effect_key = effect_entry["type"]
            if frame_index in particle_data_map:
                atomic_entry["extension"] = {
                    "ParticleStandard": _normalize_particle_standard_payload(particle_data_map[frame_index])
                }
            elif effect_key in PARTICLE_EFFECT_LUT:
                atomic_entry["extension"] = {
                    "ParticleStandard": _normalize_particle_standard_payload(PARTICLE_EFFECT_LUT[effect_key])
                }
            break

    return atomic_entry


def extend_export_order(node_ids, export_order, start_node_id):
    if start_node_id in export_order:
        start_index = export_order.index(start_node_id)
        return export_order[start_index:]
    return export_order


def get_child_frame_indices(hierarchy, parent_index):
    return [index for index, current_parent in enumerate(hierarchy) if current_parent == parent_index]


def collect_descendant_indices(hierarchy, root_index):
    descendants = [root_index]
    for child_index in get_child_frame_indices(hierarchy, root_index):
        descendants.extend(collect_descendant_indices(hierarchy, child_index))
    return descendants


def collect_animation_bone_indices(hierarchy, keyframe_count):
    return collect_descendant_indices(hierarchy, keyframe_count)


def determine_export_order(node_ids, hierarchy):
    export_order = sorted(node_ids)
    animation_start = next((node_id for node_id in export_order if node_id >= 500), None)
    if animation_start is None:
        return export_order

    export_order = extend_export_order(node_ids, export_order, animation_start)
    root_index = node_ids.index(animation_start)
    descendant_indices = collect_animation_bone_indices(hierarchy, root_index)

    ordered_node_ids = [node_ids[index] for index in descendant_indices]
    return [node_id for node_id in export_order if node_id in ordered_node_ids]


def _find_bone_type_entry(node_id, bone_type_data):
    # Later UI entries override earlier duplicates, matching the user's most
    # recent explicit configuration.
    for bone in reversed(bone_type_data or []):
        if bone.get("name") == str(node_id):
            return bone
    return None


def _is_managed_effect_property(property_line):
    normalized = re.sub(r"\s+", "", str(property_line)).lower()
    return normalized.startswith("effect=") or normalized == "decal=flat"


def _has_tag_property(property_lines):
    return any(
        re.match(r"^tag\s*=", str(property_line).strip(), flags=re.IGNORECASE)
        for property_line in property_lines
    )


def resolve_frame_user_data(node_id, user_data, bone_type_data):
    """Merge Bone Manager effects into imported/custom frame UserData.

    Existing non-effect properties (especially animation tags) are preserved.
    ``include_tag`` lets newly configured animated frames export both their tag
    and the selected snow/decal effect.
    """
    resolved = deepcopy(user_data) if isinstance(user_data, dict) else OrderedDict()
    bone_entry = _find_bone_type_entry(node_id, bone_type_data)

    if bone_entry is not None:
        property_lines = list(resolved.get("3dsmax User Properties", []))
        property_lines = [
            property_line
            for property_line in property_lines
            if not _is_managed_effect_property(property_line)
        ]

        if bone_entry.get("include_tag", False) and not _has_tag_property(property_lines):
            property_lines.insert(0, f"tag = {node_id}")

        bone_type = bone_entry.get("type")
        if bone_type == "BUILDING":
            property_lines.append("Effect=SimpleObjectWithSnow")
        elif bone_type == "DECAL":
            property_lines.extend(("Effect=BuildingDecalWithSnow", "decal=flat"))

        if property_lines:
            resolved["3dsmax User Properties"] = property_lines
        return resolved or None

    if resolved:
        return resolved
    if node_id >= 200:
        return {"3dsmax User Properties": [f"tag = {node_id}"]}
    return None


def build_default_user_data(node_id, bone_type_data):
    return resolve_frame_user_data(node_id, None, bone_type_data)


def _build_building_hanim_hierarchy(node_ids, hierarchy, export_order):
    frame_index_by_node_id = {}
    for frame_index, node_id in enumerate(node_ids):
        if node_id == -1 or node_id in frame_index_by_node_id:
            continue
        frame_index_by_node_id[node_id] = frame_index

    ordered_frame_indices = []
    seen_frames = set()

    for node_id in export_order:
        if node_id == -1:
            continue
        frame_index = frame_index_by_node_id.get(node_id)
        if frame_index is None or frame_index in seen_frames:
            continue
        ordered_frame_indices.append(frame_index)
        seen_frames.add(frame_index)

    for frame_index, node_id in enumerate(node_ids):
        if node_id == -1 or frame_index in seen_frames:
            continue
        ordered_frame_indices.append(frame_index)
        seen_frames.add(frame_index)

    node_index_by_frame = {
        frame_index: node_index
        for node_index, frame_index in enumerate(ordered_frame_indices)
    }

    children = {frame_index: [] for frame_index in ordered_frame_indices}
    for frame_index in ordered_frame_indices:
        parent_frame_index = hierarchy[frame_index]
        if parent_frame_index in node_index_by_frame:
            children[parent_frame_index].append(frame_index)

    nodes = []
    parents = []
    for frame_index in ordered_frame_indices:
        parent_frame_index = hierarchy[frame_index]
        sibling_frames = children.get(parent_frame_index, [])
        parents.append(node_index_by_frame.get(parent_frame_index, -1))
        nodes.append({
            "flags": {
                "HasChildren": len(children.get(frame_index, [])) > 0,
                "LastSibling": True if not sibling_frames else sibling_frames[-1] == frame_index,
            },
            "nodeID": node_ids[frame_index],
            "nodeIndex": node_index_by_frame[frame_index],
        })

    return nodes, parents


def get_building_animation_hanim(armature, align=False):
    bones = [armature.data.bones[name] for name in determine_bone_names_sorted(armature)]
    node_ids = [bone_name_to_node_id(bone.name) for bone in bones]
    frame_indices = [extract_index_from_frame_name(bone.name) for bone in bones]
    if frame_indices != list(range(len(bones))):
        raise RuntimeError("Repair the frame numbering in Armature Tools before checking animation tracks.")
    numbered_ids = [node_id for node_id in node_ids if node_id != -1]
    if len(set(numbered_ids)) != len(numbered_ids):
        raise RuntimeError("Multiple bones share the same HAnim NodeID.")
    hierarchy = [extract_index_from_frame_name(bone.parent.name) if bone.parent else -1 for bone in bones]
    if not align:
        order = determine_export_order(node_ids, hierarchy)
        return _build_building_hanim_hierarchy(node_ids, hierarchy, order)

    # HAnim only includes numbered frames. Connect across unnumbered helpers.
    parent_by_id = {}
    for node_id, parent in zip(node_ids, hierarchy):
        if node_id == -1:
            continue
        while parent != -1 and node_ids[parent] == -1:
            parent = hierarchy[parent]
        parent_by_id[node_id] = node_ids[parent] if parent != -1 else -1

    # Reuse an imported table when its indices and parents still match this rig.
    for bone in bones:
        stored = bone.get("hanimData", bone.get("hanimPLG"))
        if not hasattr(stored, "to_dict"):
            continue
        stored = stored.to_dict()
        nodes = stored.get("nodes") or []
        parents = stored.get("parents") or []
        order = [node.get("nodeID") for node in nodes]
        if len(order) != len(numbered_ids) or set(order) != set(numbered_ids):
            continue
        if [node.get("nodeIndex") for node in nodes] != list(range(len(order))):
            continue
        indices = {node_id: index for index, node_id in enumerate(order)}
        expected = [indices.get(parent_by_id[node_id], -1) for node_id in order]
        if parents == expected and all(parent < index for index, parent in enumerate(parents)):
            return nodes, parents

    children = {}
    for node_id, parent_id in parent_by_id.items():
        children.setdefault(parent_id, []).append(node_id)
    nodes, parents = [], []

    def append_children(parent_id, parent_index):
        siblings = children.get(parent_id, [])
        for node_id in siblings:
            index = len(nodes)
            nodes.append({
                "nodeID": node_id,
                "nodeIndex": index,
                "flags": {"HasChildren": node_id in children, "LastSibling": node_id == siblings[-1]},
            })
            parents.append(parent_index)
            append_children(node_id, index)

    append_children(-1, -1)
    return nodes, parents


def _find_building_hanim_root_frame(node_ids, hierarchy, export_order):
    ordered_frame_indices = []
    seen_frames = set()

    for node_id in export_order:
        if node_id == -1:
            continue
        for frame_index, current_node_id in enumerate(node_ids):
            if current_node_id == node_id and frame_index not in seen_frames:
                ordered_frame_indices.append(frame_index)
                seen_frames.add(frame_index)
                break

    for frame_index, node_id in enumerate(node_ids):
        if node_id == -1 or frame_index in seen_frames:
            continue
        ordered_frame_indices.append(frame_index)
        seen_frames.add(frame_index)

    valid_frame_indices = set(ordered_frame_indices)
    for frame_index in ordered_frame_indices:
        parent_frame_index = hierarchy[frame_index]
        if parent_frame_index not in valid_frame_indices:
            return frame_index

    return ordered_frame_indices[0] if ordered_frame_indices else 0


def build_frame_extension(frame_index, node_id, user_data, bone_type_data, hanim_data, root_frame_index, hanim_nodes, hanim_parents):
    extension = OrderedDict()

    resolved_user_data = resolve_frame_user_data(node_id, user_data, bone_type_data)
    if resolved_user_data is not None:
        extension["userDataPLG"] = resolved_user_data

    if frame_index != 0:
        if hanim_data is not None:
            extension["hanimPLG"] = hanim_data
        else:
            extension["hanimPLG"] = {
                "flags": {
                    "SubHierarchy": False,
                    "NoMatrices": False,
                    "UpdateModellingMatrices": False,
                    "UpdateLTMs": False,
                    "LocalSpaceMatrices": False,
                },
                "keyFrameSize": 0,
                "nodeID": node_id,
                "nodes": [],
                "parents": None,
                "ReBuildNodesArray": False,
            }

    if frame_index == root_frame_index and "hanimPLG" in extension:
        extension["hanimPLG"]["nodes"] = hanim_nodes
        extension["hanimPLG"]["parents"] = hanim_parents
        extension["hanimPLG"]["keyFrameSize"] = 36
        extension["hanimPLG"]["ReBuildNodesArray"] = False

    return extension


def build_building_frame_entries(bone_names_sorted, hierarchy, rest_matrices, user_data_entries, bone_type_data, hanim_data_entries, hanim_layout=None):
    node_ids = [bone_name_to_node_id(bone_name) for bone_name in bone_names_sorted]
    if hanim_layout is None:
        export_order = determine_export_order(node_ids, hierarchy)
        hanim_nodes, hanim_parents = _build_building_hanim_hierarchy(node_ids, hierarchy, export_order)
    else:
        hanim_nodes, hanim_parents = hanim_layout
        export_order = [node["nodeID"] for node in hanim_nodes]
    root_frame_index = _find_building_hanim_root_frame(node_ids, hierarchy, export_order)

    frame_entries = []
    for frame_index, parent_index in enumerate(hierarchy):
        transform = rest_matrices[frame_index]
        position = transform.to_translation()
        rotation = transform.to_3x3().transposed()
        node_id = node_ids[frame_index]

        frame_entry = OrderedDict()
        frame_entry["frame"] = OrderedDict()
        frame_entry["frame"]["parentFrameIndex"] = parent_index
        frame_entry["frame"]["position"] = {
            "x": position[0],
            "y": position[1],
            "z": position[2],
        }
        frame_entry["frame"]["rotationMatrix"] = [
            vector_to_js_triplet(rotation[0]),
            vector_to_js_triplet(rotation[1]),
            vector_to_js_triplet(rotation[2]),
        ]
        frame_entry["extension"] = build_frame_extension(
            frame_index,
            node_id,
            user_data_entries[frame_index],
            bone_type_data,
            hanim_data_entries[frame_index],
            root_frame_index,
            hanim_nodes,
            hanim_parents,
        )
        frame_entries.append(frame_entry)

    return frame_entries


def _activate_armature_for_export(context, armature_object):
    current_active = context.view_layer.objects.active
    if current_active is not None and current_active.mode != "OBJECT":
        if not bpy.ops.object.mode_set.poll():
            raise RuntimeError(
                f"Cannot leave {current_active.mode} mode before Building export."
            )
        bpy.ops.object.mode_set(mode="OBJECT")

    for selected_object in list(context.selected_objects):
        if selected_object != armature_object:
            selected_object.select_set(False)

    try:
        armature_object.hide_set(False)
    except RuntimeError:
        pass
    armature_object.hide_viewport = False
    armature_object.select_set(True)
    context.view_layer.objects.active = armature_object

    if context.view_layer.objects.active != armature_object:
        raise RuntimeError(f"Could not activate Armature '{armature_object.name}'.")


def resolve_armature_for_export(context):
    active_object = context.object

    if active_object is None or active_object.type != "ARMATURE":
        active_object = next(
            (obj for obj in context.view_layer.objects if obj.type == "ARMATURE"),
            None,
        )

    if active_object is None:
        raise RuntimeError(
            "No Armature object is available in the active View Layer."
        )

    _activate_armature_for_export(context, active_object)
    return active_object


def collect_armature_export_state(armature_object):
    bone_names_sorted = determine_bone_names_sorted(armature_object)
    _activate_armature_for_export(bpy.context, armature_object)

    if not bpy.ops.object.mode_set.poll():
        raise RuntimeError(
            f"Cannot enter Edit Mode for Armature '{armature_object.name}'."
        )

    bpy.ops.object.mode_set(mode="EDIT")
    try:
        if armature_object.mode != "EDIT":
            raise RuntimeError(
                f"Armature '{armature_object.name}' did not enter Edit Mode."
            )
        if len(armature_object.data.edit_bones) != len(bone_names_sorted):
            raise RuntimeError(
                f"Armature '{armature_object.name}' exposes "
                f"{len(armature_object.data.edit_bones)} edit bones for "
                f"{len(bone_names_sorted)} bones."
            )

        hierarchy = []
        rest_matrices = []
        user_data_entries = []
        hanim_data_entries = []

        for bone_name in bone_names_sorted:
            bone = get_bone_by_name(armature_object.data.edit_bones, bone_name)
            if bone is None:
                print(f"[WARN] Bone {bone_name} not found!")
                continue

            user_data_entries.append(bone.get("userData").to_dict() if "userData" in bone else None)
            hanim_data_entries.append(bone.get("hanimPLG").to_dict() if "hanimPLG" in bone else None)

            parent_index = extract_index_from_frame_name(bone.parent.name) if bone.parent else -1
            hierarchy.append(parent_index)

            relative_matrix = edit_bone_to_matrix(bone)
            if bone.parent:
                parent_matrix = edit_bone_to_matrix(bone.parent)
                relative_matrix = parent_matrix.inverted() @ relative_matrix

            rest_matrices.append(relative_matrix)

        return {
            "bone_names_sorted": bone_names_sorted,
            "hierarchy": hierarchy,
            "rest_matrices": rest_matrices,
            "user_data_entries": user_data_entries,
            "hanim_data_entries": hanim_data_entries,
        }
    finally:
        if armature_object.mode == "EDIT" and bpy.ops.object.mode_set.poll():
            bpy.ops.object.mode_set(mode="OBJECT")


def get_bone_index_by_name(bone_names, bone_name):
    for index, current_name in enumerate(bone_names):
        if current_name == bone_name:
            return index
    return -1


def collect_meshes_for_armature(armature_object):
    meshes = [
        obj
        for obj in bpy.data.objects
        if obj.type == "MESH" and any(mod.type == "ARMATURE" and mod.object == armature_object for mod in obj.modifiers)
    ]

    scene = getattr(bpy.context, "scene", None)
    geometry_order = []
    if scene is not None and hasattr(scene, "geometry_tool_items"):
        geometry_order = [entry.mesh_name for entry in scene.geometry_tool_items]

    if geometry_order:
        index_by_name = {name: index for index, name in enumerate(geometry_order)}
        return sorted(
            meshes,
            key=lambda obj: (
                index_by_name.get(obj.name, 10**9),
                int(re.search(r"\d+$", obj.name).group()) if re.search(r"\d+$", obj.name) else 10**9,
                obj.name,
            ),
        )

    return sorted(
        meshes,
        key=lambda obj: int(re.search(r"\d+$", obj.name).group()) if re.search(r"\d+$", obj.name) else -1,
    )


def collect_geometry_export_targets(scene, armature_object):
    ordered_meshes = collect_meshes_for_armature(armature_object)
    targets = []
    seen_mesh_names = set()

    if scene is not None and hasattr(scene, "geometry_tool_items"):
        for entry in scene.geometry_tool_items:
            mesh_object = _resolve_geometry_entry_mesh_object(entry, armature_object)
            if mesh_object is not None:
                if mesh_object.name in seen_mesh_names:
                    continue
                seen_mesh_names.add(mesh_object.name)
                targets.append({"kind": "mesh", "mesh_object": mesh_object})
                continue

            targets.append({"kind": "empty", "entry": entry})

    for mesh_object in ordered_meshes:
        if mesh_object.name in seen_mesh_names:
            continue
        targets.append({"kind": "mesh", "mesh_object": mesh_object})

    return targets


def resolve_empty_geometry_frame_index(entry, bone_names_sorted):
    bone_index_raw = str(_entry_value(entry, "bone_index", "")).strip()
    if bone_index_raw.isdigit():
        frame_index = int(bone_index_raw)
        if 0 <= frame_index < len(bone_names_sorted):
            return frame_index

    mesh_name = _entry_value(entry, "mesh_name", "Empty-Geometry")
    print(f"[WARN] Empty Geometry '{mesh_name}' uebersprungen: ungueltiger Bone Index '{bone_index_raw}'.")
    return -1


def accumulate_rest_matrix(rest_matrices, hierarchy, frame_index):
    accumulated_matrix = rest_matrices[frame_index]
    parent_index = hierarchy[frame_index]
    visited = set()

    while parent_index != -1 and parent_index not in visited:
        visited.add(parent_index)
        accumulated_matrix = rest_matrices[parent_index] @ accumulated_matrix
        parent_index = hierarchy[parent_index]

    return accumulated_matrix


def build_building_export_json(
    context,
    bone_type_data,
    particle_data,
    geometry_data,
    atomic_material_fx_data,
    particle_data_map,
    geometry_source_indices=None,
    strict_mesh_triangles=True,
    geometry_target_names=None,
    include_geometry_texture_coordinates=True,
):
    armature_object = resolve_armature_for_export(context)
    atomic_material_fx_data, particle_data_map = get_building_frame_effects(
        armature_object, atomic_material_fx_data, particle_data_map,
    )
    armature_state = collect_armature_export_state(armature_object)

    bone_names_sorted = armature_state["bone_names_sorted"]
    hierarchy = armature_state["hierarchy"]
    rest_matrices = armature_state["rest_matrices"]

    hanim_layout = None
    if armature_object.get(ALIGN_ANIMATION_TRACKS_PROP):
        hanim_layout = get_building_animation_hanim(armature_object, align=True)

    clump = OrderedDict()
    clump["frames"] = build_building_frame_entries(
        bone_names_sorted,
        hierarchy,
        rest_matrices,
        armature_state["user_data_entries"],
        bone_type_data,
        armature_state["hanim_data_entries"],
        hanim_layout,
    )
    clump["atomics"] = []
    clump["geometries"] = []

    scene = getattr(context, "scene", None)
    target_names = set(geometry_target_names) if geometry_target_names is not None else None
    for target in collect_geometry_export_targets(scene, armature_object):
        if target_names is not None:
            if target["kind"] != "mesh" or target["mesh_object"].name not in target_names:
                continue
        geometry_index = len(clump["geometries"])

        if target["kind"] == "mesh":
            mesh_object = target["mesh_object"]
            if not mesh_object.vertex_groups:
                print(f"[WARN] Mesh ohne Vertex Group uebersprungen: {mesh_object.name}")
                continue

            bone_name = mesh_object.vertex_groups[0].name
            frame_index = get_bone_index_by_name(bone_names_sorted, bone_name)
            if frame_index == -1:
                print(f"[WARN] Bone not found for mesh: {mesh_object.name}")
                continue

            frame_rest_matrix = accumulate_rest_matrix(rest_matrices, hierarchy, frame_index)
            clump["geometries"].append(
                build_building_geometry_payload(
                    mesh_object,
                    frame_rest_matrix.inverted(),
                    geometry_data,
                    strict_mesh_triangles=strict_mesh_triangles,
                    include_texture_coordinates=include_geometry_texture_coordinates,
                )
            )
            if geometry_source_indices is not None:
                geometry_source_indices[mesh_object.name] = geometry_index
        else:
            entry = target["entry"]
            frame_index = resolve_empty_geometry_frame_index(entry, bone_names_sorted)
            if frame_index == -1:
                continue

            clump["geometries"].append(
                build_empty_building_geometry_payload(_geometry_metadata_from_entry(entry))
            )

        geometry_payload = clump["geometries"][geometry_index]

        clump["atomics"].append(
            build_building_atomic_entry(
                frame_index,
                geometry_index,
                particle_data,
                bone_type_data,
                atomic_material_fx_data,
                particle_data_map,
                geometry_has_material_fx=_geometry_payload_has_material_fx(geometry_payload),
            )
        )
    payload = OrderedDict()
    payload["$schema"] = "https://github.com/mcb5637/S5Converter/raw/refs/heads/master/schema.json"
    payload["clump"] = clump
    payload["BuildNum"] = 10
    payload["VersionNum"] = 225282
    payload["ConvertRadians"] = True
    return payload


def collect_building_scene_export_payload(scene):
    bone_type_data = [
        {
            "index": bone.bone_index,
            "name": bone.bone_name,
            "type": bone.bone_type,
            "include_tag": bone.include_tag,
        }
        for bone in scene.bone_items
    ] or None

    particle_data = [
        {"name": particle.bone_index, "type": particle.effect_type}
        for particle in scene.particle_effects
    ] or None

    geometry_data = {
        _geometry_entry_mesh_name(geo): {
            "materials": [
                {
                    "name": mat.name,
                    "ambient": mat.ambient,
                    "specular": mat.specular,
                    "diffuse": mat.diffuse,
                    "uv_trans": mat.uv_trans,
                    "dual_tex": mat.dual_tex,
                    "snow_texture": mat.snow_texture,
                    "secondary_texture_type": mat.secondary_texture_type,
                    "texture_alpha": mat.texture_alpha,
                }
                for mat in geo.materials
            ],
            "bin_mesh_data": geo.bin_mesh_data,
        }
        for geo in scene.geometry_tool_items
    } or None

    return bone_type_data, particle_data, geometry_data


def _geometry_entry_mesh_name(geometry_entry):
    mesh_name = geometry_entry.mesh_name
    mesh_object = getattr(geometry_entry, "mesh_object", None)

    if not getattr(geometry_entry, "linked_to_object", False) or mesh_object is None:
        return mesh_name

    try:
        if mesh_object.type == "MESH":
            return mesh_object.name
    except ReferenceError:
        pass

    return mesh_name


def build_building_export_payload(bone_type_data, particle_data, geometry_data, atomic_material_fx_data, particle_data_map):
    return build_building_export_json(
        bpy.context,
        bone_type_data,
        particle_data,
        geometry_data,
        atomic_material_fx_data,
        particle_data_map,
    )


def write_building_model(path, bone_type_data, particle_data, geometry_data, atomic_material_fx_data, particle_data_map):
    converter_path = get_converter_exe_location()
    payload = build_building_export_payload(
        bone_type_data,
        particle_data,
        geometry_data,
        atomic_material_fx_data,
        particle_data_map,
    )
    raise_for_export_preflight(payload, "Building export preflight failed")
    save_building_model_payload(path, payload, converter_path)


def _ensure_filepath_extension(filepath, extension):
    root, _old_ext = os.path.splitext(filepath)
    return root + extension if root else filepath + extension


class BuildingExportOperator(Operator, ExportHelper):
    bl_idname = "export_model.building"
    bl_label = "Novator-Export-Buidling (.dff/.json)"
    filename_ext = ".dff"
    filter_glob: StringProperty(default="*.dff;*.json", options={"HIDDEN"})
    file_format: EnumProperty(
        name="Format",
        items=(
            ("DFF", ".dff", "Export as .dff"),
            ("JSON", ".json", "Export as .json"),
        ),
        default="DFF",
    )

    def check(self, _context):
        desired_ext = ".dff" if self.file_format == "DFF" else ".json"
        updated_path = _ensure_filepath_extension(self.filepath, desired_ext)
        if updated_path != self.filepath:
            self.filepath = updated_path
            return True
        return False

    def draw(self, _context):
        self.layout.prop(self, "file_format")

    def execute(self, context):
        from . import export_building_model_state

        try:
            material_sync = sync_geometry_tool_materials(context.scene)
        except Exception as exc:
            message = f"Material synchronization failed: {exc}"
            print(f"[Geometry Materials] ERROR: {message}")
            self.report({"ERROR"}, message)
            return {"CANCELLED"}

        if material_sync["errors"]:
            for message in material_sync["errors"]:
                print(f"[Geometry Materials] ERROR: {message}")
            self.report(
                {"ERROR"},
                f"Material synchronization failed for {len(material_sync['errors'])} Geometry entries. "
                "See the Blender Info Log.",
            )
            return {"CANCELLED"}

        for changed_entry in material_sync["changed_entries"]:
            for change in changed_entry["changes"]:
                print(
                    f"[Geometry Materials] Geometry {changed_entry['index'] + 1} "
                    f"({changed_entry['name']}): {change}"
                )

        bone_type_data, particle_data, geometry_data = collect_building_scene_export_payload(context.scene)
        export_path = _ensure_filepath_extension(self.filepath, ".dff" if self.file_format == "DFF" else ".json")
        try:
            export_building_model_state(export_path, bone_type_data, particle_data, geometry_data)
            if material_sync["changed_count"]:
                self.report(
                    {"INFO"},
                    f"Export completed; synchronized materials for "
                    f"{material_sync['changed_count']} Geometry entries.",
                )
            else:
                self.report({"INFO"}, "Export completed; Geometry materials already matched the Scene meshes.")
            return {"FINISHED"}
        except Exception as exc:
            self.report({"ERROR"}, str(exc))
            return {"CANCELLED"}
