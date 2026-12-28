"""Preview or create a reviewed Markdown host adapter. Never calls host tools."""
import argparse
import json
from pathlib import Path
import re

FIELDS = ("evidence", "dispatch", "status", "result", "messaging", "workspace", "recovery")


def unique(pairs):
    if len(pairs) != len(dict(pairs)):
        raise ValueError("Duplicate adapter fields")
    return dict(pairs)


def render(spec):
    if not isinstance(spec, dict) or set(spec) != {"host", *FIELDS}:
        raise ValueError("Expected host and " + ", ".join(FIELDS))
    for value in spec.values():
        if not isinstance(value, str) or not value.strip() or not value.isprintable():
            raise ValueError("Each adapter field must be a printable line")
    host = spec["host"]
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", host) or len(host) > 50:
        raise ValueError("Invalid host slug")
    if host in {"autonomous", "orca", "codex", "claude-code"}:
        raise ValueError("Use the existing orchestration route")
    name = host + "-orchestration"
    body = "\n".join(f"- **{key.title()}** {spec[key]}" for key in FIELDS)
    return name, f"""---
name: {name}
description: "Run approved visible child tasks under the active {host} parent with autonomous-orchestration."
---

# {host} orchestration

Use only inside the verified {host} session. Follow the parent coordinator's
approved task, permissions and endpoint. Never spawn workers without approval.
A dispatched worker returns its assignment without further delegation.

{body}

Verify the actual parent, child ID and checkout before edits. Report missing
capabilities to the parent. Reconcile ambiguous operations before retrying.
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--spec", required=True, type=Path)
    parser.add_argument("--approved-create", action="store_true")
    args = parser.parse_args()
    try:
        name, content = render(json.loads(args.spec.read_text(encoding="utf-8"),
                                          object_pairs_hook=unique))
        root = args.root.resolve(strict=True)
        if not root.is_dir():
            parser.error("Select an existing skills directory")
        folder = root / name
        target = folder / "SKILL.md"
        if folder.exists() or folder.is_symlink():
            parser.error(f"Refusing to replace {folder}")
        if not args.approved_create:
            print(f"Preview: {target}\n{content}")
            return
        folder.mkdir()
        with target.open("x", encoding="utf-8") as stream:
            stream.write(content)
        if target.read_text(encoding="utf-8") != content:
            parser.error("Read-back mismatch")
        print(target)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
