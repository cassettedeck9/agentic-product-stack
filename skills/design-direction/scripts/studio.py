#!/usr/bin/env python3
"""Local approval ledger for Design Direction. Not a security/identity boundary.

Python 3.10+, standard library only. All writes stay in the chosen workspace.
Native authorization is recorded and checked, never executed by this program.
"""
from __future__ import annotations

import argparse
import copy
from contextlib import contextmanager
from datetime import datetime, timezone
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile
from typing import Any, Iterator

OLD_GATES = ("BRIEF", "SEARCH", "REFERENCES", "SYNTHESIS", "STRUCTURE", "VISUAL", "HANDOFF")
GATES = ("BRIEF", "SEARCH", "REFERENCES", "SYNTHESIS", "STRUCTURE", "VISUAL", "FIGMA", "RETURN", "HANDOFF")
LABELS = dict(zip(GATES, (
    "Design spec", "Focused research + search plan",
    "References + five structural hypotheses", "Dictated reviews + synthesis direction",
    "Option Six + task-reviewed structure", "Visual design ready for Figma",
    "Six editable Figma designs + stop for manual refinement", "Fresh designer-refined Figma source", "Native handoff",
)))
SCHEMA = 3
VERSION = "2.2.0"
LAYOUT_GATES = ("SEARCH", "REFERENCES")
REFINABLE_GATES = ("STRUCTURE", "VISUAL", "RETURN")
IGNORED = {"node_modules", "dist", ".git", "__pycache__", ".pytest_cache", ".DS_Store"}
RESERVED = {"state.json", "RESUME.md", ".state.lock", "checkpoints"}
STATUSES = {"not_started", "awaiting_approval", "approved"}
MAX_FILE_BYTES = 10 * 1024 * 1024
MAX_FILES = 1000


class StudioError(Exception):
    """An expected, user-actionable validation failure."""


def now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def require(condition: bool, message: str) -> None:
    if not condition:
        raise StudioError(message)


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def relative_path(root: Path, text: str) -> Path:
    raw = Path(text)
    require(bool(text.strip()) and not raw.is_absolute(), "Use a nonempty workspace-relative path.")
    require(".." not in raw.parts, "Parent traversal is not allowed.")
    target = (root / raw).resolve()
    require(target != root and target.is_relative_to(root), "Path escapes the workspace or selects its root.")
    return target


@contextmanager
def locked(root: Path) -> Iterator[None]:
    root.mkdir(parents=True, exist_ok=True)
    path = root / ".state.lock"
    try:
        fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError as exc:
        raise StudioError("Workspace is locked. Confirm no writer is running before removing .state.lock.") from exc
    try:
        with os.fdopen(fd, "w") as stream:
            stream.write(f"pid={os.getpid()} time={now()}\n")
        yield
    finally:
        path.unlink(missing_ok=True)


