import json
import os

from collections import OrderedDict
from itertools import zip_longest

import bpy

from bpy.props import EnumProperty, StringProperty
from bpy.types import Operator
from bpy_extras.io_utils import ExportHelper

from .Comfort.bin_mesh_utils import empty_bin_mesh, validate_bin_mesh
from .Comfort.constants import (
    ATOMIC_EXTENSION_PROP,
    ATOMIC_FRAME_INDEX_PROP,
    FRAME_UNKNOWN_INT_PROP,
    GEOMETRY_USER_DATA_PROP,
    MATERIAL_AMBIENT_PROP,
    MATERIAL_DIFFUSE_PROP,
    MATERIAL_DUAL_TEX_PROP,
    MATERIAL_PAYLOAD_PROP,
    MATERIAL_SPECULAR_PROP,
    MATERIAL_SPEC_TEXTURE_PROP,
    ROOT_HANIM_NODES_PROP,
    ROOT_HANIM_PARENTS_PROP,
    TEXTURE_ALPHA_PROP,
    TEXTURE_NAME_PROP,
    UNIT_ATOMIC_ORDER_PROP,
    UNIT_NORMAL_ATTRIBUTE,
)
from .building_model_export import (
    _build_material_fx_extension,
    _build_texture_payload,
    _collect_triangles,
    _dual_texture_blend_modes,
    _geometry_payload_has_material_fx,
)
from .Comfort.geometry_materials import is_empty_geometry_entry, resolve_geometry_mesh_object
from .Comfort.io_utils import save_building_model_payload
from .Comfort.json_utils import json_loads_or_default, list_or_empty, mapping_or_empty, nested_mapping
from .Comfort.mesh_utils import build_geometry_format, collect_texture_coordinates
from .Comfort.transform_utils import (
    accumulate_rest_matrix,
    bone_name_to_node_id,
    edit_bone_to_matrix,
    get_converter_exe_location,
)
from .Comfort.validation_utils import raise_for_export_preflight


def resolve_unit_armature_for_export(context):
    active_object = context.object
    if active_object is None or active_object.type != "ARMATURE":
        active_object = next((obj for obj in context.scene.objects if obj.type == "ARMATURE"), None)

    if active_object is None:
        raise RuntimeError("Kein Armature-Objekt für den Unit-Export gefunden.")

    context.view_layer.objects.active = active_object
    active_object.select_set(True)
    return active_object


def determine_unit_bone_names_sorted(armature_object):
    bone_names = [bone.name for bone in armature_object.data.bones]
    return sorted(
        bone_names,
        key=lambda name: int(name.split("_")[1]) if len(name.split("_")) > 1 and name.split("_")[1].isdigit() else 10 ** 9,
    )


def collect_unit_armature_export_state(armature_object):
    bone_names_sorted = determine_unit_bone_names_sorted(armature_object)

    if not bpy.ops.object.mode_set.poll():
        raise RuntimeError("Kann nicht in EDIT-Mode wechseln (kein aktives Armature im passenden Kontext).")

    bpy.ops.object.mode_set(mode="EDIT")
    try:
        hierarchy = []
        rest_matrices = []
        hanim_data_entries = []
        frame_unknown_ints = []
        node_ids = []

        for bone_name in bone_names_sorted:
            bone = armature_object.data.edit_bones.get(bone_name)
            if bone is None:
                continue

            parent_index = -1
            if bone.parent is not None and bone.parent.name in bone_names_sorted:
                parent_index = bone_names_sorted.index(bone.parent.name)
            hierarchy.append(parent_index)

            relative_matrix = edit_bone_to_matrix(bone)
            if bone.parent:
                parent_matrix = edit_bone_to_matrix(bone.parent)
                relative_matrix = parent_matrix.inverted() @ relative_matrix
            rest_matrices.append(relative_matrix)

            hanim_data = bone.get("hanimData")
            hanim_data_entries.append(hanim_data.to_dict() if hanim_data is not None else None)
            frame_unknown_ints.append(int(bone.get(FRAME_UNKNOWN_INT_PROP, 0)))
            node_ids.append(bone_name_to_node_id(bone_name))

        return {
            "bone_names_sorted": bone_names_sorted,
            "hierarchy": hierarchy,
            "rest_matrices": rest_matrices,
            "hanim_data_entries": hanim_data_entries,
            "frame_unknown_ints": frame_unknown_ints,
            "node_ids": node_ids,
            "root_hanim_nodes": json_loads_or_default(armature_object.get(ROOT_HANIM_NODES_PROP, "null"), None),
            "root_hanim_parents": json_loads_or_default(armature_object.get(ROOT_HANIM_PARENTS_PROP, "null"), None),
        }
    finally:
        bpy.ops.object.mode_set(mode="OBJECT")


