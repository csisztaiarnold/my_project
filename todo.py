#!/usr/bin/env python3
"""A tiny command-line todo app."""
import json
import sys
from pathlib import Path

DB = Path(__file__).with_name("todos.json")


def load():
    return json.loads(DB.read_text()) if DB.exists() else []


def save(todos):
    DB.write_text(json.dumps(todos, indent=2))


def main(args):
    todos = load()
    cmd = args[0] if args else "list"

    if cmd == "add" and len(args) > 1:
        todos.append({"text": " ".join(args[1:]), "done": False})
        save(todos)
        print(f"Added: {todos[-1]['text']}")
    elif cmd == "done" and len(args) > 1:
        todos[int(args[1]) - 1]["done"] = True
        save(todos)
        print("Marked as done.")
    elif cmd == "undo" and len(args) > 1:
        todos[int(args[1]) - 1]["done"] = False
        save(todos)
        print("Marked as not done.")
    elif cmd == "remove" and len(args) > 1:
        removed = todos.pop(int(args[1]) - 1)
        save(todos)
        print(f"Removed: {removed['text']}")
    elif cmd == "edit" and len(args) > 2:
        item = todos[int(args[1]) - 1]
        old, item["text"] = item["text"], " ".join(args[2:])
        save(todos)
        print(f"Renamed: {old} -> {item['text']}")
    elif cmd == "clear":
        remaining = [t for t in todos if not t["done"]]
        save(remaining)
        print(f"Cleared {len(todos) - len(remaining)} completed item(s).")
    elif cmd == "list":
        if not todos:
            print("Nothing to do!")
        for i, t in enumerate(todos, 1):
            print(f"{i}. [{'x' if t['done'] else ' '}] {t['text']}")
    else:
        print("Usage: todo.py [list | add <text> | done <n> | undo <n> | remove <n> | edit <n> <text> | clear]")


if __name__ == "__main__":
    main(sys.argv[1:])
