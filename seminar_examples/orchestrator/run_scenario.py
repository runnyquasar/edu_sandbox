"""
Оркестратор — полный сценарий D→A→B→C→D
"""
import httpx

# URLs сервисов
SERVICE_A = "http://localhost:8001"
SERVICE_B = "http://localhost:8002"
SERVICE_C = "http://localhost:8003"
SERVICE_D = "http://localhost:8004"

TRACE_ID = "trace-001"
HEADERS = {"X-Trace-Id": TRACE_ID}


def run_scenario(course_code: str, learner_id: str):
    trace = []

    # Шаг 1: D вызывает A — GET /courses/{courseCode}/intake
    resp_a = httpx.get(f"{SERVICE_A}/courses/{course_code}/intake", headers=HEADERS)
    trace.append({"step": "D→A", "status": resp_a.status_code, "body": resp_a.json()})
    if resp_a.status_code != 200:
        return trace
    data_a = resp_a.json()

    # Шаг 2: A вызывает B — POST /eligibility-checks
    resp_b = httpx.post(
        f"{SERVICE_B}/eligibility-checks",
        headers=HEADERS,
        json={"learnerId": learner_id, "courseId": data_a["courseId"], "cohortId": data_a["cohortId"]},
    )
    trace.append({"step": "A→B", "status": resp_b.status_code, "body": resp_b.json()})
    if resp_b.status_code != 200:
        return trace
    data_b = resp_b.json()

    if data_b["decision"] == "DENIED":
        trace.append({"note": "Цепочка остановлена — допуск DENIED"})
        return trace

    # Шаг 3: B вызывает C — POST /applications
    resp_c = httpx.post(
        f"{SERVICE_C}/applications",
        headers=HEADERS,
        json={
            "learnerId": learner_id,
            "courseId": data_a["courseId"],
            "cohortId": data_a["cohortId"],
            "decision": data_b["decision"],
            "eligibilityId": data_b["eligibilityId"],
        },
    )
    trace.append({"step": "B→C", "status": resp_c.status_code, "body": resp_c.json()})
    if resp_c.status_code != 201:
        return trace
    data_c = resp_c.json()

    # Шаг 4: C вызывает D — POST /confirmations
    resp_d = httpx.post(
        f"{SERVICE_D}/confirmations",
        headers=HEADERS,
        json={"applicationId": data_c["applicationId"], "applicationStatus": data_c["applicationStatus"]},
    )
    trace.append({"step": "C→D", "status": resp_d.status_code, "body": resp_d.json()})

    return trace


if __name__ == "__main__":
    import json

    print("=== Успешный сценарий (CS101) ===")
    trace = run_scenario("CS101", "learner-1")
    print(json.dumps(trace, indent=2, ensure_ascii=False))

    print("\n=== DENIED сценарий ===")
    trace = run_scenario("CS101", "learner-99")
    print(json.dumps(trace, indent=2, ensure_ascii=False))

    print("\n=== Курс не найден ===")
    trace = run_scenario("CS999", "learner-1")
    print(json.dumps(trace, indent=2, ensure_ascii=False))
