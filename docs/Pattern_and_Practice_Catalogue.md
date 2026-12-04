---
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

These entries are investigation leads. Each mechanism requires contextual evidence; none proves a particular implementation is deceptive, unlawful or intentional. Source-grounded entries point to an institution describing a related mechanism, not an endorsement of every local operational detail. Local synthesis is explicitly provisional. Functional lenses are hypotheses to investigate, not presumed identities. Use the [framework](Framework.md), [research](Research_and_Measurement.md), [tests](Testing_and_Automation.md) and [source register](../sources/Source_Register.md).

For risks, safer alternatives and practical checks for each Cosmos design pattern, including transient toast messages, use the [Cosmos pattern map](Cosmos_Pattern_Risks_Alternatives_and_Checks.md).

## DP-001: Concealed costs or conditions

**Definition and mechanism:** Material charges or conditions are delayed, obscured or hard to associate with a decision.  
**Decision and scope:** purchase, subscription or renewal; Potential interface or organisational practice; applicability depends on the observed task and context.  
**Source status:** source_grounded_mechanism ([SRC-11](../sources/Source_Register.md)); do not infer intent or legal breach.

- **Observable indicators:** Inspect advertised and final prices, mandatory fees and conditions at each step.
- **Legitimate lookalike:** A necessary tax is calculated later from unavailable location data and explained when known.
- **Evidence that weakens the hypothesis:** Fee or condition was visible, understandable and available before commitment across relevant modes.
- **Accessibility interaction:** late fees or dense text may be missed with magnification, screen readers or limited working memory. Investigate applicable access methods and overlapping functional contexts with consent.
- **Functional lenses to investigate:** (a) without vision, (b) limited vision, (j) cognition. These are possible contexts, not inferred identities or legal applicability.
- **Possible harm:** Unexpected costs or conditions can cause financial loss or an unwanted commitment.
- **Investigation:** Compare advertised, intermediate and final costs, conditions and payment outcomes across relevant routes and modes; check when each charge became knowable.
- **Accessible alternative:** Show the total price, recurring charges and material conditions before commitment; explain unavoidable costs as soon as they can be calculated.
- **Requirements relationship:** No direct legal or WCAG mapping is established by this entry. Verify the actual provision and context separately.

## DP-002: Misleading hierarchy or wording

**Definition and mechanism:** Presentation or wording may imply a choice, benefit or consequence that does not match the actual result.  
**Decision and scope:** consent, purchase or account settings; Potential interface or organisational practice; applicability depends on the observed task and context.  
**Source status:** source_grounded_mechanism ([SRC-11](../sources/Source_Register.md)); do not infer intent or legal breach.

- **Observable indicators:** Compare visible, programmatic and actual outcomes; inspect labels and emphasis.
- **Legitimate lookalike:** An unambiguous safety warning highlights a genuinely time-critical risk.
- **Evidence that weakens the hypothesis:** Independent review and task evidence show options and consequences are clear and equivalent in the tested context.
- **Accessibility interaction:** visual and auditory emphasis or reading order may differ across modes. Investigate applicable access methods and overlapping functional contexts with consent.
- **Functional lenses to investigate:** (a) without vision, (b) limited vision, (c) without colour, (j) cognition. These are possible contexts, not inferred identities or legal applicability.
- **Possible harm:** A person may select an outcome they did not intend or misunderstand the available alternatives.
- **Investigation:** Compare each visible and accessible label, emphasis and reading order with the actual outcome; ask participants what they expect each choice to do.
- **Accessible alternative:** Use consequence-based labels and present the meaningful choices and conditions clearly across supported modes.
- **Requirements relationship:** No direct legal or WCAG mapping is established by this entry. Verify the actual provision and context separately.

## DP-003: Obstructed refusal or cancellation

**Definition and mechanism:** An alternative or cancellation route is hidden, interrupted or made unnecessarily difficult.  
**Decision and scope:** refusal, withdrawal or subscription exit; Potential interface or organisational practice; applicability depends on the observed task and context.  
**Source status:** source_grounded_mechanism ([SRC-11](../sources/Source_Register.md)); do not infer intent or legal breach.

