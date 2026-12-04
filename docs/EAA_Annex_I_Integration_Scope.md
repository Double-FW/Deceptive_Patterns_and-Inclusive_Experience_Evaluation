---
title: "EAA Annex I integration scope"
version: "1.0.0-draft"
author: "Double FW Ltd"
date: "2026-12-04"
language: "en-GB"
repository: "Double-FW/Deceptive_Patterns_and-Inclusive_Experience_Evaluation"
artifact_type: "legal_scope_guidance"
use_case: "identify legal applicability questions for agent integrations"
license: "MIT"
status: "draft_for_owner_review"
---

# EAA Annex I integration scope

This is a planning aid, not a legal or conformance decision. An MCP server, RAG server or prompt pipeline is not automatically a covered product or service because of its technical name. Identify the actual end-to-end offering, economic operator, market, users, product and service category, supply chain, applicable national implementation, dates and exceptions. A legal owner decides applicability; record an unanswered decision as unknown. The [original official Directive text](https://eur-lex.europa.eu/eli/dir/2019/882/oj) and [official publication PDF, Annex I](https://accessibilite-produits-services.public.lu/dam-assets/lgislation/celex-32019l0882-en-txt-1.pdf#page=31) were inspected on 4 December 2026; verify the current consolidated text and national law. This is a paraphrase, not a quotation.

**States:** potentially in scope means assess the stated scenario; needs a legal decision means available facts are insufficient; out of scope is a decision only for an expressly described deployment and must be made by the legal owner, never inferred from a server label. Examples of evidence below support early planning and do not establish compliance. Each row names a role to involve; the organisation must designate actual accountable people.

## MCP server

Tool access, agent or host interfaces and underlying service may form part of a covered offering.

| Annex I section | Planning status and reason | Evidence to capture early | Role to involve |
|---|---|---|---|
| I: Covered products: information, interface, functionality and support | Needs a legal decision: determine whether the deployment belongs to a covered product and the section applies. | product and service architecture, supported user interfaces, accessible instructions and test evidence; record version and unresolved gaps. | product owner |
| II: Covered product packaging and installation or maintenance instructions, subject to the stated self-service-terminal exception | Needs a legal decision: determine whether the deployment belongs to a covered product and the section applies. | distribution form, packaging applicability decision and installation instructions; record version and unresolved gaps. | product owner |
| III: General requirements for covered services, including service information, websites and mobile applications | Potentially in scope if the deployment forms part of a service covered by Article 2(2); otherwise legal decision needed. | service category, user journeys, interface and accessibility test coverage; record version and unresolved gaps. | service owner |
| IV: Additional requirements for specific covered services | Potentially in scope if the deployment forms part of a service covered by Article 2(2); otherwise legal decision needed. | service category, functionality, sector-specific requirements and evidence; record version and unresolved gaps. | service owner |
| V: Answering 112 emergency communications by the appropriate public safety answering point | Needs a legal decision: investigate only if used in the relevant 112 answering arrangement. | whether the deployment is part of 112 answering, responsible organisation and communication modes; record version and unresolved gaps. | emergency-service owner |
| VI: Features or functions and other Union acts under Article 24(2) | Needs a legal decision: assess the other Union act, relevant feature and Article 24 conditions. | other applicable Union act, assessed features and source-specific evidence; record version and unresolved gaps. | legal owner |
| VII: Functional performance criteria subject to their conditions and relationship to Sections I–VI | Potentially in scope when its functional-criteria conditions apply; identify functions and applicable requirements. | unaddressed functions, applicable functional criteria, evidence and any proposed alternative assessment; record version and unresolved gaps. | accessibility owner |

## RAG server

Retrieval and generated information may support an interface or a covered service; the service boundary needs examination.

| Annex I section | Planning status and reason | Evidence to capture early | Role to involve |
|---|---|---|---|
| I: Covered products: information, interface, functionality and support | Needs a legal decision: determine whether the deployment belongs to a covered product and the section applies. | product and service architecture, supported user interfaces, accessible instructions and test evidence; record version and unresolved gaps. | product owner |
| II: Covered product packaging and installation or maintenance instructions, subject to the stated self-service-terminal exception | Needs a legal decision: determine whether the deployment belongs to a covered product and the section applies. | distribution form, packaging applicability decision and installation instructions; record version and unresolved gaps. | product owner |
| III: General requirements for covered services, including service information, websites and mobile applications | Potentially in scope if the deployment forms part of a service covered by Article 2(2); otherwise legal decision needed. | service category, user journeys, interface and accessibility test coverage; record version and unresolved gaps. | service owner |
| IV: Additional requirements for specific covered services | Potentially in scope if the deployment forms part of a service covered by Article 2(2); otherwise legal decision needed. | service category, functionality, sector-specific requirements and evidence; record version and unresolved gaps. | service owner |
| V: Answering 112 emergency communications by the appropriate public safety answering point | Needs a legal decision: investigate only if used in the relevant 112 answering arrangement. | whether the deployment is part of 112 answering, responsible organisation and communication modes; record version and unresolved gaps. | emergency-service owner |
| VI: Features or functions and other Union acts under Article 24(2) | Needs a legal decision: assess the other Union act, relevant feature and Article 24 conditions. | other applicable Union act, assessed features and source-specific evidence; record version and unresolved gaps. | legal owner |
| VII: Functional performance criteria subject to their conditions and relationship to Sections I–VI | Potentially in scope when its functional-criteria conditions apply; identify functions and applicable requirements. | unaddressed functions, applicable functional criteria, evidence and any proposed alternative assessment; record version and unresolved gaps. | accessibility owner |

## Prompt pipeline

Templates, orchestration and outputs may affect an interface or covered service; a development artefact alone does not settle scope.

| Annex I section | Planning status and reason | Evidence to capture early | Role to involve |
|---|---|---|---|
| I: Covered products: information, interface, functionality and support | Needs a legal decision: determine whether the deployment belongs to a covered product and the section applies. | product and service architecture, supported user interfaces, accessible instructions and test evidence; record version and unresolved gaps. | product owner |
| II: Covered product packaging and installation or maintenance instructions, subject to the stated self-service-terminal exception | Needs a legal decision: determine whether the deployment belongs to a covered product and the section applies. | distribution form, packaging applicability decision and installation instructions; record version and unresolved gaps. | product owner |
| III: General requirements for covered services, including service information, websites and mobile applications | Potentially in scope if the deployment forms part of a service covered by Article 2(2); otherwise legal decision needed. | service category, user journeys, interface and accessibility test coverage; record version and unresolved gaps. | service owner |
| IV: Additional requirements for specific covered services | Potentially in scope if the deployment forms part of a service covered by Article 2(2); otherwise legal decision needed. | service category, functionality, sector-specific requirements and evidence; record version and unresolved gaps. | service owner |
| V: Answering 112 emergency communications by the appropriate public safety answering point | Needs a legal decision: investigate only if used in the relevant 112 answering arrangement. | whether the deployment is part of 112 answering, responsible organisation and communication modes; record version and unresolved gaps. | emergency-service owner |
| VI: Features or functions and other Union acts under Article 24(2) | Needs a legal decision: assess the other Union act, relevant feature and Article 24 conditions. | other applicable Union act, assessed features and source-specific evidence; record version and unresolved gaps. | legal owner |
| VII: Functional performance criteria subject to their conditions and relationship to Sections I–VI | Potentially in scope when its functional-criteria conditions apply; identify functions and applicable requirements. | unaddressed functions, applicable functional criteria, evidence and any proposed alternative assessment; record version and unresolved gaps. | accessibility owner |

## Evidence and escalation

Record the decision question, scope, source revision, architecture, affected user journey, accessibility tests and gaps, supplier evidence, owner and decision date. Distinguish early evidence from an assessment result and from a legally authorised conformance claim. If the integration offers no user interface, examine host interfaces, support and outcomes as well as the backend. Do not treat Section VII as a general replacement for specific applicable requirements; the Directive sets conditions for alternative use.
