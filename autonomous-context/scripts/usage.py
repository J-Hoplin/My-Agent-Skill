"""Read only explicitly selected provider logs. Emit aggregate counts, never content."""
import argparse
from datetime import datetime
import json
from pathlib import Path


def timestamp(value):
    stamp = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if stamp.tzinfo is None:
        raise ValueError("Timestamp requires a timezone")
    return stamp


def counters(usage, provider):
    raw = usage["input_tokens"]
    output = usage["output_tokens"]
    if provider == "codex":
        cached = usage["cached_input_tokens"]
        created = 0  # Included in Codex input. Never add reasoning on top of output.
    else:
        cached = usage["cache_read_input_tokens"]
        created = usage["cache_creation_input_tokens"]
    if any(type(v) is not int or v < 0 for v in (raw, output, cached, created)):
        raise ValueError("Invalid token counters")
    if provider == "codex":
        raw -= cached
        if raw < 0:
            raise ValueError("Invalid cache counters")
    return raw, created, cached, output


def records(path, provider):
    if not path.is_file() or path.suffix != ".jsonl":
        raise ValueError("Supply an uncompressed provider JSONL file")
    session = None
    previous = None
    with path.open(encoding="utf-8") as source:
        for line in source:
            row = json.loads(line)
            if provider == "claude":
                if row.get("type") != "assistant":
                    continue
                message = row["message"]
                if not message.get("usage"):
                    continue
                key = message.get("id") or row.get("requestId")
                if not key:
                    raise ValueError("Claude message ID missing")
                usage = counters(message["usage"], provider)
            else:
                payload = row.get("payload") or {}
                if row.get("type") == "session_meta":
                    session = payload.get("id") or payload.get("session_id")
                if row.get("type") != "event_msg" or payload.get("type") != "token_count":
                    continue
                info = payload.get("info")
                if not info:
                    continue
                if not session:
                    raise ValueError("Codex session metadata missing")
                total = counters(info["total_token_usage"], provider)
                if previous == total:
                    continue
                if previous is None:
                    # Forked sessions can begin with an inherited cumulative counter.
                    usage = counters(info["last_token_usage"], provider)
                else:
                    usage = tuple(a - b for a, b in zip(total, previous))
                    if min(usage) < 0:
                        raise ValueError("Codex counter reset. Split the measurement window.")
                previous = total
                key = (session, total)
            if sum(usage):
                yield key, timestamp(row["timestamp"]), usage


def measure(paths, provider, since, until):
    unique = {}
    messages = {}
    for path in paths:
        found = False
        for key, stamp, usage in records(path, provider):
            if provider == "claude":
                # A streamed reply can span files and buckets. Assign it once,
                # using the first observed timestamp and largest cumulative sample.
                found = True
                first, peak = messages.get(key, (stamp, usage))
                messages[key] = min(first, stamp), max(peak, usage, key=lambda v: (sum(v), v))
            elif since <= stamp < until:
                found = True
                if key in unique and unique[key] != usage:
                    raise ValueError("Conflicting Codex records")
                unique[key] = usage
        if not found:
            raise ValueError("No matching usage in a selected file. Verify interval and schema.")
    if provider == "claude":
        unique = {k: v for k, (stamp, v) in messages.items() if since <= stamp < until}
    fresh, created, cache, output = (map(sum, zip(*unique.values())) if unique else (0, 0, 0, 0))
    return dict(calls=len(unique), input=fresh + created + cache, cache_read=cache,
                output=output, total=fresh + created + cache + output,
                excluding_cache_reads=fresh + created + output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for provider in ("codex", "claude"):
        parser.add_argument("--" + provider, type=Path, action="append", default=[])
    parser.add_argument("--since", required=True)
    parser.add_argument("--until", required=True)
    args = parser.parse_args()
    if not (args.codex or args.claude):
        parser.error("Supply at least one provider log")
    try:
        start, stop = timestamp(args.since), timestamp(args.until)
        if start >= stop:
            raise ValueError("Expected since < until")
        groups = {p: measure(paths, p, start, stop)
                  for p, paths in (("codex", args.codex), ("claude", args.claude)) if paths}
    except (OSError, KeyError, TypeError, AttributeError, ValueError) as exc:
        parser.error(f"Measurement unavailable ({type(exc).__name__}). Check logs and time range.")
    groups["combined"] = {k: sum(g[k] for g in groups.values())
                          for k in next(iter(groups.values()))}
    print(json.dumps(groups))


if __name__ == "__main__":
    main()
