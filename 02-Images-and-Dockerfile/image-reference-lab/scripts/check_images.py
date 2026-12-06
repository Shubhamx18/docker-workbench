#!/usr/bin/env python3
"""Flag implicit and latest tags for simple Docker image references."""
import argparse
from pathlib import Path


def check(image):
    image = image.strip()
    if not image or any(ch.isspace() for ch in image):
        return "INVALID_REFERENCE"
    if '@sha256:' in image:
        name, digest = image.rsplit('@sha256:', 1)
        if name and len(digest) == 64 and all(ch in '0123456789abcdefABCDEF' for ch in digest):
            return "DIGEST_PINNED"
        return "INVALID_DIGEST"
    if '@' in image:
        return "UNSUPPORTED_DIGEST"
    last = image.rsplit('/', 1)[-1]
    if ':' not in last:
        return "IMPLICIT_TAG"
    tag = last.rsplit(':', 1)[-1]
    return "LATEST_TAG" if tag == 'latest' else ("EXPLICIT_TAG" if tag else "INVALID_REFERENCE")


def read_images(text):
    return [(line.strip(), check(line.strip())) for line in text.splitlines() if line.strip() and not line.lstrip().startswith('#')]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('references_file')
    args = p.parse_args()
    try:
        rows = read_images(Path(args.references_file).read_text(encoding='utf-8'))
    except OSError as exc:
        p.error(str(exc))
    for image, status in rows:
        print(f'{image}: {status}')
    return 1 if any(status in ('IMPLICIT_TAG','LATEST_TAG','INVALID_REFERENCE','INVALID_DIGEST','UNSUPPORTED_DIGEST') for _, status in rows) else 0


if __name__ == '__main__':
    raise SystemExit(main())
