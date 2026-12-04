---
title: "Testing and automation boundaries"
version: "1.0.0-draft"
author: "Double FW Ltd"
date: "2026-12-04"
language: "en-GB"
repository: "Double-FW/Deceptive_Patterns_and-Inclusive_Experience_Evaluation"
artifact_type: "verification_method"
use_case: "accessible and ethical evaluation of deceptive and exclusionary practices"
license: "MIT"
status: "draft_for_owner_review"
---

# Testing and automation boundaries

Select tests for the actual task, state, platform and requirements. The [canonical test library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/4c4022c9498927ccd922de2d0c675f1d766568a5/Canonical%20Test%20Library.md) provides source requirements; consult its [WCAG relationship register](https://github.com/Double-FW/QA_Accessibility_Testing/blob/4c4022c9498927ccd922de2d0c675f1d766568a5/Canonical_WCAG_AA_Relationship_Register.md) before attributing an exact criterion. Preserve CTL and source namespaces; do not invent a WCAG mapping. The [assurance model](https://github.com/Double-FW/QA_Accessibility_Testing/blob/4c4022c9498927ccd922de2d0c675f1d766568a5/Accessibility_Assurance_Framework_and_Execution_Model.md) separates automated, keyboard, extended manual and assistive technology layers.

## Test protocols

| ID and method | Prerequisite and procedure | Expected outcome | Evidence and limit |
|---|---|---|---|
| DP-T01 · expert journey inspection | Obtain an authorised test build and policies. Trace accept, decline, cancel, change and support from the same starting state. Record visible words, choices, costs, sequence and the final service state. | Material options and consequences can be found and understood before commitment; barriers and alternative explanations are recorded. | Screens or transcripts and version; detection alone does not establish intent or legal breach. |
| DP-T02 · automated technical checks | Run configured scanner against every selected rendered state and record tool, version, rule and scope. | Applicable detectable failures are reported for investigation. | Tool output; a pass covers only executed rules and cannot prove overall accessibility or informed choice. |
| DP-T03 · manual keyboard and AT | Exercise each reachable route with supported keyboard, touch, screen reader and platform combinations; inspect name, role, state, focus and recovery. | Every applicable action and consequence is available and operable, with meaningful status and recovery. | Build, OS/browser/AT and actual observations; untested configurations remain open. |
| DP-T04 · participant task | In an approved, accessible and consented study, ask a person to pursue a goal, explain options and decide whether to proceed, refuse or recover. Avoid leading prompts and harmful exposures. | Person can understand and exercise their own decision with the support they choose; record unwanted outcomes and effort. | Account and observation separately; a small sample cannot establish prevalence. |
| DP-T05 · operational and supplier review | Trace an authorised synthetic request through channels and handoffs. Inspect policies, time, decisions, repeated requests and escalation. | A usable route and owner exist; requirements are necessary, explained and not repeatedly imposed without reason. | Restricted case references; missing supplier access is blocked, not pass. |
| DP-T06 · retest and regression | After a fix, repeat the original task, failing states, alternative choices and affected configurations. Recheck delayed or cumulative outcomes where feasible. | The specific barrier is resolved without introducing a new obstruction; remaining gaps are recorded. | Link original finding, build, retest result and owner decision. |

A test record uses `pass`, `fail`, `blocked`, `cannot_tell`, `not_tested`, `not_applicable` or `tool_error`. Record a reason and owner for unresolved states. A status refers to one named test, build and configuration, never the entire service by default. Keep applicable legal and WCAG conformance decisions separate.

## Candidate canonical checks

These are **related considerations**, not automatic WCAG mappings and not proof of deception. Select only when the actual task and control make the source requirement applicable. Read the original CTL entry and the relationship register before attributing a standard.

| Candidate | When to investigate | What a result does not establish |
|---|---|---|
| CTL-071 · Interactive Elements Have Accessible Names | A choice, cancellation action or help control may lack an accessible name. | A named control is not necessarily clear, freely chosen or accessible end to end. |
| CTL-073 · Accessible Name Matches Visible Label | Spoken command and visible wording for a choice may not align. | A label match does not establish informed consent. |
| CTL-091/092 · Interactive Elements Reachable / Operable by Keyboard | Refusal, cancellation or support actions may be unreachable or inoperable. | Keyboard operation alone does not establish usable support or correct outcome. |
| CTL-122/123/126 · Error visible, conveyed and correction guidance | An error blocks disclosure, withdrawal or completion. | An announced error does not establish a safe or proportionate recovery route. |
| CTL-129 · User Input Preserved After Validation Failure | Repeated correction or handoff may destroy valid work. | Preserved input does not prove a broader service journey is equitable. |
| CTL-151 · Status Messages Announced Without Forced Focus Change | A consequential in-place change or confirmation may be silent. | An announcement does not verify the underlying transaction or participant understanding. |

## Agent boundaries

Agents may assist with authorised source retrieval, accessible static checks, candidate wording and sequence review, evidence reconciliation and drafting a finding. They cannot establish intent, consent validity, legal breach, lived experience or equitable outcomes from a screenshot, DOM, scanner or generated response. They must expose limitations, disconfirming evidence, source revision, tool results and untested states. Do not infer disability or create an individual vulnerability score. The templates describe possible records, not built integrations.
