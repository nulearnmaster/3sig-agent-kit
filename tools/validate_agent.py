#!/usr/bin/env python3
"""Validate an agent.json manifest against the 3sig Agent Kit rules.

Standard library only. Usage:
    python3 tools/validate_agent.py examples/3sig.com/agent.json
Exit code 0 = valid, 1 = invalid.
"""
import json
import sys

REQUIRED_TOP = ["name", "description", "capabilities", "endpoints", "limits", "policy"]
REQUIRED_CAP = ["name", "description", "mode"]
MODES = {"read_only", "write", "action"}
ALLOWED_TOP = {
    "name", "description", "version", "capabilities", "endpoints",
    "auth", "limits", "policy", "citation", "state",
}
ALLOWED_ENDPOINTS = {"mcp", "openapi", "llms", "readme", "api"}


def fail(msg):
    print(f"FAIL: {msg}")
    return False


def main(path):
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    except Exception as e:  # noqa: BLE001
        return fail(f"cannot parse {path}: {e}")
    if not isinstance(data, dict):
        return fail("top level must be an object")
    for key in REQUIRED_TOP:
        if key not in data:
            return fail(f"missing required field: {key}")
    for key in data:
        if key not in ALLOWED_TOP:
            return fail(f"unknown top-level field: {key}")
    if not isinstance(data["name"], str) or not data["name"].strip():
        return fail("name must be a non-empty string")
    if not isinstance(data["description"], str) or not data["description"].strip():
        return fail("description must be a non-empty string")
    caps = data["capabilities"]
    if not isinstance(caps, list) or not caps:
        return fail("capabilities must be a non-empty array")
    for i, cap in enumerate(caps):
        if not isinstance(cap, dict):
            return fail(f"capabilities[{i}] must be an object")
        for key in REQUIRED_CAP:
            if key not in cap:
                return fail(f"capabilities[{i}] missing field: {key}")
        if cap["mode"] not in MODES:
            return fail(f"capabilities[{i}].mode must be one of {sorted(MODES)}")
    ep = data["endpoints"]
    if not isinstance(ep, dict):
        return fail("endpoints must be an object")
    for key in ("llms", "readme"):
        if key not in ep:
            return fail(f"endpoints missing field: {key}")
    for key in ep:
        if key not in ALLOWED_ENDPOINTS:
            return fail(f"unknown endpoints field: {key}")
    limits = data["limits"]
    if not isinstance(limits, dict) or not isinstance(limits.get("requests_per_minute"), int) \
            or limits["requests_per_minute"] < 1:
        return fail("limits.requests_per_minute must be an integer >= 1")
    if not isinstance(data["policy"], str) or not data["policy"].startswith("https://"):
        return fail("policy must be an https URL")
    print(f"OK: {path} ({len(caps)} capabilities)")
    return True


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("usage: python3 tools/validate_agent.py <agent.json>")
        sys.exit(2)
    sys.exit(0 if main(sys.argv[1]) else 1)
