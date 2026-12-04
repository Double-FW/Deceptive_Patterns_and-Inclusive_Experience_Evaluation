---
title: "Templates and controlled values"
version: "1.0.0-draft"
author: "Double FW Ltd"
date: "2026-12-04"
language: "en-GB"
repository: "Double-FW/Deceptive_Patterns_and-Inclusive_Experience_Evaluation"
artifact_type: "template_index"
use_case: "accessible and ethical evaluation of deceptive and exclusionary practices"
license: "MIT"
status: "draft_for_owner_review"
---

# Templates and controlled values

- [Structured finding](finding.json) follows [finding schema 1.0](../schemas/finding.schema.json).
- [Research brief](research_brief.md) scopes voluntary participation and analysis.
- [Remediation](remediation.md) and [escalation](escalation.md) record accountable follow-up.
- The [pattern schema](../schemas/pattern.schema.json) validates [pattern records](../data/patterns.json).

A template is a record shape, not proof of execution. Use null, empty arrays and `unknown` where information is not established. Do not copy participant-level evidence or secrets into this public repository.

Finding classifications are `suspected_deceptive`, `deceptive_mechanism_supported`, `exclusionary`, `accessibility_failure`, `usability`, `legitimate_safeguard`, `unresolved`; multiple values need individual rationale. Evidence status is `not_assessed`, `signal`, `investigating`, `supported`, `inconclusive`, `disconfirmed`. Severity is `critical`, `high`, `medium`, `low`, `unknown`. Confidence is `high`, `medium`, `low`, `unknown`. Legal review is `not_assessed`, `pending`, `reviewed_no_conclusion`, `conclusion_recorded`. Disposition is `open`, `investigating`, `remediation_planned`, `in_progress`, `retest_pending`, `closed_verified`, `accepted_risk`, `not_applicable`.

Requirement relationship types are `direct_requirement`, `supporting_evidence`, `related_consideration`, `no_mapping_established`. Use `direct_requirement` only after source, exact provision and applicability are independently verified. Legal and conformance conclusions require an authorised human and evidence. Review absence of evidence; do not use an empty list to imply no barrier.
