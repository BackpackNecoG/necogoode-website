#!/usr/bin/env python3
import json, sys
schema = json.load(open("/workspace/look-engine/look.schema.json"))
look = json.load(open(sys.argv[1]))
missing = [k for k in schema["required"] if k not in look]
assert not missing, f"Missing required look.json keys: {missing}"
assert look["schema_version"] == "grok_look_v1", f"Bad schema_version: {look['schema_version']}"
assert isinstance(look["shots"], list) and len(look["shots"]) >= 1, "shots[] must be non-empty"
for sh in look["shots"]:
    for req in schema["properties"]["shots"]["items"]["required"]:
        assert req in sh, f"Shot {sh.get('shot_id')} missing {req}"
print(f"VALID look.json: {look['look_id']} ({len(look['shots'])} shots)")
