#!/usr/bin/env python3
"""Check that table transcriptions and controlled vocabularies remain aligned."""
import json,re
from pathlib import Path
R=Path(__file__).resolve().parents[1]
def load(p):return json.loads((R/p).read_text())
def table(p,heading):
 text=(R/p).read_text().split(heading,1)[1];started=False;rows=[]
 for line in text.splitlines():
  if line.startswith('|'):
   cells=[c.strip() for c in line.strip('|').split('|')]
   if not started:headers=cells;started=True;continue
   if all(re.fullmatch(r'[: -]+',c) for c in cells):continue
   if len(cells)==len(headers):rows.append(dict(zip(headers,cells)))
  elif started:break
 return rows
pairs=[('data/functional_criteria.json',table('docs/Functional_Performance_and_Segmentation.md','## Legal source and conditions')),('data/severity_levels.json',table('docs/Remediation_and_Governance.md','## Decide proportionately')),('data/source_records.json',table('sources/Source_Register.md','# Source register'))]
for f,actual in pairs:
 if load(f)!=actual:raise SystemExit(f'{f} differs from its source table')
a=load('data/test_protocols.json')
if a!={'protocols':table('docs/Testing_and_Automation.md','## Test protocols'),'candidate_checks':table('docs/Testing_and_Automation.md','## Candidate canonical checks')}:raise SystemExit('test protocol transcription drift')
rows=table('docs/Cosmos_Pattern_Risks_Alternatives_and_Checks.md','## Pattern-by-pattern map');data=load('data/component_patterns.json');ids={p['id'] for p in load('data/patterns.json')}
if len(rows)!=len(data):raise SystemExit('component pattern count drift')
for a,b in zip(rows,data):
 m=re.match(r'\[([^]]+)\]\(([^)]+)\)',a.pop('Cosmos pattern'))
 if not m or b['name']!=m.group(1) or b['source_url']!=m.group(2) or any(b[k]!=v for k,v in a.items()):raise SystemExit('component pattern content drift')
 for x in b['candidate_pattern_relations']:
  if x['pattern_id'] not in ids or x['relationship']!='hypothesis' or not x['rationale']:raise SystemExit('invalid component relation')
schema=load('schemas/finding.schema.json');vocab=(R/'templates/README.md').read_text().split('## Classification and decision vocabulary',1)[1]
all_vocab=(R/'templates/README.md').read_text()
enums={'classification':schema['properties']['classifications']['items']['enum']}
for k in ('evidence_status','severity','confidence','legal_review_status','disposition'):
 enums[k]=schema['properties'][k]['enum']
enums['relationship']=schema['properties']['requirement_mappings']['items']['properties']['relationship']['enum']
for name,values in enums.items():
 for v in values:
  if f'`{v}`' not in (vocab if name=='classification' else all_vocab):raise SystemExit(f'{name} missing from vocabulary: {v}')
print('Structured source tables, component hypotheses and controlled vocabulary match.')
