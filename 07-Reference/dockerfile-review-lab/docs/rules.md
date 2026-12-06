# How to use these findings

- **D001**: Prefer a deliberate image version or immutable digest to improve reproducibility. Tags can still move.
- **D002**: Consider a non-root runtime user where the application supports it; this rule cannot infer image-provided defaults.
- **D003**: Prefer `COPY` for basic file copying. `ADD` can still be legitimate for archive extraction or other features; review intent.

This tool is an introductory heuristic, not an image scanner, Dockerfile linter, or production security gate. It doesn't evaluate continued instructions, ARG substitutions, stages or runtime settings.
