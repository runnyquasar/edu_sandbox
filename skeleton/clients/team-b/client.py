"""
Клиент команды B: вызывает C (applications) только при ALLOWED.
"""
import os
import sys
import json
import httpx

APPLICATIONS_URL = os.environ.get("APPLICATIONS_URL", "http://localhost:8083")


def call_applications(learner_id, course_id, cohort_id, decision, eligibility_id, trace_id):
    if decision != "ALLOWED":
        return {"skipped": True, "reason": "Decision is not ALLOWED"}

    headers = {"X-Trace-Id": trace_id, "Content-Type": "application/json"}
    body = {
        "learnerId": learner_id,
        "courseId": course_id,
        "cohortId": cohort_id,
        "decision": decision,
        "eligibilityId": eligibility_id,
    }

    resp = httpx.post(f"{APPLICATIONS_URL}/applications", json=body, headers=headers, timeout=10)
    return {"status": resp.status_code, "body": resp.json() if resp.text else None}


if __name__ == "__main__":
    input_data = json.loads(sys.stdin.read())
    trace_id = input_data.get("traceId", "trace-001")
    decision = input_data.get("decision")

    if decision != "ALLOWED":
        print(json.dumps({"skipped": True, "reason": "Decision is not ALLOWED"}))
        sys.exit(0)

    result = call_applications(
        learner_id=input_data["learnerId"],
        course_id=input_data["courseId"],
        cohort_id=input_data["cohortId"],
        decision=decision,
        eligibility_id=input_data.get("eligibilityId"),
        trace_id=trace_id,
    )
    result["traceId"] = trace_id
    print(json.dumps(result))