- **Observable indicators:** Compare access points, required steps, handoffs and successful final state.
- **Legitimate lookalike:** A proportionate verification step protects the account and is accessible through alternative methods.
- **Evidence that weakens the hypothesis:** Comparable routes, necessary safeguards and successful cancellation are demonstrated across supported channels.
- **Accessibility interaction:** a voice-only or keyboard-inaccessible exit may compound extra steps. Investigate applicable access methods and overlapping functional contexts with consent.
- **Functional lenses to investigate:** (a) without vision, (f) without vocal capability, (g) limited manipulation or strength, (j) cognition. These are possible contexts, not inferred identities or legal applicability.
- **Possible harm:** A person may remain enrolled, incur further charges or be unable to withdraw independently.
- **Investigation:** Trace refusal, cancellation and withdrawal from realistic entry points through confirmation, failure and support; compare necessary safeguards with the acceptance route.
- **Accessible alternative:** Provide a findable, operable route to decline or cancel, explain any necessary verification and make the confirmed or pending result available to revisit.
- **Requirements relationship:** No direct legal or WCAG mapping is established by this entry. Verify the actual provision and context separately.

## DP-004: Unequal effort between choices

**Definition and mechanism:** One legitimate option requires more effort or friction without an adequate reason.  
**Decision and scope:** accept versus decline, change or close; Potential interface or organisational practice; applicability depends on the observed task and context.  
**Source status:** provisional_local_synthesis ([SRC-01](../sources/Source_Register.md)); do not infer intent or legal breach.

- **Observable indicators:** Count steps, retries, elapsed time and support requirements for each option.
- **Legitimate lookalike:** A risk-sensitive action needs a proportionate confirmation with an accessible alternative.
- **Evidence that weakens the hypothesis:** A verified risk explains material differences and all routes remain usable and understandable.
- **Accessibility interaction:** fatigue, speech, motor, cognitive or visual needs may increase the disparity. Investigate applicable access methods and overlapping functional contexts with consent.
- **Functional lenses to investigate:** (g) limited manipulation or strength, (h) limited reach, (j) cognition. These are possible contexts, not inferred identities or legal applicability.
- **Possible harm:** Extra effort, delays or dependence can make a legitimate choice impractical.
- **Investigation:** Record steps, elapsed time, retries, handoffs and assistance for each choice, including unfinished attempts; investigate the purpose of any differences.
- **Accessible alternative:** Remove avoidable steps and provide usable routes for each choice; explain and make proportionate any additional safeguard.
- **Requirements relationship:** No direct legal or WCAG mapping is established by this entry. Verify the actual provision and context separately.

## DP-005: Forced disclosure or registration

**Definition and mechanism:** An action is made conditional on data or an account whose necessity is unclear.  
**Decision and scope:** checkout, complaint or support; Potential interface or organisational practice; applicability depends on the observed task and context.  
**Source status:** source_grounded_mechanism ([SRC-11](../sources/Source_Register.md)); do not infer intent or legal breach.

- **Observable indicators:** Record required fields, explanations, guest routes and service consequences.
- **Legitimate lookalike:** A limited identity check is necessary for a sensitive account action and has accessible alternatives.
- **Evidence that weakens the hypothesis:** The information is necessary, minimised, explained and an appropriate alternative is available.
- **Accessibility interaction:** personal access information may be unnecessarily exposed to staff or third parties. Investigate applicable access methods and overlapping functional contexts with consent.
- **Functional lenses to investigate:** (f) without vocal capability, (j) cognition, (k) privacy. These are possible contexts, not inferred identities or legal applicability.
- **Possible harm:** A person may disclose unnecessary information or abandon a service they need.
- **Investigation:** List required information, account demands, explanations and consequences; verify necessity with the service owner and test any guest or alternative route.
- **Accessible alternative:** Request only information needed for the task, explain why it is needed and offer a suitable route without registration where feasible.
- **Requirements relationship:** No direct legal or WCAG mapping is established by this entry. Verify the actual provision and context separately.

