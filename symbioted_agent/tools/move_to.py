from ..tool import Tool

TOOL = Tool(
    "move_to",
    "Fly to a position without changing any block.",
    ("go", "move", "fly"), {"x": int, "y": int, "z": int}, target="looking_at")
