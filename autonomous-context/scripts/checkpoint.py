"""Small local workflow checkpoints. Run inside the intended Git checkout."""
import argparse
from contextlib import contextmanager
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import time
from uuid import uuid4

RUN = re.compile(r"[a-f0-9]{32}")
TASK = re.compile(r"[a-z0-9][a-z0-9_-]{0,63}")
STAGES = ("planned", "implementing", "verifying", "review", "paused", "complete")
TERMINAL = {"done", "cancelled"}


def git(*args):
    return subprocess.check_output(
        ["git", *args], text=True,
        env={k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    ).rstrip("\n")


def child(folder, name):
    path = folder / name
    if path.is_symlink():
        raise ValueError("Refusing linked checkpoint path")
    return path


def storage():
    if git("rev-parse", "--is-inside-work-tree") != "true":
        raise ValueError("Run inside a Git worktree")
    common = Path(git("rev-parse", "--git-common-dir")).resolve(strict=True)
    # Refuse custom gitdirs inside a checkout, where git add could see run files.
    if common.name != ".git":
        raise ValueError("Unsupported Git directory. Keep the brief in memory.")
    return child(child(common, "my-agent-skills"), "runs")


def text(value, limit=512):
    if not isinstance(value, str) or not value.strip() or len(value) > limit:
        raise ValueError(f"Expected 1 to {limit} characters of summary text")
    return value


def unique(pairs):
    if len(dict(pairs)) != len(pairs):
        raise ValueError("Duplicate checkpoint fields")
    return dict(pairs)


def validate_tasks(tasks):
    if not isinstance(tasks, dict):
        raise ValueError("Expected a task map")
    for key, item in tasks.items():
        if not TASK.fullmatch(key) or not isinstance(item, dict):
            raise ValueError("Invalid task ID or record")
        if set(item) - {"status", "owner", "depends", "branch", "base", "result", "retain"}:
            raise ValueError("Unexpected task field")
        if type(item.get("retain", False)) is not bool:
            raise ValueError("retain must be a boolean")
        if item.get("status") not in ("pending", "running", "blocked", "done", "cancelled"):
            raise ValueError("Invalid task status")
        for field in ("owner", "branch", "base", "result"):
            if field in item:
                text(item[field])
        deps = item.get("depends", [])
        if not isinstance(deps, list) or any(not isinstance(d, str) or d not in tasks or d == key for d in deps):
            raise ValueError("Invalid dependency")


def read_state(folder):
    with child(folder, "state.json").open(encoding="utf-8") as source:
        state = json.loads(text(source.read(65537), 65536), object_pairs_hook=unique)
    if (not isinstance(state, dict) or state.get("version") != 1
            or state.get("id") != folder.name or state.get("stage") not in STAGES
            or type(state.get("revision")) is not int or not isinstance(state.get("tasks"), dict)):
        raise ValueError("Invalid checkpoint. Reconcile manually.")
    text(state.get("title"), 160)
    for key in ("updated", "head"):
        text(state.get(key))
    validate_tasks(state["tasks"])
    return state


def write(path, data):
    tmp = tempfile.NamedTemporaryFile(dir=path.parent, mode="w", encoding="utf-8",
                                      delete=False)
    try:
        with tmp:
            tmp.write(data)
        os.replace(tmp.name, path)
    finally:
        Path(tmp.name).unlink(missing_ok=True)


@contextmanager
def exclusive(folder):
    lock = folder / ".writing"
    for _ in range(50):
        try:
            lock.mkdir()
            break
        except FileExistsError:
            time.sleep(0.04)
    else:
        raise ValueError("Busy or interrupted write. Inspect before retrying.")
    try:
        yield
    finally:
        lock.rmdir()


def save(folder, state):
    state.update(updated=datetime.now(timezone.utc).isoformat(),
                 branch=git("branch", "--show-current"), head=git("rev-parse", "HEAD"))
    state["revision"] += 1
    payload = json.dumps(state, ensure_ascii=False, indent=2) + "\n"
    write(child(folder, "state.json"), text(payload, 65536))
    print(state["id"], state["revision"], state["stage"])


def summary(folder):
    s = read_state(folder)
    return {k: s.get(k) for k in ("id", "title", "stage", "revision", "updated", "branch", "prd", "pr")}


def resume(folder, state, include):
    """Bound the first read. Preserve full records on disk for selective follow-up."""
    tasks = state["tasks"]
    keep = set(include)
    if keep - tasks.keys():
        raise ValueError("Unknown task ID")
    keep.update(k for k, v in tasks.items() if v["status"] not in TERMINAL or v.get("retain"))
    pending = list(keep)
    while pending:
        for dep in tasks[pending.pop()].get("depends", []):
            if dep not in keep:
                keep.add(dep)
                pending.append(dep)
    result = dict(state)
    result["tasks"] = {k: v for k, v in tasks.items() if k in keep}
    result["omitted"] = {k: v["status"] for k, v in tasks.items() if k not in keep}
    for section in ("brief", "decisions", "handoff"):
        path = note_path(folder, section)
        if path.exists():
            with path.open(encoding="utf-8") as source:
                result[section] = text(source.read(8193), 8192)
    print(json.dumps(result, ensure_ascii=False, separators=(",", ":")))


def run(args):
    runs = storage()
    if args.action == "list":
        for folder in sorted(runs.iterdir()) if runs.exists() else []:
            if RUN.fullmatch(folder.name) and not folder.is_symlink():
                try:
                    record = summary(folder)
                    if args.all or record["stage"] != "complete":
                        print(json.dumps(record, ensure_ascii=False))
                except (ValueError, OSError) as error:
                    print(f"Unreadable run {folder.name}: {error}", file=sys.stderr)
        return
    if args.action == "init":
        title = text(args.title, 160)
        brief = text(sys.stdin.read(4097), 4096)
        git("rev-parse", "--verify", "HEAD")
        if not git("branch", "--show-current"):
            raise ValueError("Initialize on the coordinator branch")
        folder = runs / uuid4().hex
        folder.mkdir(mode=0o700, parents=True)
        (folder / "tasks").mkdir(mode=0o700)
        write(folder / "brief.md", brief)
        save(folder, dict(version=1, id=folder.name, revision=0, title=title,
                          stage="planned", tasks={}))
        return
    if not RUN.fullmatch(args.run):
        raise ValueError("Use the exact run ID from list")
    folder = child(runs, args.run)
    if args.action == "resume":
        resume(folder, read_state(folder), args.include)
        return
    if args.action == "show":
        state = read_state(folder)
        if args.section == "state":
            print(json.dumps(state, ensure_ascii=False, indent=2))
        else:
            with note_path(folder, args.section).open(encoding="utf-8") as source:
                print(text(source.read(8193), 8192))
        return
    data = text(sys.stdin.read(8193), 8192)
    with exclusive(folder):
        state = read_state(folder)
        if state["stage"] == "complete":
            raise ValueError("Completed runs are closed")
        task_note = args.action == "note" and args.section.startswith("task:")
        if not task_note and git("branch", "--show-current") != state["branch"]:
            raise ValueError("Save from the original coordinator branch")
        if args.action == "note":
            path = note_path(folder, args.section)
            if task_note and args.section[5:] not in state["tasks"]:
                raise ValueError("Unknown task")
            if not path.exists() or path.read_text(encoding="utf-8") != data:
                write(path, data)
            return
        if args.revision != state["revision"]:
            raise ValueError("Stale revision. Read and reconcile the current checkpoint.")
        previous = dict(state, tasks=state["tasks"].copy())
        patch = json.loads(data, object_pairs_hook=unique)
        if not isinstance(patch, dict) or not patch or set(patch) - {"stage", "prd", "pr", "tasks", "next"}:
            raise ValueError("Invalid state patch")
        if patch.get("stage", state["stage"]) not in STAGES:
            raise ValueError("Invalid stage")
        tasks = patch.pop("tasks", {})
        if not isinstance(tasks, dict):
            raise ValueError("Expected a task map")
        state["tasks"].update(tasks)
        validate_tasks(state["tasks"])
        for key, value in patch.items():
            state[key] = text(value)
        if state["stage"] == "complete":
            if any(t["status"] not in TERMINAL for t in state["tasks"].values()):
                raise ValueError("Unfinished tasks remain")
            state.pop("next", None)
        if state == previous and git("rev-parse", "HEAD") == state["head"]:
            print(state["id"], state["revision"], state["stage"])
            return
        save(folder, state)


def note_path(folder, section):
    if section in ("brief", "decisions", "handoff"):
        return child(folder, section + ".md")
    if section.startswith("task:") and TASK.fullmatch(section[5:]):
        return child(child(folder, "tasks"), section[5:] + ".md")
    raise ValueError("Choose brief, decisions, handoff or task:<id>")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    cmds = parser.add_subparsers(dest="action", required=True)
    cmds.add_parser("init").add_argument("title")
    cmds.add_parser("list").add_argument("--all", action="store_true")
    recovery = cmds.add_parser("resume", help="Read open tasks and selected completed evidence")
    recovery.add_argument("run")
    recovery.add_argument("--include", action="append", default=[], metavar="TASK")
    for action in ("show", "save", "note"):
        sub = cmds.add_parser(action)
        sub.add_argument("run")
        if action == "save":
            sub.add_argument("revision", type=int)
        elif action == "show":
            sub.add_argument("section", nargs="?", default="state")
        else:
            sub.add_argument("section")
    try:
        run(parser.parse_args())
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        parser.error(str(exc))
