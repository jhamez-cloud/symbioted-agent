import re

from ..building import blueprints
from ..tool import Tool


def expand(a):
    blueprints.save(a["name"])
    return {}


TOOL = Tool("save_blueprint", "Save the last structure built, under a name.", ("save",),
            {"name": str}, parse=lambda text: {"name": re.findall(r"[a-z0-9_]+", text)[-1]},
            expand=expand)
