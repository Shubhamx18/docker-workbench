#!/usr/bin/env python3
"""Summarize container metadata without displaying environment variables."""
import argparse
import json
import sys
from pathlib import Path


def summarize(payload):
    if not isinstance(payload, list):
        raise ValueError("Expected a list from docker inspect")
    results = []
    for container in payload:
        if not isinstance(container, dict):
            raise ValueError("Invalid container record")
        state = container.get("State") or {}
        config = container.get("Config") or {}
        network_settings = container.get("NetworkSettings") or {}
        networks = network_settings.get("Networks") or {}
        if not isinstance(networks, dict):
            networks = {}
        user = str(config.get("User") or "").strip()
        root_warning = not user or user.split(":", 1)[0] in ("root", "0")
        health = state.get("Health") or {}
        results.append({
            "name": str(container.get("Name") or "<unnamed>").lstrip("/"),
            "status": str(state.get("Status") or "unknown"),
            "restart_count": int(container.get("RestartCount") or 0),
            "health": str(health.get("Status") or "not configured"),
            "networks": sorted(str(k) for k in networks),
            "root_user_warning": root_warning
        })
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inspect_json", help="docker inspect JSON file or - for stdin")
    args = parser.parse_args()
    try:
        data = json.load(sys.stdin) if args.inspect_json == "-" else json.loads(
            Path(args.inspect_json).read_text(encoding="utf-8"))
        rows = summarize(data)
    except (OSError, ValueError, TypeError) as exc:
        parser.exit(2, f"Cannot read inspect data: {exc}\\n")
    for row in rows:
        print(f"Container: {row['name']}")
        print(f"  Status: {row['status']} | Restarts: {row['restart_count']}")
        print(f"  Health: {row['health']}")
        print(f"  Networks: {', '.join(row['networks']) or '(none)'}")
        print(f"  Review user privileges: {'yes' if row['root_user_warning'] else 'no'}")
    print(f"Containers reviewed: {len(rows)}")


if __name__ == "__main__":
    main()
