---
name: datadog-root-cause-analysis
description: Use when investigating production incidents, errors, latency regressions, resource saturation, failed deployments, dependency failures, Kubernetes symptoms, or unexplained behavior with Datadog MCP, especially when the user asks for root cause, team-owned improvements, responsible code locations, or evidence-backed remediation and verification.
---

# Investigating Root Causes with Datadog

## Overview

Use Datadog MCP as the primary evidence source. Separate initiating change, failure mechanism, propagated symptoms, and impact. Prefer qualified conclusions over unsupported precision.

## Non-Negotiable Rules

- Keep the investigation read-only. Do not change Datadog entities without a separate explicit request. Never change Kubernetes resources while using this skill.
- Discover Datadog guidance before querying. Run `list_datadog_skills` with symptom keywords and, when an exact general domain skill name is already known, load it in parallel. Do not guess unknown skill names. Load every clearly relevant result and required related skill. Load `datadog/visualizations` for data-domain or chart work.
- Keep `service`, `env`, `version`, region, and time window consistent across signals.
- Treat sampled, truncated, paginated, or missing data as incomplete evidence, never proof of absence.
- Follow traces to the final downstream hop and correlate them with logs before assigning ownership.
- Label claims as fact, inference, or hypothesis. State confidence and disconfirming evidence.
- Name an exact code location only when telemetry or repository evidence supports it.

## Investigation Workflow

1. **Normalize the request.** Capture symptom, service, environment, version, region, time window, expected behavior, and impact. State defaults and assumptions.
2. **Discover Datadog guidance.** Load matching investigation, logs, traces, metrics, change-tracking, profiling, RUM, database, or infrastructure skills before using their tools.
3. **Set incident and baseline windows.** Compare the affected window with a healthy period or cohort. Prefer rates, percentiles, and distributions.
4. **Map dependencies and request flow.** Identify callers, downstream services, databases, queues, providers, Kubernetes workloads, and ownership boundaries.
5. **Cross-investigate signals.** Correlate metrics, traces, logs, changes, monitors, incidents, and provider status. Add profiling, RUM, DBM, or Kubernetes evidence when warranted.
6. **Build the causal chain.** Separate trigger, mechanism, contributing factors, propagated symptoms, and impact. Test alternatives and record what was ruled out.
7. **Narrow to runtime and code.** Use profiles, stacks, span metadata, Git tags, version, and the deployed repository revision. Follow [code-attribution.md](references/code-attribution.md).
8. **Recommend improvements and verification.** Separate mitigation, direct fix, resilience, prevention, and observability. Give effect, risk, rollback, and measurable success criteria.
9. **Report uncertainty.** State confidence, contradictions, telemetry gaps, uninspected scope, and the next deciding evidence.

## Conditional Investigation

- For causality and completeness standards, read [evidence-and-causality.md](references/evidence-and-causality.md).
- For pod restarts, OOM, CrashLoopBackOff, readiness failures, throttling, or node pressure, read [kubernetes-read-only.md](references/kubernetes-read-only.md). Use Kubernetes MCP or `kubectl` only for read actions.
- For the final response, follow [report-contract.md](references/report-contract.md).

## Completion Gate

Do not finish until the report covers scoped impact, timeline, causal chain, evidence, ownership, code attribution, improvements, verification, ruled-out alternatives, and uncertainty. If root cause is unsupported, report the strongest hypothesis and smallest next investigation.
