---
title: "Agent prompts"
version: "1.0.0-draft"
author: "Double FW Ltd"
date: "2026-12-04"
language: "en-GB"
repository: "Double-FW/Deceptive_Patterns_and-Inclusive_Experience_Evaluation"
artifact_type: "prompt_index"
use_case: "accessible and ethical evaluation of deceptive and exclusionary practices"
license: "MIT"
status: "draft_for_owner_review"
---

# Agent prompts

Use these prompts with [agent instructions](../AGENTS.md) and a defined, authorised host scope. Provide source revisions and restricted evidence references rather than sensitive participant records. The prompts do not grant permission to run tests, contact people, publish or modify a service.

## Review and triangulate

“Assess [task, route, build and supported configurations] against the framework and candidate catalogue IDs. Separate directly observed events, participant accounts, measurements, inference and unknowns. Identify competing explanations and disconfirming evidence. Select relevant technical requirements only after verifying applicability and relationship. Return a schema-conformant finding, methods, untested areas and accountable owner. Do not infer intent, disability or legal breach.”

## Remediate and retest

“Given [finding ID and approved evidence], propose changes that preserve informed choice and access across [routes and platforms]. Identify shared component, supplier and operational dependencies, human decisions, privacy controls and unintended effects. Provide a retest plan for original and alternative paths, actual status and evidence fields. Treat any tests not executed as `not_tested`; do not claim release approval or conformance.”

## Task inputs, outputs and stop conditions

The existing prompts above remain available. For each task provide source revisions and authorised scope. If a non-essential input is missing, state it as unknown and continue safely. Do not create an owner, approval, participant account or result. A schema-valid example is in [synthetic examples](../examples/legitimate-safeguard.json); its contents are fictional and must not be reused as evidence.

| Task | Required inputs | Output and missing-input behaviour | Stop or escalation |
|---|---|---|---|
| Triage a signal | Task, signal, authorised material | Candidate classification, alternative explanation, unknowns and next step in the [finding schema](../schemas/finding.schema.json); label missing context. | Stop unsafe activity; escalate serious harm through authorised channels. |
| Review a journey | Task, route, build or unknown, permission | Observations, choices, affected states and untested routes in the [finding schema](../schemas/finding.schema.json); do not claim a test without a build. | Stop unauthorised testing. |
| Record a finding | Task, classification, synthetic choice, evidence or explicit unknown | [Finding schema](../schemas/finding.schema.json); separate observation and inference. Missing evidence remains unknown. | Do not create a real finding from a template or invent evidence. |
| Plan research | Decision, population, proposed task and consent arrangements or gaps | [Research brief](../templates/research_brief.md), including accessibility and missing approvals. | Do not recruit or expose participants without authorisation and safeguards. |
| Remediate | Finding, affected route, authorised scope | [Remediation record](../templates/remediation.md), alternatives and owner gap. | Stop before unauthorised deployment or risk acceptance. |
| Retest | Finding, candidate build, supported configuration and permission | Actual result, evidence, untested routes and next owner in the [remediation record](../templates/remediation.md); use blocked if unavailable. | No closure on missing evidence or an untested route. |
| Maintain | Requested change, baseline, relevant sources and authority | Patch, source revisions and validation report using the [contribution guidance](../CONTRIBUTING.md). | Stop on unresolved source conflict or failed required checks. |

For any row, use the task name as the instruction: “Perform the task above using the required inputs and linked output. Report what is observed, inferred, unknown, not tested and blocked; preserve disconfirming evidence.”
