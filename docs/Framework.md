---
title: "Framework and decision rules"
version: "1.0.0-draft"
author: "Double FW Ltd"
date: "2026-12-04"
language: "en-GB"
repository: "Double-FW/Deceptive_Patterns_and-Inclusive_Experience_Evaluation"
artifact_type: "method"
use_case: "accessible and ethical evaluation of deceptive and exclusionary practices"
license: "MIT"
status: "draft_for_owner_review"
---

# Framework and decision rules

## Purpose and boundaries

Protect informed choice, participation and comparable outcomes in a person's real context. Include products and operational practices: consent, identity, support, billing, procurement, internal tools, connected devices, AI recommendations, complaints, escalation and service handoffs. Consider effects over repeated visits, channels, time and work. Do not optimise conversion, retention, engagement or average satisfaction at the expense of access or control.

## Classification

| Label | Working rule | What it does not establish |
|---|---|---|
| Deceptive or coercive mechanism | Evidence indicates a feature or practice misleads, pressures or obstructs an informed, freely exercised decision. | A catalogue match alone does not establish this finding, intention or illegality. |
| Exclusionary practice | A barrier creates unequal access, participation, effort or outcomes in a stated context. | It need not be intentional or deceptive; do not infer a person's diagnosis. |
| Accessibility requirement failure | An observed result fails an identified applicable requirement, assessed within its scope. | A single test does not establish complete WCAG or legal non-conformance. |
| Usability problem | A task is unnecessarily difficult; deception or unequal effect is not established. | Difficulty alone is not proof of manipulation. |
| Legitimate safeguard or necessary complexity | A documented security, legal or operational objective may justify a step; necessity, proportionality and accessible alternatives are still assessed. | A stated rationale does not automatically justify a barrier. |
| Suspected or unresolved | A signal requires investigation; evidence is missing, conflicting or insufficient. | Unknown is not pass, fail, intent or absence of harm. |

Apply multiple labels only with separate rationale and evidence. Record **category**, **evidence status**, **severity**, **confidence** and **legal review** separately. A misleading consequence can be evidenced without proving intent. Do not allege a person's or organisation's motive from an interface. Report counterevidence and reasonable alternatives.

## Related organisational outcomes

The following are candidate [Inclusive Digital Service Outcome Dataset](https://github.com/Double-FW/Inclusive_and_Effective_Design/blob/b3b3b89ba85d191b66158d8220a4dfad76b5a67d/Inclusive_Digital_Service_Outcome_Dataset.md) identifiers. Retrieve the complete source record and select applicability for the actual task. They are Double FW organisational outcomes, not EAA clauses or WCAG criteria. For consolidated design guidance, review [Design Thinking: service outcomes (IDSO)](https://github.com/Double-FW/Design_Thinking/blob/main/outcomes-and-evidence/outcome-framework/service-outcomes.md), draft for review; the pinned source remains the evidence reference and canonical IDSO v1.0 record.

| Question | Source outcomes to consider |
|---|---|
| Can the person perceive and understand the choice? | IDSO-01, IDSO-02, IDSO-05 |
| Can they operate the route and obtain support? | IDSO-03, IDSO-06, IDSO-08 |
| Can they complete, recover and manage time or effort? | IDSO-09, IDSO-10, IDSO-11 |
| Are autonomy, privacy and service outcomes maintained? | IDSO-12, IDSO-13, IDSO-14, IDSO-15 |
| What do people say about confidence, dignity, satisfaction and participation? | IDSO-16, IDSO-17, IDSO-18, IDSO-19 |

A mapped outcome is not an observed result. Record accessible methods, scope, contrary evidence and unknowns before deciding whether an outcome is met.

## How harm can accumulate

A cue can obscure a choice; a technical barrier can make its alternative harder to reach; support may require another channel; repeated attempts may cost time, money, privacy or confidence. Record each step and its contribution before inferring a mechanism. A single completed task can still conceal unwanted acceptance, third-party help, unnecessary disclosure or abandonment on another route.

## Evaluation sequence

1. **Scope:** name the task, relevant population, service and version, decision owner, supported channels, applicable baseline, constraints and incentives. Establish what is unknown.
2. **Map the journey:** include start, choices, consequences, consent, refusal, changes, recovery, handoffs and later outcomes. Identify equivalent alternatives, necessary safeguards and any inaccessible point.
3. **Inspect:** record exact wording, control state, ordering, effort, timing and actual outcome. Use catalogue IDs as leads, then select relevant requirement-level tests from the canonical QA source.
4. **Fix known severe barriers before participant exposure**, while involving affected people in problem framing and co-design. Select a proportionate accessible protocol, consent, sample and support plan.
5. **Observe:** collect technical, operational, participant and task evidence with method, scope and limits. Include people unable to start, abandoners and participant-chosen help where ethically recruited.
6. **Triangulate:** compare accept, refuse, cancel and recover paths. Seek alternative explanations, contradictory evidence and missing groups. Do not assume symmetry where different legitimate safeguards are justified.
7. **Decide and act:** describe potential harm, severity and confidence separately. Assign human owners for legal and release decisions; address shared causes and supplier handoffs.
8. **Retest and monitor:** verify the same scenarios and supported configurations, including formerly blocked paths and later outcomes. Record residual risk and revisit following substantive changes.

## Evidence rules

Keep direct observation, participant report, measurement, inference, pattern classification, legal assessment, proposed action and decision as distinct records. A generated response or completed template is not evidence that testing occurred. High satisfaction does not cancel a barrier; low satisfaction alone does not establish deception. A non-significant group difference is not evidence of equality. An automated pass does not establish conformance, choice, trust or satisfaction. Retain scope, build, method, timestamp, evidence reference, limitations, confidence and owner.

## Worked route

For a cancellation flow, capture the entry point, terms, step sequence, actual cancellation status and any support fallback. Run applicable technical checks. Ask consenting participants to find the route and explain what they think happens, including if they stop. Compare with sign-up only after documenting legitimate security or contractual differences. If evidence shows a route is unavailable without voice, record an exclusionary barrier; investigate whether a separate obstruction mechanism is supported. See [synthetic example](../examples/obstructed-cancellation.json).
