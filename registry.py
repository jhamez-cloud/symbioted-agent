"""Finds every file in tools/ and checks that tools cannot be confused with each other."""
import importlib
import pkgutil

from . import tools

MAX_STEPS = 12


def load():
    found, words = {}, {}
    for module in pkgutil.iter_modules(tools.__path__):
        tool = importlib.import_module(f"{tools.__name__}.{module.name}").TOOL
        if tool.name in found:
            raise RuntimeError(f"duplicate tool name: {tool.name}")
        for word in tool.keywords:
            if word in words:
                raise RuntimeError(f"'{word}' is used by {words[word]} and {tool.name}")
            words[word] = tool.name
        found[tool.name] = tool
    return found


def validate_plan(registry, calls):
    """calls is [(name, args)]. The whole plan is accepted or rejected."""
    if not 0 < len(calls) <= MAX_STEPS:
        raise ValueError(f"a plan needs 1 to {MAX_STEPS} steps")
    steps = []
    for index, (name, args) in enumerate(calls):
        if name not in registry:
            raise ValueError(f"unknown tool: {name}")
        if registry[name].ends_plan and index != len(calls) - 1:
            raise ValueError(f"{name} must be the last step")
        steps.append(registry[name].validate(args))
    return steps
