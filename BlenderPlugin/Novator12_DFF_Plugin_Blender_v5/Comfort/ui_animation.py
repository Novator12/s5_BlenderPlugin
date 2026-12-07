import re

import bpy

from bpy.app.handlers import persistent
from bpy.types import Operator, Panel

from ..building_anm_export import (
    collect_building_export_animation_bones,
    collect_building_model_animation_bones,
    resolve_export_root_id,
)
from ..unit_anm_export import (
    collect_unit_export_animation_bones,
    collect_unit_model_animation_bones,
    resolve_unit_animation_root_id,
)
from .anim_utils import (
    collect_action_fcurves,
    ensure_action_stashed_in_muted_nla,
    parse_action_anim_fps,
    parse_action_start_prev_keyframe,
)
from .constants import (
    ACTION_ANIM_FPS_PROP,
    ACTION_ANIM_FORMAT_PROP,
    ACTION_EXPORT_NAME_PROP,
    ACTION_START_PREV_KEYFRAME_PROP,
    ALIGN_ANIMATION_TRACKS_PROP,
    DEFAULT_S5_FPS,
    DEFAULT_START_PREV_KEYFRAME,
    ROOT_HANIM_NODES_PROP,
)


_LAST_ACTION_SYNC_KEY = None
_LAST_ACTION_BY_OBJECT = {}


def reset_animation_ui_state():
    global _LAST_ACTION_SYNC_KEY, _LAST_ACTION_BY_OBJECT
    _LAST_ACTION_SYNC_KEY = None
    _LAST_ACTION_BY_OBJECT = {}


def _get_active_armature_action(context):
    active_object = getattr(context, "object", None)
    if active_object is None or active_object.type != "ARMATURE":
        return None, None

    animation_data = getattr(active_object, "animation_data", None)
    if animation_data is None:
        return active_object, None

    return active_object, animation_data.action


def _resolve_active_action(context):
    space_data = getattr(context, "space_data", None)
    action = getattr(space_data, "action", None)
    if action is not None:
        return action

    _armature_object, action = _get_active_armature_action(context)
    return action


def _collect_action_fcurves(action):
    fcurves = []
    seen = set()

    def _append_fcurve(fc):
        if fc is None:
            return
        identifier = getattr(fc, "as_pointer", None)
        key = identifier() if callable(identifier) else id(fc)
        if key in seen:
            return
        seen.add(key)
        fcurves.append(fc)

    try:
        for fc in action.fcurves:
            _append_fcurve(fc)
    except Exception:
        pass

    try:
        slots = list(getattr(action, "slots", []))
        layers = list(getattr(action, "layers", []))
        for layer in layers:
            for strip in getattr(layer, "strips", []):
                if slots:
                    for slot in slots:
                        try:
                            channelbag = strip.channelbag(slot)
                        except Exception:
                            continue
                        if channelbag:
                            for fc in getattr(channelbag, "fcurves", []):
                                _append_fcurve(fc)
                else:
                    try:
                        channelbag = strip.channelbag(action_slot=None)
                    except Exception:
                        channelbag = None
                    if channelbag:
                        for fc in getattr(channelbag, "fcurves", []):
                            _append_fcurve(fc)
    except Exception:
        pass

    return fcurves


def _sync_scene_range_to_action(scene, action):
    if action is None:
        return

    try:
        action_start = float(action.frame_range[0])
        action_end = float(action.frame_range[1])
    except Exception:
        return

    frame_length = max(0, int(round(action_end - action_start)))
    scene.frame_start = 0
    scene.frame_end = frame_length
    scene.frame_set(0)
    bpy.context.view_layer.update()