def _stored_node_indices(nodes):
    return {
        node["nodeID"]: node["nodeIndex"]
        for node in (nodes or [])
        if isinstance(node, dict)
        and isinstance(node.get("nodeID"), int)
        and isinstance(node.get("nodeIndex"), int)
        and node["nodeIndex"] >= 0
    }


def _build_unit_hanim_nodes(node_ids, hierarchy, root_hanim_nodes=None, root_hanim_parents=None):
    frames_by_id = {}
    for frame_index, node_id in enumerate(node_ids):
        if node_id != -1:
            if node_id in frames_by_id:
                raise RuntimeError(f"Unit-Export: HAnim-Node-ID {node_id} ist mehrfach vergeben.")
            frames_by_id[node_id] = frame_index

    original_indices = _stored_node_indices(root_hanim_nodes)
    original_ids_by_index = {index: node_id for node_id, index in original_indices.items()}
    has_original_tree = (
        isinstance(root_hanim_parents, list)
        and len(original_indices) == len(root_hanim_nodes or []) == len(root_hanim_parents)
        and set(original_ids_by_index) == set(range(len(original_indices)))
        and all(isinstance(parent, int) and -1 <= parent < len(original_indices) for parent in root_hanim_parents)
    )
    if has_original_tree and original_indices.keys() == frames_by_id.keys():
        return root_hanim_nodes, root_hanim_parents, {
            frame_index: original_indices[node_id] for node_id, frame_index in frames_by_id.items()
        }

    def parent_frame_for_node(node_id, frame_index):
        if has_original_tree and node_id in original_indices:
            # Preserve the imported HAnim parent override. If an intermediate
            # node was deleted, connect to its nearest surviving HAnim ancestor.
            index = original_indices[node_id]
            seen = {index}
            while (parent_index := root_hanim_parents[index]) != -1:
                if parent_index in seen:
                    raise RuntimeError("Unit-Export: Gespeicherte HAnim-Hierarchie enthält einen Zyklus.")
                parent_id = original_ids_by_index[parent_index]
                if parent_id in frames_by_id:
                    return frames_by_id[parent_id]
                seen.add(parent_index)
                index = parent_index

        # New nodes and rigs without usable imported metadata follow the live
        # Blender frame hierarchy, skipping frames with no HAnim node.
        parent_frame = hierarchy[frame_index]
        while parent_frame != -1 and node_ids[parent_frame] == -1:
            parent_frame = hierarchy[parent_frame]
        return parent_frame

    children_by_parent = {}
    for node_id in sorted(frames_by_id, key=lambda node_id: original_indices.get(node_id, float("inf"))):
        frame_index = frames_by_id[node_id]
        parent_frame = parent_frame_for_node(node_id, frame_index)
        children_by_parent.setdefault(parent_frame, []).append(frame_index)

    nodes = []
    parents = []
    frame_index_to_node_index = {}

    def append_children(parent_frame, parent_index):
        children = children_by_parent.get(parent_frame, [])
        for frame_index in children:
            node_index = len(nodes)
            frame_index_to_node_index[frame_index] = node_index
            nodes.append({
                "flags": {
                    "HasChildren": frame_index in children_by_parent,
                    "LastSibling": frame_index == children[-1],
                },
                "nodeID": node_ids[frame_index],
                "nodeIndex": node_index,
            })
            parents.append(parent_index)
            append_children(frame_index, node_index)

    append_children(-1, -1)
    if len(frame_index_to_node_index) != len(frames_by_id):
        raise RuntimeError("Unit-Export: HAnim-Hierarchie enthält einen Zyklus oder nicht erreichbare Bones.")
    return nodes, parents, frame_index_to_node_index


