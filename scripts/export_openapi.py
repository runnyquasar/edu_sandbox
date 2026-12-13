#!/usr/bin/env python3
"""
Export OpenAPI: сохраняет спецификации всех сервисов в artifacts/openapi/.
"""
import os
import json
import httpx

SERVICES = {
    "catalog": "http://catalog:8080",
    "eligibility": "http://eligibility:8080",
    "applications": "http://applications:8080",
    "confirmations": "http://confirmations:8080",
}

os.makedirs("artifacts/openapi", exist_ok=True)

for name, base in SERVICES.items():
    try:
        r = httpx.get(f"{base}/openapi.json", timeout=10)
        if r.status_code == 200:
            path = f"artifacts/openapi/{name}.json"
            with open(path, "w") as f:
                json.dump(r.json(), f, indent=2, ensure_ascii=False)
            print(f"OK   {name} -> {path}")
        else:
            print(f"FAIL {name}: status {r.status_code}")
    except Exception as e:
        print(f"FAIL {name}: {e}")
