from ..tool import Tool

TOOL = Tool(
    "place",
    "Put ONE block from inventory at a position. For a whole wall use build_wall.",
    ("place", "put"), {"x": int, "y": int, "z": int, "item": str}, target="place_at", defaults={"item": "plank"})