class ACTION_OT_apply_animation_fps(Operator):
    bl_idname = "action.apply_animation_fps"
    bl_label = "Apply FPS"

    def execute(self, context):
        action = _resolve_active_action(context)
        if action is None:
            self.report({"ERROR"}, "Keine aktive Action gefunden.")
            return {"CANCELLED"}

        try:
            target_fps = parse_action_anim_fps(action, DEFAULT_S5_FPS)
            parse_action_start_prev_keyframe(action, DEFAULT_START_PREV_KEYFRAME)
        except ValueError as exc:
            self.report({"ERROR"}, str(exc))
            return {"CANCELLED"}

        current_fps = int(round(context.scene.render.fps)) if context.scene.render.fps > 0 else DEFAULT_S5_FPS
        if current_fps <= 0:
            current_fps = DEFAULT_S5_FPS

        scale = float(target_fps) / float(current_fps)
        if abs(scale - 1.0) > 1.0e-9:
            for fcurve in _collect_action_fcurves(action):
                for keyframe in getattr(fcurve, "keyframe_points", []):
                    keyframe.co.x *= scale
                    keyframe.handle_left.x *= scale
                    keyframe.handle_right.x *= scale
                try:
                    fcurve.update()
                except Exception:
                    pass

        scene = context.scene
        scene.render.fps = target_fps
        scene.render.fps_base = 1.0
        _sync_scene_range_to_action(scene, action)

        self.report({"INFO"}, "Animation FPS auf {} angewendet.".format(target_fps))
        return {"FINISHED"}


def _animation_structure(context, restructure=False):
    armature, action = _get_active_armature_action(context)
    if action is None or action != _resolve_active_action(context):
        raise RuntimeError("Select the armature and its active Action first.")
    if armature.mode == "EDIT":
        raise RuntimeError("Leave Armature Edit Mode before checking animation tracks.")

    export_name = getattr(action, ACTION_EXPORT_NAME_PROP, "") or action.get(ACTION_EXPORT_NAME_PROP) or action.name
    aligned = bool(armature.get(ALIGN_ANIMATION_TRACKS_PROP))
    if ROOT_HANIM_NODES_PROP in armature:
        root = resolve_unit_animation_root_id(armature, export_name)
        model = collect_unit_model_animation_bones(armature, root)
        tracks = model if restructure else collect_unit_export_animation_bones(armature, root)
    else:
        root = resolve_export_root_id(armature, export_name)
        model = collect_building_model_animation_bones(armature, root, align=aligned or restructure)
        tracks = model if restructure else collect_building_export_animation_bones(armature, root)

    model_names = [bone.name for bone in model]
    track_names = [bone.name for bone in tracks]
    model_set = set(model_names)
    channels = set()
    for curve in collect_action_fcurves(action, armature.animation_data.action_slot):
        match = re.match(r'^pose\.bones\["((?:\\.|[^"\\])*)"\]\.', curve.data_path)
        if match:
            channels.add(bpy.utils.unescape_identifier(match[1]))
    missing = channels.difference(armature.data.bones.keys())
    if missing:
        print(f"[Animation Tool] Missing bones in {action.name}: {', '.join(sorted(missing))}")
        preview = ", ".join(sorted(missing)[:3])
        raise RuntimeError(f"{len(missing)} animation bone(s) missing from the rig: {preview}")
    if not channels.intersection(model_set):
        raise RuntimeError(f"Action has no bone channels for HAnim root {root}.")

    print(f"[Animation Tool] {action.name} (root {root}) model: {', '.join(model_names)}")
    print(f"[Animation Tool] {action.name} (root {root}) tracks: {', '.join(track_names)}")
    outside = channels - model_set
    if outside:
        print(f"[Animation Tool] Bone channels outside root {root}: {', '.join(sorted(outside))}")
    return armature, root, model_names, track_names, len(model_set - channels), len(outside)


class ACTION_OT_validate_animation_structure(Operator):
    bl_idname = "action.validate_animation_structure"
    bl_label = "Validate"
    bl_description = "Compare the active Action's bone channels and ANM export order with the model's HAnim layout"

    def execute(self, context):
        try:
            _armature, root, model, tracks, static_count, outside_count = _animation_structure(context)
        except (RuntimeError, ValueError, KeyError) as exc:
            self.report({"ERROR"}, str(exc))
            return {"CANCELLED"}

        if tracks != model:
            self.report({"WARNING"}, f"Root {root}: ANM and DFF track order differ. Use Restructure.")
        elif outside_count:
            self.report({"WARNING"}, f"Root {root}: order matches. {outside_count} bone channel(s) outside this root.")
        else:
            self.report({"INFO"}, f"Root {root}: {len(tracks)} tracks match the model ({static_count} unkeyed).")
        return {"FINISHED"}


