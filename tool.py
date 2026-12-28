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
    parse: object = None      # rules mode: text -> args
    expand: object = None     # args -> extra data the game needs

    def validate(self, args):
        """Return a clean step, or raise ValueError. Never guess missing values."""
        args = {**self.defaults, **args}
        if set(args) != set(self.params):
            raise ValueError(f"{self.name} needs {sorted(self.params)}, got {sorted(args)}")
        step = {"tool": self.name, **{k: args[k] if kind is list else kind(args[k])
                                      for k, kind in self.params.items()}}
        return {**step, **self.expand(step)} if self.expand else step

    def schema(self):
        types = {int: "integer", str: "string", list: "array"}
        return {"type": "function", "function": {
            "name": self.name, "description": self.description,
            "parameters": {"type": "object", "required": list(self.params),
                           "properties": {k: {"type": types[v]} for k, v in self.params.items()}}}}
