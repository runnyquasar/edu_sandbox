#!/usr/bin/env python3
"""
E2E: запуск общего сценария с сохранением трассы.
"""
import sys
import os

# Добавляем clients/team-d в путь
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "clients", "team-d"))

from client import run_scenario
import json

def main():
    case = "happy"
    for i, arg in enumerate(sys.argv):
        if arg == "--case" and i + 1 < len(sys.argv):
            case = sys.argv[i + 1]

    fixtures = {
        "happy": ("SYS-API", "learner-001"),
        "happy2": ("SYS-API", "learner-003"),
        "denied": ("SYS-API", "learner-002"),
    }

    if case not in fixtures:
        print(f"Unknown case: {case}. Available: {list(fixtures.keys())}", file=sys.stderr)
        sys.exit(1)

    course_code, learner_id = fixtures[case]
    trace = run_scenario(course_code, learner_id, case)

    os.makedirs("artifacts/runs", exist_ok=True)
    trace_id = trace[0]["traceId"]
    filename = f"artifacts/runs/{case}_{trace_id}.json"
    with open(filename, "w") as f:
        json.dump(trace, f, indent=2, ensure_ascii=False)

    print(json.dumps(trace, indent=2, ensure_ascii=False))

    # Проверка
    last = trace[-1]
    if "error" in last or last.get("stopped_at"):
        print(f"\nE2E [{case}]: FAILED at step {last.get('stopped_at', 'unknown')}")
        sys.exit(1)

    print(f"\nE2E [{case}]: OK, trace saved to {filename}")


if __name__ == "__main__":
    main()
