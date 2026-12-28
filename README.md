# SymbioteD Agent

Run: `python3 -m symbioted_agent --llm qwen3:4b` (omit `--llm` for rules)
Test: `python3 -m unittest discover -s tests`

## Add a tool
1. Add one file in `symbioted_agent/tools/` exporting `TOOL`.
2. Add a matching action in the game (`symbiote.gd`).
3. Add a test. Tools never import each other.
