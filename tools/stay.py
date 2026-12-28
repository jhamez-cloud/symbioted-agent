from ..tool import Tool

TOOL = Tool(
    "stay",
    "Wait at the current spot. Ends the plan.",
    ("stay", "wait"), ends_plan=True)
