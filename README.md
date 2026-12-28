# SymbioteD Agent

The Python planning service for the SymbioteD game. It listens on
`127.0.0.1:9999` for a JSON game state, returns an ordered action plan, and
sends each response back to the game's UDP address.

The agent has two planning modes:

- **Rules mode** (default): a fast, offline keyword parser.
- **LLM mode**: a local Ollama chat model whose tool calls are validated before
  they reach the game.

## Requirements

- Python 3
- A running SymbioteD Godot client
- Ollama only for `--llm`

## Run

This checkout directory is named `symbioted-agent`, while the Python package
imports use `symbioted_agent`. Create a local alias once from the parent
directory, then run the package from the alias:

```bash
cd ..
ln -sfn symbioted-agent symbioted_agent
cd symbioted_agent
python3 -m symbioted_agent
```

For Ollama mode:

```bash
ollama pull qwen3:4b
python3 -m symbioted_agent --llm qwen3:4b
```

Start Ollama before running the service. If Ollama or the model is unavailable,
the agent reports the failure and returns a short fallback message.

Stop the service with `Ctrl+C`.

## State and response

The game sends a state object containing the player's and fairy's positions,
the aimed-at block, the fairy's inventory, and nearby materials. The service
returns:

```json
{
  "steps": [{"tool": "gather", "item": "wood", "amount": 12}],
  "say": "On it."
}
```

Plans are limited to 12 steps. Every tool call is checked by
`registry.validate_plan()` for known names, exact parameters, and terminal
actions. Short commands of six words or fewer stay in rules mode even when an
LLM is selected.

## Available tools

| Tool | Use |
|---|---|
| `gather` | Find and collect a nearby material |
| `mine` | Break one aimed-at block |
| `place` | Place one inventory item at the aimed-at position |
| `move_to` | Fly to an aimed-at position |
| `follow` | Follow the player; terminal action |
| `stay` | Wait at the current position; terminal action |
| `stop` | Cancel the current plan; terminal action |
| `give` | Transfer the fairy's inventory to the player |
| `build` | Build a house, tower, wall, bridge, stairs, or saved blueprint |
| `design` | Build a custom structure from shape parts |
| `save_blueprint` | Save the last structure under a valid underscore name |

Use `then` to chain rule-mode commands, for example:
`gather wood then build a house then follow`.

The `build` tool generates at most 240 blocks and supports:
`house`, `tower`, `wall`, `bridge`, and `stairs`. Custom blueprints are JSON
files in `blueprints/` and can be loaded by name.

## Test

With the local package alias created:

```bash
cd symbioted_agent
PYTHONPATH=.. python3 tests/test_plans.py
PYTHONPATH=.. python3 tests/test_build.py
```

The tests cover chained plans, ambiguous keywords, missing targets, terminal
actions, build ordering, and build limits.

## Add a tool

1. Add a Python module in `tools/` exporting a `Tool` as `TOOL`.
2. Give it unique name and keyword values.
3. Implement the matching action in the game's `actions.gd`.
4. Use `registry.validate_plan()` behavior to keep the tool contract exact.
5. Add a focused test in `tests/`.

Tools must not import or depend on other tools. The Godot action registry is the
final execution boundary for mining, placing, and crafting.
