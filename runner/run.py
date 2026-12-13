#!/usr/bin/env python3
"""
Entry point для runner контейнера.
Команды: preflight, export-openapi, e2e --case <case>
"""
import sys
import os
import subprocess

os.chdir("/app")

if len(sys.argv) < 2:
    print("Usage: runner <preflight|export-openapi|e2e> [--case <case>]")
    sys.exit(1)

command = sys.argv[1]

if command == "preflight":
    sys.exit(subprocess.run([sys.executable, "scripts/preflight.py"]).returncode)

elif command == "export-openapi":
    sys.exit(subprocess.run([sys.executable, "scripts/export_openapi.py"]).returncode)

elif command == "e2e":
    sys.exit(subprocess.run([sys.executable, "scripts/e2e.py"] + sys.argv[2:]).returncode)

else:
    print(f"Unknown command: {command}")
    sys.exit(1)
