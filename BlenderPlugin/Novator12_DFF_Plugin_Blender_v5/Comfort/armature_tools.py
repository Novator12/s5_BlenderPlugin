import json
import re
from uuid import uuid4

import bpy

from ..building_model_export import BUILDING_FRAME_EFFECTS_PROP, get_building_frame_effects
from .anim_utils import collect_action_fcurves
from .constants import ATOMIC_FRAME_INDEX_PROP, BONE_NAME_PADDING
from .transform_utils import bone_name_to_node_id


FRAME_NAME = re.compile(r"(frame_)([0-9]{%d})(_-?[0-9]+)?" % BONE_NAME_PADDING)
POSE_BONE_PATH = re.compile(r'^pose\.bones\["([^"]+)"\]')


def _numbered_bones(armature):
    bones = armature.data.bones
    if not bones:
        raise ValueError("The active armature has no bones.")
    if len(bones) > 10 ** BONE_NAME_PADDING:
        raise ValueError(f"The armature exceeds the {BONE_NAME_PADDING}-digit frame index limit.")

    indices = {}
    seen = set()
    for bone in bones:
        match = FRAME_NAME.fullmatch(bone.name)
        if match is None:
            raise ValueError(f"'{bone.name}' needs a frame_NNN or frame_NNN_NodeID name.")
        index = int(match[2])
        if index in seen:
            raise ValueError(f"Frame index {index:03d} is used more than once. Give each bone a unique index first.")
        seen.add(index)
        indices[bone.name] = index

    roots = [bone for bone in bones if bone.parent is None]
    if len(roots) != 1:
        raise ValueError(f"The DFF needs one root bone. This armature has {len(roots)}.")
    return indices, roots[0]


def _hierarchy_order(root, indices):
    pending = [root]
    while pending:
        bone = pending.pop()
        yield bone
        pending.extend(sorted(bone.children, key=lambda child: indices[child.name], reverse=True))


def _linked_meshes(armature):
    return {
        obj for obj in bpy.data.objects
        if obj.type == "MESH"
        and any(mod.type == "ARMATURE" and mod.object == armature for mod in obj.modifiers)
    }


def _index_updates(armature, meshes, new_indices):
    updates = []
    for scene in armature.users_scene:
        scene_items = [*scene.bone_items, *scene.particle_effects]
        scene_items.extend(item for item in scene.geometry_tool_items if not item.mesh_object)
        shared_scene = any(obj.type == "ARMATURE" and obj != armature for obj in scene.objects)
        for item in scene_items:
            value = item.bone_index.strip()
            if value.isascii() and value.isdecimal() and int(value) in new_indices:
                new_index = new_indices[int(value)]
                if new_index != int(value):
                    if shared_scene:
                        raise ValueError(f"Scene '{scene.name}' has multiple armatures and shared frame-index settings.")
                    updates.append((item, str(new_index)))
        for item in scene.geometry_tool_items:
            value = item.bone_index.strip()
            if item.mesh_object in meshes and value.isascii() and value.isdecimal():
                index = int(value)
                if index in new_indices and new_indices[index] != index:
                    updates.append((item, str(new_indices[index])))
    return updates


def _unassigned_action_updates(armature, indices, names):
    if any(obj.type == "ARMATURE" and obj != armature for obj in bpy.data.objects):
        return []

    updates = []
    for action in bpy.data.actions:
        if not action.is_editable or action.users != int(action.use_fake_user):
            continue
        curves = collect_action_fcurves(action)
        matches = [(curve, POSE_BONE_PATH.match(curve.data_path)) for curve in curves]
        if not all(match is None or match[1] in indices for _, match in matches):
            continue
        for curve, match in matches:
            if match is not None and match[1] in names:
                path = f'pose.bones["{names[match[1]]}"]{curve.data_path[match.end():]}'
                updates.append((curve, path))
    return updates


def _renumber(armature, indices, root):
    ordered = list(_hierarchy_order(root, indices))
    new_indices = {indices[bone.name]: index for index, bone in enumerate(ordered)}
    renames = [
        (bone, bone.name, f"frame_{index:0{BONE_NAME_PADDING}d}" + bone.name[6 + BONE_NAME_PADDING:])
        for index, bone in enumerate(ordered)
        if indices[bone.name] != index
    ]
    if not renames:
        return 0

    if any(obj.type == "ARMATURE" and obj != armature and obj.data == armature.data
           for obj in bpy.data.objects):
        raise ValueError("Make the armature data single-user before repairing its frame numbers.")

    meshes = _linked_meshes(armature)
    names = {old: new for _, old, new in renames}
    for mesh in meshes:
        if not mesh.is_editable:
            raise ValueError(f"Linked mesh '{mesh.name}' is read-only.")
        collision = next((name for name in names.values() if name in mesh.vertex_groups and name not in names), None)
        if collision:
            raise ValueError(f"Mesh '{mesh.name}' already has an unrelated vertex group named '{collision}'.")

    index_updates = _index_updates(armature, meshes, new_indices)
    atomic_updates = [
        (mesh, new_indices[old_index])
        for mesh in meshes
        if (old_index := mesh.get(ATOMIC_FRAME_INDEX_PROP)) in new_indices
        and new_indices[old_index] != old_index
    ]
    action_updates = _unassigned_action_updates(armature, indices, names)
    from .. import AtomicMaterialFX_Data, ParticleDataList

    frame_effects = get_building_frame_effects(armature, AtomicMaterialFX_Data, ParticleDataList)
    effect_data = json.dumps([
        {new_indices[index]: data for index, data in mapping.items() if index in new_indices}
        for mapping in frame_effects
    ]) if any(frame_effects) else None

    # Blender updates bound vertex groups, constraints and assigned animation paths on a bone rename.
    # Temporary names keep either phase from colliding with an existing bone name.
    temporary_prefix = f"__s5_renumber_{uuid4().hex}_"
    for index, (bone, _, _) in enumerate(renames):
        bone.name = temporary_prefix + str(index)
    for bone, _, new_name in renames:
        bone.name = new_name

    for item, new_index in index_updates:
        item.bone_index = new_index
    for mesh, new_index in atomic_updates:
        mesh[ATOMIC_FRAME_INDEX_PROP] = new_index
    for curve, new_path in action_updates:
        curve.data_path = new_path
    if effect_data is not None:
        armature[BUILDING_FRAME_EFFECTS_PROP] = effect_data
    return len(renames)