def build_unit_frame_entries(
    hierarchy,
    rest_matrices,
    hanim_data_entries,
    node_ids,
    root_hanim_nodes=None,
    root_hanim_parents=None,
    frame_unknown_ints=None,
):
    hanim_nodes, hanim_parents, frame_index_to_node_index = _build_unit_hanim_nodes(
        node_ids,
        hierarchy,
        root_hanim_nodes,
        root_hanim_parents,
    )
    root_frame_index = next(
        (frame_index for frame_index, node_id in enumerate(node_ids) if node_id == 2000),
        next((frame_index for frame_index, node_id in enumerate(node_ids) if node_id != -1), 0),
    )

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
            {"x": rotation[0][0], "y": rotation[0][1], "z": rotation[0][2]},
            {"x": rotation[1][0], "y": rotation[1][1], "z": rotation[1][2]},
            {"x": rotation[2][0], "y": rotation[2][1], "z": rotation[2][2]},
        ]
        frame_entry["frame"]["UnknownIntProbablyUnused"] = (
            int(frame_unknown_ints[frame_index])
            if frame_unknown_ints is not None and frame_index < len(frame_unknown_ints)
            else 0
        )

        extension = OrderedDict()
        if frame_index != 0 and node_id != -1:
            if hanim_data_entries[frame_index] is not None:
                extension["hanimPLG"] = dict(hanim_data_entries[frame_index], nodeID=node_id)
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

        frame_entry["extension"] = extension
        frame_entries.append(frame_entry)

    return frame_entries, frame_index_to_node_index


def collect_unit_meshes_for_armature(armature_object):
    meshes = [
        obj
        for obj in bpy.data.objects
        if obj.type == "MESH" and any(mod.type == "ARMATURE" and mod.object == armature_object for mod in obj.modifiers)
    ]

    return sorted(
        meshes,
        key=lambda mesh: (
            int(mesh.get(UNIT_ATOMIC_ORDER_PROP, 10 ** 9)),
            mesh.name,
        ),
    )


def _collect_unit_normals(mesh_object):
    normal_attribute = mesh_object.data.attributes.get(UNIT_NORMAL_ATTRIBUTE)
    if (
        normal_attribute is not None
        and normal_attribute.domain == "POINT"
        and normal_attribute.data_type == "FLOAT_VECTOR"
        and len(normal_attribute.data) == len(mesh_object.data.vertices)
    ):
        normals = []
        for vertex, attribute_value in zip(mesh_object.data.vertices, normal_attribute.data):
            normal = attribute_value.vector
            if normal.length_squared <= 1.0e-12:
                normal = vertex.normal
            normals.append(OrderedDict((("x", normal.x), ("y", normal.y), ("z", normal.z))))
        return normals

    return [
        OrderedDict((("x", vertex.normal.x), ("y", vertex.normal.y), ("z", vertex.normal.z)))
        for vertex in mesh_object.data.vertices
    ]


def _collect_unit_vertices(mesh_object):
    return [
        OrderedDict((("x", vertex.co.x), ("y", vertex.co.y), ("z", vertex.co.z)))
        for vertex in mesh_object.data.vertices
    ]


def _collect_unit_sphere(mesh_object):
    for child in mesh_object.children:
        if child.type == "MESH" and child.get("s5_sphere_type") == "SelectionSphere":
            return {
                "x": float(child.location.x),
                "y": float(child.location.y),
                "z": float(child.location.z),
                "radius": float(child.dimensions.x / 2.0),
            }
    return None


