# Root-Cause Report Contract

Use this structure for the final analysis. Keep every section concise under time pressure rather than removing it. Omit an optional section only when it is genuinely irrelevant; never omit scope, evidence grade, code attribution status, uncertainty, verification, or the investigation record.

## Executive Conclusion

- Status: `confirmed`, `likely`, or `unknown`
- Confidence: `high`, `medium`, or `low`
- One-sentence root cause or strongest hypothesis
- One-sentence user or business impact

## Scope and Impact

State the services, environment, versions, regions, resources, users, time range, error rate, latency, throughput, and saturation that were actually inspected. Mark unknown fields.

## Timeline

| Time | Event or signal | Interpretation |
|---|---|---|

Include onset, relevant changes, propagation, mitigation, and recovery.

## Causal Chain

`trigger -> mechanism -> propagated symptoms -> user/business impact`

Separate contributing factors from the initiating cause.

## Evidence

| Claim | Signal and scoped observation | Grade | Link or query |
|---|---|---|---|

Use fact, inference, or hypothesis as the grade. Mention sampling, truncation, pagination, or retention limits.

## Root-Cause Classification and Ownership

Classify the cause and distinguish:

- where the failure originated;
- which services propagated it;
- what the team owns and can improve;
- what belongs to an external dependency or another owner.

## Code Attribution

| Repository and revision | Location | Runtime evidence | Attribution level |
|---|---|---|---|

If unsupported, state that no responsible source location was confirmed.

## Improvements

Group recommendations into:

1. Immediate mitigation
2. Direct fix
3. Resilience
4. Recurrence prevention
5. Observability

For each recommendation, include priority, expected effect, risk, verification, rollback, and owner when known. Do not invent an owner.

## Verification Plan

Define measurable before/after checks using the same scope and aggregation. Include error rate, p95/p99 latency, throughput, saturation, trace or log recurrence, canary or cohort comparison, observation duration, and explicit success criteria as applicable.

## Ruled-Out Alternatives

List each credible alternative, the evidence checked, and why it is weaker or unresolved.

## Uncertainty and Next Evidence

State contradictory evidence, missing telemetry, uninspected scope, confidence limits, and the smallest next investigation that could change the conclusion.

## Investigation Record

Record the exact time windows, timezone, service, environment, version, filters, Datadog links or queries, repository revision, and any read-only Kubernetes commands used. This enables another investigator to reproduce the analysis.
