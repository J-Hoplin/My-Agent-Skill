# Evidence and Causality

Use this reference to decide whether an observation is a root cause, a contributing factor, a propagated symptom, or merely correlated.

## Build the Causal Chain

Express the incident as:

`triggering change or condition -> failure mechanism -> propagated symptoms -> user/business impact`

Do not promote a symptom such as a restart, OOM kill, 5xx response, queue backlog, or connection-pool saturation to root cause until the initiating mechanism is known.

## Grade Every Claim

| Grade | Meaning | Required wording |
|---|---|---|
| Fact | Directly observed in scoped telemetry or source | State the observation and link or query |
| Inference | Multiple observations support one explanation | State reasoning and confidence |
| Hypothesis | Plausible but missing decisive evidence | State the next falsifying check |

Use `high`, `medium`, or `low` confidence. High confidence normally requires:

- onset timing that follows the suspected trigger;
- a mechanism that explains the observed signal chain;
- a counterfactual, rollback, unaffected cohort, or before/after comparison;
- weaker alternatives or evidence that rules them out.

Do not call a conclusion conclusive when evidence is sampled, truncated, from a single trace, or missing a meaningful comparison.

## Compare Like with Like

Keep environment, service, version, region, resource, and aggregation constant. Compare:

- incident window versus healthy baseline;
- affected version versus unaffected version;
- affected region, pod, host, or user cohort versus peers;
- p50, p95, p99, error rate, throughput, and saturation rather than averages alone.

Explain traffic-volume or sampling changes that could distort comparisons.

## Cross-Check Signals

Use the smallest sufficient combination:

- Metrics quantify onset, magnitude, distribution, and saturation.
- Traces locate latency and error propagation across service boundaries.
- Logs provide exceptions, stack traces, input context, and handler behavior.
- Change tracking identifies deployments, flags, configuration, schema, Kubernetes, scale, and traffic changes.
- Profiling identifies CPU, allocation, retained heap, lock, and runtime hotspots.
- RUM ties backend or frontend behavior to real user impact.
- DBM, infrastructure, and provider status confirm dependency-specific mechanisms.

For traces, inspect `span.kind`, hidden children, error paths, long gaps, and the final downstream hop. Search correlated logs. Never present a propagating service as the originating service without evidence.

## Classify Ownership

Choose the narrowest supported class:

- application code bug;
- missing edge-case handling;
- configuration or feature-flag issue;
- database or dependency behavior;
- infrastructure, network, or capacity issue;
- expected protection behavior under load;
- external provider or upstream traffic issue;
- insufficient observability.

Separate root-cause ownership from improvement ownership. An external trigger can still expose team-owned retry, timeout, isolation, or fallback weaknesses.

## Handle Incomplete Evidence

Check tool responses for truncation, pagination, sampling, retention, and missing tags. Expand or narrow queries before concluding. If gaps remain:

1. State what was inspected.
2. State what was not observable.
3. Lower confidence.
4. Give the smallest next query or instrumentation change that would decide the issue.

## Common Failure Modes

- Treating temporal correlation as causation.
- Stopping at the first error span or proxy.
- Assuming no matching result means no event occurred.
- Comparing different environments, versions, or aggregations.
- Blaming code when the evidence only identifies a dependency timeout.
- Recommending a fix without rollback and measurable verification.
