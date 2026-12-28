"""Keyword planner. Split on 'then'; the first keyword in each part picks its tool."""
import re

from .registry import validate_plan


def plan(registry, state):
    words = {w: tool for tool in registry.values() for w in tool.keywords}
    calls = []
    for part in re.split(r"\bthen\b", state["text"].lower()):
        tool = next((words[w] for w in re.findall(r"[a-z]+", part) if w in words), None)
        if tool is None:
            raise ValueError(f"I don't understand '{part.strip()}'")
        args = dict(tool.defaults)
        if tool.parse:
            args.update(tool.parse(part))
        if tool.target:
            at = state.get(tool.target)
            if not at:
                raise ValueError("Aim at a block first")
            args.update(zip(("x", "y", "z"), at))
        calls.append((tool.name, {k: args[k] for k in tool.params}))
    return validate_plan(registry, calls)
