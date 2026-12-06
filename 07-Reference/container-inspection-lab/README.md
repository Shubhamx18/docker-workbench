# Docker container inspection lab

This read-only lab expands `07-Reference/container-diagnostics.md` with a
small, testable container metadata review. It does not stop, start, delete,
restart, or modify containers.

## Offline sample (does not need Docker)

From the repository root:

```bash
python3 07-Reference/container-inspection-lab/scripts/summarize-inspect.py \
  07-Reference/container-inspection-lab/fixtures/sample-inspect.json
python3 -m unittest discover -s 07-Reference/container-inspection-lab/tests -v
bash 07-Reference/container-inspection-lab/tests/check-shell.sh
```

## Inspect your own container

```bash
docker ps -a
bash 07-Reference/container-inspection-lab/scripts/review-container.sh YOUR_CONTAINER
```

The Bash script uses `docker inspect` only. You need access to the local Docker
daemon. The Python script emits a small set of metadata: container name, state,
restart count, network names, configured health status and whether the
container runs as root (or has no explicitly configured user).

**Privacy caution:** Raw `docker inspect` output may include environment
variables and sensitive settings. The script streams that JSON directly to
the parser; it does not store or print complete inspect data. Never post
unredacted inspect output publicly.

## Scope

A container can be running while its application is unhealthy. A missing
HEALTHCHECK appears as `not configured`, not automatically `healthy`.
Root-user detection is a best-effort warning based on configured user; it
does not prove the effective user within every image.
