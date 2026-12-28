"""Model planner."""
import json
import urllib.request

from .registry import validate_plan

PROMPT = ("You are a fairy partner in a voxel game. Call tools in the order to carry them out. "
          "Positions are [x, y, z]. 'there' and 'that' mean looking_at; build at place_at. 'nearby' lists materials in range with their distance; use only those, or what is in inventory. Planks are crafted from wood.")


def plan(registry, state, model):
    body = {
            "model": model, "stream": False, "think": False,
            "tools": [t.schema() for t in registry.values()],
            "messages": [{"role": "system", "content": PROMPT},
                         {"role": "user", "content": json.dumps(state)}],
            "keep_alive": "30m",}
    request = urllib.request.Request("http://localhost:11434/api/chat", json.dumps(body).encode(),
                                     {"Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=60) as response:
        calls = json.load(response)["message"].get("tool_calls") or []
    return validate_plan(registry, [(c["function"]["name"], c["function"].get("arguments") or {})
                                    for c in calls])
