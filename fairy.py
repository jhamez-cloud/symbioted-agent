"""The fairy's mind. Run: python3 agent/fairy.py   (add --llm qwen3:4b for a local model)"""
import argparse
import json
import socket
import urllib.request

TOOLS = {  # name: (description, parameters)
    "follow": ("Fly beside the player.", []),
    "stay": ("Wait here.", []),
    "stop": ("Cancel the current plan.", []),
    "move_to": ("Fly to a map position.", ["x", "z"]),
    "mine": ("Mine the block at a position.", ["x", "y", "z"]),
    "place": ("Place a block from your inventory.", ["x", "y", "z", "item"]),
    "gather_wood": ("Collect wood from nearby trees.", []),
    "build_wall": ("Build a wall in front of the player. Needs 6 planks.", []),
    "give": ("Hand your items to the player.", []),
}


def rules(state):
    words = state["text"].lower().split()
    look, spot = state.get("looking_at"), state.get("place_at")
    for word, tool in [("stop", "stop"), ("stay", "stay"), ("follow", "follow"), ("come", "follow"),
                       ("wall", "build_wall"), ("wood", "gather_wood"), ("give", "give")]:
        if word in words:
            return [{"tool": tool}], "On it."
    for word, tool, at in [("mine", "mine", look), ("place", "place", spot), ("go", "move_to", look)]:
        if word in words and at:
            return [{"tool": tool, "x": at[0], "y": at[1], "z": at[2], "item": "plank"}], "On it."
    return [], "Try: go there, mine that, place there, wood, wall, give or stop."


def llm(state, model):
    tools = []
    for name, (text, params) in TOOLS.items():
        properties = {p: {"type": "string" if p == "item" else "integer"} for p in params}
        tools.append({"type": "function", "function": {"name": name, "description": text,
            "parameters": {"type": "object", "properties": properties, "required": params}}})
    body = {"model": model, "stream": False, "think": False, "tools": tools, "messages": [
        {"role": "system", "content":
            "You are a fairy partner in a voxel game. Call tools in the order to carry them out. "
            "Positions are [x, y, z]. 'there' and 'that' mean looking_at; build at place_at."},
        {"role": "user", "content": json.dumps(state)}]}
    request = urllib.request.Request("http://localhost:11434/api/chat", json.dumps(body).encode(),
                                     {"Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=60) as response:
        calls = json.load(response)["message"]["tool_calls"]
    steps = []
    for call in calls[:12]:
        name, args = call["function"]["name"], call["function"].get("arguments") or {}
        if name not in TOOLS or any(p not in args for p in TOOLS[name][1]):
            raise ValueError(f"bad tool call {name} {args}")
        step = {"tool": name}
        for p in TOOLS[name][1]:
            step[p] = str(args[p]) if p == "item" else int(args[p])
        steps.append(step)
    return steps, "On it."


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--llm", metavar="MODEL")
    model = parser.parse_args().llm
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind(("127.0.0.1", 9999))
    print("Fairy brain ready.")
    while True:
        packet, address = sock.recvfrom(4096)
        state = json.loads(packet)
        try:
            steps, say = llm(state, model) if model else rules(state)
        except Exception as error:  # model missing, slow or confused
            print("Model failed, using rules:", error)
            steps, say = rules(state)
        print(repr(state["text"]), "->", steps)
        sock.sendto(json.dumps({"steps": steps, "say": say}).encode(), address)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
