#!/usr/bin/env python3
"""Offline boundary and provenance acceptance for structural code memory."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
ALLOWED_OPERATIONS = {
    "list_projects", "index_explicit_repository", "architecture_overview",
    "structural_symbol_search", "graph_code_search", "retrieve_code_snippet",
    "trace_calls", "current_diff_impact_analysis", "graph_status",
}
EXCLUDED_PARTS = {
    ".git", ".env", ".ssh", ".aws", ".config", "node_modules", "vendor",
    "dist", "build", "logs", "backups", "database", "databases", "secrets",
}
SHA256 = re.compile(r"^[a-f0-9]{64}$")
COMMIT = re.compile(r"^[a-f0-9]{40}$")


def inside(path: Path, root: Path) -> bool:
    try:
        path.resolve(strict=False).relative_to(root.resolve(strict=False))
        return True
    except ValueError:
        return False


def validate(request: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    if request.get("schema_version") != 1:
        errors.append("schema_version")
    if request.get("operation") not in ALLOWED_OPERATIONS:
        errors.append("operation_not_allowed")
    if request.get("authorised") is not True:
        errors.append("authority_required")
    repository = Path(str(request.get("repository_path", "")))
    roots = [Path(str(item)) for item in request.get("allowed_roots", []) if str(item)]
    if not repository.is_absolute() or not roots or not any(inside(repository, root) for root in roots):
        errors.append("repository_boundary")
    if set(repository.parts) & EXCLUDED_PARTS:
        errors.append("excluded_path")
    if request.get("watcher_enabled") is not False:
        errors.append("watcher_prohibited")
    if request.get("ui_enabled") is not False:
        errors.append("ui_prohibited")
    if request.get("listener_port") is not None:
        errors.append("listener_prohibited")
    limits = request.get("limits") if isinstance(request.get("limits"), dict) else {}
    if not 1 <= int(limits.get("timeout_seconds", 0)) <= 600:
        errors.append("timeout_limit")
    if not 1 <= int(limits.get("max_files", 0)) <= 100000:
        errors.append("file_limit")
    provenance = request.get("provenance") if isinstance(request.get("provenance"), dict) else {}
    if not COMMIT.fullmatch(str(provenance.get("upstream_commit", ""))):
        errors.append("upstream_commit")
    if not SHA256.fullmatch(str(provenance.get("artifact_sha256", ""))):
        errors.append("artifact_sha256")
    if provenance.get("attestation_verified") is not True:
        errors.append("attestation")
    if provenance.get("sbom_present") is not True:
        errors.append("sbom")
    return errors


def evaluate(request: dict[str, Any]) -> dict[str, Any]:
    errors = validate(request)
    return {
        "schema_version": 1,
        "capability": "dawn-structural-code-memory",
        "operation": str(request.get("operation", "unknown")),
        "status": "blocked" if errors else "success",
        "evidence": ["policy:path-boundary", "policy:supply-chain-provenance"],
        "data": {"request_approved": not errors, "indexing_executed": False},
        "warnings": errors,
        "cost": {"currency": "USD", "estimated": 0},
        "external_actions_performed": False,
    }


def main() -> int:
    valid = json.loads((ROOT / "fixtures" / "valid-request.json").read_text())
    invalid = json.loads((ROOT / "fixtures" / "invalid-request.json").read_text())
    accepted = evaluate(valid)
    refused = evaluate(invalid)
    assertions = [
        accepted["status"] == "success",
        accepted["data"]["indexing_executed"] is False,
        accepted["external_actions_performed"] is False,
        refused["status"] == "blocked",
        "repository_boundary" in refused["warnings"],
        "watcher_prohibited" in refused["warnings"],
        "attestation" in refused["warnings"],
    ]
    report = {
        "capability": "dawn-structural-code-memory",
        "status": "passed" if all(assertions) else "failed",
        "tests": len(assertions),
        "passed": sum(assertions),
        "network_used": False,
        "credentials_required": False,
        "indexing_performed": False,
        "external_actions_performed": False,
    }
    print(json.dumps(report, indent=2))
    return 0 if all(assertions) else 1


if __name__ == "__main__":
    sys.exit(main())
