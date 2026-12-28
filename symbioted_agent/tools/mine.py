from ..tool import Tool

TOOL = Tool(
    "mine",
    "Break ONE block at a position. For collecting lots of wood use gather_wood.",
    ("mine", "break", "dig"), {"x": int, "y": int, "z": int}, target="looking_at")
