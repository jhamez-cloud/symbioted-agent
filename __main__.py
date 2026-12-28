"""Run: python3 -m symbioted_agent [--llm qwen3:4b]"""
import argparse
import json
import socket

from . import ollama, registry, rules


def respond(tools, state, model):
    def ok(steps, source):
        print("via", source)
        return {"steps": steps, "say": "On it."}

    try:
        if not model or len(state["text"].split()) <= 6:
            return ok(rules.plan(tools, state), "rules")
    except ValueError as error:
        if not model:
            return {"steps": [], "say": str(error)}
    try:
        return ok(ollama.plan(tools, state, model), "model")
    except Exception as error:
        print("Model failed:", error)
        return {"steps": [], "say": "I couldn't work that out. Try a shorter command."}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--llm", metavar="MODEL")
    model = parser.parse_args().llm
    tools = registry.load()
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind(("127.0.0.1", 9999))
    print("Fairy ready with:", ", ".join(sorted(tools)))
    while True:
        packet, address = sock.recvfrom(4096)
        state = json.loads(packet)
        reply = respond(tools, state, model)
        print(repr(state["text"]), "->", reply["steps"] or reply["say"])
        sock.sendto(json.dumps(reply).encode(), address)


try:
    main()
except KeyboardInterrupt:
    pass
