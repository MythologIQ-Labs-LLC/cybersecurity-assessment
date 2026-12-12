# First assessment

This exercise illustrates how an AI-assisted skill can start or advance a cybersecurity conversation. It is not a comprehensive investigation, a security verdict or a demonstration that the organization is secure.

## Fictional discovery exercise

Open [Critical Business Infrastructure Discovery](../skills/critical-business-infrastructure-discovery/SKILL.md). Read its authority and scope before giving any material to a host. The following is a fictional illustration, not observed host behavior or a completed organizational assessment.

**Supplied evidence:** service S-01 handles order intake; process owner role is Operations; approved evidence record E-01 states that failure prevents intake; dependency D-01 is an identity service; the owner has not confirmed D-01's criticality. The fictional assessment is read-only, limited to S-01 and the supplied records. No live systems or real identities are involved.

**Request:** Review the supplied evidence to identify supported criticality claims, unconfirmed dependencies and questions for the owner. Do not discover additional systems or assign unsupported criticality.

**Expected evidence shape:** a scoped service record referencing E-01, a distinct unresolved dependency D-01, the relevant owner role, and an explicit request for validation. Do not invent evidence or characterize D-01 as confirmed. This is an illustrative expected result, not a native run receipt.

## Continue the conversation

The first useful action is to locate the skill, identify its inputs and produce a traceable question for the owner. In this example, D-01 remains unresolved: ask Operations to validate its criticality, seek authorized supporting evidence and examine whether the initial service boundary omitted relevant dependencies. Record what was not examined as well as what was found. Do not assume that the absence of further findings establishes the absence of risk.

The next inquiry may require another skill, a different investigation method or qualified human expertise. For real work, obtain separate authorization and use minimized evidence. Accountable owners and security professionals determine what further work is appropriate; the AI output does not close the investigation or approve remediation or operational actions.
