from ..tool import Tool

TOOL = Tool(
    "stop",
    "Cancel everything now. Only when told to stop.",
    ("stop", "cancel"), ends_plan=True)
