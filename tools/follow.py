from ..tool import Tool

TOOL = Tool(
    "follow",
    "Fly beside the player. Ends the plan.",
    ("follow", "come"), ends_plan=True)
