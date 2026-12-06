# Image reference review

- `nginx` has an implicit default tag (`latest` on typical pulls), so record an intended version explicitly.
- `nginx:latest` is mutable and non-reproducible.
- `nginx:1.27` expresses an intended release but may still be moved by the publisher.
- `nginx@sha256:...` identifies content by digest (the example checker validates only basic digest syntax).
- A registry reference may have a port: `localhost:5000/app:1.0`. The checker inspects the **last path component** so it does not confuse the registry port with an image tag.

Before updating a working deployment, confirm compatibility and an approved image source. No deployment manifests are modified by this lab.
