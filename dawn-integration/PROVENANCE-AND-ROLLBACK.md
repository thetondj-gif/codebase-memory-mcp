# DAWN Codebase Memory MCP — Provenance and Rollback Gate

## Licence

Upstream is MIT-licensed. Preserve the upstream licence and attribution in any packaged adapter or distribution.

## Approved distribution path

Wave 1 may use only one of these paths:

1. build from the pinned reviewed source commit in an isolated environment; or
2. use an immutable upstream release after checksum, GitHub attestation and signature verification.

Runtime download scripts are not permitted inside the DAWN adapter.

## Required provenance record

Record:

- upstream repository;
- exact source SHA;
- release tag where applicable;
- binary filename;
- SHA-256 checksum;
- GitHub attestation result;
- signature-verification result;
- build platform and architecture;
- licence identifier;
- SBOM reference;
- scan result;
- reviewer;
- review date.

## Canary restrictions

- Explicit repository allowlist only.
- Read-only adapter operations only.
- No automatic repository discovery.
- No file watching.
- No UI.
- No persistent port 9749 listener.
- No writable ADR or repository mutation.
- No deletion or index purge against an unapproved path.
- Exclude `.git`, credentials, environment files, databases, logs, backups, build output and dependency caches.
- Enforce subprocess, memory, CPU, input and output limits.

## Acceptance evidence

The canary must prove:

1. an allowlisted test repository can be indexed;
2. a non-allowlisted path is refused;
3. excluded files do not appear in the graph;
4. read-only structural queries return bounded output;
5. process termination leaves no listener, watcher or orphan process;
6. removing the index and adapter restores the previous state;
7. existing Hindsight, Qdrant and Obsidian/Drive memory are unchanged.

## Rollback

1. Disable the capability registration.
2. Stop the canary subprocess if present.
3. Remove only the canary configuration and canary index directory.
4. Remove the verified binary or isolated source build.
5. Confirm no port, watcher or process remains.
6. Confirm the target repository is unchanged.
7. Confirm the existing memory services remain healthy.
8. Record rollback evidence.

## Current verdict

`CAPABILITY_RESEARCH_COMPLETE`.

The fork-side workstream and Hermes PR #56 remain separate. Neither may be described as connected until GitHub security tests and a Mac-local canary both pass.
