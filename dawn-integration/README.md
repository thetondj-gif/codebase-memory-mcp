# DAWN Structural Code Memory — Capability Foundry Wave 1

## Status

`CAPABILITY_RESEARCH_COMPLETE`

This fork workstream supports the governed Hermes integration track in PR #56. It does not install or activate Codebase Memory MCP on the live Mac.

## Objective

Prepare a read-only structural repository intelligence layer for architecture, symbols, call relationships, snippets, graph search and current-diff impact analysis.

## First implementation slice

1. Reconcile the fork with the latest approved upstream revision on an isolated sync branch.
2. Document build, release, attestation and checksum verification.
3. Define repository allowlists and canonical-path enforcement.
4. Define exclusions for credentials, backups, databases, logs, generated media and private documents.
5. Add bounded indexing, worker, memory, timeout and output controls.
6. Add tests proving no automatic watch, UI, port 9749 listener, deletion or writable ADR operations.
7. Keep the Hermes adapter implementation and Mac-local acceptance evidence in the governed PR #56 track.

## Wave 1 boundary

No runtime downloads, global agent configuration, automatic indexing, automatic watching, UI launch, listener activation, production repository mutation or live DAWN connection is permitted.

## Connection gate

The capability may become canary-ready only after upstream reconciliation, security review, verified build provenance, adapter tests, acceptance runner, machine-readable evidence and exact rollback instructions are complete.
