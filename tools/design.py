from ..building import blueprints
from ..building.compile import compile_parts
from ..tool import Tool


def expand(a):
    blocks = compile_parts(a["parts"])
    blueprints.last[:] = a["parts"]
    return {"blocks": blocks}


TOOL = Tool("design", "Build a custom structure that no template covers. parts is a list of "
            '{"shape": box|walls|stairs|clear, "at": [x,y,z], "size": [w,h,l], "item": material}. '
            "y is up, z is away from the player.", ("design",), {"parts": list}, expand=expand)
