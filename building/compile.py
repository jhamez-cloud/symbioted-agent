"""Turns parts into an ordered block list the game can place."""
import json

from .shapes import SHAPES

MAX_BLOCKS = 240
ITEMS = ("grass", "dry_grass", "sand", "snow", "rock", "stone", "dirt", "wood", "leaves", "plank")


def compile_parts(parts):
    if isinstance(parts, str):
        parts = json.loads(parts)
    blocks = {}
    for p in parts:
        shape, size, at = p["shape"], [int(v) for v in p["size"]], [int(v) for v in p["at"]]
        item = p.get("item") or "plank"
        if shape not in SHAPES or item not in ITEMS:
            raise ValueError(f"unknown shape or material: {shape}, {item}")
        if not all(1 <= v <= 16 for v in size) or not all(0 <= v <= 16 for v in at):
            raise ValueError("parts are limited to 16 blocks per side")
        for pos, block in SHAPES[shape](*size, item).items():
            blocks[tuple(a + b for a, b in zip(at, pos))] = block
    out = [[*pos, item] for pos, item in blocks.items() if item]
    if not 0 < len(out) <= MAX_BLOCKS:
        raise ValueError(f"a build needs 1 to {MAX_BLOCKS} blocks, this has {len(out)}")
    return sorted(out, key=lambda b: b[1])  # bottom up
