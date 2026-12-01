---
name: dockerfile-compose-security
description: "Blocks (some rules ask) when a change to a Dockerfile, Containerfile or compose file adds: an untagged, floating or unresolvable base image; a root final stage; TLS or signature checks off; secret ENV/ARG/environment literals; COPY of key or .env files; remote ADD without checksum (an ARG default URL too); fetch piped to a shell; RUN --security=insecure; chmod 777 or setuid; sudo, sshd, chpasswd; unpinned git clone; ONBUILD RUN; compose privileged, dangerous cap_add, unconfined profiles, devices, host namespaces, runtime socket or host-root mounts, DB ports on every interface (a profiled or compose.dev service only notes a port or cap_add SYS_PTRACE). A one-line form goes to a sibling gate only where it is installed; scan-secrets lines always. Misses: digest pinning, build args overriding defaults, ADD of an ARG with no default, an unlisted cap_add, commands in variables, aliases or $'' quoting, bake and k8s files, extends or include, other file names, a self-added profiles:. Friction, not a boundary."
metadata:
  chock.artifact: rule
  chock.enforcement: block
  chock.hooks: com.github.copilot/hooks/hooks.json
---

# Dockerfile and Compose Security

Blocks (some rules ask) when a change to a Dockerfile, Containerfile or compose file adds: an untagged, floating or unresolvable base image; a root final stage; TLS or signature checks off; secret ENV/ARG/environment literals; COPY of key or .env files; remote ADD without checksum (an ARG default URL too); fetch piped to a shell; RUN --security=insecure; chmod 777 or setuid; sudo, sshd, chpasswd; unpinned git clone; ONBUILD RUN; compose privileged, dangerous cap_add, unconfined profiles, devices, host namespaces, runtime socket or host-root mounts, DB ports on every interface (a profiled or compose.dev service only notes a port or cap_add SYS_PTRACE). A one-line form goes to a sibling gate only where it is installed; scan-secrets lines always. Misses: digest pinning, build args overriding defaults, ADD of an ARG with no default, an unlisted cap_add, commands in variables, aliases or $'' quoting, bake and k8s files, extends or include, other file names, a self-added profiles:. Friction, not a boundary.

```
flag(container_change): Dockerfile|Containerfile|compose adds floating image (no tag, latest, stable, edge), root final stage, TLS|signature off, literal secret, key-file COPY, privileged|cap_add|host ns|docker.sock|host-root mount, db port on 0.0.0.0
prefer: pinned tag@sha256, USER <uid>, RUN --mount=type=secret, cap_add narrow, named volumes; waiver: '# chock: allow <rule-id>', person only
```

This policy is enforced in this client by the Stop hook installed with the plugin: the write itself is not judged here, because the client records no write-tool vocabulary, and what the turn left on disk is judged at its end instead. Subject to the fail conditions stated in the plugin description. Repo-wide enforcement across every commit and in CI still needs `chock sync`. See https://github.com/open-coder-ai/chock
