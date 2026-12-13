#!/usr/bin/env python3
"""
Preflight: проверка доступности API, OpenAPI и стартовых данных.
"""
import sys
import httpx

SERVICES = {
    "catalog": "http://catalog:8080",
    "eligibility": "http://eligibility:8080",
    "applications": "http://applications:8080",
    "confirmations": "http://confirmations:8080",
}

ok = True

for name, base in SERVICES.items():
    # healthz
    try:
        r = httpx.get(f"{base}/healthz", timeout=5)
        if r.status_code != 200:
            print(f"FAIL {name}/healthz: status {r.status_code}")
            ok = False
        else:
            print(f"OK   {name}/healthz")
    except Exception as e:
        print(f"FAIL {name}/healthz: {e}")
        ok = False

    # openapi.json
    try:
        r = httpx.get(f"{base}/openapi.json", timeout=5)
        if r.status_code != 200:
            print(f"FAIL {name}/openapi.json: status {r.status_code}")
            ok = False
        else:
            data = r.json()
            print(f"OK   {name}/openapi.json ({len(data.get('paths', {}))} paths)")
    except Exception as e:
        print(f"FAIL {name}/openapi.json: {e}")
        ok = False

if ok:
    print("\nPreflight: ALL OK")
    sys.exit(0)
else:
    print("\nPreflight: FAILURES DETECTED")
    sys.exit(1)
