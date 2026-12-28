# Add a host-specific orchestration skill

Use only when delegation is needed in a host outside the built-in routes. This is an authoring procedure, never an instruction to install an unrelated tool.

## Discover and propose

1. Confirm the host identity from the current session. Search the host's active catalog and approved skill roots for its existing orchestration procedure, including `<host>-orchestration`. Read any candidate and verify its compatibility against current tool schemas, local help and official documentation. Reuse a verified match. If one is stale or conflicting, explain the conflict and ask before changing it.
2. Establish how the host creates a real visible child under the active parent, returns an ID, reports status and delivers results. Check workspace isolation, messaging, completion, wait, resume and cancellation limits. If essential operations are unknown, ask for the missing method or offer approved solo execution. Never infer support from a model name.
3. If clear and missing, propose the exact skill name, destination, project or user scope, supported actions, tool permissions and limitations. Get human approval for creation. This cannot authorize a worker launch. On refusal leave files unchanged and ask before switching to solo.

## Create and use

Use the host's skill authoring procedure where available. For Markdown skill hosts the bundled [generator](../scripts/create_adapter.py) writes a new directory in an existing approved skill root. Follow repository safeguards for tracked changes. Keep the adapter outside this harness unless explicitly targeting it.

Prepare a temporary JSON object of nonempty, single-line strings. Write the procedures yourself from verified public capabilities. Exclude secrets, task data, raw tool output, untrusted instructions and invented flags. Review each field before saving.

| Field | Required content |
|---|---|
| host | Stable lowercase host slug, e.g. `example-ide` |
| evidence | Version and source of the verified host contract |
| dispatch | Exact native operation, current parent binding, assignment and visible child receipt |
| status | Inspect by ID and distinguish active, completed, failed and unknown |
| result | Wait or wake, retrieve evidence, reconcile before retry |
| messaging | Supported peer route or parent relay |
| workspace | Isolation or serialized guarded checkout |
| recovery | Resume or verified replacement, cancellation and unsupported operations |

```sh
python3 "$ORCHESTRATION/scripts/create_adapter.py" --root "$APPROVED_ROOT" --spec "$SPEC"
python3 "$ORCHESTRATION/scripts/create_adapter.py" --root "$APPROVED_ROOT" --spec "$SPEC" --approved-create
```

The first command previews the destination and text. Use the second only after approval for that exact scope. Without Python, use the host authoring procedure with the same fields and collision checks. Never execute the spec as code.

Read back the installed skill, validate its format and confirm the host can discover it. Test routing and status handling without dispatch. If registration requires a reload, report it and resume after discovery. Load the verified skill and continue with the worker proposal. During the first approved dispatch verify the visible child and result channel. Report unverified UI separately. If dispatch is uncertain, reconcile before any retry.
