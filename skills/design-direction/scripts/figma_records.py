#!/usr/bin/env python3
"""Validate LOCAL Figma export/return records, not Figma or human authenticity.

Python 3.10+, standard library. No network, credentials, Figma writes or application edits.
A passing record is a caller attestation plus local integrity checks, never a remote audit.
"""
from __future__ import annotations
import argparse
from datetime import datetime
import hashlib
import json
from pathlib import Path
import re
import sys
from typing import Any
from urllib.parse import urlparse, parse_qs

CHECKS = ('native_text', 'separate_ui_layers', 'named_sections', 'layout_editable',
          'fonts_checked', 'resize_checked', 'not_flattened')
METHODS = {'use_figma', 'html_to_figma', 'generate_figma_design'}


class RecordError(ValueError):
    """An incomplete or inconsistent handoff record."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RecordError(message)


def text(value: Any, name: str) -> str:
    require(isinstance(value, str) and bool(value.strip()), f'{name} must be nonempty text.')
    return value.strip()


def sha(value: Any, name: str) -> str:
    require(isinstance(value, str) and bool(re.fullmatch(r'[0-9a-f]{64}', value)),
            f'{name} must be a lowercase SHA-256 digest.')
    return value


def file_hash(path: Path) -> str:
    h = hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def node(value: Any) -> str:
    n = text(value, 'node_id').replace('-', ':')
    require(bool(re.fullmatch(r'\d+:\d+', n)), 'Use the actual Figma numeric node ID.')
    return n


def locator(url: Any, *, frame: bool = False) -> tuple[str, str | None]:
    p = urlparse(text(url, 'Figma URL'))
    try:
        port = p.port
    except ValueError as exc:
        raise RecordError('Invalid Figma URL port.') from exc
    require(p.scheme == 'https' and p.hostname in {'figma.com', 'www.figma.com'}
            and not p.username and not p.password and port in {None, 443},
            'Use an actual HTTPS figma.com Design URL, not an arbitrary host.')
    parts = [x for x in p.path.split('/') if x]
    require(len(parts) >= 2 and parts[0] in {'design', 'file'}
            and bool(re.fullmatch(r'[A-Za-z0-9]+', parts[1])),
            'Expected Figma Design file URL (not FigJam, Make, prototype or an image).')
    values = parse_qs(p.query).get('node-id', [])
    require(len(values) <= 1, 'Ambiguous node-id query.')
    n = node(values[0]) if values else None
    require(not frame or n is not None, 'Use a specific frame link with node-id, not only a file URL.')
    return parts[1], n


def timestamp(value: Any) -> None:
    try:
        dt = datetime.fromisoformat(text(value, 'observed_at').replace('Z', '+00:00'))
    except ValueError as exc:
        raise RecordError('observed_at must be an ISO timestamp with timezone.') from exc
    require(dt.tzinfo is not None, 'observed_at must include its timezone.')


def base(record: Any, kind: str) -> None:
    require(isinstance(record, dict), 'Record must be an object.')
    require(record.get('schema_version') == 1, 'Unsupported Figma record schema.')
    require(record.get('kind') == kind, f'Expected {kind} record.')
    require(record.get('status') == 'verified', 'Record is not verified; partial or pending is not completion.')
    require(record.get('unresolved_blockers') == [], 'Resolve and disclose blockers before completion.')
    require(record.get('app_writes_authorized') is False, 'A design record cannot authorize app writes.')
    timestamp(record.get('observed_at'))


def validate_export(record: Any) -> dict[str, Any]:
    base(record, 'figma_export')
    require(record.get('method') in METHODS, 'Select an actual available supported Figma write method.')
    dest = record.get('destination')
    require(isinstance(dest, dict), 'Destination is required.')
    file_key, _ = locator(dest.get('file_url'))
    node(dest.get('page_node_id'))
    text(dest.get('user_authorization'), 'Actual destination/write authorization')
    revisions = record.get('source_revisions')
    require(isinstance(revisions, dict), 'Source gate revisions are required.')
    for gate in ('SYNTHESIS', 'STRUCTURE', 'VISUAL'):
        value = revisions.get(gate)
        require(type(value) is int and value > 0, f'{gate} revision must be a positive integer.')
    require(record.get('next_action') == 'awaiting_designer_refinement',
            'Export must stop for manual designer refinement, not start build.')
    options = record.get('options')
    require(isinstance(options, list) and len(options) == 6, 'Exactly six exported base options are required.')
    seen_ids: set[int] = set(); seen_nodes: set[str] = set()
    for item in options:
        require(isinstance(item, dict), 'Each option must be an object.')
        option_id = item.get('option_id')
        require(type(option_id) is int and option_id in range(1, 7) and option_id not in seen_ids,
                'Unique Option IDs 1 through 6 are required.')
        seen_ids.add(option_id)
        text(item.get('title'), 'Option title')
        text(item.get('source_artifact'), 'Actual source artifact')
        sha(item.get('source_sha256'), 'Source artifact hash')
        require(item.get('fidelity') in {'rough', 'visual'}, 'Label actual fidelity as rough or visual.')
        key, node_id = locator(item.get('frame_url'), frame=True)
        require(key == file_key, 'All six base exports must be in the approved destination file.')
        require(node_id == node(item.get('node_id')), 'Frame URL and recorded node ID disagree.')
        require(node_id not in seen_nodes, 'Each option needs a distinct exported frame.')
        seen_nodes.add(node_id)
        names = item.get('section_names')
        require(isinstance(names, list) and bool(names), 'Preserve the option\'s named sections.')
        for value in names: text(value, 'Section name')
        require(len(set(names)) == len(names), 'Section names must be unique within an option.')
        checks = item.get('editability')
        require(isinstance(checks, dict), 'Per-frame editability evidence is required.')
        for check in CHECKS:
            require(checks.get(check) is True, f'Option {option_id}: {check} not verified.')
        require(checks.get('auto_layout') in {'verified', 'mixed_with_explanation'},
                'Assess native Auto Layout; capture alone is not evidence.')
        if checks['auto_layout'] == 'mixed_with_explanation':
            text(checks.get('layout_exception'), 'Explain intentional non-Auto-Layout areas')
        text(checks.get('node_inspection_ref'), 'Actual native-node inspection reference')
        text(checks.get('visual_inspection_ref'), 'Actual rendered-frame inspection reference')
        require(checks.get('unresolved_issues') == [], 'Per-frame editability issues remain unresolved.')
    return {'ok': True, 'kind': 'figma_export', 'verified_options': sorted(seen_ids),
            'limit': 'Local record validation only; MCP truth and editability require actual remote inspection.'}


def validate_return(record: Any, export_record: dict[str, Any], export_sha256: str) -> dict[str, Any]:
    base(record, 'figma_return'); validate_export(export_record)
    require(datetime.fromisoformat(record['observed_at'].replace('Z', '+00:00')) >=
            datetime.fromisoformat(export_record['observed_at'].replace('Z', '+00:00')),
            'Return inspection predates the export; read the selected frame afresh.')
    require(sha(record.get('export_record_sha256'), 'Export record hash') == export_sha256,
            'Return references a different or stale export record.')
    key, node_id = locator(record.get('frame_url'), frame=True)
    require(node_id == node(record.get('node_id')), 'Returned frame URL and node ID disagree.')
    require(record.get('file_key') == key, 'Returned frame URL and file key disagree.')
    text(record.get('selected_by_user'), 'Actual user selection of this frame')
    option = record.get('source_option')
    require(option is None or (type(option) is int and option in range(1, 7)),
            'source_option must be 1–6 or null for a custom combination.')
    text(record.get('derivation'), 'Source option/duplicate/combined derivation')
    inspection = record.get('fresh_inspection')
    require(isinstance(inspection, dict), 'Fresh MCP inspection is required.')
    for name in ('design_context_ref', 'screenshot_ref', 'structure_ref'):
        text(inspection.get(name), name)
    require(inspection.get('read_current_frame') is True, 'A cached export is not a fresh return inspection.')
    snapshot = record.get('snapshot')
    require(isinstance(snapshot, dict), 'Returned frame snapshot is required.')
    path = Path(text(snapshot.get('path'), 'Snapshot path'))
    require(not path.is_absolute() and '..' not in path.parts and str(path) != '.',
            'Snapshot must be a local path inside the return artifact directory.')
    sha(snapshot.get('sha256'), 'Snapshot hash')
    changes = record.get('changes')
    require(isinstance(changes, list), 'Record observed changes, or an explicitly empty list.')
    for change in changes:
        require(isinstance(change, dict), 'Change entry must be an object.')
        for field in ('section', 'observed_change', 'resolution'):
            text(change.get(field), field)
        require(type(change.get('affects_tasks')) is bool, 'affects_tasks must be true/false.')
    if any(c['affects_tasks'] for c in changes):
        require(record.get('task_recheck_completed') is True,
                'Task-affecting human changes require a focused task review before acceptance.')
    require(record.get('next_action') == 'awaiting_return_approval',
            'Return inspection is not final approval or permission to build.')
    return {'ok': True, 'kind': 'figma_return', 'selected_frame': record['frame_url'],
            'limit': 'Local snapshot validation is not proof of remote freshness or user approval.'}


def read(path: Path) -> dict[str, Any]:
    try:
        data = json.loads(path.read_text(encoding='utf-8'))
    except (OSError, ValueError) as exc:
        raise RecordError(f'Cannot read JSON record: {path.name}') from exc
    require(isinstance(data, dict), 'Record must be a JSON object.')
    return data


def validate_return_file(path: Path, export_path: Path,
                         allowed_files: set[Path] | None = None) -> dict[str, Any]:
    record = read(path)
    result = validate_return(record, read(export_path), file_hash(export_path))
    snapshot = (path.parent / record['snapshot']['path']).resolve()
    require(snapshot.is_relative_to(path.parent.resolve()), 'Snapshot escapes return directory.')
    require(snapshot.is_file(), 'Returned frame snapshot file is missing.')
    if allowed_files is not None:
        require(snapshot in {p.resolve() for p in allowed_files}, 'Snapshot must be included in RETURN submission.')
    require(file_hash(snapshot) == record['snapshot']['sha256'], 'Returned frame snapshot changed or has wrong hash.')
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--file', type=Path, required=True)
    parser.add_argument('--export', type=Path, help='Approved export record for a return validation.')
    args = parser.parse_args()
    try:
        record = read(args.file)
        if record.get('kind') == 'figma_export':
            result = validate_export(record)
        else:
            require(args.export is not None, 'Pass --export for return-record validation.')
            result = validate_return_file(args.file, args.export)
        print(json.dumps(result, indent=2)); return 0
    except (RecordError, OSError, TypeError, KeyError) as exc:
        print(json.dumps({'ok': False, 'error': str(exc)}), file=sys.stderr); return 2

if __name__ == '__main__':
    raise SystemExit(main())
