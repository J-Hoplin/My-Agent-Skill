# Code Attribution

Use this reference when the user asks which repository, commit, file, line, function, or component caused the incident.

## Evidence Priority

Prefer evidence in this order:

1. Correlated error stack trace with file, line, exception, and trace ID.
2. Profiling hotspot with function, call path, runtime scope, and affected time window.
3. Trace resource or operation with error metadata and service ownership.
4. Source Code Integration tags such as `git.repository_url`, `git.commit.sha`, `git.branch`, `version`, and deployment environment.
5. Inspection of the exact deployed commit in the repository.

Use frontend source maps or equivalent symbolication before naming minified browser code.

## Attribution Levels

| Level | Allowed conclusion |
|---|---|
| Confirmed | Exact deployed source explains the observed runtime path and telemetry |
| Strong candidate | Stack or profile identifies a location, but source or mechanism is incomplete |
| Component only | Evidence identifies a service, endpoint, dependency, or subsystem |
| Unknown | Telemetry cannot identify a responsible code location |

Do not convert a log emission site into the defect location automatically. A stack frame may be where an error is observed, wrapped, retried, or propagated. Inspect callers, ownership, timeout budgets, and the originating downstream failure.

## Repository Inspection

When repository access is available:

1. Resolve the repository and exact deployed commit from telemetry.
2. Preserve user changes and inspect that revision without switching or resetting their worktree.
3. Trace the runtime call path from the observed endpoint or operation to the suspicious function.
4. Verify configuration, generated code, dependency versions, and feature-flag behavior active in that deployment.
5. Identify the smallest code or configuration location whose behavior explains the evidence.

If the deployed revision cannot be resolved, state that code analysis is against a candidate revision.

## Required Output

For each candidate, report:

- repository and commit or version;
- file, line, function, or component;
- runtime evidence;
- why it is causal, contributing, or only propagating;
- attribution level and confidence;
- missing evidence needed for confirmation.

If no location is supportable, say: `No responsible source location was confirmed from the available telemetry.` Then recommend the instrumentation needed, such as trace-log correlation, stack capture, profiling, source maps, or Git metadata.