def _has_active_armature(context):
    obj = context.object
    return obj is not None and obj.type == "ARMATURE" and obj.mode in {"OBJECT", "POSE"}


class ARMATURE_OT_validate_s5_hierarchy(bpy.types.Operator):
    bl_idname = "armature.s5_validate_hierarchy"
    bl_label = "Validate Hierachie"
    bl_description = "Check DFF frame numbering, parent order and duplicate HAnim NodeIDs"

    @classmethod
    def poll(cls, context):
        return _has_active_armature(context)

    def execute(self, context):
        armature = context.object
        try:
            indices, _ = _numbered_bones(armature)
        except ValueError as exc:
            problems = [str(exc)]
        else:
            problems = [
                f"'{bone.name}' loads before its parent '{bone.parent.name}'."
                for bone in armature.data.bones
                if bone.parent and indices[bone.parent.name] >= indices[bone.name]
            ]
            if sorted(indices.values()) != list(range(len(indices))):
                problems.append("Frame indices must run consecutively from 000.")

        bones_by_node_id = {}
        for bone in armature.data.bones:
            if FRAME_NAME.fullmatch(bone.name) is None:
                continue
            node_id = bone_name_to_node_id(bone.name)
            if node_id != -1:
                bones_by_node_id.setdefault(node_id, []).append(bone.name)
        for node_id, bone_names in sorted(bones_by_node_id.items()):
            if len(bone_names) > 1:
                names = "\n".join(f"  {name}" for name in sorted(bone_names))
                problems.append(f"Duplicate HAnim NodeID {node_id}:\n{names}")

        lines = [f"Armature: {armature.name} ({len(armature.data.bones)} frames)"]
        if problems:
            lines.extend(f"ERROR: {problem}" for problem in problems)
            for problem in problems:
                print(f"[Armature Tools] {problem}")
            self.report({"WARNING"}, f"Hierarchy validation found {len(problems)} issue(s). See Armature Tools.")
        else:
            lines.append("OK: Frame indices are unique and consecutive.")
            lines.append("OK: Each parent loads before its children.")
            lines.append("OK: HAnim NodeIDs are unique.")
            self.report({"INFO"}, f"Hierarchy is valid ({len(indices)} frames).")

        context.window_manager.s5_hierarchy_validation_armature = armature.data
        context.window_manager.s5_hierarchy_validation_report = "\n".join(lines)
        return {"FINISHED"}


class ARMATURE_OT_repair_s5_hierarchy(bpy.types.Operator):
    bl_idname = "armature.s5_repair_hierarchy"
    bl_label = "Renumerate Bone Hierachie"
    bl_description = "Renumber bones from 000 in parent-first branch order and keep the HAnim node IDs"
    bl_options = {"REGISTER", "UNDO"}

    @classmethod
    def poll(cls, context):
        if not _has_active_armature(context):
            cls.poll_message_set("Select an armature in Object Mode or Pose Mode.")
            return False
        if not context.object.is_editable or not context.object.data.is_editable:
            cls.poll_message_set("The selected armature must be editable.")
            return False
        return True

    def execute(self, context):
        armature = context.object
        try:
            indices, root = _numbered_bones(armature)
            renamed = _renumber(armature, indices, root)
        except ValueError as exc:
            self.report({"WARNING"}, str(exc))
            return {"CANCELLED"}

        if renamed:
            window_manager = context.window_manager
            if window_manager.s5_hierarchy_validation_armature == armature.data:
                window_manager.s5_hierarchy_validation_armature = None
                window_manager.s5_hierarchy_validation_report = ""
            self.report({"INFO"}, f"Renumbered {renamed} of {len(indices)} frames.")
        else:
            self.report({"INFO"}, "The hierarchy is already numbered top to bottom.")
        return {"FINISHED"}


class ARMATURE_PT_s5_tools(bpy.types.Panel):
    bl_idname = "VIEW3D_PT_s5_armature_tools"
    bl_label = "Armature Tools"
    bl_category = "Armature Tools"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"

    def draw(self, context):
        layout = self.layout
        if not _has_active_armature(context):
            layout.label(text="Select an armature in Object or Pose Mode.", icon="INFO")
        layout.operator(ARMATURE_OT_validate_s5_hierarchy.bl_idname, icon="CHECKMARK")
        layout.operator(ARMATURE_OT_repair_s5_hierarchy.bl_idname, icon="FILE_REFRESH")

        box = layout.box()
        window_manager = context.window_manager
        if (_has_active_armature(context)
                and window_manager.s5_hierarchy_validation_armature == context.object.data
                and window_manager.s5_hierarchy_validation_report):
            for line in window_manager.s5_hierarchy_validation_report.splitlines():
                icon = "CHECKMARK" if line.startswith("OK:") else "CANCEL" if line.startswith("ERROR:") else "INFO"
                box.label(text=line, icon=icon)
        else:
            box.label(text="Run Validate Hierachie to see the result.", icon="INFO")
