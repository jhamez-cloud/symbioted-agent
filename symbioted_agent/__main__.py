"""Run: python3 -m symbioted_agent [--llm qwen3:4b]"""
import argparse
import json
import socket

from . import ollama, registry, rules


def respond(tools, state, model):
    try:
        if model:
            try:
                return {"steps": ollama.plan(tools, state, model), "say": "On it."}
            except Exception as error:
                print("Model failed, using rules:", error)
        return {"steps": rules.plan(tools, state), "say": "On it."}
    except ValueError as error:
        return {"steps": [], "say": str(error)}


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
