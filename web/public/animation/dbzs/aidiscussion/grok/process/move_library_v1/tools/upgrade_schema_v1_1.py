#!/usr/bin/env python3
"""Upgrade fight_frame_schema.json to add move_clip_v1.1 authoring fields and scene-authoring objects (backward compatible)."""
import json, sys
p = sys.argv[1]
s = json.load(open(p, encoding="utf-8"))
D = s["$defs"]
mc = D["move_clip_v1_0"]
mc["properties"]["schema_version"] = {"type": "string", "enum": ["move_clip_v1.0", "move_clip_v1.1"], "description": "move_clip_v1.1 adds optional scene-authoring fields (entry_state, exit_state, scene_role, intent, contact, quality). v1.0 clips stay valid."}
prov = mc["properties"]["provenance"]
prov["required"] = [k for k in prov["required"] if k != "source_license"]
prov["properties"].pop("source_license", None)

state = {
    "type": "object",
    "description": "Pose/motion state at the first (entry_state) or last (exit_state) frame, used to decide whether two moves can tie together and how long a blend is needed.",
    "required": ["posture", "stance", "guard", "facing_deg", "range", "lead_foot", "root_velocity_H_s"],
    "properties": {
        "posture": {"type": "string"},
        "stance": {"type": "string", "description": "orthodox | southpaw | neutral | clinch | supine | prone | ..."},
        "guard": {"type": "string", "enum": ["high", "mid", "low", "open", "clinch", "none"]},
        "facing_deg": {"type": "number", "description": "Torso yaw relative to the opponent direction (0 = facing the opponent)."},
        "facing": {"type": "string", "enum": ["toward_opponent", "angled", "away", "unknown"]},
        "range_H": {"type": ["number", "null"], "description": "Opponent distance in character heights H, null if solo/unknown."},
        "range": {"type": "string", "enum": ["clinch", "close", "mid", "long", "unknown"]},
        "lead_foot": {"type": "string", "enum": ["left", "right", "even", "unknown"]},
        "root_velocity_H_s": {"type": ["array", "null"], "minItems": 3, "maxItems": 3, "items": {"type": "number"}, "description": "Root velocity [x, y, z] in H per second over the first/last ~3 frames, in the clip's stored root axes."},
        "root_speed_H_s": {"type": ["number", "null"]},
        "pelvis_height_H": {"type": ["number", "null"]},
        "derived_from": {"type": "string"}
    }
}
D["move_state_descriptor"] = state
mc["properties"].update({
    "source": {"type": "object", "description": "Neutral origin of the clip, for reconversion.", "required": ["dataset", "path"], "properties": {"dataset": {"type": "string"}, "path": {"type": "string"}}},
    "entry_state": {"$ref": "#/$defs/move_state_descriptor"},
    "exit_state": {"$ref": "#/$defs/move_state_descriptor"},
    "scene_role": {"type": "string", "enum": ["beat", "filler", "transition", "reaction"], "description": "beat = scripted story action; filler = in-between activity (guard, circling, feints); transition = locomotion/stance change bridging states; reaction = response to being hit."},
    "intent": {
        "type": "object", "description": "Text/voice lookup tags.",
        "required": ["action", "target", "strike_type", "direction"],
        "properties": {
            "action": {"type": "string", "description": "strike | kick | knee | block | dodge | grapple | locomotion | idle | reaction | getup | knockdown | taunt | energy | weapon | other"},
            "target": {"type": "string", "enum": ["head", "body", "legs", "none"]},
            "strike_type": {"type": ["string", "null"], "description": "jab, cross, hook, uppercut, elbow, knee, roundhouse, side_kick, sweep, ... or null"},
            "direction": {"type": "string", "enum": ["straight", "horizontal", "rising", "downward", "spinning", "lateral", "backward", "forward", "none"]},
            "side": {"type": "string", "enum": ["lead", "rear", "left", "right", "both", "none"]},
            "keywords": {"type": "array", "items": {"type": "string"}}
        }
    },
    "contact": {
        "type": ["object", "null"],
        "description": "Primary contact used to align the hit to its target on the impact frame. Null when the move has no contact.",
        "required": ["frame", "effector"],
        "properties": {
            "frame": {"type": "integer", "minimum": 0},
            "effector": {"type": "string"},
            "target_region": {"type": ["string", "null"]},
            "kind": {"type": ["string", "null"]},
            "window": {"type": "array", "minItems": 2, "maxItems": 2, "items": {"type": "integer"}},
            "source": {"type": "string"}
        }
    },
    "quality": {"type": "string", "description": "Optional quality note, e.g. catalogue_rejected."},
    "quality_note": {"type": "object"},
    "blend_in_frames": {"type": "integer", "minimum": 0},
    "blend_out_frames": {"type": "integer", "minimum": 0}
})

