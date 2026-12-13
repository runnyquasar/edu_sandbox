"""
Клиент команды C: вызывает D (confirmations).
"""
import os
import sys
import json
import httpx

CONFIRMATIONS_URL = os.environ.get("CONFIRMATIONS_URL", "http://localhost:8084")


def call_confirmations(application_id, application_status, trace_id):
    headers = {"X-Trace-Id": trace_id, "Content-Type": "application/json"}
    body = {"applicationId": application_id, "applicationStatus": application_status}

    resp = httpx.post(f"{CONFIRMATIONS_URL}/confirmations", json=body, headers=headers, timeout=10)
    return {"status": resp.status_code, "body": resp.json() if resp.text else None}


if __name__ == "__main__":
    input_data = json.loads(sys.stdin.read())
    trace_id = input_data.get("traceId", "trace-001")

    result = call_confirmations(
        application_id=input_data["applicationId"],
        application_status=input_data["applicationStatus"],
        trace_id=trace_id,
    )
    result["traceId"] = trace_id
    print(json.dumps(result))
