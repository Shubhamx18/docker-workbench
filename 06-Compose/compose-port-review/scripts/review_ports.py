#!/usr/bin/env python3
"""Review published host port overlap in normalized Docker Compose JSON."""
import argparse
import json
from pathlib import Path


def review(doc):
    services = doc.get("services") if isinstance(doc, dict) else None
    if not isinstance(services, dict):
        raise ValueError("Expected a services mapping")
    findings = []
    active = []
    for name in sorted(services):
        service = services[name]
        if not isinstance(service, dict):
            raise ValueError("Each service must be a mapping")
        for port in service.get("ports", []) or []:
            if not isinstance(port, dict):
                continue  # normalized docker compose config preferred
            published = port.get("published")
            if published is None:
                continue
            protocol = str(port.get("protocol", "tcp")).lower()
            host = str(port.get("host_ip") or "0.0.0.0")
            value = str(published)
            if host in ("0.0.0.0", "::"):
                findings.append((name, "WILDCARD_BIND", value))
            for other_name, other_host, other_port, other_proto in active:
                overlap = (other_host == host or host in ("0.0.0.0", "::") or other_host in ("0.0.0.0", "::"))
                if other_port == value and other_proto == protocol and overlap:
                    findings.append((name, "PORT_COLLISION", f"{other_name}:{value}/{protocol}"))
            active.append((name, host, value, protocol))
    return findings


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("json_file")
    args = p.parse_args()
    try:
        result = review(json.loads(Path(args.json_file).read_text(encoding="utf-8")))
    except (OSError, ValueError, TypeError) as exc:
        p.error(str(exc))
    for service, finding, detail in result:
        print(f"{service}: {finding}: {detail}")
    print(f"{len(result)} finding(s)")
    return 1 if result else 0


if __name__ == "__main__":
    raise SystemExit(main())