class ACTION_OT_restructure_animation_tracks(Operator):
    bl_idname = "action.restructure_animation_tracks"
    bl_label = "Restructure"
    bl_description = "Align this rig's ANM export tracks with its model HAnim order while keeping the Action keyframes"
    bl_options = {"UNDO"}

    def execute(self, context):
        try:
            armature, root, model, _tracks, _static, outside = _animation_structure(context, restructure=True)
            armature[ALIGN_ANIMATION_TRACKS_PROP] = True
        except (RuntimeError, ValueError, KeyError, TypeError) as exc:
            self.report({"ERROR"}, str(exc))
            return {"CANCELLED"}

        message = f"Root {root}: aligned {len(model)} tracks. Re-export the model and ANM."
        if outside:
            message += f" {outside} bone channel(s) are outside this root."
        self.report({"WARNING"} if outside else {"INFO"}, message)
        return {"FINISHED"}


class ACTION_PT_animation_fps(Panel):
    bl_idname = "DOPESHEET_PT_animation_fps"
    bl_label = "FPS Configuration"
    bl_space_type = "DOPESHEET_EDITOR"
    bl_region_type = "UI"
    bl_category = "Animation Tool"
    bl_order = 0

    def draw(self, context):
        layout = self.layout
        try:
            action = _resolve_active_action(context)

            if action is None:
                layout.label(text="Keine aktive Action gefunden.")
                return

            col = layout.column(align=True)
            row = col.row(align=True)
            row.label(text="Animation:")
            row.label(text=action.name)
            col.prop(action, ACTION_ANIM_FPS_PROP, text="FPS", slider=False)
            col.prop(action, ACTION_ANIM_FORMAT_PROP, text="Anim-Type")
            col.prop(action, ACTION_START_PREV_KEYFRAME_PROP, text="Start-Prev-Keyframe", slider=False)
            layout.separator()
            layout.operator(ACTION_OT_apply_animation_fps.bl_idname, text="Apply FPS")
        except Exception as exc:
            layout.label(text="UI-Fehler im Animation Tool.")
            layout.label(text=str(exc))


class ACTION_PT_animation_track_validation(Panel):
    bl_idname = "DOPESHEET_PT_animation_track_validation"
    bl_label = "Animation Track Validation"
    bl_space_type = "DOPESHEET_EDITOR"
    bl_region_type = "UI"
    bl_category = "Animation Tool"
    bl_order = 1

    def draw(self, context):
        armature, active_action = _get_active_armature_action(context)
        buttons = self.layout.column(align=True)
        buttons.enabled = active_action is not None and active_action == _resolve_active_action(context)
        buttons.operator(ACTION_OT_validate_animation_structure.bl_idname, icon="CHECKMARK")
        buttons.operator(ACTION_OT_restructure_animation_tracks.bl_idname, icon="FILE_REFRESH")
        if armature is not None and armature.get(ALIGN_ANIMATION_TRACKS_PROP):
            self.layout.label(text="Track alignment enabled", icon="CHECKMARK")


@persistent
def sync_timeline_to_selected_action(_scene=None):
    global _LAST_ACTION_SYNC_KEY, _LAST_ACTION_BY_OBJECT

    context = bpy.context
    scene = getattr(context, "scene", None)
    if scene is None:
        return

    armature_object, action = _get_active_armature_action(context)
    action_name = None if action is None else action.name_full
    object_name = None if armature_object is None else armature_object.name_full
    action_key = (object_name, action_name)

    if action_key == _LAST_ACTION_SYNC_KEY:
        return

    if armature_object is not None:
        previous_action = _LAST_ACTION_BY_OBJECT.get(object_name)
        if previous_action is not None and previous_action != action:
            try:
                ensure_action_stashed_in_muted_nla(armature_object, previous_action, clear_active=False)
            except Exception:
                pass

    _LAST_ACTION_SYNC_KEY = action_key
    if object_name is not None:
        if action is None:
            _LAST_ACTION_BY_OBJECT.pop(object_name, None)
        else:
            _LAST_ACTION_BY_OBJECT[object_name] = action
    if action is not None:
        _sync_scene_range_to_action(scene, action)
