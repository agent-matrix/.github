"""Offline rehearsal only. No workflow hooks, approvals or network access."""

import argparse
import copy
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

FIXTURES = {
    "matrix-os": (
        "tests/fixtures/hello.json",
        "98e6c222c911f959732b4fdd5e5c0638a77c1b9c74d77a78cdc7907f65778945",
    ),
    "a2a-validator": (
        "tests/fixtures/matrixlink_v1.json",
        "0989fcae6c15f4caf3729dd55634cf3ca8b74d6ce5a630c4386fd7b807c0a6b3",
    ),
}


def omissions(record):
    keys = "producer consumer contract head base scope writer reviewer before after not_run cost rollback_owner rollback decision verdict"
    missing = [key for key in keys.split() if not record.get(key)]
    pins = record.get("dependencies") or {}
    for repo in ("matrix-os", "matrixlink", "a2a-validator"):
        if not re.fullmatch("[0-9a-f]{40}", str(pins.get(repo, ""))):
            missing.append(f"dependencies.{repo}")
    if record.get("writer") == record.get("reviewer"):
        missing.append("independent reviewer")
    return missing


def replay(root):
    root = root.resolve()
    data = {}
    for repo, (path, expected) in FIXTURES.items():
        raw = (root / repo / path).read_bytes()
        if hashlib.sha256(raw).hexdigest() != expected:
            raise SystemExit(f"WITHHOLD — changed fixture in {repo}")
        data[repo] = json.loads(raw)

    producer = root / "matrix-os"
    consumer = root / "matrixlink/libs/matrixlink/src"
    validator = root / "a2a-validator"
    if not (consumer / "matrixlink/a2a.py").is_file():
        raise SystemExit("WITHHOLD — missing MatrixLink client")
    os.environ["MATRIX_OS_HOME"] = str(producer)
    sys.path.insert(0, str(producer))
    from matrix_os.contracts import validate

    records = data["matrix-os"]
    for schema, value in records.items():
        validate(schema, value)
    run = records["run-envelope-v2"]
    plan = records["plan-ir-v2"]
    graph = records["work-graph-v1"]
    task = data["a2a-validator"]["task"]
    expected = {key: run[key] for key in ("run_id", "trace_id", "tenant_id")}
    expected.update(
        plan_id=plan["plan_id"],
        task_id=plan["steps"][0]["step_id"],
        graph_id=graph["graph_id"],
        capability=graph["nodes"][0]["capability"],
        policy_ref=records["policy-grant"]["grant_id"],
        budget_ref=records["budget-grant"]["grant_id"],
    )
    if any(task.get(key) != value for key, value in expected.items()):
        raise SystemExit("WITHHOLD — task and producer disagree")
    env = dict(os.environ, PYTHONPATH=os.pathsep.join(map(str, (producer, consumer))))
    # An unavailable optional dependency must not turn a skipped check into a pass.
    subprocess.run(
        [sys.executable, "-c", "import httpx, matrixlink.a2a, matrix_os.contracts"],
        cwd=validator,
        env=env,
        timeout=30,
        check=True,
    )
    subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "tests/test_matrixlink_profile.py"],
        cwd=validator,
        env=env,
        timeout=60,
        check=True,
    )
    print("Producer and consumer fixture agree. Review pending.")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument(
        "--replay", type=Path, help="directory containing three reviewed checkouts"
    )
    args = parser.parse_args()
    example = Path(__file__).with_name("handoff-example.md").read_text(encoding="utf-8")
    record = json.loads(example.split("```json\n", 1)[1].split("\n```", 1)[0])
    if missing := omissions(record):
        raise SystemExit("WITHHOLD — " + ", ".join(missing))
    if args.self_test:
        broken = copy.deepcopy(record)
        del broken["dependencies"]["matrix-os"], broken["rollback_owner"]
        errors = omissions(broken)
        if set(errors) != {"dependencies.matrix-os", "rollback_owner"}:
            raise SystemExit("negative control failed")
        print("Negative control correctly withheld for", ", ".join(errors))
    if args.replay:
        replay(args.replay)
    print("Checklist complete. Independent verdict still required.")


if __name__ == "__main__":
    main()
