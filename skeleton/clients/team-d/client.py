"""
Клиент команды D — оркестратор полного сценария.
D → A → B → C → D
"""
import os
import sys
import json
import uuid
import httpx
from datetime import datetime, timezone

CATALOG_URL = os.environ.get("CATALOG_URL", "http://localhost:8081")
ELIGIBILITY_URL = os.environ.get("ELIGIBILITY_URL", "http://localhost:8082")
APPLICATIONS_URL = os.environ.get("APPLICATIONS_URL", "http://localhost:8083")
CONFIRMATIONS_URL = os.environ.get("CONFIRMATIONS_URL", "http://localhost:8084")


def run_scenario(course_code: str, learner_id: str, case: str = "happy"):
    trace_id = f"trace-{uuid.uuid4().hex[:8]}"
    headers = {"X-Trace-Id": trace_id, "Content-Type": "application/json"}
    trace = [{"traceId": trace_id, "case": case, "startedAt": datetime.now(timezone.utc).isoformat()}]

    # Шаг 1: D вызывает A — GET /courses/{courseCode}/intake
    try:
        resp = httpx.get(f"{CATALOG_URL}/courses/{course_code}/intake", headers=headers, timeout=10)
        trace.append({"step": 1, "from": "D", "to": "A", "method": "GET", "url": f"/courses/{course_code}/intake",
                       "status": resp.status_code, "body": resp.json() if resp.text else None})
        if resp.status_code != 200:
            trace.append({"error": "Step 1 failed", "stopped_at": 1})
            return trace
        data_a = resp.json()
    except Exception as e:
        trace.append({"step": 1, "from": "D", "to": "A", "error": str(e), "stopped_at": 1})
        return trace

    # Шаг 2: A вызывает B — POST /eligibility-checks
    try:
        body_b = {"learnerId": learner_id, "courseId": data_a["courseId"], "cohortId": data_a["cohortId"]}
        resp = httpx.post(f"{ELIGIBILITY_URL}/eligibility-checks", json=body_b, headers=headers, timeout=10)
        trace.append({"step": 2, "from": "A", "to": "B", "method": "POST", "url": "/eligibility-checks",
                       "request": body_b, "status": resp.status_code, "body": resp.json() if resp.text else None})
        if resp.status_code != 200:
            trace.append({"error": "Step 2 failed", "stopped_at": 2})
            return trace
        data_b = resp.json()
    except Exception as e:
        trace.append({"step": 2, "from": "A", "to": "B", "error": str(e), "stopped_at": 2})
        return trace

    if data_b.get("decision") == "DENIED":
        trace.append({"note": "Chain stopped — eligibility DENIED", "stopped_at": 2})
        return trace

    # Шаг 3: B вызывает C — POST /applications
    try:
        body_c = {
            "learnerId": learner_id,
            "courseId": data_a["courseId"],
            "cohortId": data_a["cohortId"],
            "decision": data_b["decision"],
            "eligibilityId": data_b.get("eligibilityId"),
        }
        resp = httpx.post(f"{APPLICATIONS_URL}/applications", json=body_c, headers=headers, timeout=10)
        trace.append({"step": 3, "from": "B", "to": "C", "method": "POST", "url": "/applications",
                       "request": body_c, "status": resp.status_code, "body": resp.json() if resp.text else None})
        if resp.status_code != 201:
            trace.append({"error": "Step 3 failed", "stopped_at": 3})
            return trace
        data_c = resp.json()
    except Exception as e:
        trace.append({"step": 3, "from": "B", "to": "C", "error": str(e), "stopped_at": 3})
        return trace

    # Шаг 4: C вызывает D — POST /confirmations
    try:
        body_d = {"applicationId": data_c["applicationId"], "applicationStatus": data_c["applicationStatus"]}
        resp = httpx.post(f"{CONFIRMATIONS_URL}/confirmations", json=body_d, headers=headers, timeout=10)
        trace.append({"step": 4, "from": "C", "to": "D", "method": "POST", "url": "/confirmations",
                       "request": body_d, "status": resp.status_code, "body": resp.json() if resp.text else None})
        if resp.status_code != 201:
            trace.append({"error": "Step 4 failed", "stopped_at": 4})
            return trace
        data_d = resp.json()

        # Проверка: applicationId совпадает
        if data_d.get("applicationId") != data_c["applicationId"]:
            trace.append({"error": "applicationId mismatch between C and D"})
    except Exception as e:
        trace.append({"step": 4, "from": "C", "to": "D", "error": str(e), "stopped_at": 4})

    trace.append({"completedAt": datetime.now(timezone.utc).isoformat()})
    return trace


def main():
    case = "happy"
    for i, arg in enumerate(sys.argv):
        if arg == "--case" and i + 1 < len(sys.argv):
            case = sys.argv[i + 1]

    # Фикстуры
    if case == "happy":
        course_code = "SYS-API"
        learner_id = "learner-001"
    elif case == "happy2":
        course_code = "SYS-API"
        learner_id = "learner-003"
    elif case == "denied":
        course_code = "SYS-API"
        learner_id = "learner-002"
    else:
        print(f"Unknown case: {case}", file=sys.stderr)
        sys.exit(1)

    trace = run_scenario(course_code, learner_id, case)

    # Сохраняем трассу
    os.makedirs("artifacts/runs", exist_ok=True)
    filename = f"artifacts/runs/{case}_{trace[0]['traceId']}.json"
    with open(filename, "w") as f:
        json.dump(trace, f, indent=2, ensure_ascii=False)

    print(json.dumps(trace, indent=2, ensure_ascii=False))

    # Проверка результата
    last = trace[-1]
    if "error" in last or last.get("stopped_at"):
        sys.exit(1)


if __name__ == "__main__":
    main()
