#!/usr/bin/env python3
"""Validate schema, references and basic Markdown structure for this edition."""
from collections import Counter
import json
from pathlib import Path
import re
import sys
import subprocess
import yaml
from urllib.parse import unquote, urlsplit

try:
    from jsonschema import Draft202012Validator
except ImportError:
    raise SystemExit('Install jsonschema>=4,<5 to run schema validation: python -m pip install -r requirements-validation.txt') from None

ROOT = Path(__file__).resolve().parents[1]
errors = []

def load(name):
    try:
        return json.loads((ROOT / name).read_text(encoding='utf-8'))
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f'{name}: {exc}')
        return None


def heading_anchors(text):
    seen, anchors, fence = Counter(), set(), None
    for line in text.splitlines():
        m = re.match(r'^\s{0,3}(`{3,}|~{3,})(.*)$', line)
        if m:
            marker = m.group(1)
            if fence is None:
                fence = marker
            elif marker[0] == fence[0] and len(marker) >= len(fence) and not m.group(2).strip():
                fence = None
            continue
        if fence:
            continue
        h = re.match(r'^\s{0,3}#{1,6}\s+(.+?)\s*#*\s*$', line)
        if h:
            s = re.sub(r'[^\w\- ]', '', h.group(1).lower()).replace(' ', '-')
            n = seen[s]; seen[s] += 1
            anchors.add(s if not n else f'{s}-{n}')
    return anchors, fence


finding_schema = load('schemas/finding.schema.json')
pattern_schema = load('schemas/pattern.schema.json')
for name, schema in [('finding', finding_schema), ('pattern', pattern_schema)]:
    if schema is not None:
        try:
            Draft202012Validator.check_schema(schema)
        except Exception as exc:
            errors.append(f'{name} schema: {exc}')
patterns = load('data/patterns.json')
source_text = (ROOT / 'sources/Source_Register.md').read_text(encoding='utf-8')
source_ids = set(re.findall(r'\bSRC-\d{2}\b', source_text))
if isinstance(patterns, list) and pattern_schema:
    pattern_ids = [p.get('id') for p in patterns]
    if len(pattern_ids) != len(set(pattern_ids)):
        errors.append('Duplicate pattern IDs')
    catalogue = (ROOT / 'docs/Pattern_and_Practice_Catalogue.md').read_text(encoding='utf-8')
    for row in patterns:
        header = f"## {row.get('id')}: {row.get('title')}"
        if sum(line == header for line in catalogue.splitlines()) != 1:
            errors.append(f'Catalogue missing or duplicating {header}')
    for row in patterns:
        for source_id in row.get('sources', []):
            if source_id not in source_ids:
                errors.append(f'pattern {row.get("id")}: unknown source {source_id}')
        for error in Draft202012Validator(pattern_schema).iter_errors(row):
            errors.append(f'pattern {row.get("id")}: {error.message}')
else:
    pattern_ids = []
finding_ids = []
for p in [ROOT / 'templates/finding.json', *sorted((ROOT / 'examples').glob('*.json'))]:
    row = load(str(p.relative_to(ROOT)))
    if row is None or finding_schema is None:
        continue
    if p.parent.name == 'templates':
        if row.get('synthetic', 'missing') is not None:
            errors.append('finding template must require an explicit synthetic choice')
        row = dict(row, synthetic=False, task="Template validation", journey="Template validation")
    for error in Draft202012Validator(finding_schema).iter_errors(row):
        errors.append(f'{p.relative_to(ROOT)}: {error.message}')
    finding_ids.append(row.get('finding_id'))
    for pid in row.get('pattern_ids', []):
        if pid not in pattern_ids:
            errors.append(f'{p.name}: unknown pattern {pid}')
    if p.parent.name == 'examples' and not row.get('synthetic'):
        errors.append(f'{p.name}: synthetic marker required')
if len(finding_ids) != len(set(finding_ids)):
    errors.append('Duplicate finding IDs')
if len(list((ROOT / 'examples').glob('*.json'))) < 5:
    errors.append('At least five synthetic cases are required')

for p in sorted(ROOT.rglob('*.md')):
    rel = p.relative_to(ROOT)
    text = p.read_text(encoding='utf-8')
    if not text.startswith('---\n'):
        errors.append(f'{rel}: missing front matter')
    else:
        meta = text.split('---\n', 2)
        if len(meta) < 3:
            errors.append(f'{rel}: incomplete front matter')
        else:
            try:
                parsed = yaml.safe_load(meta[1])
                if not isinstance(parsed, dict):
                    raise ValueError('front matter must be a mapping')
                for key in ('title', 'version', 'author', 'date', 'language', 'artifact_type', 'use_case'):
                    if key not in parsed or parsed[key] in ('', None):
                        errors.append(f'{rel}: missing or empty {key}')
            except (yaml.YAMLError, ValueError) as exc:
                errors.append(f'{rel}: invalid front matter: {exc}')
    _, fence = heading_anchors(text)
    if fence:
        errors.append(f'{rel}: unclosed code fence')
    for raw in re.findall(r'(?<!!)\[[^\]]+\]\(([^)]+)\)', text):
        url = urlsplit(raw.strip('<>'))
        if url.scheme or url.netloc:
            continue
        target = (p.parent / unquote(url.path)).resolve() if url.path else p
        if target.is_dir():
            target = target / 'README.md'
        if not target.is_file():
            errors.append(f'{rel}: missing link {raw}')
        elif url.fragment and target.suffix == '.md' and unquote(url.fragment) not in heading_anchors(target.read_text(encoding='utf-8'))[0]:
            errors.append(f'{rel}: missing fragment {raw}')

# Keep referenced IDs and generated catalogue in sync with canonical records.
if finding_schema and set(finding_schema['properties']['pattern_ids']['items']['enum']) != set(pattern_ids):
    errors.append('Finding schema pattern ID enumeration differs from canonical records')
render = subprocess.run([sys.executable, str(ROOT / 'scripts/render_catalogue.py'), '--check'], capture_output=True, text=True)
if render.returncode:
    errors.append(render.stdout + render.stderr)
manifest = subprocess.run([sys.executable, str(ROOT / 'scripts/render_manifest.py'), '--check'], capture_output=True, text=True)
if manifest.returncode:
    errors.append(manifest.stdout + manifest.stderr)
checks = subprocess.run([sys.executable, str(ROOT / 'scripts/check_structured.py')], capture_output=True, text=True)
if checks.returncode:
    errors.append(checks.stdout + checks.stderr)

if errors:
    print('\n'.join(errors), file=sys.stderr)
    raise SystemExit(1)
print(f'Validated {len(pattern_ids)} patterns, {len(list((ROOT / "examples").glob("*.json")))} synthetic findings, schemas, templates, Markdown metadata and local links.')
print('External links, legal applicability, service behaviour and participant experience are not checked.')
