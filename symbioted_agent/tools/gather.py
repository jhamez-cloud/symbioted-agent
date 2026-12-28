import re

from ..building.compile import ITEMS
from ..tool import Tool


def parse(text):
    words = re.findall(r"[a-z_0-9]+", text)
    return {"item": next((i for i in ITEMS if i in words), "wood"),
            "amount": next((int(w) for w in words if w.isdigit()), 12)}


TOOL = Tool("gather", "Collect a material found nearby. Check 'nearby' first.",
            ("gather", "collect", "chop", "wood", "timber"), {"item": str, "amount": int}, parse=parse)
