# Docker image reference lab (29 January learning session)

Practice detecting mutable and implicit image tags in **simple image references**. This offline lab is distinct from the 30 January Compose port-binding exercise. It does not contact registries or pull images.

```bash
python3 02-Images-and-Dockerfile/image-reference-lab/scripts/check_images.py 02-Images-and-Dockerfile/image-reference-lab/fixtures/images.txt
python3 -m unittest discover -s 02-Images-and-Dockerfile/image-reference-lab/tests -v
```

Use the findings to practice explicit tags and digest-pinning concepts. They are educational signals, not vulnerability or authenticity checks. A version tag is not immutable; a verified digest identifies exact image content.
