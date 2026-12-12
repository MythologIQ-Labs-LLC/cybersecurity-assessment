![MythologIQ Labs Cybersecurity Assessment: evidence-driven discovery, assurance and resilience](assets/banner.png)

# Cybersecurity Assessment

Security teams need to know what matters, which protections are supported by evidence, and where uncertainty remains. Inventories, reports and green dashboards alone cannot answer those questions.

**Cybersecurity Assessment** is an open-source collection of eight independently usable AI-assisted assessment skills. Each provides a structured way to review authorized evidence, document gaps and identify the next question an accountable owner should answer.

> [!IMPORTANT]
> **A starting point for the cybersecurity conversation, not its conclusion.** These skills help people use AI to initiate or continue a security investigation, build awareness, surface evidence gaps and ask better questions. They are deliberately bounded, not an exhaustive assessment methodology. Even using all eight skills does not guarantee coverage of every relevant threat, asset, dependency, control, investigation step or organizational risk. An AI-generated result is a contribution to the conversation, not a definitive security judgment.

Start with the skill that matches your immediate decision. Read its instructions, use an appropriate host with approved access, and retain the evidence behind every finding. Involve accountable owners and qualified security professionals to challenge the results, broaden the inquiry where needed and determine appropriate next steps.

[![License: MIT](https://img.shields.io/badge/license-MIT-176e76)](https://github.com/MythologIQ-Labs-LLC/cybersecurity-assessment/blob/main/LICENSE)
[![Skills: 8 at v1.0.0](https://img.shields.io/badge/8%20skills-v1.0.0-176e76)](https://github.com/Knapp-Kevin/skillz/releases/tag/authored-38a37861b6c07434d69431b831023cd03216eadb)
[![Qualification: static reference](https://img.shields.io/badge/qualification-static%20reference-344b64)](https://github.com/Knapp-Kevin/skillz/issues/1066)

## What you can take away

Use the collection to turn an open-ended security concern into a more focused, evidence-informed discussion. It is intended for security and IT practitioners, engineering teams, risk and business owners, and others working with authorized evidence.

| Your situation | A useful starting result |
| --- | --- |
| Unsure which systems matter most | A scoped inventory of critical services, dependencies and unresolved ownership questions. |
| Reviewing recovery, protection or exposure claims | An evidence-linked record of supported claims, gaps and questions requiring validation. |
| Preparing for incidents or assessing AI workflows | A review of preparedness or workflow controls against approved expectations, with unresolved matters for follow-up. |

These are potential outputs, not guaranteed findings. Start with a specific decision and a small, authorized evidence set. Use the [fictional first assessment](docs/first-assessment.md) to see the expected shape before introducing organizational information.

## On this page

- [What you can take away](#what-you-can-take-away)
- [Start here](#start-here)
- [The eight skills](#the-eight-skills)
- [Assessment approach](#assessment-approach)
- [Compatibility and limitations](#compatibility-and-limitations)
- [Documentation](#documentation)
- [Contributions and license](#contributions-and-license)

## Start here

1. Choose a skill from the table below and read its `SKILL.md`, including its trigger, inputs and authority boundaries.
2. Download the pinned ZIP, or copy the complete corresponding directory from [skills](skills/). Keep its supporting files and license intact. Consult the [host matrix](docs/compatibility.md) before loading a package into an AI host.
3. Begin with a fictional or sanitized evidence set, an explicitly authorized scope and a defined decision. For a first assessment, open the [worked discovery example](docs/first-assessment.md).
4. Compare the result with the supplied evidence. A useful first result is a scoped finding or evidence gap with an accountable owner and a traceable reason, not a generic security score.
5. Continue the conversation: challenge assumptions, identify what was not examined, seek corroborating evidence and decide which additional investigations require human expertise or separate authorization.

No scanner, agent service, API key or mandatory companion skill is required to read the source. Loading or executing anything in a host is a separate, host-specific action. Do not grant permissions simply because a skill asks for evidence.

## The eight skills

Choose by decision, not by sequence. Each package is standalone; related packages are optional, not dependencies. All downloads below are pinned to the same qualified upstream source snapshot.

| Skill | Decision it supports | Source / ZIP |
| --- | --- | --- |
| **C1 · Critical Business Infrastructure Discovery** | Identify essential services, assets and dependencies that require protection. | [Read](skills/critical-business-infrastructure-discovery/SKILL.md) · [Download](https://github.com/Knapp-Kevin/skillz/releases/download/authored-38a37861b6c07434d69431b831023cd03216eadb/critical-business-infrastructure-discovery.zip) |
| **C2 · Operational Resilience and Recovery Feasibility** | Evaluate continuity and recovery claims against approved tolerances. | [Read](skills/operational-resilience-and-recovery-feasibility/SKILL.md) · [Download](https://github.com/Knapp-Kevin/skillz/releases/download/authored-38a37861b6c07434d69431b831023cd03216eadb/operational-resilience-and-recovery-feasibility.zip) |
| **C3 · Cybersecurity Visibility Baseline Assurance** | Reconcile a baseline with current authorized observations and gaps. | [Read](skills/cybersecurity-visibility-baseline-assurance/SKILL.md) · [Download](https://github.com/Knapp-Kevin/skillz/releases/download/authored-38a37861b6c07434d69431b831023cd03216eadb/cybersecurity-visibility-baseline-assurance.zip) |
| **C4 · Data Protection Architecture Assessment** | Assess protection evidence against approved data handling requirements. | [Read](skills/data-protection-architecture-assessment/SKILL.md) · [Download](https://github.com/Knapp-Kevin/skillz/releases/download/authored-38a37861b6c07434d69431b831023cd03216eadb/data-protection-architecture-assessment.zip) |
| **C5 · Exposure and Remediation Evidence Assurance** | Review supplied exposure findings and evidence of remediation closure. | [Read](skills/exposure-and-remediation-evidence-assurance/SKILL.md) · [Download](https://github.com/Knapp-Kevin/skillz/releases/download/authored-38a37861b6c07434d69431b831023cd03216eadb/exposure-and-remediation-evidence-assurance.zip) |
| **C6 · Third-Party Cybersecurity Dependency Assurance** | Evaluate supplier security evidence against approved obligations. | [Read](skills/third-party-cybersecurity-dependency-assurance/SKILL.md) · [Download](https://github.com/Knapp-Kevin/skillz/releases/download/authored-38a37861b6c07434d69431b831023cd03216eadb/third-party-cybersecurity-dependency-assurance.zip) |
| **C7 · Cyber Incident Readiness Assessment** | Review pre-incident authority, coordination and preparedness evidence. | [Read](skills/cyber-incident-readiness-assessment/SKILL.md) · [Download](https://github.com/Knapp-Kevin/skillz/releases/download/authored-38a37861b6c07434d69431b831023cd03216eadb/cyber-incident-readiness-assessment.zip) |
| **C8 · Agentic AI Workflow Security Assessment** | Reconcile supplied evidence against approved workflow security invariants. | [Read](skills/agentic-ai-workflow-security-assessment/SKILL.md) · [Download](https://github.com/Knapp-Kevin/skillz/releases/download/authored-38a37861b6c07434d69431b831023cd03216eadb/agentic-ai-workflow-security-assessment.zip) |

## Assessment approach

- **Discover:** establish business criticality and the approved scope.
- **Evaluate:** review evidence of resilience, visibility, data protection, exposures and external dependencies.
- **Prepare:** assess readiness for incidents and the security of AI-assisted workflows.

This is a suggested decision map, not a mandatory workflow, a claim of dependency or a complete inventory of cybersecurity concerns. Every assessment should distinguish facts, gaps, unknowns, scope limits and owner decisions. A missing observation is not evidence that a protection works; a skill's silence is not evidence that a risk is absent. AI may overlook relevant evidence, produce incorrect conclusions or fail to recognize that its inputs are incomplete.

Treat findings as leads for further inquiry. Corroborate them with authoritative evidence, question whether the original scope was sufficient, and record unresolved matters for follow-up. Use additional methods, specialists and approved testing as the organization's environment and risks warrant. Neither a completed skill nor a completed collection establishes that the investigation is complete.

> [!IMPORTANT]
> These are defensive, read-only assessment reference packages. They do not authorize scanning, exploitation, live incident response, data collection outside approved scope, operational changes or disclosure. They are not a certification framework, a substitute for qualified security professionals, or proof of compliance or security effectiveness.

## Compatibility and limitations

The upstream v1.0.0 packages passed scoped static qualification and publication. Ten assessed host profiles were package-ready for this cohort; ChatGPT upload and the unidentified openclaude-other host remain on HOLD. Designed acceptance cases are not observed host executions. Native behavior remains NOT_TESTED.

See the [compatibility matrix](docs/compatibility.md) and [upstream portfolio closeout](https://github.com/Knapp-Kevin/skillz/issues/1066) for the actual evidence boundary. Optional helpers within packages do not establish production safety or grant execution authority.

## Documentation

- [First assessment](docs/first-assessment.md): a fictional, read-only discovery exercise and expected evidence shape.
- [Distribution and verification](docs/distribution.md): canonical ownership, exact package identities, integrity and update process.
- [Host compatibility](docs/compatibility.md): static profiles, variant downloads and holds.
- [Distribution manifest](distribution.json): source commit, package tree and entrypoint identities, upstream archive hashes and host statuses.
- [Security reporting](SECURITY.md) and [contribution guide](CONTRIBUTING.md).

## Contributions and license

This repository is maintained by [MythologIQ Labs](https://mythologiq.studio) as the public cybersecurity discovery and distribution surface. [Skillz](https://github.com/Knapp-Kevin/skillz) remains the canonical source for package development, review and release. Package corrections belong upstream; this repository imports qualified versions without altering their bytes. Documentation and distribution issues belong here.

The skills and supporting documentation are provided under the [MIT License](LICENSE). Original package notices are retained. MythologIQ Labs branding is excluded from the general code/documentation license; see [branding provenance](assets/README.md). No endorsement or affiliation is implied by reuse.

