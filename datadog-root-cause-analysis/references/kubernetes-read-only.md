# Read-Only Kubernetes Investigation

Use Kubernetes MCP or `kubectl` only when Kubernetes state can explain the symptom. Keep every action read-only even if a restart, rollback, or patch appears likely to mitigate the incident.

## Investigate When Relevant

Check Kubernetes for pod restarts, `CrashLoopBackOff`, `OOMKilled`, pending pods, readiness or liveness failures, CPU throttling, memory pressure, node concentration, endpoint loss, rollout skew, scheduling failures, or version-specific 5xx responses.

## Allowed Actions

Prefer Kubernetes MCP tools whose documented behavior is `get`, `list`, `search`, `describe`, `read`, or log retrieval.

Safe `kubectl` patterns include:

```text
kubectl config current-context
kubectl auth can-i <read-verb> <resource> --namespace <namespace>
kubectl get ...
kubectl describe ...
kubectl logs ... [--previous]
kubectl top pod|node ...
kubectl rollout history ...
kubectl get events ...
```

Scope every command to the narrowest known context, namespace, workload, label, pod, container, and time range. Confirm the current context before querying. Prefer metadata over full manifests when metadata is sufficient.

Do not retrieve Secret values. Avoid printing sensitive ConfigMap content, environment variables, tokens, credentials, or customer data. Redact sensitive values from findings.

## Prohibited Actions

Do not run or invoke equivalents of:

- `create`, `apply`, `replace`, `patch`, `edit`, or `delete`;
- `scale`, `autoscale`, `expose`, `label`, or `annotate`;
- `set image`, `rollout restart`, `rollout undo`, or deployment mutation;
- `cordon`, `uncordon`, `drain`, or `taint`;
- `exec`, `attach`, `debug`, `cp`, `port-forward`, or `proxy`;
- any Helm, Argo CD, GitOps, cloud-provider, or Kubernetes MCP write operation.

Do not restart a pod to test a hypothesis. Restarts destroy transient evidence and introduce a new variable.

## Evidence Collection Order

1. Confirm context, namespace, workload, version, and incident window.
2. Compare affected and healthy pods, nodes, zones, and revisions.
3. Inspect status, restart counts, termination reason, probes, resources, and rollout history.
4. Read current and previous container logs within the incident window.
5. Inspect events and EndpointSlices for scheduling, probe, and routing evidence.
6. Correlate Kubernetes timestamps with Datadog metrics, traces, logs, and changes.

If mitigation is needed, describe the proposed action, owner, blast radius, prerequisites, verification, and rollback. Stop before execution and state that the skill's Kubernetes boundary is read-only.
