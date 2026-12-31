"""Read-only Git preflight for a single worker worktree from an integration checkout."""
import argparse
import os
from pathlib import Path
import re
import subprocess


def git(directory, *args):
    return subprocess.check_output(
        ["git", "--no-optional-locks", "-C", str(directory), *args],
        env={k: v for k, v in os.environ.items() if not k.startswith("GIT_")},
        text=True, stderr=subprocess.PIPE
    ).rstrip("\n")


def inspect(target, branch, base):
    if target.is_symlink() or not re.fullmatch(r"(?:[0-9a-f]{40}|[0-9a-f]{64})", base):
        raise ValueError("Require a real worktree and full recorded starting SHA")
    source = Path(git(".", "rev-parse", "--show-toplevel")).resolve()
    path = target.resolve(strict=True)
    if path == source or path in source.parents or source in path.parents:
        raise ValueError("Keep coordinator and nested directories")
    if Path(git(path, "rev-parse", "--show-toplevel")).resolve() != path:
        raise ValueError("Not a worktree root")
    if not (path / ".git").is_file():
        raise ValueError("Keep primary checkout")
    common = (source / git(source, "rev-parse", "--git-common-dir")).resolve()
    if (path / git(path, "rev-parse", "--git-common-dir")).resolve() != common:
        raise ValueError("Different repository")
    if "/" not in branch or git(path, "symbolic-ref", "HEAD") != "refs/heads/" + branch:
        raise ValueError("Unexpected worker branch")
    if git(path, "rev-parse", "HEAD") != base:
        raise ValueError("Worker has a different revision")
    git(source, "merge-base", "--is-ancestor", base, "HEAD")
    admin = Path(git(path, "rev-parse", "--absolute-git-dir"))
    for marker in ("locked", "MERGE_HEAD", "CHERRY_PICK_HEAD", "REVERT_HEAD",
                   "rebase-merge", "rebase-apply", "sequencer", "BISECT_START"):
        if (admin / marker).exists():
            raise ValueError("Locked or unfinished operation")
    if git(path, "status", "--porcelain", "--ignored", "--untracked-files=all",
           "--ignore-submodules=none"):
        raise ValueError("Local changes or extra files")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    parser.add_argument("branch")
    parser.add_argument("base")
    args = parser.parse_args()
    try:
        inspect(args.path, args.branch, args.base)
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"Keep worktree: {error}\n")
    print("Git checks passed. Verify ownership, inactivity, integration and approval separately.")
