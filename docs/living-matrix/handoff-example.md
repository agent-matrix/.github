# Handoff example for an offline delegation

This is a filled rehearsal for [LM-001](https://github.com/agent-matrix/matrix-os/pull/15)
and [LM-012](https://github.com/agent-matrix/matrixlink/pull/2). The
[LM-026 fixture](https://github.com/agent-matrix/a2a-validator/pull/2)
connects the two. The head and review assignments below describe the
documentation pilot only. Nobody has signed off on a release.

```json
{
  "producer": "LM-001",
  "consumer": "LM-012",
  "contract": [
    "run-envelope-v2",
    "plan-ir-v2",
    "work-graph-v1",
    "matrix.task.v1"
  ],
  "dependencies": {
    "matrix-os": "02880eb2e4d20caffa37be8c1275608104854a6e",
    "matrixlink": "62101133563abd538a8a6594ee5d147e8aa67625",
    "a2a-validator": "4d6f4a1d3117a0596f43fc50afe073e3df80e979"
  },
  "head": "docs/LM-033-opt-in-handoff",
  "base": "ultimate",
  "scope": "Offline review documentation and replay only",
  "writer": "LM-033 documentation owner",
  "reviewer": "Independent integration reviewer, unassigned",
  "before": "Unknown protocol passes basic card lint",
  "after": "One accepted task and one artifact after stream replay",
  "not_run": [
    "live specialist",
    "durable recovery across processes",
    "production authorization"
  ],
  "cost": "One synthetic unit, zero paid calls. CPU cost unmeasured.",
  "rollback_owner": "LM-033 documentation owner",
  "rollback": "Withdraw this optional example if any pin or result changes",
  "decision": "Does the future LM-012 durable consumer reconcile the same receipt?",
  "verdict": "pending"
}
```

## Reproduce the exchange

Use reviewed checkouts at the three commits above. In this example they
are siblings of this checkout. Install pytest, httpx, jsonschema and PyYAML
in an isolated Python 3.12 environment. Run from this repository's root.

```sh
python docs/living-matrix/check_handoff.py --self-test
python docs/living-matrix/check_handoff.py --replay ..
```

**Producer.** At the fixture clock, the [OS records](https://github.com/agent-matrix/matrix-os/blob/02880eb2e4d20caffa37be8c1275608104854a6e/tests/fixtures/hello.json)
validate under six schemas. The checker compares the run, tenant, plan,
graph, read capability and grant references with the task data part.

**Consumer.** The current MatrixLink A2AClient sends the synthetic task
to an in-memory endpoint. After acceptance the first stream closes.
Reconnecting returns the accepted event again and the completion event.
Expect one submission, two distinct event IDs, one completed receipt and
one artifact reference. The same test suite proves a well-formed card
with an unknown protocol fails the delegation check.

**Review boundary.** The replay checks fixture bytes and behavior. Verify
the checkout commits independently. This rehearsal does not test durable
storage, real grants, or a remote specialist. The remaining integration
decision belongs to the LM-012 reviewer. Record the review against a fixed
head before making a decision. If anything is missing, follow the
[withhold procedure](handoff-checklist.md).
