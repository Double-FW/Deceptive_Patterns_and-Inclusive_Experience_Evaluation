#!/usr/bin/env python3
"""Build a deterministic, self-checking repository routing manifest."""
import json,argparse
from pathlib import Path
R=Path(__file__).resolve().parents[1]
def info(p):
 n=p.as_posix();name=p.name
 if n.startswith('examples/'):return ('Fictional worked record','example','Load when learning the record shape; never treat as evidence.')
 if n.startswith('sources/'):return ('Inspected source or provenance','provenance','Load when checking source authority, revisions or conflicts.')
 if n.startswith('data/'):return ('Structured source or routing data','supporting','Load only for the relevant subject; check source and status.')
 if n.startswith('schemas/'):return ('Record structure and constraints','supporting','Load when producing or validating that record type.')
 if n.startswith('tests/') or n.startswith('scripts/') or n.startswith('.github/'):return ('Repository verification or generation','supporting','Load when maintaining or verifying the repository.')
 if n.startswith('templates/'):return ('Record template and controlled vocabulary','supporting','Load when creating this record or resolving vocabulary.')
 if n=='LICENSE':return ('Repository licence','normative','Load when checking repository reuse rights.')
 if n=='AGENTS.md':return ('Agent task routing and safeguards','supporting','Load at the start of an agent task.')
 if n=='README.md':return ('Overview and resource index','supporting','Load when orienting or finding a topic.')
 if n.startswith('docs/'):return (name.removesuffix('.md').replace('_',' '),'supporting','Load when the task route names this topic.')
 return ('Repository maintenance or overview','supporting','Load when relevant to maintenance or the task.')
def build():
 paths=sorted(p.relative_to(R) for p in R.rglob('*') if p.is_file() and '.git' not in p.parts and '__pycache__' not in p.parts and p.name!='manifest.json' and not p.name.endswith('.pyc'))
 out=[]
 for p in paths:
  purpose,authority,when=info(p);out.append({'path':p.as_posix(),'purpose':purpose,'authority':authority,'when_to_load':when,'approximate_tokens':(len((R/p).read_bytes())+3)//4})
 out.append({'path':'manifest.json','purpose':'Generated repository routing manifest','authority':'supporting','when_to_load':'Load for file discovery.','approximate_tokens':None})
 return json.dumps({'token_estimate':'UTF-8 bytes divided by four; rough heuristic, not tokenizer measurement.','files':out},ensure_ascii=False,indent=2)+'\n'
p=argparse.ArgumentParser();p.add_argument('--check',action='store_true');args=p.parse_args();content=build();target=R/'manifest.json'
if args.check:
 if not target.exists() or target.read_text()!=content:raise SystemExit('Manifest differs from current files; run python scripts/render_manifest.py')
 print('Manifest matches current files.')
else:target.write_text(content)