def _collect_unit_triangles(mesh_object):
    triangles_raw = mesh_object.get("s5_triangles")
    if triangles_raw:
        try:
            stored_triangles = json.loads(triangles_raw, object_pairs_hook=OrderedDict)
            if isinstance(stored_triangles, list) and stored_triangles:
                return stored_triangles
        except Exception:
            pass

    return _collect_triangles(mesh_object, strict=False)


def _material_prop(material, key, default):
    return material.get(key, default) if material is not None else default


def _apply_geometry_material(payload, entry):
    if entry is None:
        return payload

    textures = list_or_empty(payload.get("textures"))
    texture = mapping_or_empty(textures[0]) if textures else {}
    texture_name = entry.name.strip()
    # Unit import uses "Unknown" in Geometry Tools for an untextured material.
    if not textures and texture_name == "Unknown":
        texture_name = ""
    if texture:
        if texture_name:
            texture["texture"] = texture_name
        texture["textureAlpha"] = entry.texture_alpha
    elif texture_name:
        payload["textures"] = [_build_texture_payload(entry)]

    surface_props = mapping_or_empty(payload.get("SurfaceProps"))
    for key in ("ambient", "specular", "diffuse"):
        enabled = getattr(entry, key)
        if key not in surface_props or bool(surface_props[key]) != enabled:
            surface_props[key] = int(enabled)
    payload["SurfaceProps"] = surface_props

    extension = mapping_or_empty(payload.get("extension"))
    fx_data = nested_mapping(extension, "MaterialFXMat", "Data1")
    current_type = fx_data.get("Type")
    if entry.uv_trans:
        desired_type = "UVTransformMat"
    elif entry.dual_tex:
        desired_type = "DualTexture"
    else:
        desired_type = None

    if desired_type != current_type and (
        desired_type or current_type in {"UVTransformMat", "DualTexture"}
    ):
        extension.pop("MaterialFXMat", None)
        extension.pop("MaterialUVAnim", None)
        extension.update(_build_material_fx_extension(entry))
        fx_data = nested_mapping(extension, "MaterialFXMat", "Data1")
    if desired_type == "DualTexture":
        if entry.snow_texture != "No data":
            secondary_texture = mapping_or_empty(fx_data.get("Texture1"))
            if secondary_texture:
                secondary_texture["texture"] = entry.snow_texture
            else:
                fx_data["Texture1"] = _build_material_fx_extension(entry)["MaterialFXMat"]["Data1"]["Texture1"]
        blend_modes = _dual_texture_blend_modes(entry)
        if blend_modes is not None:
            fx_data["SrcBlendMode"], fx_data["DstBlendMode"] = blend_modes
    payload["extension"] = extension

    return payload


