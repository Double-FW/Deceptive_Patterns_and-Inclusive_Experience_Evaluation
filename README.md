---
title: "Deceptive patterns and inclusive experience evaluation"
version: "1.0.0-draft"
author: "Double FW Ltd"
date: "2026-12-04"
language: "en-GB"
repository: "Double-FW/Deceptive_Patterns_and-Inclusive_Experience_Evaluation"
artifact_type: "repository_overview"
use_case: "accessible and ethical evaluation of deceptive and exclusionary practices"
license: "MIT"
status: "draft_for_owner_review"
---

# Deceptive patterns and inclusive experience evaluation

A practical draft method for identifying, investigating, preventing and correcting deception, pressure, obstruction and exclusion across websites, applications, internal tools, AI interfaces, support channels and connected services. It is for design, accessibility, product, engineering, research, governance and operational teams, and agents assisting them.

**Draft for owner review.** This repository contains guidance and synthetic examples, not a running detector, a completed study, legal advice or evidence of a particular organisation’s conduct. The repository uses the MIT licence; linked third-party sources remain subject to their own terms.

## Start here

1. Identify the person's real task, choices, starting point, service version, routes and decision owner. Use the [framework](docs/Framework.md) to classify what is known.
2. Compare the whole journey, including acceptance, refusal, cancellation, correction, support and later effects. Use the [pattern and practice catalogue](docs/Pattern_and_Practice_Catalogue.md) to form a testable hypothesis; a match alone is not a finding of deception or intent.
3. Select relevant technical and operational checks and plan research with affected people. Use [functional criteria and segmentation](docs/Functional_Performance_and_Segmentation.md), [research and measurement](docs/Research_and_Measurement.md) and [testing and automation](docs/Testing_and_Automation.md).
4. Record observations, participant accounts, conflicting evidence, inferred mechanisms and outstanding questions separately in a [finding](templates/finding.json). Preserve the applicable IDs and full source relationships.
5. Prioritise, assign an owner, correct the barrier and retest the actual journey. Use [remediation and governance](docs/Remediation_and_Governance.md). Release and legal decisions belong to accountable people.

## Contents

| Resource | Purpose |
|---|---|
| [Agent instructions](AGENTS.md) | Agent workflow, boundaries, escalation and evidence |
| [Framework](docs/Framework.md) | Definitions, decision rules and evaluation process |
| [Catalogue](docs/Pattern_and_Practice_Catalogue.md) and [mechanism index](docs/Pattern_and_Practice_Catalogue.md#find-a-mechanism), [pattern records](data/patterns.json) and [Cosmos pattern map](docs/Cosmos_Pattern_Risks_Alternatives_and_Checks.md) | Mechanisms, safer alternatives and component checks |
| [Functional criteria and segmentation](docs/Functional_Performance_and_Segmentation.md) | EAA criteria and separate voluntary research lenses |
| [EAA integration scope](docs/EAA_Annex_I_Integration_Scope.md) | Questions for MCP, RAG and prompt deployments; legal applicability remains a decision |
| [Research and measurement](docs/Research_and_Measurement.md) | Sampling, measures, questions, privacy and analysis |
| [Testing and automation](docs/Testing_and_Automation.md) | Repeatable technical, expert, research and operational methods |
| [Remediation and governance](docs/Remediation_and_Governance.md) | Prioritisation, owners, corrective action and retesting |
| [Finding schema](schemas/finding.schema.json), [pattern schema](schemas/pattern.schema.json) and [templates](templates/README.md) | Structured recording and controlled values |
| [Synthetic examples](examples/README.md) and [agent prompts](prompts/README.md) | Worked practice, counterexamples and reusable tasks |
| [Source register](sources/Source_Register.md), [related public guidance](sources/Public_Double_FW_Alignment_and_Routing.md) and [dependencies](sources/Dependencies_and_Conflicts.md) | Sources read, related design and research guidance, limitations and unresolved decisions |
| [Contributing](CONTRIBUTING.md), [changelog](CHANGELOG.md) and [licence](LICENSE) | Review, maintenance and rights |

## Authority and evidence

Distinguish a design concern, a measured barrier, a finding against an applicable requirement, a pattern hypothesis, a legal conclusion and a person's account. A difficult experience is not automatically deceptive; intent is not required to document a harmful mechanism and must not be inferred. Completion or high satisfaction cannot cancel a reproducible barrier. A technical pass cannot establish informed choice or a legal conclusion. Never trade autonomy or access for conversion or an average score.

EAA Annex I Section VII criteria apply subject to the Directive's conditions and national implementation. The voluntary research lenses in this repository are not legal categories or a substitute for an applicability decision. Use only consented, proportionate research and do not infer disability from behaviour or assistive technology. Keep participant-level data outside this public repository.

## Agent handover

An agent should start with [AGENTS.md](AGENTS.md), the task and host constraints. It may identify candidate mechanisms and propose tests; it must state what was observed, inferred, unknown and not tested. Human owners decide applicability, legal characterisation, prioritisation and release. Use the actual host's permissions and approved channels.

## Agent discovery

Use the [generated manifest](manifest.json) to find files and estimate their size. Start with the task routes in [AGENTS.md](AGENTS.md). Estimates are rough and do not prove a particular model’s token use.

## Agentic experience guidance

For agentic consent, disclosure, recommendations and delegated decisions that may influence a person's choices, use the [LGIR+S Agentic Experience Principles](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles) to consider legibility, governance, interpretation, robustness and satisfactory outcomes. LGIR+S is an editorial draft. Evaluate its relevance and outcomes with people affected by the experience.

## About the author
Gareth Ford Williams is a senior leader in accessibility and inclusive design and co-founder of Double FW Ltd. His work spans accessibility, UX, technical standards, assistive technology and inclusive media. At the BBC, he led accessibility and UX work and chaired standards governance, translating research and policy into practical guidance.

## About Double FW Ltd
Double FW Ltd is a UK accessibility and inclusive design consultancy. It helps organisations build accessibility into strategy, governance, brands, products, content and services. Its public repositories provide practical guidance for people and AI-assisted workflows.
