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

- [Structured finding](finding.json) uses [finding schema 1.1](../schemas/finding.schema.json).
- [Research brief](research_brief.md) scopes voluntary participation and analysis.
- [Remediation](remediation.md) and [escalation](escalation.md) record accountable follow-up.
- The [pattern schema](../schemas/pattern.schema.json) validates [pattern records](../data/patterns.json).

The blank finding template deliberately has `synthetic: null` and is not a valid finding until the author chooses `true` or `false`. It is validated as a template separately. A template is a record shape, not proof of execution. Use null, empty arrays and `unknown` where information is not established. Do not copy participant-level evidence or secrets into this public repository.

Finding classifications are `suspected_deceptive`, `deceptive_mechanism_supported`, `exclusionary`, `accessibility_failure`, `usability`, `legitimate_safeguard`, `unresolved`; multiple values need individual rationale. Evidence status is `not_assessed`, `signal`, `investigating`, `supported`, `inconclusive`, `disconfirmed`. Severity is `critical`, `high`, `medium`, `low`, `unknown`. Confidence is `high`, `medium`, `low`, `unknown`. Legal review is `not_assessed`, `pending`, `reviewed_no_conclusion`, `conclusion_recorded`. Disposition is `open`, `investigating`, `remediation_planned`, `in_progress`, `retest_pending`, `closed_verified`, `accepted_risk`, `not_applicable`.

Requirement relationship types are `direct_requirement`, `supporting_evidence`, `related_consideration`, `no_mapping_established`. Use `direct_requirement` only after source, exact provision and applicability are independently verified. Legal and conformance conclusions require an authorised human and evidence. Review absence of evidence; do not use an empty list to imply no barrier.

## Classification and decision vocabulary

The schema values are the machine-readable authority for spelling. A decision tier is an operational response, not a classification or evidence status. Multiple labels need separate rationales; one overall status cannot prove every label.

| Framework label | Finding classification | Agent tier or response |
|---|---|---|
| Deceptive or coercive mechanism | `deceptive_mechanism_supported` | Potential deception or pressure; requires supported evidence, not inferred intent. |
| Exclusionary practice | `exclusionary` | Reproducible barrier or unresolved signal, depending on evidence. |
| Accessibility requirement failure | `accessibility_failure` | Reproducible barrier only when the requirement and scope are verified. |
| Usability problem | `usability` | Signal or observed difficulty; no automatic deception or legal claim. |
| Legitimate safeguard or necessary complexity | `legitimate_safeguard` | Investigate purpose, proportionality and accessible alternatives. |
| Suspected or unresolved | `suspected_deceptive`, `unresolved` | Signal only or ambiguous evidence; retain uncertainty. |

Serious risk is an escalation tier, not a finding classification. `unknown`, `not_assessed`, `not_tested` and `blocked` are never a pass.
