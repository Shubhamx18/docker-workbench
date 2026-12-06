# Docker Compose published-port review (30 January learning session)

Read-only inspection of a JSON-rendered Compose configuration. The reviewer detects duplicate host port bindings and wildcard host interfaces. It does not start containers or open ports.

```bash
python3 06-Compose/compose-port-review/scripts/review_ports.py 06-Compose/compose-port-review/fixtures/config.json
python3 -m unittest discover -s 06-Compose/compose-port-review/tests -v
```

For a real Compose project, review `docker compose config --format json` locally and remove credentials before storing or sharing the output. This lab intentionally reviews a small subset of the Compose model (published ports) and requires the **normalized long port syntax**, not arbitrary unrendered YAML.
