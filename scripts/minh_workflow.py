"""Minh's Day21 handoff: validate/redact incoming ZIPs, run the supplied CLI.

No annotation generation or CVAT writes. Group steps fail closed on missing files.
Run from the repository root using .venv/Scripts/python.exe.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from zipfile import ZipFile, ZIP_DEFLATED

from defusedxml import ElementTree as SafeET
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
os.environ.setdefault('PYTHONUTF8', '1')
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
os.environ.setdefault('OMP_NUM_THREADS', '1')


def expected(stage: str) -> set[str]:
    clips = ['c1'] if stage == 'overlap' else ['c1', 'c2', 'c3']
    suffix = '-r2' if stage == 'overlap' else ''
    return {f'day21-g01-{kind}-g01-{clip}{suffix}.zip'
            for kind in ['state', 'landmark'] for clip in clips}


def digest(blob: bytes) -> str:
    return hashlib.sha256(blob).hexdigest()


def clean_zip(source: Path, stage: str) -> dict:
    if source.name not in expected(stage):
        raise ValueError(f'Unexpected ZIP for {stage}: {source.name}')
    raw = source.read_bytes()
    with ZipFile(source) as zin:
        if zin.namelist() != ['annotations.xml']:
            raise ValueError(f'{source.name}: must contain annotations.xml only')
        info = zin.getinfo('annotations.xml')
        if info.file_size > 64 * 1024 * 1024:
            raise ValueError(f'{source.name}: XML larger than 64 MiB')
        xml = SafeET.fromstring(zin.read(info))
    if xml.findtext('./meta/task/name') != source.stem:
        raise ValueError(f'{source.name}: task name in XML does not match filename')
    for tag in ['owner', 'assignee']:
        for parent in xml.iter(tag):
            for element in parent.iter():
                if element is not parent:
                    element.text = ''
    cleaned = ET.tostring(xml, encoding='utf-8', xml_declaration=True)
    dest = ROOT / 'exports' / stage / source.name
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists():
        with ZipFile(dest) as current:
            if current.read('annotations.xml') != cleaned:
                raise FileExistsError(f'{dest}: different version already present; keep it and use a new stage folder for revisions')
        return {'file': source.name, 'result': 'already present'}
    # Preserve incoming raw bytes outside submission; never alter source exports.
    backup = ROOT / 'exports' / 'raw_received' / stage / digest(raw)[:16] / source.name
    backup.parent.mkdir(parents=True, exist_ok=True)
    if not backup.exists():
        backup.write_bytes(raw)
    with ZipFile(dest, 'w', ZIP_DEFLATED) as zout:
        zout.writestr('annotations.xml', cleaned)
    return {'file': source.name, 'result': 'imported/redacted', 'source_sha256': digest(raw)}


def inventory(stage: str) -> dict:
    directory = ROOT / 'exports' / stage
    present = {p.name for p in directory.glob('*.zip')} if directory.exists() else set()
    want = expected(stage)
    return {'expected': len(want), 'present': sorted(present & want),
            'missing': sorted(want - present), 'unexpected': sorted(present - want)}


def require(stage: str) -> None:
    state = inventory(stage)
    if state['missing'] or state['unexpected']:
        raise ValueError(f'{stage}: incomplete group exports\n' + json.dumps(state, indent=2))


def cli(*args: str, allow_blocker: bool = False) -> None:
    result = subprocess.run([sys.executable, '-X', 'utf8', '-m', 'dms_lab', *args], cwd=ROOT)
    allowed = (0, 2) if allow_blocker else (0,)
    if result.returncode not in allowed:
        raise RuntimeError(f'dms_lab {args[0]} returned {result.returncode}')


def run_stage(stage: str) -> None:
    require(stage)
    cli('normalize', '--input', f'exports/{stage}', '--out', f'work/{stage}')
    if stage != 'overlap':
        cli('check', '--input', f'work/{stage}', '--out', f'reports/{stage}', allow_blocker=True)


def package() -> None:
    for stage in ['before', 'after', 'overlap']:
        require(stage)
    files = ['qc/review_log.csv', 'qc/agreement.json', 'qc/qc_form.csv', 'qc/qc_summary.json',
             'reports/before/issues.csv', 'reports/before/summary.json', 'reports/before/report.html',
             'reports/after/issues.csv', 'reports/after/summary.json', 'reports/after/report.html',
             'work/after/normalization_report.json']
    missing = [f for f in files if not (ROOT / f).is_file()]
    if missing:
        raise ValueError('Cannot package: missing ' + ', '.join(missing))
    frozen_path = ROOT / 'qc/overlap_frozen_sha256.json'
    if frozen_path.exists():
        for name, expected_hash in json.loads(frozen_path.read_text(encoding='utf-8')).items():
            if name not in expected('overlap') or digest((ROOT / 'exports/overlap' / name).read_bytes()) != expected_hash:
                raise ValueError(f'Frozen overlap changed: {name}')
    target = ROOT / 'submission'
    (target / 'manifest').mkdir(parents=True, exist_ok=True)
    shutil.copy2(ROOT / 'data/manifests/clips.csv', target / 'manifest/clips.csv')
    # Server IDs are machine-local. Keep the package's name/frame mapping portable.
    with (ROOT / 'data/manifests/frame_map.csv').open(encoding='utf-8-sig', newline='') as source:
        reader = csv.DictReader(source)
        fields = reader.fieldnames
        mapping = list(reader)
    for row in mapping:
        row['task_id'] = ''
    with (target / 'manifest/frame_map.csv').open('w', encoding='utf-8', newline='') as destination:
        writer = csv.DictWriter(destination, fieldnames=fields)
        writer.writeheader()
        writer.writerows(mapping)
    for stage in ['before', 'after', 'overlap']:
        shutil.copytree(ROOT / 'exports' / stage, target / 'exports' / stage, dirs_exist_ok=True)
    shutil.copytree(ROOT / 'work/after', target / 'normalized', dirs_exist_ok=True)
    for stage in ['before', 'after']:
        shutil.copytree(ROOT / 'reports' / stage, target / 'qc' / stage, dirs_exist_ok=True)
    for name in ['review_log.csv', 'agreement.json', 'qc_form.csv', 'qc_summary.json',
                 'qc_input_before.yaml', 'qc_input_after.yaml', 'adjudication.csv',
                 'overlap_frozen_sha256.json', 'state_fix_audit.csv', 'landmark_fix_audit.csv',
                 'event_audit.csv', 'minh_finalization.json']:
        source = ROOT / 'qc' / name
        if source.exists():
            shutil.copy2(source, target / 'qc' / name)
    print('Copied submission artifacts. Review README/report and Vũ checks before publishing.')


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('status')
    ingest = sub.add_parser('ingest')
    ingest.add_argument('--stage', choices=['before', 'after', 'overlap'], required=True)
    ingest.add_argument('--source', type=Path, action='append', required=True)
    for command in ['before', 'after', 'agreement', 'qc', 'package']:
        sub.add_parser(command)
    args = parser.parse_args()
    try:
        if args.command == 'status':
            print(json.dumps({s: inventory(s) for s in ['before', 'after', 'overlap']}, indent=2))
        elif args.command == 'ingest':
            for source in args.source:
                paths = [source] if source.is_file() else sorted(source.glob('*.zip'))
                if not paths:
                    raise ValueError(f'No ZIPs found at {source}')
                for path in paths:
                    print(json.dumps(clean_zip(path.resolve(), args.stage)))
        elif args.command in ['before', 'after']:
            run_stage(args.command)
        elif args.command == 'agreement':
            run_stage('after')
            run_stage('overlap')
            cli('compare', '--ref', 'work/after', '--pred', 'work/overlap', '--intersect', '--out', 'qc/agreement.json')
        elif args.command == 'qc':
            require('before')
            require('after')
            for name in ['qc_input_before.yaml', 'qc_input_after.yaml', 'review_log.csv', 'agreement.json']:
                if not (ROOT / 'qc' / name).exists():
                    raise ValueError(f'Need reviewed input qc/{name}; no counts or sign-off are fabricated')
            cli('qc', '--input', 'qc/qc_input_after.yaml', '--before', 'qc/qc_input_before.yaml', '--out', 'qc/qc_summary.json')
        elif args.command == 'package':
            package()
        return 0
    except (ValueError, OSError, RuntimeError) as exc:
        print(str(exc), file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