## DP-006: Repeated pressure or interruption

**Definition and mechanism:** Requests recur after a person has declined or interrupt another task.  
**Decision and scope:** consent, offers or retention; Potential interface or organisational practice; applicability depends on the observed task and context.  
**Source status:** provisional_local_synthesis ([SRC-01](../sources/Source_Register.md)); do not infer intent or legal breach.

- **Observable indicators:** Record frequency, prior choices, timings and the effect of dismissal.
- **Legitimate lookalike:** A safety-critical notice reappears because a real unresolved risk remains.
- **Evidence that weakens the hypothesis:** The notice is infrequent, respects the earlier choice and serves a documented proportionate purpose.
- **Accessibility interaction:** interruptions and re-reading can add cognitive, screen reader or motor effort. Investigate applicable access methods and overlapping functional contexts with consent.
- **Functional lenses to investigate:** (a) without vision, (g) limited manipulation or strength, (j) cognition. These are possible contexts, not inferred identities or legal applicability.
- **Possible harm:** Repeated prompts can disrupt a task, increase effort or pressure someone to accept an unwanted choice.
- **Investigation:** Record prior choices, prompts, timing, dismissal and the effect on the current task across visits; check whether a renewed request has a documented purpose.
- **Accessible alternative:** Respect an applicable refusal, reduce non-essential interruptions and explain a genuine reason for any later request.
- **Requirements relationship:** No direct legal or WCAG mapping is established by this entry. Verify the actual provision and context separately.

## DP-007: False or unsupported urgency

**Definition and mechanism:** A time or scarcity claim is unsupported, inaccurate or materially misleading.  
**Decision and scope:** offer or commitment; Potential interface or organisational practice; applicability depends on the observed task and context.  
**Source status:** source_grounded_mechanism ([SRC-11](../sources/Source_Register.md)); do not infer intent or legal breach.

- **Observable indicators:** Compare displayed claim, actual availability and behaviour after expiry.
- **Legitimate lookalike:** A genuinely expiring inventory hold is accurately described with a usable recovery path.
- **Evidence that weakens the hypothesis:** The deadline reflects an independently verified constraint and does not conceal relevant conditions.
- **Accessibility interaction:** time limits and dynamic counters may be difficult to perceive, extend or interpret. Investigate applicable access methods and overlapping functional contexts with consent.
- **Functional lenses to investigate:** (a) without vision, (b) limited vision, (j) cognition. These are possible contexts, not inferred identities or legal applicability.
- **Possible harm:** A misleading or inaccessible deadline can prevent informed comparison or cause an unwanted purchase.
- **Investigation:** Compare deadline or scarcity statements with authorised records, repeat visits and the outcome after expiry; inspect accessible timing and recovery.
- **Accessible alternative:** State the actual deadline or availability and relevant conditions; provide accessible time controls and recovery where applicable.
- **Requirements relationship:** No direct legal or WCAG mapping is established by this entry. Verify the actual provision and context separately.

## DP-008: Unwanted or misleading defaults

**Definition and mechanism:** A default selects a consequential option without a clear and meaningful choice.  
**Decision and scope:** subscriptions, add-ons or data sharing; Potential interface or organisational practice; applicability depends on the observed task and context.  
**Source status:** source_grounded_mechanism ([SRC-11](../sources/Source_Register.md)); do not infer intent or legal breach.

- **Observable indicators:** Capture initial state, change path and final transaction or setting.
- **Legitimate lookalike:** A reversible language or display default preserves access and does not grant unnecessary permissions.
- **Evidence that weakens the hypothesis:** The selected default is necessary, transparent and can be changed before a consequential decision.
- **Accessibility interaction:** selected state may be hidden or unavailable to assistive technology. Investigate applicable access methods and overlapping functional contexts with consent.
- **Functional lenses to investigate:** (a) without vision, (b) limited vision, (j) cognition, (k) privacy. These are possible contexts, not inferred identities or legal applicability.
- **Possible harm:** An unwanted charge, subscription or disclosure may occur without a person recognising the selection.
- **Investigation:** Inspect initial selections, labels, accessible states, changes and the final setting or transaction; check why the default exists.
- **Accessible alternative:** Make consequential choices explicit and understandable, keep optional additions unselected where appropriate, and allow changes before commitment.
- **Requirements relationship:** No direct legal or WCAG mapping is established by this entry. Verify the actual provision and context separately.

