# Dockerfile hygiene review (offline)

A simple educational Dockerfile reviewer for specific common patterns. No Docker daemon or image build is required. It never invokes `docker build` and does not modify containers.

From this lab directory:
```bash
python3 scripts/review_dockerfile.py fixtures/Dockerfile
python3 -m unittest discover -s tests -v
```

Rules: D001 `FROM ...:latest` or untagged base, D002 missing `USER` instruction, D003 `ADD` usage worthy of review. Findings are prompts to review rather than proof of vulnerabilities. The script uses a line-oriented parser; multistage nuances and full Dockerfile syntax are not covered.
