#!/usr/bin/env python3
"""Render the catalogue from data/patterns.json; --check detects drift."""
import argparse,json,re
from pathlib import Path
R=Path(__file__).resolve().parents[1]
HEADER='''---
title: "Pattern and practice catalogue"
version: "1.0.0-draft"
author: "Double FW Ltd"
date: "2026-12-04"
language: "en-GB"
repository: "Double-FW/Deceptive_Patterns_and-Inclusive_Experience_Evaluation"
artifact_type: "catalogue"
use_case: "accessible and ethical evaluation of deceptive and exclusionary practices"
license: "MIT"
status: "draft_for_owner_review"
---

# Pattern and practice catalogue

These entries are investigation leads. A match does not establish deception, intent or a legal breach. Source-grounded entries refer to a related mechanism, not endorsement of every local detail. Functional lenses are possible contexts, not inferred identities or legal applicability; investigate applicable access methods and overlapping contexts with consent. Use the [framework](Framework.md), [research](Research_and_Measurement.md), [tests](Testing_and_Automation.md) and [source register](../sources/Source_Register.md).

For risks, safer alternatives and checks for each Cosmos design pattern, including transient toasts, use the [Cosmos pattern map](Cosmos_Pattern_Risks_Alternatives_and_Checks.md). This catalogue is generated from [pattern records](../data/patterns.json); edit those records and run `python scripts/render_catalogue.py`.
'''
def render(rows):
 out=HEADER
 ids=[p['id'] for p in rows]
 if len(set(ids))!=len(ids):raise ValueError('Duplicate pattern ID')
 out+="\n## Find a mechanism\n\n"+f"**{len(rows)} draft mechanisms.** Select a lead by the decision or task and retrieve its detailed entry before evaluating. Source status is not a finding or approval. The table is navigation only, not independent corroboration. For the distinct test methods use [test protocols](Testing_and_Automation.md#test-protocols); the [Cosmos component map](Cosmos_Pattern_Risks_Alternatives_and_Checks.md) provides related design considerations.\n\n| Pattern ID and name | Affected decision or task | Source status |\n| --- | --- | --- |\n"
 for p in rows:
  heading=f"{p['id']}: {p['title']}"
  anchor=re.sub(r'[^\w\- ]','',heading.lower()).replace(' ','-')
  out+=f"| [{heading}](#{anchor}) | {'; '.join(p['affected_decisions'])} | {p['source_status']} |\n"
 out+="\n"
 fields=[('Observable indicators','observable_indicators'),('Legitimate lookalike','legitimate_lookalikes'),('Evidence that weakens the hypothesis','disconfirming_evidence'),('Accessibility interaction','accessibility_interactions'),('Functional lenses to investigate','functional_lenses'),('Possible harm','potential_harms'),('Investigation','investigation_methods'),('Accessible alternative','accessible_alternatives')]
 for p in rows:
  sources=', '.join(f'[{s}](../sources/Source_Register.md)' for s in p['sources'])
  out+=f"\n## {p['id']}: {p['title']}\n\n**Definition:** {p['definition']}\n\n**Decision and scope:** {'; '.join(p['affected_decisions'])}; {p['scope']}\n\n**Source status:** {p['source_status']} ({sources}); do not infer intent or legal breach.\n\n"
  for label,key in fields:out+=f"- **{label}:** {'; '.join(p[key])}\n"
  for m in p['requirement_mappings']:out+=f"- **Requirements relationship ({m['relationship']}):** {m['source']}\n"
 return out
if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('--check',action='store_true');a=parser.parse_args();target=R/'docs/Pattern_and_Practice_Catalogue.md';out=render(json.loads((R/'data/patterns.json').read_text()))
 if a.check:
  if target.read_text()!=out:raise SystemExit('Catalogue differs from canonical pattern records')
  print('Catalogue matches canonical pattern records.')
 else:target.write_text(out)