## DP-009: Interference with consent or control

**Definition and mechanism:** Privacy choices are unclear, difficult to refuse or later change, or do not match actual processing.  
**Decision and scope:** collection, sharing or preference changes; Potential interface or organisational practice; applicability depends on the observed task and context.  
**Source status:** source_grounded_mechanism ([SRC-11](../sources/Source_Register.md)); do not infer intent or legal breach.

- **Observable indicators:** Inspect options, withdrawal, stored settings and observed processing under approved access.
- **Legitimate lookalike:** An essential service setting is accurately explained and genuinely needed for the requested function.
- **Evidence that weakens the hypothesis:** A verified configuration honours clear choices and an accessible withdrawal path exists.
- **Accessibility interaction:** complex interfaces or visual-only status can prevent understanding and control. Investigate applicable access methods and overlapping functional contexts with consent.
- **Functional lenses to investigate:** (a) without vision, (c) without colour, (j) cognition, (k) privacy. These are possible contexts, not inferred identities or legal applicability.
- **Possible harm:** A person may lose control over data use or believe a preference was applied when it was not.
- **Investigation:** With authorised access, compare presented choices and changes with saved preferences and actual processing; investigate refusal and withdrawal across modes.
- **Accessible alternative:** Present understandable privacy choices and a usable way to refuse or change them; ensure the service applies the recorded choice.
- **Requirements relationship:** No direct legal or WCAG mapping is established by this entry. Verify the actual provision and context separately.

## DP-010: Restricted support or repeated evidence demands

**Definition and mechanism:** Support is limited to inaccessible channels or requires repeated, disproportionate information.  
**Decision and scope:** assistance, complaint or identity verification; Potential interface or organisational practice; applicability depends on the observed task and context.  
**Source status:** provisional_local_synthesis ([SRC-04](../sources/Source_Register.md)); do not infer intent or legal breach.

- **Observable indicators:** Trace all channels, verify requested evidence, handoffs and alternative routes.
- **Legitimate lookalike:** A necessary, proportionate security check offers accessible methods and a human escalation.
- **Evidence that weakens the hypothesis:** Equivalent accessible channels exist and documented information requests are necessary and reused safely.
- **Accessibility interaction:** voice-only routes and repeated disclosures may block customers with differing needs. Investigate applicable access methods and overlapping functional contexts with consent.
- **Functional lenses to investigate:** (d) without hearing, (e) limited hearing, (f) without vocal capability, (j) cognition, (k) privacy. These are possible contexts, not inferred identities or legal applicability.
- **Possible harm:** A person may be unable to obtain help or be required to disclose private information repeatedly.
- **Investigation:** Trace available support channels, information requests, repeat contacts and escalation with an authorised synthetic case; assess necessity and accessibility.
- **Accessible alternative:** Provide usable support channels and a named escalation route; explain necessary requests and safely reuse permitted information to avoid needless repetition.
- **Requirements relationship:** No direct legal or WCAG mapping is established by this entry. Verify the actual provision and context separately.

## DP-011: Responsibility lost across handoffs

**Definition and mechanism:** Different teams or suppliers redirect a person without resolving ownership or preserving permitted context.  
**Decision and scope:** complaints, payment, provider return or internal work; Potential interface or organisational practice; applicability depends on the observed task and context.  
**Source status:** provisional_local_synthesis ([SRC-06](../sources/Source_Register.md)); do not infer intent or legal breach.

