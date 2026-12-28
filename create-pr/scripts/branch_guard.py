#!/usr/bin/env python3
"""Create a task branch from live origin HEAD or validate the current checkout."""
import argparse
from pathlib import Path
import re
import subprocess
import sys
import unicodedata

SHARED = {
    "main", "master", "trunk", "develop", "development", "dev", "staging",
    "stage", "production", "prod", "release", "stable", "gh-pages", "head",
}


def git(*args, optional=False, cwd=None):
    result = subprocess.run(["git", *args], text=True, stdout=subprocess.PIPE, cwd=cwd)
    if result.returncode == 1 and optional:
        return ""
    if result.returncode:
        raise ValueError(f"git {args[0]} failed. Check repository state and origin access.")
    return result.stdout.rstrip("\n")


def segment(text):
    text = unicodedata.normalize("NFC", text.strip())
    text = re.sub(r"[^\w.-]+", "-", text)
    text = re.sub(r"\.{2,}", "-", text).strip(".-")
    if not text or not any(c.isalnum() for c in text):
        raise ValueError("Provide a nonempty Git nickname and a descriptive task title.")
    return text


def task_branch(title):
    nickname = segment(git("config", "--get", "user.name", optional=True))
    if nickname.casefold() in {"head", "origin", "refs", "remotes"}:
        raise ValueError("The Git nickname conflicts with a reserved ref prefix.")
    branch = f"{nickname}/{segment(title.lower())}"
    git("check-ref-format", "--branch", branch)
    return branch


def checkout(cwd=None):
    ref = git("symbolic-ref", "--quiet", "HEAD", optional=True, cwd=cwd)
    if not ref.startswith("refs/heads/"):
        raise ValueError("Detached HEAD or non-local ref. Check out a local branch first.")
    for state in ("MERGE_HEAD", "CHERRY_PICK_HEAD", "REVERT_HEAD", "rebase-merge",
                  "rebase-apply", "sequencer", "BISECT_START"):
        if (Path(cwd or ".") / git("rev-parse", "--git-path", state, cwd=cwd)).exists():
            raise ValueError(f"Unfinished Git operation ({state}). Preserve it and stop.")
    return ref[len("refs/heads/"):], git("rev-parse", "--verify", "HEAD^{commit}", cwd=cwd)


def remote_state(branch):
    target = f"refs/heads/{branch}"
    output = git("ls-remote", "--symref", "origin", "HEAD", target)
    fields = [line.split("\t", 1) for line in output.splitlines() if "\t" in line]
    bases = [v[len("ref: refs/heads/"):] for v, k in fields
             if k == "HEAD" and v.startswith("ref: refs/heads/")]
    tips = [v for v, k in fields if k == "HEAD" and not v.startswith("ref:")]
    if len(bases) != 1 or len(tips) != 1:
        raise ValueError("Cannot determine origin's default branch and tip. No local fallback.")
    base = bases[0]
    git("check-ref-format", "refs/heads/" + base)
    if branch.casefold() == base.casefold():
        raise ValueError("The requested task branch is the default branch on origin.")
    return base, tips[0], any(k == target for _, k in fields)


def new_worktree_path(path):
    if path.exists() or path.is_symlink() or not path.parent.is_dir():
        raise ValueError("Choose an unused worktree path under an existing directory.")
    target = path.resolve()
    for flag in ("--show-toplevel", "--git-common-dir"):
        root = Path(git("rev-parse", flag)).resolve()
        if root == target or root in target.parents:
            raise ValueError("Place the new worktree outside the checkout and Git directory.")
    return target


def run(action, title, worktree=None):
    current, head = checkout()
    if worktree is not None:
        if action != "start":
            raise ValueError("--worktree is only for start. Run check inside the target checkout.")
        worktree = new_worktree_path(worktree)
    branch = task_branch(title)
    if action == "check" and (current.casefold() in SHARED or current != branch):
        raise ValueError(f"Expected {branch}, found {current}. Do not commit or push.")
    base, tip, exists = remote_state(branch)
    if action == "start":
        if exists or git("branch", "--list", branch):
            raise ValueError("Task branch already exists. Do not reset or replace it.")
        if worktree is None and head != tip and git("status", "--porcelain"):
            raise ValueError("Local changes on a different base. Preserve them in place.")
        tracking = f"refs/remotes/origin/{base}"
        if git("symbolic-ref", "--quiet", tracking, optional=True):
            raise ValueError("Remote-tracking ref is symbolic. Refusing to update it.")
        git("fetch", "--no-tags", "--no-recurse-submodules", "--refmap=", "origin",
            f"refs/heads/{base}:{tracking}")
        if git("rev-parse", "--verify", tracking) != tip or remote_state(branch) != (base, tip, False):
            raise ValueError("Origin changed during preparation. Inspect and retry from scratch.")
        if checkout() != (current, head):
            raise ValueError("Checkout changed during preparation. Stop and inspect.")
        if worktree is None:
            git("switch", "--no-track", "-c", branch, tip)
        else:
            git("worktree", "add", "--no-track", "-b", branch, str(worktree), tip)
            if checkout() != (current, head):
                raise ValueError("Coordinator checkout changed during worktree creation.")
            if git("status", "--porcelain", cwd=worktree):
                raise ValueError("New worktree is dirty. Inspect before dispatch.")
        if checkout(worktree) != (branch, tip):
            raise ValueError("New checkout does not match the verified origin tip.")
    elif checkout() != (branch, head):
        raise ValueError("Checkout changed during verification. Stop and inspect.")
    if worktree is not None:
        print(f"worktree={worktree}")
    print(f"branch={branch}\nbase=origin/{base}\norigin_tip={tip}\nhead={checkout(worktree)[1]}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["start", "check"])
    parser.add_argument("title", help="Task title, without the Git nickname")
    parser.add_argument("--worktree", type=Path, help="Start in a new linked checkout")
    args = parser.parse_args()
    try:
        run(args.action, args.title, args.worktree)
    except (ValueError, OSError) as error:
        sys.exit(f"Blocked: {error}")
