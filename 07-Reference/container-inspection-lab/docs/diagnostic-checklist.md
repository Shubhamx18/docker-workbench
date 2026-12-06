# Docker container diagnostic checklist

## Before investigating

- Confirm the Docker context and host (`docker context show`).
- Identify the intended container by name or ID (`docker ps -a`).
- Avoid pasting raw `docker inspect` JSON into tickets; it may contain secrets.

## Read-only checks

| Symptom | Follow-up command |
| --- | --- |
| Container exits | `docker ps -a`; `docker logs --tail 50 CONTAINER` |
| High restart count | `docker inspect --format '{{.RestartCount}}' CONTAINER` |
| Unhealthy status | `docker inspect --format '{{json .State.Health}}' CONTAINER` (redact output) |
| Service not reachable | `docker port CONTAINER`; `docker network inspect NETWORK` (redact output) |
| Resource pressure | `docker stats --no-stream`; `docker system df` |
| Container runs as root | Review image `USER`, Compose `user`, and least-privilege requirements |

The review helper never makes configuration changes. Diagnose the application
logs and health-check command before changing restart policies or images.

## Evidence record

- Docker context:
- Container name:
- Collected at:
- State / restart count:
- Health status:
- Network names:
- User configuration finding:
- Follow-up / outcome:

Record findings only after performing the relevant checks.
