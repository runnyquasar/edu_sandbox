"""
Клиент команды A: вызывает B (eligibility)
Получает ответ от A (catalog) и передаёт его в B.
"""
import os
import sys
import httpx

ELIGIBILITY_URL = os.environ.get("ELIGIBILITY_URL", "http://localhost:8082")


def call_eligibility(course_id: str, cohort_id: str, learner_id: str, trace_id: str):
    """Вызвать POST /eligibility-checks сервиса B."""
    headers = {"X-Trace-Id": trace_id, "Content-Type": "application/json"}
    body = {"learnerId": learner_id, "courseId": course_id, "cohortId": cohort_id}

    resp = httpx.post(f"{ELIGIBILITY_URL}/eligibility-checks", json=body, headers=headers, timeout=10)
    return {"status": resp.status_code, "body": resp.json() if resp.text else None}


if __name__ == "__main__":
    # stdin: JSON от предыдущего шага
    import json
    input_data = json.loads(sys.stdin.read())
    trace_id = input_data.get("traceId", "trace-001")
    learner_id = input_data["learnerId"]
    course_id = input_data["courseId"]
    cohort_id = input_data["cohortId"]

    result = call_eligibility(course_id, cohort_id, learner_id, trace_id)
    result["traceId"] = trace_id
    result["learnerId"] = learner_id
    result["courseId"] = course_id
    result["cohortId"] = cohort_id
    print(json.dumps(result))
