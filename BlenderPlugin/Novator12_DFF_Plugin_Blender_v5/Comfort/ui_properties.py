import bpy

from bpy.props import BoolProperty, CollectionProperty, EnumProperty, PointerProperty, StringProperty
from bpy.types import PropertyGroup

from ..particle_effects_data import PARTICLE_EFFECT_LUT, PARTICLE_EFFECT_RETIRED_IDS, PARTICLE_EFFECT_SPLITS


# Blender stores the enum numbers in .blend files. These were the original
# positions of the entries. Append new catalog entries to keep their IDs stable.
_LEGACY_PARTICLE_EFFECT_ORDER = (
    "PB_Weathermachine_lightning",
    "TMP_resourceGold_Sparkle",
    "XD_StoneSparkles",
    "XF_Leaves",
    "fire01",
    "fire02",
    "firewheel",
    "salimTrapIcon",
    "smoke10",
    "smoke11",
    "smoke12",
    "sulfur_spray",
    "woodchip",
)
_particle_effect_ids = {name: index for index, name in enumerate(_LEGACY_PARTICLE_EFFECT_ORDER, 1)}
for name, previous_ids in PARTICLE_EFFECT_RETIRED_IDS.items():
    if name not in PARTICLE_EFFECT_SPLITS:
        _particle_effect_ids[name] = previous_ids[0]

_next_particle_effect_id = max(
    max(_particle_effect_ids.values()),
    max(value for ids in PARTICLE_EFFECT_RETIRED_IDS.values() for value in ids),
) + 1
for name in PARTICLE_EFFECT_LUT:
    if name not in _particle_effect_ids:
        _particle_effect_ids[name] = _next_particle_effect_id
        _next_particle_effect_id += 1

_renamed_effect_ids = {
    value: _particle_effect_ids[name]
    for name, previous_ids in PARTICLE_EFFECT_RETIRED_IDS.items()
    for value in previous_ids
}

PARTICLE_EFFECT_ITEMS = [
    ("Ubisoft", "Ubisoft", "Vom Import gefundener Particle-Effect wird verwendet.", 0),
    *((name, name, name, _particle_effect_ids[name]) for name in sorted(PARTICLE_EFFECT_LUT)),
]


def _get_particle_effect_type(binding):
    stored_id = binding.get("effect_type", _particle_effect_ids["smoke10"])
    return _renamed_effect_ids.get(stored_id, stored_id)


def _set_particle_effect_type(binding, effect_id):
    binding["effect_type"] = effect_id


class BoneMappingItem(PropertyGroup):
    bone_index: StringProperty(name="Bone Index", default="")
    bone_name: StringProperty(name="Bone Name", default="")
    bone_type: EnumProperty(
        name="Type",
        items=[
            ("DECAL", "Decal", "Markiert den Bone als Decal"),
            ("BUILDING", "Building", "Markiert den Bone als Building"),
        ],
        default="DECAL",
    )
    include_tag: BoolProperty(
        name="Tag + Effect",
        description=(
            "Keeps or adds 'tag = <Bone Name>' together with the selected effect; "
            "use this for animated snow/decal frames"
        ),
        default=False,
    )


class ParticleEffectBinding(PropertyGroup):
    bone_index: StringProperty(name="Bone Index", default="")
    effect_type: EnumProperty(
        name="Effekte",
        items=PARTICLE_EFFECT_ITEMS,
        default="smoke10",
        get=_get_particle_effect_type,
        set=_set_particle_effect_type,
    )


class GeometryMaterialRecord(PropertyGroup):
    name: StringProperty(name="Material Name")
    uv_trans: BoolProperty(name="UVTrans", default=False)
    dual_tex: BoolProperty(name="DualTex", default=False)
    ambient: BoolProperty(name="Ambient", default=True)
    specular: BoolProperty(name="Specular", default=False)
    diffuse: BoolProperty(name="Diffuse", default=True)
    # Keep the stored property name for existing .blend files.
    snow_texture: StringProperty(name="Second Texture", default="No data")
    secondary_texture_type: EnumProperty(
        name="Second Texture Type",
        items=(
            ("AUTO", "Auto", "Detect Spec or Snow from the second texture name"),
            ("SNOW", "Snow", "Use alpha blending for the second texture"),
            ("SPEC", "Spec", "Use additive blending for the second texture"),
        ),
        default="AUTO",
    )
    texture_alpha: StringProperty(name="Texture Alpha", default="")


def geometry_mesh_object_poll(_self, obj):
    return obj is not None and getattr(obj, "type", None) == "MESH"


def update_geometry_mesh_object(self, _context):
    mesh_object = self.mesh_object
    if mesh_object is None:
        self.linked_to_object = False
        return

    self.mesh_name = mesh_object.name
    self.linked_to_object = True


class GeometryExportRecord(PropertyGroup):
    mesh_name: StringProperty(name="Mesh Name", default="No data")
    bone_index: StringProperty(name="Bone Index", default="")
    mesh_object: PointerProperty(
        name="Mesh Object",
        type=bpy.types.Object,
        poll=geometry_mesh_object_poll,
        update=update_geometry_mesh_object,
    )
    linked_to_object: BoolProperty(name="Linked To Mesh Object", default=False)
    empty_sphere: PointerProperty(type=bpy.types.Object)
    materials: CollectionProperty(type=GeometryMaterialRecord)
    bin_mesh_data: StringProperty(name="BinMesh Data", default="No data")