def load(root: Path, expected_schema: int = SCHEMA, expected_gates: tuple[str, ...] = GATES) -> dict[str, Any]:
    try:
        state = json.loads((root / "state.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise StudioError("Cannot read a valid state.json. Restore the ledger; do not recreate approvals.") from exc
    require(isinstance(state, dict) and state.get("schema_version") == expected_schema, "Unsupported state schema. Preserve old work. Schema 2 requires explicit migrate-v2 with consent; schema 1 requires a separate workspace. Never rename gates or copy approvals.")
    require(isinstance(state.get("gates"), dict) and set(state["gates"]) == set(expected_gates), "Invalid gate ledger.")
    require(isinstance(state.get("events"), list), "Invalid event ledger.")
    for gate in expected_gates:
        g = state["gates"][gate]
        require(isinstance(g, dict) and g.get("status") in STATUSES, f"Invalid {gate} status.")
        require(isinstance(g.get("revision"), int) and g["revision"] >= 0, f"Invalid {gate} revision.")
        require(isinstance(g.get("artifacts"), list), f"Invalid {gate} artifacts.")
        require(isinstance(g.get("inputs"), list) and all(isinstance(v, str) for v in g["inputs"]), f"Invalid {gate} input inventory.")
        for item in g["artifacts"]:
            require(isinstance(item, dict) and all(k in item for k in ("path", "snapshot", "sha256")),
                    f"Invalid {gate} artifact record.")
            relative_path(root, item["path"])
            relative_path(root, item["snapshot"])
    require(isinstance(state.get("paused"), bool) and isinstance(state.get("implementation"), dict),
            "Invalid workflow flags.")
    require(isinstance(state.get("version"), int), "Invalid state version.")
    return state


def current(state: dict[str, Any]) -> str | None:
    return next((g for g in GATES if state["gates"][g]["status"] != "approved"), None)


def integrity(root: Path, state: dict[str, Any], gates: tuple[str, ...] = GATES) -> list[dict[str, str]]:
    failures = []
    for gate in gates:
        g = state["gates"][gate]
        if g["artifacts"]:
            try:
                live = {p.relative_to(root).as_posix() for p in gather(root, g["inputs"])}
                expected = {item["path"] for item in g["artifacts"]}
                if live != expected:
                    failures.append({"gate": gate, "file": ", ".join(g["inputs"]), "reason": "source file inventory changed"})
            except (StudioError, OSError) as exc:
                failures.append({"gate": gate, "file": ", ".join(g["inputs"]), "reason": str(exc)})
        for item in g["artifacts"]:
            for key in ("path", "snapshot"):
                p = relative_path(root, item[key])
                if not p.is_file() or digest(p) != item["sha256"]:
                    failures.append({"gate": gate, "file": item[key], "reason": "missing or changed"})
    return failures


def verify_prior(root: Path, state: dict[str, Any], gate: str, include_gate: bool = False) -> None:
    i = GATES.index(gate)
    for previous in GATES[:i]:
        require(state["gates"][previous]["status"] == "approved", f"{previous} must be approved before {gate}.")
    failures = integrity(root, state, GATES[:i + int(include_gate)])
    require(not failures, f"Stale artifact(s): {failures}. Reopen the earliest affected gate.")


def assert_active(state: dict[str, Any]) -> None:
    require(not state["paused"], "Workflow is paused; explicitly resume first.")


def event(state: dict[str, Any], action: str, **fields: Any) -> None:
    state["events"].append({"at": now(), "action": action, **fields})
    state["version"] += 1
    state["updated_at"] = now()


def atomic_text(path: Path, text: str) -> None:
    fd, name = tempfile.mkstemp(prefix=".studio-", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as stream:
            stream.write(text)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(name, path)
    finally:
        if os.path.exists(name):
            os.unlink(name)


def save(root: Path, state: dict[str, Any]) -> None:
    atomic_text(root / "state.json", json.dumps(state, indent=2, ensure_ascii=False) + "\n")
    rows = [f"# Resume — {state['title']}", "", "Run studio.py status before relying on this summary.",
            "This lists only what the helper recorded. SESSION.md names the current design; if they disagree, follow SESSION.md.",
            f"State version: {state['version']}; paused: {state['paused']}; current: {current(state) or 'design complete'}.", ""]
    for gate in GATES:
        g = state["gates"][gate]
        rows.append(f"- {gate} / {LABELS[gate]}: {g['status']} / revision {g['revision']}")
        if (g["approval"] or {}).get("covered_by"):
            rows.append(f"  Under the yes to {g['approval']['covered_by']}; not shown to the user first")
        if g["artifacts"]:
            rows.append(f"  Checkpoint: checkpoints/{gate}/r{g['revision']}/manifest.json")
    rows += ["", f"Native authorization: {state['implementation']['status']}.",
             "Design approval is not app-write authorization. The ledger does not enforce tool permissions.", "",
             "Read the approved BRIEF and the current gate only; load additional evidence as needed."]
    atomic_text(root / "RESUME.md", "\n".join(rows) + "\n")


def initialize(root: Path, title: str) -> dict[str, Any]:
    require(bool(title.strip()), "A title is required.")
    require(not (root / "state.json").exists(), "Workspace already initialized; use status or resume.")
    state = {
        "schema_version": SCHEMA, "workflow_version": VERSION, "version": 0, "title": title.strip(), "created_at": now(),
        "updated_at": now(), "paused": False,
        "gates": {g: {"status": "not_started", "revision": 0, "artifacts": [], "inputs": [], "approval": None} for g in GATES},
        "implementation": {"status": "not_authorized"}, "events": [],
    }
    event(state, "initialized")
    save(root, state)
    return {"ok": True, "workspace": str(root), "current_gate": "BRIEF"}


def gather(root: Path, paths: list[str]) -> list[Path]:
    found: set[Path] = set()
    for text in paths:
        target = relative_path(root, text)
        rel = target.relative_to(root)
        require(rel.parts[0] not in RESERVED, "Ledger/checkpoints cannot be submitted as source artifacts.")
        require(target.exists(), f"Artifact not found: {text}")
        candidates = [target] if target.is_file() else target.rglob("*")
        for item in candidates:
            lexical = item.relative_to(root)
            if any(part in IGNORED for part in lexical.parts):
                continue
            if item.is_symlink():
                require(item.resolve().is_relative_to(root), f"Symlink escapes workspace: {lexical}")
                require(not item.is_dir(), f"Directory symlinks are not supported as artifacts: {lexical}")
            if not item.is_file():
                continue
            require(not any(part.startswith(".env") for part in lexical.parts)
                    and item.suffix.lower() not in {".pem", ".key", ".p12"},
                    f"Potential secret file refused: {lexical}")
            require(item.stat().st_size <= MAX_FILE_BYTES, f"Artifact exceeds 10 MiB: {lexical}")
            found.add(item)
    require(bool(found), "No files to submit.")
    require(len(found) <= MAX_FILES, "Too many artifact files; exclude dependency/build output.")
    return sorted(found, key=lambda p: p.as_posix())


def figma_module():
    spec = importlib.util.spec_from_file_location("design_direction_figma_records", Path(__file__).with_name("figma_records.py"))
    require(spec is not None and spec.loader is not None, "Figma record validator is missing.")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def validate_figma_submission(root: Path, state: dict[str, Any], gate: str, files: list[Path]) -> None:
    if gate not in {"FIGMA", "RETURN"}:
        return
    module = figma_module()
    name = "figma-export.json" if gate == "FIGMA" else "figma-return.json"
    records = [p for p in files if p.name == name]
    require(len(records) == 1, f"{gate} must submit exactly one {name} with actual inspection evidence.")
    try:
        if gate == "FIGMA":
            record = module.read(records[0]); module.validate_export(record)
            for previous in ("SYNTHESIS", "STRUCTURE", "VISUAL"):
                require(record["source_revisions"][previous] == state["gates"][previous]["revision"],
                        f"Export references a stale {previous} revision.")
            # Every option must be traceable to an actual frozen source, not an invented path/hash.
            sources = {item["path"]: item["sha256"] for prior in GATES[:GATES.index("FIGMA")]
                       for item in state["gates"][prior]["artifacts"]}
            for option in record["options"]:
                require(sources.get(option["source_artifact"]) == option["source_sha256"],
                        f"Option {option['option_id']} source is not in the approved artifact inventory.")
        else:
            previous = [item for item in state["gates"]["FIGMA"]["artifacts"]
                        if Path(item["path"]).name == "figma-export.json"]
            require(len(previous) == 1, "Approved FIGMA export record is missing or ambiguous.")
            module.validate_return_file(records[0], relative_path(root, previous[0]["snapshot"]), set(files))
    except (ValueError, TypeError, KeyError, OSError) as exc:
        raise StudioError(f"{gate} record validation failed: {exc}") from exc


def freeze(root: Path, gate: str, revision: int, files: list[Path]) -> list[dict[str, Any]]:
    """Copy the files into an immutable checkpoint and return their records."""
    destination = root / "checkpoints" / gate / f"r{revision}"
    require(not destination.exists(), "Checkpoint directory already exists; inspect interrupted submission before retrying.")
    records = []
    try:
        destination.mkdir(parents=True)
        for source in files:
            relative = source.relative_to(root)
            snapshot = destination / "files" / relative
            snapshot.parent.mkdir(parents=True, exist_ok=True)
            before = digest(source)
            shutil.copy2(source, snapshot)
            require(digest(source) == before == digest(snapshot), "Artifact changed while snapshotting; retry after edits finish.")
            records.append({"path": relative.as_posix(), "snapshot": snapshot.relative_to(root).as_posix(),
                            "sha256": before, "bytes": source.stat().st_size})
        atomic_text(destination / "manifest.json", json.dumps({"gate": gate, "revision": revision, "files": records}, indent=2) + "\n")
    except Exception:
        shutil.rmtree(destination, ignore_errors=True)
        raise
    return records


def submit(root: Path, state: dict[str, Any], gate: str, artifacts: list[str]) -> dict[str, Any]:
    assert_active(state)
    verify_prior(root, state, gate)
    require(current(state) == gate, "Only the earliest unapproved gate can be submitted; reopen to revisit earlier work.")
    g = state["gates"][gate]
    revision = g["revision"] + 1
    files = gather(root, artifacts)
    validate_figma_submission(root, state, gate, files)
    records = freeze(root, gate, revision, files)
    g.update(status="awaiting_approval", revision=revision, artifacts=records, inputs=artifacts, approval=None)
    state["implementation"] = {"status": "not_authorized"}
    event(state, "submitted", gate=gate, revision=revision)
    save(root, state)
    return {"ok": True, "gate": gate, "revision": revision, "status": "awaiting_approval", "files": len(records)}


def approve(root: Path, state: dict[str, Any], gate: str, revision: int, evidence: str | None,
            covers_layouts: bool = False, under_brief: bool = False) -> dict[str, Any]:
    """Record a yes. One yes to the brief can also cover the searches and choosing five layouts."""
    assert_active(state)
    require(not covers_layouts or gate == "BRIEF", "Only the yes to BRIEF can cover the searches and layouts.")
    require(not (under_brief and evidence), "Use the user's own words or the yes to the brief, not both.")
    if under_brief:
        require(gate in LAYOUT_GATES, "Only SEARCH and REFERENCES can be covered by the yes to the brief.")
        brief = state["gates"]["BRIEF"]["approval"] or {}
        require(gate in brief.get("covers", []), "The yes to the brief didn't cover this. Ask the user.")
        evidence = brief["user_message"]
    evidence = evidence or ""
    verify_prior(root, state, gate, include_gate=True)
    g = state["gates"][gate]
    require(g["status"] == "awaiting_approval", "This gate is not awaiting approval.")
    require(g["revision"] == revision, "Revision mismatch; ask the user to review the pending revision.")
    require(bool(evidence.strip()), "Actual explicit user approval text is required.")
    g["approval"] = {"at": now(), "revision": revision, "user_message": evidence,
                     "identity_verified": False}
    if covers_layouts:
        g["approval"]["covers"] = list(LAYOUT_GATES)
    if under_brief:
        g["approval"].update(covered_by=f"BRIEF r{state['gates']['BRIEF']['revision']}", shown_to_user=False)
    g["status"] = "approved"
    event(state, "approved", gate=gate, revision=revision, user_message=evidence, under_brief=under_brief)
    save(root, state)
    return {"ok": True, "approved": gate, "next_gate": current(state), "app_writes_authorized": False}


def amend_spec(root: Path, state: dict[str, Any], changed: str, evidence: str) -> dict[str, Any]:
    """Record agreed corrections to the approved design spec, keeping later approvals.

    The caller attests that the user agreed to these lines and that what the options had to
    solve is unchanged. A change to that needs reopen, which invalidates later work.
    """
    assert_active(state)
    require(bool(changed.strip()), "List the lines that changed.")
    require(bool(evidence.strip()), "Actual explicit user agreement to these lines is required.")
    g = state["gates"]["BRIEF"]
    require(g["status"] == "approved", "Only an approved design spec can be amended; edit a pending one and submit it again.")
    require(state["gates"]["HANDOFF"]["status"] == "not_started", "HANDOFF already uses this design spec. Reopen HANDOFF first.")
    files = gather(root, g["inputs"])
    old = {item["path"]: item for item in g["artifacts"]}
    require({p.relative_to(root).as_posix() for p in files} == set(old), "The design spec's file inventory changed; reopen BRIEF.")
    require(any(digest(p) != old[p.relative_to(root).as_posix()]["sha256"] for p in files), "The design spec hasn't changed.")
    for item in g["artifacts"]:
        kept = relative_path(root, item["snapshot"])
        require(kept.is_file() and digest(kept) == item["sha256"], "The earlier version's snapshot is missing or changed.")
    later = integrity(root, state, GATES[1:])
    require(not later, f"Stale artifact(s): {later}. Resolve those first.")
    previous, revision = g["revision"], g["revision"] + 1
    g["artifacts"] = freeze(root, "BRIEF", revision, files)
    g["revision"] = revision
    g["approval"].update(revision=revision, amended={"at": now(), "from_revision": previous, "changed": changed, "user_message": evidence})
    event(state, "design_spec_amended", revision=revision, changed=changed, user_message=evidence, identity_verified=False)
    save(root, state)
    return {"ok": True, "gate": "BRIEF", "revision": revision, "current_gate": current(state), "approvals_kept": True}


def reopen(root: Path, state: dict[str, Any], gate: str, reason: str) -> dict[str, Any]:
    require(bool(reason.strip()), "A reopening reason is required.")
    active = current(state)
    require(active is None or GATES.index(gate) <= GATES.index(active), "Cannot reopen an unvisited future gate.")
    invalidated = list(GATES[GATES.index(gate):])
    for name in invalidated:
        state["gates"][name].update(status="not_started", artifacts=[], inputs=[], approval=None)
    state["implementation"] = {"status": "not_authorized"}
    event(state, "reopened", gate=gate, reason=reason, invalidated=invalidated)
    save(root, state)
    return {"ok": True, "current_gate": current(state), "invalidated": invalidated, "implementation_revoked": True}


def refine(root: Path, state: dict[str, Any], gate: str, scope: str, evidence: str) -> dict[str, Any]:
    """Open a bounded revision of an approved baseline; never grant approval or edit designs.

    Scope and consent are caller attestations. The program cannot judge semantic scope or
    authenticate the human. Existing milestone ordering, hashes and build guards remain.
    """
    assert_active(state)
    require(gate in REFINABLE_GATES, "Focused refinement requires STRUCTURE, VISUAL or RETURN; agree broader scope separately.")
    require(bool(scope.strip()), "Record the agreed section/problem, fixed decisions and allowable changes.")
    require(bool(evidence.strip()), "Actual explicit user agreement to focused scope is required.")
    require(state["gates"]["RETURN"]["status"] != "approved" or gate == "RETURN",
            "The accepted final Figma frame is authoritative. Use RETURN refinement, or explicitly agree a broader reopen; do not refine a superseded local baseline.")
    baseline = state["gates"][gate]
    require(baseline["status"] == "approved", "An approved baseline is required. Iterate a pending milestone normally; do not fabricate approval.")
    approval = baseline.get("approval")
    require(isinstance(approval, dict) and approval.get("revision") == baseline["revision"]
            and bool(approval.get("user_message", "").strip()) and bool(baseline["artifacts"]),
            "Baseline approval or frozen artifacts are incomplete; reconcile the actual record first.")
    verify_prior(root, state, gate, include_gate=True)
    require(not integrity(root, state), "Artifact integrity failed. Resolve the earliest changed record before refinement.")
    active = current(state)
    require(active is None or GATES.index(gate) < GATES.index(active), "Earlier pending work must be resolved before revisiting this approved baseline.")
    # Preserve exact frozen identities and approval as history before invalidating current gates.
    frozen = copy.deepcopy(baseline)
    invalidated = list(GATES[GATES.index(gate):])
    for name in invalidated:
        state["gates"][name].update(status="not_started", artifacts=[], inputs=[], approval=None)
    state["implementation"] = {"status": "not_authorized"}
    state["workflow_version"] = VERSION
    event(state, "focused_refinement_started", gate=gate, scope=scope, user_message=evidence,
          baseline=frozen, invalidated=invalidated, identity_verified=False)
    save(root, state)
    return {"ok": True, "current_gate": gate, "baseline_revision": frozen["revision"],
            "invalidated": invalidated, "implementation_revoked": True,
            "notice": "Baseline preserved; only ledger records changed. Re-review the result. Scope is not enforced on other tools."}


def authorized_files(project_root: Path, files: list[str]) -> list[str]:
    require(project_root.is_dir(), "Implementation project root must be an existing directory.")
    result = []
    for value in files:
        require(not any(c in value for c in "*?[]"), "Authorization requires exact paths, not globs.")
        p = relative_path(project_root, value)
        require(not p.is_dir(), "Authorize exact files, not directories.")
        result.append(p.relative_to(project_root).as_posix())
    require(bool(result), "At least one exact file path is required.")
    return sorted(set(result))


def authorize(root: Path, state: dict[str, Any], revision: int, app: Path, files: list[str], evidence: str) -> dict[str, Any]:
    assert_active(state)
    require(current(state) is None, "All design gates, including HANDOFF, must be approved first.")
    require(not integrity(root, state), "Artifact integrity failed; reopen the affected checkpoint.")
    require(state["gates"]["HANDOFF"]["revision"] == revision, "Handoff revision mismatch.")
    require(bool(evidence.strip()), "Actual explicit user implementation authorization is required.")
    scope = authorized_files(app, files)
    state["implementation"] = {"status": "authorized", "at": now(), "handoff_revision": revision,
        "project_root": str(app), "files": scope, "user_message": evidence, "identity_verified": False}
    event(state, "implementation_authorized", revision=revision, project_root=str(app), files=scope, user_message=evidence)
    save(root, state)
    return {"ok": True, "scope": scope, "notice": "Recorded only. No app files changed; this is not filesystem enforcement."}


def check_path(root: Path, state: dict[str, Any], value: str) -> dict[str, Any]:
    assert_active(state)
    auth = state["implementation"]
    require(auth.get("status") == "authorized", "Native implementation is not authorized.")
    require(current(state) is None and not integrity(root, state), "Design approvals are incomplete or stale.")
    require(auth.get("handoff_revision") == state["gates"]["HANDOFF"]["revision"], "Authorization references an outdated handoff.")
    app = Path(auth["project_root"]).resolve()
    raw = Path(value)
    require(".." not in raw.parts, "Parent traversal is not allowed.")
    p = (raw if raw.is_absolute() else app / raw).resolve()
    require(p.is_relative_to(app) and p != app, "Requested write is outside the app root.")
    rel = p.relative_to(app).as_posix()
    require(rel in auth["files"] and not p.is_dir(), "Requested file is outside the authorized exact file list.")
    return {"ok": True, "allowed_by_recorded_scope": True, "path": str(p), "enforced_by_tool_permissions": False}


def report(root: Path, state: dict[str, Any]) -> dict[str, Any]:
    failed = integrity(root, state)
    return {"ok": True, "workspace": str(root), "title": state["title"], "version": state["version"],
        "paused": state["paused"], "current_gate": current(state), "integrity_ok": not failed,
        "integrity_failures": failed,
        "gates": {g: {"status": state["gates"][g]["status"], "revision": state["gates"][g]["revision"]} for g in GATES},
        "implementation": state["implementation"],
        "next_action": "Reopen earliest changed gate." if failed else (
            "Await the designer's chosen final Figma frame; do not build." if current(state) == "RETURN" and state["gates"]["RETURN"]["status"] == "not_started"
            else "Wait for user approval or work only on the current gate.")}


def migrate_v2(root: Path, evidence: str) -> dict[str, Any]:
    require(bool(evidence.strip()), "Actual user consent to migrate this workspace is required.")
    state = load(root, expected_schema=2, expected_gates=OLD_GATES)
    require(state.get("workflow_version") == "2.0.0", "Only the 2.0.0 ledger can use this migration.")
    require(not integrity(root, state, OLD_GATES), "Old artifact integrity failed. Resolve it before migrating.")
    # Refuse a malformed out-of-order ledger rather than granting accidental upstream approvals.
    pending_seen = False
    for gate in OLD_GATES:
        status = state["gates"][gate]["status"]
        require(not (pending_seen and status == "approved"), "Old ledger has out-of-order approvals.")
        pending_seen = pending_seen or status != "approved"
    backup = root / "migrations" / "v2.0.0-original-state.json"
    require(not backup.exists(), "Migration backup already exists. Inspect it; do not overwrite history.")
    backup.parent.mkdir(parents=True, exist_ok=True)
    # Exclusive write preserves exact prior bytes before touching the live ledger.
    with backup.open("xb") as stream:
        stream.write((root / "state.json").read_bytes())
    old_handoff_revision = state["gates"]["HANDOFF"]["revision"]
    for gate in ("FIGMA", "RETURN", "HANDOFF"):
        state["gates"][gate] = {"status": "not_started", "revision": old_handoff_revision if gate == "HANDOFF" else 0,
                                "artifacts": [], "inputs": [], "approval": None}
    state["schema_version"] = SCHEMA; state["workflow_version"] = VERSION
    state["implementation"] = {"status": "not_authorized"}
    event(state, "migrated_from_2.0.0", user_message=evidence, backup=backup.relative_to(root).as_posix(),
          invalidated=["HANDOFF", "implementation"])
    save(root, state)
    return {"ok": True, "backup": str(backup), "current_gate": current(state),
            "implementation_revoked": True, "notice": "Unchanged verified upstream history retained. New Figma and return approvals are pending."}


def parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description=__doc__)
    subs = p.add_subparsers(dest="command", required=True)
    for name in ("init", "status", "submit", "approve", "reopen", "note", "pause", "resume", "revoke", "authorize", "check-path", "migrate-v2", "refine", "amend-spec"):
        s = subs.add_parser(name)
        s.add_argument("--workspace", required=True, help="Absolute or shell-relative screen workspace.")
        if name == "init":
            s.add_argument("--title", required=True)
        if name in {"submit", "approve", "reopen"}:
            s.add_argument("--gate", choices=GATES, required=True)
        if name == "refine":
            s.add_argument("--gate", choices=REFINABLE_GATES, required=True)
            s.add_argument("--scope", required=True, help="Agreed sections, problem, fixed decisions and allowable changes.")
            s.add_argument("--evidence", required=True, help="Verbatim actual agreement to focused scope; not identity verification.")
        if name == "amend-spec":
            s.add_argument("--changed", required=True, help="The lines that changed, old and new wording.")
            s.add_argument("--evidence", required=True, help="Verbatim actual agreement to those lines; not identity verification.")
        if name == "submit":
            s.add_argument("--artifact", action="append", required=True, help="Workspace-relative file/directory; repeatable.")
        if name in {"approve", "authorize"}:
            s.add_argument("--revision", type=int, required=True)
            s.add_argument("--evidence", required=name == "authorize", help="Verbatim actual user message; caller attestation, not identity verification.")
        if name == "approve":
            s.add_argument("--covers-layouts", action="store_true", help="BRIEF only: the message they said yes to also named the searches and five layouts.")
            s.add_argument("--under-brief", action="store_true", help="SEARCH and REFERENCES only: use the yes to the brief that covered them.")
        if name in {"reopen", "revoke"}:
            s.add_argument("--reason", required=True)
        if name == "note":
            s.add_argument("--text", required=True)
        if name == "authorize":
            s.add_argument("--project-root", required=True)
            s.add_argument("--file", action="append", required=True, help="Exact app-relative file; repeatable.")
        if name == "check-path":
            s.add_argument("--path", required=True)
        if name == "migrate-v2":
            s.add_argument("--evidence", required=True, help="Actual consent to preserve history and reset downstream handoff/build approval.")
    return p


def dispatch(args: argparse.Namespace) -> dict[str, Any]:
    root = Path(args.workspace).expanduser().resolve()
    if args.command == "status":
        return report(root, load(root))
    if args.command == "check-path":
        return check_path(root, load(root), args.path)
    # All mutating operations take the lock, including initialization.
    with locked(root):
        if args.command == "init":
            return initialize(root, args.title)
        if args.command == "migrate-v2":
            return migrate_v2(root, args.evidence)
        state = load(root)
        if args.command == "refine":
            return refine(root, state, args.gate, args.scope, args.evidence)
        if args.command == "amend-spec":
            return amend_spec(root, state, args.changed, args.evidence)
        if args.command == "submit":
            return submit(root, state, args.gate, args.artifact)
        if args.command == "approve":
            return approve(root, state, args.gate, args.revision, args.evidence, args.covers_layouts, args.under_brief)
        if args.command == "reopen":
            return reopen(root, state, args.gate, args.reason)
        if args.command == "authorize":
            return authorize(root, state, args.revision, Path(args.project_root).expanduser().resolve(), args.file, args.evidence)
        if args.command in {"pause", "resume"}:
            state["paused"] = args.command == "pause"
            event(state, args.command)
        elif args.command == "note":
            require(bool(args.text.strip()), "Note text is required.")
            event(state, "note", text=args.text)
        elif args.command == "revoke":
            require(bool(args.reason.strip()), "Revocation reason is required.")
            state["implementation"] = {"status": "not_authorized"}
            event(state, "implementation_revoked", reason=args.reason)
        save(root, state)
        return {"ok": True, "action": args.command, "current_gate": current(state)}


def main(argv: list[str] | None = None) -> int:
    try:
        result = dispatch(parser().parse_args(argv))
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 0
    except (StudioError, OSError) as exc:
        print(json.dumps({"ok": False, "error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
