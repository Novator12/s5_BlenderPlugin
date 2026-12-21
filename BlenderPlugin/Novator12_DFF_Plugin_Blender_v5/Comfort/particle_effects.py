from copy import deepcopy
from hashlib import sha256
import json
import re

from ..particle_effects_data import PARTICLE_EFFECT_LUT, PARTICLE_EFFECT_VARIANTS
from .constants import PARTICLE_BONE_PAYLOAD_PROP


def extract_particle_payload(extension):
    if not isinstance(extension, dict):
        return None

    payload = extension.get("ParticleStandard")
    if isinstance(payload, dict) and isinstance(payload.get("Emitters"), list):
        return payload
    if isinstance(extension.get("Emitters"), list):
        return extension
    return None


def collect_particle_payloads(clump):
    payloads = {}
    for atomic in clump["atomics"]:
        frame_index = atomic.get("frameIndex")
        payload = extract_particle_payload(atomic.get("extension"))
        if frame_index is not None and payload is not None:
            payloads.setdefault(int(frame_index), payload)
    return payloads


def set_bone_particle_payload(bone, payload):
    bone[PARTICLE_BONE_PAYLOAD_PROP] = json.dumps(payload, separators=(",", ":"))


def get_bone_particle_payload(bone):
    raw_payload = bone.get(PARTICLE_BONE_PAYLOAD_PROP)
    if raw_payload is None:
        return None
    payload = extract_particle_payload(json.loads(raw_payload))
    if payload is None:
        raise ValueError(f"Bone '{bone.name}' has invalid ParticleStandard data.")
    return payload


def normalize_particle_standard_payload(payload):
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
        elif "ParticleSize" in emitter_standard:
            emitter_standard.setdefault("ParticleSizeSeriMisstake", -2130706433)

        particle_texture = emitter_standard.get("ParticleTexture")
        if isinstance(particle_texture, dict):
            particle_texture.setdefault("TexPadding", [0])
            particle_texture.setdefault("TextureAlphaPadding", [0, 98, 95, 97])
            particle_texture.setdefault("extension", {})

    return normalized


def _freeze_payload(value):
    if isinstance(value, dict):
        return ("dict", tuple(sorted((key, _freeze_payload(item)) for key, item in value.items())))
    if isinstance(value, list):
        return ("list", tuple(_freeze_payload(item) for item in value))
    if isinstance(value, bool):
        return ("bool", value)
    if isinstance(value, float) and value.is_integer():
        return int(value)
    return value


def particle_effect_signature(payload):
    normalized = normalize_particle_standard_payload(payload)
    for emitter in normalized.get("Emitters", []):
        if not isinstance(emitter, dict):
            continue
        standard = emitter.get("EmitterStandard")
        texture = standard.get("ParticleTexture") if isinstance(standard, dict) else None
        if isinstance(texture, dict):
            # Padding can differ between files with identical texture settings.
            texture.pop("TexPadding", None)
            texture.pop("TextureAlphaPadding", None)

        point_list = emitter.get("AdvPointList")
        if isinstance(point_list, dict) and point_list.get("DirectionList") == []:
            point_list["DirectionList"] = None

    return _freeze_payload(normalized)


def particle_effect_fingerprint(payload):
    signature = json.dumps(particle_effect_signature(payload), separators=(",", ":"))
    return sha256(signature.encode("ascii")).hexdigest()


def particle_building_family(model_name):
    name = re.sub(r"^[pc]b_", "", model_name.lower())
    return re.sub(r"\d+$", "", name.removesuffix("_activated"))


_PRESET_NAMES = {}
_PRESET_FINGERPRINTS = {}
_VARIANT_NAMES = {}
for _name, _payload in PARTICLE_EFFECT_LUT.items():
    _fingerprint = particle_effect_fingerprint(_payload)
    _PRESET_FINGERPRINTS[_name] = _fingerprint
    _PRESET_NAMES.setdefault(_fingerprint, _name)
for _name, (_family, _variants) in PARTICLE_EFFECT_VARIANTS.items():
    for _fingerprint in (_PRESET_FINGERPRINTS[_name], *_variants):
        _VARIANT_NAMES.setdefault(_fingerprint, {})[_family] = _name


def match_particle_effect(payload, model_name=""):
    if extract_particle_payload(payload) is None:
        return None
    fingerprint = particle_effect_fingerprint(payload)
    variants = _VARIANT_NAMES.get(fingerprint, {})
    return (
        variants.get(particle_building_family(model_name))
        or _PRESET_NAMES.get(fingerprint)
        or next(iter(variants.values()), None)
    )


def particle_effect_matches(payload, effect_name):
    if extract_particle_payload(payload) is None:
        return False
    fingerprint = particle_effect_fingerprint(payload)
    return (
        _PRESET_FINGERPRINTS.get(effect_name) == fingerprint
        or effect_name in _VARIANT_NAMES.get(fingerprint, {}).values()
    )
