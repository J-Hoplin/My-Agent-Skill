"""Resolve PRD defaults outside the installed skill. Python 3.8+, standard library."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import tempfile

DEFAULT = {"provider": "github-issue", "target": "current"}


def validate(data):
    if not isinstance(data, dict) or set(data) != {"provider", "target"}:
        raise ValueError("Expected only provider and target")
    if any(not isinstance(v, str) or not v.strip() or not v.isprintable()
           for v in data.values()):
        raise ValueError("Expected nonempty printable strings")
    return data


def unique(pairs):
    if len(dict(pairs)) != len(pairs):
        raise ValueError("Duplicate destination keys")
    return dict(pairs)


def read(path):
    try:
        return validate(json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique))
    except FileNotFoundError:
        if path.is_symlink():
            raise ValueError(f"Broken link at {path}")
        return None
    except ValueError as exc:
        raise ValueError(f"Invalid destination at {path}: {exc}") from exc


def paths(root):
    # Git worktrees share preferences without tracking them in the product.
    project = root / ".my-agent-skills"
    if (root / ".git").exists():
        result = subprocess.run(["git", "rev-parse", "--git-common-dir"], cwd=root,
                                text=True, capture_output=True,
                                env={k: v for k, v in os.environ.items()
                                     if not k.startswith("GIT_")})
        if result.returncode or not result.stdout.strip():
            raise ValueError(f"Cannot locate shared Git settings for {root}")
        project = (root / result.stdout.rstrip("\n")).resolve() / "my-agent-skills"
    return {"project": project / "prd.json",
            "global": Path.home() / ".config" / "my-agent-skills" / "prd.json"}


def resolve(root, override=None):
    if override is not None:
        return "request", validate(override)
    for scope, path in paths(root).items():
        value = read(path)
        if value is not None:
            return scope, value
    return "default", DEFAULT


def save(root, scope, value):
    validate(value)
    path = paths(root)[scope]
    if path.is_symlink() or path.parent.is_symlink():
        raise ValueError(f"Refusing to replace linked configuration: {path}")
    read(path)  # Never silently overwrite unknown or malformed settings.
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    tmp = tempfile.NamedTemporaryFile(dir=path.parent, delete=False, mode="w",
                                      encoding="utf-8")
    temp = Path(tmp.name)
    try:
        with tmp:
            json.dump(value, tmp, ensure_ascii=False, indent=2)
            tmp.write("\n")
        os.replace(temp, path)
    finally:
        temp.unlink(missing_ok=True)
    if read(path) != value:
        raise ValueError(f"Destination verification failed: {path}")
    return path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, type=Path, help="Coordinator project root")
    parser.add_argument("--destination", nargs=2, metavar=("PROVIDER", "TARGET"))
    parser.add_argument("--save", choices=["project", "global"],
                        help="Persist an explicitly approved default")
    args = parser.parse_args()
    if not args.root.is_dir():
        parser.error("Project root must exist")
    root = args.root.resolve()
    selection = None
    if args.destination:
        selection = dict(zip(("provider", "target"), args.destination))
    if args.save and not selection:
        parser.error("--save requires --destination")
    try:
        if args.save:
            path = save(root, args.save, selection)
            print(json.dumps({"saved": str(path)}, ensure_ascii=False))
        else:
            source, value = resolve(root, selection)
            print(json.dumps({"source": source, **value}, ensure_ascii=False))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
