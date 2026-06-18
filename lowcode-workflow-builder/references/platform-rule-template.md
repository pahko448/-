# Platform Rule Template

Create this rule card before implementation when the platform is not already documented.

## Required Sections

Platform name:

Workspace/environment:

Live/prod risk:

Verified evidence:

Overall evidence level:

Critical unknowns:

## Capability Checklist

- Node types available.
- Trigger/start node inputs and default fields.
- Custom input field support and field types.
- Variable scopes and persistence rules.
- Code/script node language, entry format, dependency limits, timeout, input/output declaration rules.
- Condition/router node capabilities and limits.
- Model/LLM node input, output, JSON, and parsing support.
- Knowledge/database/tool/API node input and output structures.
- Output/end node reference rules.
- Error handling and fallback branch support.
- Versioning, publish, rollback, and test-run capabilities.
- Official import/export/API capabilities.
- Browser automation reliability and known UI blockers.
- Required evidence level for each critical capability.

## Rule Card Output

Write platform rules as stable facts, not guesses. Mark each item:

- Confirmed: observed in UI/API/docs.
- External dependency: requires user/dev/account access.
- Unsupported: verified absent.
- Unknown: not yet checked and must block build if critical.

Attach evidence level to critical rules:

- A: actual trial run.
- B: platform UI screenshot.
- C: official documentation or API response.
- D: inference only; cannot drive critical design.

## Discovery Boundary

Only ask the user for items Codex cannot obtain: login/2FA, private backend contracts, inaccessible screenshots, production operation approval, or proprietary source data. Everything else should be investigated by Codex.
