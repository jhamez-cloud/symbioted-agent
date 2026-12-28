import re

from ..building import blueprints
from ..building.compile import ITEMS, compile_parts
from ..building.templates import TEMPLATES
from ..tool import Tool


def parse(text):
    words = re.findall(r"[a-z_0-9]+", text)
    name = next((w for w in words if w in TEMPLATES or (blueprints.FOLDER / f"{w}.json").exists()), None)
    if not name:
        raise ValueError(f"Build what? Try: {', '.join(TEMPLATES)}")
    size = re.search(r"(\d+)x(\d+)(?:x(\d+))?", text)
    _, w, h, l = TEMPLATES.get(name, (None, 0, 0, 0))
    if size:
        w, h, l = int(size[1]), int(size[2]), int(size[3] or l)
    item = next((i for i in ITEMS if i in words), "plank")
    return {"name": name, "width": w, "height": h, "length": l, "item": item}


def expand(a):
    if a["name"] in TEMPLATES:
        parts = TEMPLATES[a["name"]][0](a["width"], a["height"], a["length"], a["item"])
    else:
        parts = blueprints.load(a["name"])
    blocks = compile_parts(parts)
    blueprints.last[:] = parts
    return {"blocks": blocks}


TOOL = Tool("build", "Build a template (house, tower, wall, bridge, stairs) or a saved blueprint.",
            ("build", "construct"),
            {"name": str, "width": int, "height": int, "length": int, "item": str},
            defaults={"length": 4},
            parse=parse, expand=expand)