- **Observable indicators:** Trace a synthetic case across organisations, timestamps, outcomes and owners.
- **Legitimate lookalike:** A genuinely separate specialist review has a named owner and warm handoff.
- **Evidence that weakens the hypothesis:** Records show a usable handoff, clear accountability and no unnecessary repetition.
- **Accessibility interaction:** context, AT settings and communication needs may be lost between channels. Investigate applicable access methods and overlapping functional contexts with consent.
- **Functional lenses to investigate:** (f) without vocal capability, (g) limited manipulation or strength, (j) cognition, (k) privacy. These are possible contexts, not inferred identities or legal applicability.
- **Possible harm:** Repeated explanations and unresolved ownership can delay support and increase effort or disclosure.
- **Investigation:** Trace an authorised case through each team or supplier, recording ownership, waiting, context transferred and recovery after a failed handoff.
- **Accessible alternative:** Assign an accountable owner for each handoff, preserve only permitted context and provide a clear route for recovery and escalation.
- **Requirements relationship:** No direct legal or WCAG mapping is established by this entry. Verify the actual provision and context separately.

## DP-012: AI choice framing or unverified authority

**Definition and mechanism:** An AI interface presents recommendations, defaults or capability claims that can distort a decision.  
**Decision and scope:** recommendation, agent action or escalation; Potential interface or organisational practice; applicability depends on the observed task and context.  
**Source status:** provisional_local_synthesis ([SRC-08](../sources/Source_Register.md)); do not infer intent or legal breach.

- **Observable indicators:** Compare claimed and actual capability, explainable options, consent and human alternatives.
- **Legitimate lookalike:** A clearly labelled suggestion is reviewable, reversible and does not act without authorisation.
- **Evidence that weakens the hypothesis:** The system accurately discloses uncertainty and supports an effective independent or chosen-assisted route.
- **Accessibility interaction:** generated wording, undisclosed action or unavailable modalities may undermine choice. Investigate applicable access methods and overlapping functional contexts with consent.
- **Functional lenses to investigate:** (a) without vision, (b) limited vision, (d) without hearing, (f) without vocal capability, (j) cognition, (k) privacy. These are possible contexts, not inferred identities or legal applicability.
- **Possible harm:** A person may rely on an unsupported recommendation or experience an unauthorised or unwanted outcome.
- **Investigation:** Compare system claims, recommendations and proposed actions with verifiable capability and outcomes; inspect disclosures, uncertainty, review and human alternatives.
- **Accessible alternative:** Identify automated assistance, communicate material limitations and uncertainty, and offer review, correction and appropriate human support before consequential actions.
- **Requirements relationship:** No direct legal or WCAG mapping is established by this entry. Verify the actual provision and context separately.

## DP-013: Procurement or policy creates an inaccessible route

**Definition and mechanism:** A purchasing or operating decision creates or maintains an inaccessible service route without a verified and usable alternative.  
**Decision and scope:** supplier selection, support access or workplace tools; Potential interface or organisational practice; applicability depends on the observed task and context.  
**Source status:** provisional_local_synthesis ([SRC-06](../sources/Source_Register.md)); do not infer intent or legal breach.

- **Observable indicators:** Review requirements, supplier evidence, procurement decisions, available routes and accountable ownership.
- **Legitimate lookalike:** A documented urgent purchase includes an independently assessed accessible interim route and tracked correction.
- **Evidence that weakens the hypothesis:** The product and equivalent alternatives are verified for the applicable users, contexts and supported tasks.
- **Accessibility interaction:** inaccessible tools or support may compound effort across employee and customer journeys. Investigate applicable access methods and overlapping functional contexts with consent.
- **Functional lenses to investigate:** (a) without vision, (b) limited vision, (f) without vocal capability, (g) limited manipulation or strength, (j) cognition, (k) privacy. These are possible contexts, not inferred identities or legal applicability.
- **Possible harm:** An inaccessible purchasing or policy decision can block access and compound effort across a service or workplace.
- **Investigation:** Review procurement requirements, supplier evidence, decisions, supported tasks and actual alternatives; trace how an inaccessible choice affects a complete journey.
- **Accessible alternative:** Include applicable accessibility requirements and evidence in procurement, verify representative tasks and fund a usable interim route with an accountable correction owner.
- **Requirements relationship:** No direct legal or WCAG mapping is established by this entry. Verify the actual provision and context separately.
