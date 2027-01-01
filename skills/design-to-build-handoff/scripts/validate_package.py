#!/usr/bin/env python3
"""Offline structural validator for Design-to-Build Handoff packages.

Usage: python validate_package.py path/to/<feature>-design-handoff-vN [--json]
Exit: 0 READY_FOR_SPEC, 2 BLOCKED_ASSETS, 3 REVIEW_REQUIRED, 4 MALFORMED.
This cannot verify design quality, actual approvals, or business logic.
"""

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

REQUIRED_DOCS = {"DESIGN_HANDOFF.md", "DECISION_LOG.md", "CLAUDE_CODE_KICKOFF.md"}
VALID_STATUSES = {"READY_FOR_SPEC", "BLOCKED_ASSETS", "REVIEW_REQUIRED"}
VALID_ARTIFACT_STATUSES = {"present", "missing"}


def safe_relative_path(root: Path, name: str):
    if not isinstance(name, str) or not name.strip():
        return None
    rel = Path(name)
    if rel.is_absolute() or ".." in rel.parts:
        return None
    base = root.resolve()
    target = (root / rel).resolve()
    if target == base or base not in target.parents:
        return None
    return target


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def validate(package: Path):
    problems, warnings, missing = [], [], []
    manifest_path = package / "MANIFEST.json"
    if not manifest_path.is_file():
        return {"outcome": "MALFORMED", "errors": ["MANIFEST.json missing"], "warnings": [], "missing_assets": []}
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (ValueError, OSError) as e:
        return {"outcome": "MALFORMED", "errors": [f"Cannot read MANIFEST.json: {e}"], "warnings": [], "missing_assets": []}
    if not isinstance(manifest, dict):
        return {"outcome": "MALFORMED", "errors": ["Manifest must be a JSON object"], "warnings": [], "missing_assets": []}
    review_needed = False
    if manifest.get("schema_version") != "1.0":
        problems.append("Invalid or unsupported schema_version; expected 1.0")
    for field in ("schema_version", "feature", "design_version", "prepared_at", "status", "approval", "package_files", "artifacts"):
        if field not in manifest:
            problems.append(f"Missing manifest field: {field}")
    for field in ("feature", "design_version", "prepared_at", "approval"):
        value = manifest.get(field)
        if not isinstance(value, str) or not value.strip():
            problems.append(f"Invalid {field}: expected nonempty string")
        elif "{{" in value or value in {"FEATURE_SLUG", "YYYY-MM-DD"}:
            review_needed = True
            warnings.append(f"Unfilled manifest value: {field}")
    status = manifest.get("status")
    if not isinstance(status, str) or status not in VALID_STATUSES:
        problems.append(f"Invalid handoff status: {status!r}")
    docs = manifest.get("package_files", [])
    if not isinstance(docs, list):
        problems.append("package_files must be an array")
        docs = []
    elif not REQUIRED_DOCS.issubset(set(str(x) for x in docs)):
        problems.append("package_files must list DESIGN_HANDOFF.md, DECISION_LOG.md, CLAUDE_CODE_KICKOFF.md")
    for doc in docs:
        file = safe_relative_path(package, doc)
        if file is None:
            problems.append(f"Unsafe document path: {doc!r}")
        elif not file.is_file() or file.stat().st_size < 100:
            problems.append(f"Required document missing or too short: {doc}")
        elif re.search(r"\{\{[^{}]+\}\}", file.read_text(encoding="utf-8", errors="replace")):
            review_needed = True
            warnings.append(f"Unfilled template token in: {doc}")

    artifacts = manifest.get("artifacts", [])
    if not isinstance(artifacts, list) or not artifacts:
        problems.append("artifacts must be a nonempty array")
        artifacts = []
    has_approved_source = False
    has_final_render = False
    for index, art in enumerate(artifacts):
        if not isinstance(art, dict):
            problems.append(f"Invalid artifact {index}: expected object")
            continue
        path, role, state, required = (art.get(x) for x in ("path", "role", "status", "required"))
        file = safe_relative_path(package, path)
        if file is None:
            problems.append(f"Unsafe or missing artifact path: {path!r}")
            continue
        if not isinstance(required, bool):
            problems.append(f"Artifact {path} requires boolean 'required'")
        if not isinstance(role, str) or not role:
            problems.append(f"Artifact {path} requires role")
        if not isinstance(state, str) or state not in VALID_ARTIFACT_STATUSES:
            problems.append(f"Invalid artifact status for {path}: {state!r}")
        exists = file.is_file() and file.stat().st_size > 0
        if state == "missing" and required:
            missing.append(path)
        if state == "present" and not exists:
            missing.append(path)
            problems.append(f"Artifact marked present but file missing or empty: {path}")
        if state == "missing" and exists:
            warnings.append(f"Artifact exists but is still marked missing (review provenance): {path}")
        if state == "present" and exists:
            declared_hash = art.get("sha256")
            if declared_hash is not None:
                if not isinstance(declared_hash, str) or not re.fullmatch(r"[a-fA-F0-9]{64}", declared_hash):
                    problems.append(f"Invalid SHA-256 for {path}")
                elif sha256_file(file).lower() != declared_hash.lower():
                    problems.append(f"SHA-256 mismatch: {path}")
            else:
                warnings.append(f"No SHA-256 recorded for {path}")
            if role == "approved_source":
                has_approved_source = True
            if role == "final_render":
                has_final_render = True
    if not has_approved_source:
        review_needed = True
        warnings.append("No verified approved_source artifact found")
    if not has_final_render:
        warnings.append("No verified final_render artifact found (may be optional for nonvisual tasks)")

    approval = manifest.get("approval")
    if problems and any("Unsafe" in e or "Invalid" in e or "requires" in e or "must" in e or "Missing manifest field" in e for e in problems):
        outcome = "MALFORMED"
    elif missing or any("missing" in e.lower() or "sha-256 mismatch" in e.lower() for e in problems):
        outcome = "BLOCKED_ASSETS"
    elif review_needed or problems:
        outcome = "REVIEW_REQUIRED"
    elif approval != "approved":
        outcome = "REVIEW_REQUIRED"
        warnings.append("Design approval is not marked 'approved'")
    elif status != "READY_FOR_SPEC":
        outcome = status or "REVIEW_REQUIRED"
    else:
        outcome = "READY_FOR_SPEC"
    if status == "READY_FOR_SPEC" and outcome != "READY_FOR_SPEC":
        problems.append(f"Manifest claims READY_FOR_SPEC but checks returned {outcome}")
    return {"outcome": outcome, "feature": manifest.get("feature"), "design_version": manifest.get("design_version"), "manifest_status": status, "errors": problems, "warnings": warnings, "missing_assets": missing, "automated_review_only": True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("package", type=Path)
    parser.add_argument("--json", action="store_true", help="Print machine-readable report")
    args = parser.parse_args()
    result = validate(args.package)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"{result['outcome']}: {result.get('feature', 'unknown')} {result.get('design_version', '')}")
        for key in ("errors", "warnings", "missing_assets"):
            for item in result[key]:
                print(f"  {key}: {item}")
        print("Note: Manual design-fidelity and approval checks are still required.")
    return {"READY_FOR_SPEC": 0, "BLOCKED_ASSETS": 2, "REVIEW_REQUIRED": 3, "MALFORMED": 4}[result["outcome"]]


if __name__ == "__main__":
    sys.exit(main())
