"""Each shape returns {(x, y, z): item}. x = right, y = up, z = away from the player."""


def box(w, h, l, item):
    return {(x, y, z): item for x in range(w) for y in range(h) for z in range(l)}


def walls(w, h, l, item):
    return {p: item for p in box(w, h, l, item) if p[0] in (0, w - 1) or p[2] in (0, l - 1)}


def stairs(w, h, l, item):
    return {(x, y, z): item for x in range(w) for z in range(min(h, l)) for y in range(z + 1)}


def clear(w, h, l, item):
    return {p: None for p in box(w, h, l, item)}  # leaves a gap in the design


SHAPES = {"box": box, "walls": walls, "stairs": stairs, "clear": clear}
