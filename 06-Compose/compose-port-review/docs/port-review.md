# Understanding published ports

- `target` is the listening port in a container.
- `published` is the exposed port on the Docker host.
- `host_ip: 127.0.0.1` binds locally; `0.0.0.0` or a missing host IP may expose access on host interfaces (subject to the host's networking policy).
- Two services attempting to publish the same host IP/protocol/port can conflict. The lab flags obvious duplicates and wildcard-versus-specific overlap.
- Review the intended trust boundary before publishing databases or admin tools.

Container-only `expose` does not itself publish a port on the host. This simplified checker does not resolve ranges, runtime scheduling or environment interpolation.
