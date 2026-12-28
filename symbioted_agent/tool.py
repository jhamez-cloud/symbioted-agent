"""The contract every tool follows. A tool knows nothing about other tools."""
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Tool:
    name: str                 # must match the action name in Godot
    description: str          # for the model: when to use it, and when not to
    keywords: tuple           # for rules mode; no two tools may share one
    params: dict = field(default_factory=dict)   # name -> int or str
    target: str = ""          # "looking_at" or "place_at" fills x, y, z in rules mode
    defaults: dict = field(default_factory=dict)  # rules-mode values for other params
    ends_plan: bool = False   # nothing may follow it

    def validate(self, args):
        """Return a clean step, or raise ValueError. Never guess missing values."""
        if set(args) != set(self.params):
            raise ValueError(f"{self.name} needs {sorted(self.params)}, got {sorted(args)}")
        return {"tool": self.name, **{k: kind(args[k]) for k, kind in self.params.items()}}

    def schema(self):
        types = {int: "integer", str: "string"}
        return {"type": "function", "function": {
            "name": self.name, "description": self.description,
            "parameters": {"type": "object", "required": list(self.params),
                           "properties": {k: {"type": types[v]} for k, v in self.params.items()}}}}
