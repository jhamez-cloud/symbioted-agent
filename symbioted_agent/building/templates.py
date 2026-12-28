"""Ready-made designs, written as lists of shape parts."""


def part(shape, at, size, item=""):
    return {"shape": shape, "at": list(at), "size": list(size), "item": item}


def house(w, h, l, item):
    return [part("walls", (0, 0, 0), (w, h, l), item),
            part("clear", (w // 2, 0, 0), (1, 2, 1)),
            part("box", (0, h, 0), (w, 1, l), "plank")]


def tower(w, h, l, item):
    battlements = [part("box", (x, h + 1, z), (1, 1, 1), item) for x in (0, w - 1) for z in (0, w - 1)]
    return [*house(w, h, w, item)[:2], part("box", (0, h, 0), (w, 1, w), item), *battlements]


def wall(w, h, l, item):
    return [part("box", (0, 0, 0), (w, h, 1), item)]


def bridge(w, h, l, item):
    return [part("box", (0, 0, 0), (w, 1, l), item)]


def steps(w, h, l, item):
    return [part("stairs", (0, 0, 0), (w, h, l), item)]


# name: (builder, default width, height, length)
TEMPLATES = {"house": (house, 5, 3, 5), "tower": (tower, 4, 6, 4), "wall": (wall, 5, 2, 1),
             "bridge": (bridge, 3, 1, 8), "stairs": (steps, 2, 4, 4)}