D["filler_pool_v0_1"] = {
    "type": "object", "required": ["schema_version", "pool_id", "members"],
    "properties": {
        "schema_version": {"const": "filler_pool_v0.1"},
        "pool_id": {"type": "string"},
        "description": {"type": "string"},
        "selection": {"type": "object", "description": "Rules for picking filler: weighting, no-repeat window, max fillers per gap."},
        "members": {"type": "array", "items": {"type": "object", "required": ["move_id", "category"], "properties": {
            "move_id": {"type": "string"}, "category": {"type": "string"}, "weight": {"type": "number"},
            "entry_state": {"type": "object"}, "exit_state": {"type": "object"}, "quality": {"type": "string"}}}}
    }
}
D["named_sequence_v0_1"] = {
    "type": "object", "required": ["schema_version", "sequence_id", "steps"],
    "properties": {
        "schema_version": {"const": "named_sequence_v0.1"},
        "sequence_id": {"type": "string"},
        "names": {"type": "array", "items": {"type": "string"}, "description": "Spoken/text names that call this combo."},
        "description": {"type": "string"},
        "steps": {"type": "array", "items": {"type": "object", "required": ["move_id", "actor"], "properties": {
            "move_id": {"type": "string"}, "actor": {"type": "string"},
            "partner_move_id": {"type": ["string", "null"]},
            "blend_in_frames": {"type": "integer", "minimum": 0},
            "blend_out_frames": {"type": "integer", "minimum": 0},
            "start_offset_frames": {"type": "integer"}}}}
    }
}
D["scene_script_v0_1"] = {
    "type": "object", "required": ["schema_version", "scene_id", "cast", "beats"],
    "properties": {
        "schema_version": {"const": "scene_script_v0.1"},
        "scene_id": {"type": "string"},
        "description": {"type": "string"},
        "cast": {"type": "object", "additionalProperties": {"type": "object"}},
        "fps": {"type": "number"},
        "filler_policy": {"type": "object", "properties": {"pool_id": {"type": "string"}, "max_fillers_per_gap": {"type": "integer"}, "no_repeat_window": {"type": "integer"}}},
        "beats": {"type": "array", "items": {"type": "object", "required": ["beat_id", "text"], "properties": {
            "beat_id": {"type": "string"},
            "text": {"type": "string", "description": "The spoken/written line for this beat."},
            "actor": {"type": "string"},
            "target_actor": {"type": "string"},
            "kind": {"type": "string", "enum": ["beat", "filler", "transition", "reaction", "exchange"]},
            "intent": {"type": "object"},
            "sequence_id": {"type": ["string", "null"]},
            "outcome": {"type": "string", "description": "hit | blocked | dodged | whiff"},
            "filler_before": {"type": ["integer", "null"]}}}}
    }
}
D["scene_resolution_v0_1"] = {
    "type": "object", "required": ["schema_version", "scene_id", "tracks"],
    "properties": {
        "schema_version": {"const": "scene_resolution_v0.1"},
        "scene_id": {"type": "string"},
        "tracks": {"type": "object", "additionalProperties": {"type": "array", "items": {"type": "object", "required": ["move_id", "role", "start_frame"], "properties": {
            "move_id": {"type": "string"}, "role": {"type": "string"}, "beat_id": {"type": ["string", "null"]},
            "start_frame": {"type": "integer"}, "end_frame": {"type": "integer"}, "blend_in_frames": {"type": "integer"},
            "contact_global_frame": {"type": ["integer", "null"]}}}}}
    }
}
refs = [o["$ref"] for o in s["oneOf"]]
for r in ["#/$defs/filler_pool_v0_1", "#/$defs/named_sequence_v0_1", "#/$defs/scene_script_v0_1", "#/$defs/scene_resolution_v0_1"]:
    if r not in refs: s["oneOf"].append({"$": 0, "$ref": r} | {"$ref": r}); s["oneOf"][-1].pop("$", None)
note = " v1.2: move_clip_v1.1 optional scene-authoring fields (entry_state/exit_state descriptors, scene_role, intent, contact frame+effector, quality note); filler_pool_v0.1, named_sequence_v0.1, scene_script_v0.1 and scene_resolution_v0.1 objects for text/voice scene authoring."
if "move_clip_v1.1 optional scene-authoring" not in s["description"]:
    s["description"] += note
json.dump(s, open(p, "w", encoding="utf-8"), indent=2)
print("schema upgraded")