def _build_unit_material_payloads(mesh_object, geometry_entry=None):
    geometry_materials = geometry_entry.materials if geometry_entry is not None else ()
    materials = []
    scene_materials = (slot.material for slot in mesh_object.material_slots)
    for material, entry in zip_longest(scene_materials, geometry_materials):
        if material is None and entry is None:
            continue

        raw_template = _material_prop(material, MATERIAL_PAYLOAD_PROP, None)
        material_payload = json_loads_or_default(raw_template, None)
        if isinstance(material_payload, dict):
            materials.append(_apply_geometry_material(material_payload, entry))
            continue

        material_payload = OrderedDict()
        material_payload["color"] = {"alpha": 255, "red": 255, "green": 255, "blue": 255}
        material_payload["UnknownInt1"] = 0
        material_payload["UnknownInt2"] = 237627844
        material_payload["SurfaceProps"] = {
            "ambient": int(_material_prop(material, MATERIAL_AMBIENT_PROP, 1)),
            "specular": int(_material_prop(material, MATERIAL_SPECULAR_PROP, 0)),
            "diffuse": int(_material_prop(material, MATERIAL_DIFFUSE_PROP, 1)),
        }

        extension = OrderedDict()
        if bool(_material_prop(material, MATERIAL_DUAL_TEX_PROP, False)):
            extension["MaterialFXMat"] = {
                "Data1": {
                    "Type": "DualTexture",
                    "Texture1": {
                        "texture": _material_prop(material, MATERIAL_SPEC_TEXTURE_PROP, ""),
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
                    "SrcBlendMode": "rwBLENDSRCALPHA",
                    "DstBlendMode": "rwBLENDINVSRCALPHA",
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
        material_payload["extension"] = extension

        texture = OrderedDict()
        texture_name = _material_prop(material, TEXTURE_NAME_PROP, getattr(material, "name", ""))
        texture_alpha = _material_prop(material, TEXTURE_ALPHA_PROP, "")
        texture["texture"] = texture_name
        texture["textureAlpha"] = texture_alpha
        texture["FilterAddressing"] = {
            "FilterMode": "Linear_MipMap_Linear",
            "AddressModeU": "Wrap",
            "AddressModeV": "Wrap",
        }
        texture["UnusedInt1"] = 0
        texture["extension"] = {}
        if texture_alpha == texture_name + "alpha":
            texture["TextureAlphaPadding"] = [0, 0]
            texture["TexPadding"] = [0, 0, 0]
        else:
            texture["TextureAlphaPadding"] = [0, 7, 46, 196]
            texture["TexPadding"] = [0, 0]

        material_payload["textures"] = [texture]
        materials.append(_apply_geometry_material(material_payload, entry))

    return materials


def _matrix_column_to_vector(matrix, column_index):
    return {
        "x": float(matrix[0][column_index]),
        "y": float(matrix[1][column_index]),
        "z": float(matrix[2][column_index]),
    }


def _matrix_to_skin_matrix(matrix, template=None):
    template = template if isinstance(template, dict) else {}
    template_flags = template.get("Flags")
    if not isinstance(template_flags, dict):
        template_flags = {}

    return {
        "Pad1": int(template.get("Pad1", 0)),
        "Pad2": int(template.get("Pad2", 0)),
        "Pad3": int(template.get("Pad3", 0)),
        "Right": _matrix_column_to_vector(matrix, 0),
        "Up": _matrix_column_to_vector(matrix, 1),
        "At": _matrix_column_to_vector(matrix, 2),
        "Pos": _matrix_column_to_vector(matrix, 3),
        "Flags": {
            "Normal": bool(template_flags.get("Normal", True)),
            "Orthogonal": bool(template_flags.get("Orthogonal", True)),
            "Identity": bool(template_flags.get("Identity", False)),
        },
    }


def _pack_unit_bone_indices(node_indices):
    padded = list(node_indices[:4])
    while len(padded) < 4:
        padded.append(0)
    return (
        int(padded[0]) |
        (int(padded[1]) << 8) |
        (int(padded[2]) << 16) |
        (int(padded[3]) << 24)
    )


def _remap_unit_skin_split_data(split_data, original_indices, used_node_indices, mesh_name):
    remap = split_data.get("MeshBoneRemapIndices")
    mesh_runs = split_data.get("MeshBoneRLECount")
    runs = split_data.get("MeshBoneRLE")
    error = f"Unit-Export: Skin-SplitData von '{mesh_name}' kann nicht auf das geänderte Rig übertragen werden"
    if not all(isinstance(values, list) for values in (remap, mesh_runs, runs)):
        raise RuntimeError(f"{error}. Die gespeicherten Tabellen sind unvollständig.")
    if len(mesh_runs) % 2 or len(runs) % 2:
        raise RuntimeError(f"{error}. Ungültige Run-Length-Tabelle.")
    if any(not -1 <= index < len(remap) for index in original_indices):
        raise RuntimeError(f"{error}. Ungültiger ursprünglicher Bone-Index.")
    if any(original_indices[index] == -1 for index in used_node_indices):
        raise RuntimeError(f"{error}. Ein neuer Bone mit Gewichten fehlt in der ursprünglichen Aufteilung.")

    new_by_original = {old: new for new, old in enumerate(original_indices) if old != -1}
    new_mesh_runs = []
    new_runs = []
    for offset, count in zip(mesh_runs[::2], mesh_runs[1::2]):
        if not 0 <= offset <= offset + count <= len(runs) // 2:
            raise RuntimeError(f"{error}. Ein Mesh verweist auf ungültige Runs.")
        mesh_nodes = set()
        for run in range(offset, offset + count):
            start, length = runs[2 * run:2 * run + 2]
            if not 0 <= start <= start + length <= len(remap):
                raise RuntimeError(f"{error}. Ein Run verweist auf ungültige Bones.")
            mesh_nodes.update(new_by_original[i] for i in range(start, start + length) if i in new_by_original)

        # Each run stores a consecutive range of global indices. Local
        # palette slots stay attached to the same bones after compaction.
        first_run = len(new_runs) // 2
        for index in sorted(mesh_nodes):
            if len(new_runs) // 2 > first_run and new_runs[-2] + new_runs[-1] == index:
                new_runs[-1] += 1
            else:
                new_runs.extend((index, 1))
        new_mesh_runs.extend((first_run, len(new_runs) // 2 - first_run))
    if any(value > 255 for value in new_mesh_runs + new_runs):
        raise RuntimeError(f"{error}. Die neuen Runs überschreiten das Byte-Limit.")

    return dict(
        split_data,
        MeshBoneRemapIndices=[remap[index] if index != -1 else 255 for index in original_indices],
        MeshBoneRLECount=new_mesh_runs,
        MeshBoneRLE=new_runs,
    )


def _collect_unit_skin_payload(
    mesh_object, bone_names_sorted, frame_index_to_node_index, rest_matrices, hierarchy,
    original_node_indices_by_frame=None,
):
    stored_skin_payload = json_loads_or_default(mesh_object.get("s5_skin_plg", "null"), {})
    if not isinstance(stored_skin_payload, dict):
        stored_skin_payload = {}

    vertex_bone_indices = []
    vertex_bone_weights = []
    used_node_indices = []
    used_node_index_set = set()
    max_weight = 0

    for vertex in mesh_object.data.vertices:
        assignments = []
        for group in vertex.groups:
            if group.weight <= 0.0:
                continue

            group_name = mesh_object.vertex_groups[group.group].name
            if group_name not in bone_names_sorted:
                continue

            frame_index = bone_names_sorted.index(group_name)
            node_index = frame_index_to_node_index.get(frame_index)
            if node_index is None:
                continue

            assignments.append((node_index, float(group.weight)))

        assignments.sort(key=lambda item: item[1], reverse=True)
        assignments = assignments[:4]

        weight_sum = sum(weight for _node_index, weight in assignments)
        if weight_sum > 0.0:
            assignments = [(node_index, weight / weight_sum) for node_index, weight in assignments]
        max_weight = max(max_weight, len(assignments))

        packed_indices = []
        packed_weights = {"w0": 0.0, "w1": 0.0, "w2": 0.0, "w3": 0.0}
        for slot_index, (node_index, weight) in enumerate(assignments):
            if node_index not in used_node_index_set:
                used_node_index_set.add(node_index)
                used_node_indices.append(node_index)
            packed_indices.append(node_index)
            packed_weights[f"w{slot_index}"] = float(weight)

        vertex_bone_indices.append(_pack_unit_bone_indices(packed_indices))
        vertex_bone_weights.append(packed_weights)

    stored_skin_matrices = stored_skin_payload.get("SkinToBoneMatrices", [])
    if not isinstance(stored_skin_matrices, list):
        stored_skin_matrices = []

    skin_to_bone_matrices = []
    matrix_template_indices = []
    for frame_index, node_index in sorted(frame_index_to_node_index.items(), key=lambda item: item[1]):
        world_matrix = accumulate_rest_matrix(rest_matrices, hierarchy, frame_index)
        template_index = (
            node_index if original_node_indices_by_frame is None
            else original_node_indices_by_frame.get(frame_index, -1)
        )
        matrix_template_indices.append(template_index)
        matrix_template = stored_skin_matrices[template_index] if 0 <= template_index < len(stored_skin_matrices) else None
        skin_to_bone_matrices.append(_matrix_to_skin_matrix(world_matrix.inverted(), matrix_template))

    skin_payload = {
        "MaxWeight": max_weight,
        "UsedBones": used_node_indices,
        "VertexBoneIndices": vertex_bone_indices,
        "VertexBoneWeights": vertex_bone_weights,
        "SkinToBoneMatrices": skin_to_bone_matrices,
    }

    stored_split_data = stored_skin_payload.get("SplitData")
    if isinstance(stored_split_data, dict):
        has_split_tables = any(
            stored_split_data.get(key)
            for key in ("MeshBoneRemapIndices", "MeshBoneRLECount", "MeshBoneRLE")
        )
        if has_split_tables and matrix_template_indices != list(range(len(stored_skin_matrices))):
            if original_node_indices_by_frame is None:
                raise RuntimeError(
                    f"Unit-Export: Die ursprünglichen HAnim-Indizes für die Skin-SplitData "
                    f"von '{mesh_object.name}' fehlen."
                )
            stored_split_data = _remap_unit_skin_split_data(
                stored_split_data, matrix_template_indices, used_node_indices, mesh_object.name
            )
        skin_payload["SplitData"] = stored_split_data

    return skin_payload


def build_unit_geometry_payload(
    mesh_object, bone_names_sorted, frame_index_to_node_index, rest_matrices, hierarchy,
    original_node_indices_by_frame=None, geometry_entry=None,
):
    vertex_count = len(mesh_object.data.vertices)
    payload = OrderedDict()

    morph_target = OrderedDict()
    morph_target["vertices"] = _collect_unit_vertices(mesh_object)
    morph_target["normals"] = _collect_unit_normals(mesh_object)
    sphere = _collect_unit_sphere(mesh_object)
    if sphere is not None:
        morph_target["sphere"] = sphere

    payload["morphTargets"] = [morph_target]
    payload["textureCoordinates"] = collect_texture_coordinates(mesh_object, vertex_count)
    payload["format"] = build_geometry_format(mesh_object, payload["textureCoordinates"])
    payload["materials"] = _build_unit_material_payloads(mesh_object, geometry_entry)

    tool_bin_mesh = getattr(geometry_entry, "bin_mesh_data", "")
    if tool_bin_mesh and tool_bin_mesh not in {"No data", "Empty-Geometry"}:
        # The Geometry Tools BinMesh and any regeneration use the current faces.
        payload["triangles"] = _collect_triangles(mesh_object)
        report = validate_bin_mesh(mesh_object, tool_bin_mesh, len(payload["materials"]))
        if report["valid"]:
            bin_mesh_plg = report["bin_mesh"]
        else:
            print(
                f"[WARN] BinMesh for '{mesh_object.name}' is invalid and will be regenerated by S5Converter: "
                + "; ".join(report["errors"][:3])
            )
            bin_mesh_plg = empty_bin_mesh()
    else:
        payload["triangles"] = _collect_unit_triangles(mesh_object)
        imported_bin_mesh = json_loads_or_default(mesh_object.get("s5_bin_mesh_plg"), None)
        bin_mesh_plg = mapping_or_empty(imported_bin_mesh) or empty_bin_mesh()

    extension_payload = {
        "BinMeshPLG": bin_mesh_plg,
        "SkinPLG": _collect_unit_skin_payload(
            mesh_object,
            bone_names_sorted,
            frame_index_to_node_index,
            rest_matrices,
            hierarchy,
            original_node_indices_by_frame,
        ),
    }
    if GEOMETRY_USER_DATA_PROP in mesh_object:
        try:
            extension_payload["userDataPLG"] = json.loads(mesh_object[GEOMETRY_USER_DATA_PROP])
        except Exception:
            pass

    payload["extension"] = extension_payload
    return payload


def build_unit_atomic_entry(mesh_object, geometry_index):
    atomic_entry = OrderedDict()
    atomic_entry["frameIndex"] = int(mesh_object.get(ATOMIC_FRAME_INDEX_PROP, 0))
    atomic_entry["geometryIndex"] = geometry_index
    atomic_entry["Flags"] = {
        "CollisionTest": True,
        "RenderShadow": False,
        "Render": True,
    }
    atomic_entry["UnknownInt1"] = 0
    try:
        atomic_entry["extension"] = json_loads_or_default(mesh_object.get(ATOMIC_EXTENSION_PROP, "null"), {})
    except Exception:
        atomic_entry["extension"] = {}
    return atomic_entry


def build_unit_export_json(context):
    armature_object = resolve_unit_armature_for_export(context)
    armature_state = collect_unit_armature_export_state(armature_object)

    bone_names_sorted = armature_state["bone_names_sorted"]
    hierarchy = armature_state["hierarchy"]
    rest_matrices = armature_state["rest_matrices"]
    hanim_data_entries = armature_state["hanim_data_entries"]
    node_ids = armature_state["node_ids"]
    original_indices = _stored_node_indices(armature_state["root_hanim_nodes"])
    original_node_indices_by_frame = (
        {frame: original_indices[node_id] for frame, node_id in enumerate(node_ids) if node_id in original_indices}
        if original_indices else None
    )

    frame_entries, frame_index_to_node_index = build_unit_frame_entries(
        hierarchy,
        rest_matrices,
        hanim_data_entries,
        node_ids,
        armature_state["root_hanim_nodes"],
        armature_state["root_hanim_parents"],
        frame_unknown_ints=armature_state["frame_unknown_ints"],
    )

    meshes = collect_unit_meshes_for_armature(armature_object)
    if not meshes:
        raise RuntimeError("Keine mit der Armature verbundene Unit-Meshes für den Export gefunden.")

    geometry_entries = {}
    for entry in getattr(context.scene, "geometry_tool_items", ()):
        mesh_object = resolve_geometry_mesh_object(entry)
        if mesh_object is None or is_empty_geometry_entry(entry, mesh_object):
            continue
        existing_entry = geometry_entries.get(mesh_object.name)
        if existing_entry is None or (
            existing_entry.mesh_object != mesh_object and entry.mesh_object == mesh_object
        ):
            geometry_entries[mesh_object.name] = entry

    geometries = []
    atomics = []
    for geometry_index, mesh_object in enumerate(meshes):
        geometry = build_unit_geometry_payload(
            mesh_object,
            bone_names_sorted,
            frame_index_to_node_index,
            rest_matrices,
            hierarchy,
            original_node_indices_by_frame,
            geometry_entry=geometry_entries.get(mesh_object.name),
        )
        geometries.append(geometry)
        atomic = build_unit_atomic_entry(mesh_object, geometry_index)
        if _geometry_payload_has_material_fx(geometry):
            atomic["extension"].setdefault("MaterialFXAtomic_EffectsEnabled", True)
        atomics.append(atomic)

    clump = OrderedDict()
    clump["frames"] = frame_entries
    clump["atomics"] = atomics
    clump["geometries"] = geometries
    clump["Lights"] = []
    clump["extension"] = {}

    payload = OrderedDict()
    payload["$schema"] = "https://github.com/mcb5637/S5Converter/raw/refs/heads/master/schema.json"
    payload["clump"] = clump
    payload["BuildNum"] = 45
    payload["VersionNum"] = 225282
    payload["ConvertRadians"] = True
    return payload


def _ensure_filepath_extension(filepath, extension):
    root, _old_ext = os.path.splitext(filepath)
    return root + extension if root else filepath + extension


def write_unit_model(path, context):
    converter_path = get_converter_exe_location()
    payload = build_unit_export_json(context)
    raise_for_export_preflight(payload, "Unit export preflight failed")
    save_building_model_payload(path, payload, converter_path)


class UnitExportOperator(Operator, ExportHelper):
    bl_idname = "export_model.unit"
    bl_label = "Novator-Export-Unit (.dff/.json)"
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
        from . import export_unit_model_state

        export_path = _ensure_filepath_extension(self.filepath, ".dff" if self.file_format == "DFF" else ".json")
        try:
            export_unit_model_state(export_path, context)
            return {"FINISHED"}
        except Exception as exc:
            self.report({"ERROR"}, str(exc))
            return {"CANCELLED"}
