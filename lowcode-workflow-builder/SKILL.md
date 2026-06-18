---
name: lowcode-workflow-builder
description: Build, validate, review, and automate low-code workflow platforms such as Coze, Dify, n8n, Make, Zapier, FastGPT, workflow/chatflow builders, bot builders, and similar visual node platforms. Use when the user wants Codex to design, troubleshoot, migrate, document, automate, or implement a workflow, dialogue flow, agent flow, node DSL, state machine, platform capability audit, acceptance checklist, or reusable delivery process while avoiding repeated requirement churn and platform-assumption rework.
---

# Low-code Workflow Builder

Use this skill to turn workflow requirements into a verified, platform-aware delivery package before building. The default posture is: lock business rules, verify platform rules, freeze state and node design, then build and test. Do not treat this as a node generator; treat it as a rework-prevention workflow for low-code platforms.

## Non-Negotiable Order

1. Restate the requested platform, target workflow, live/prod risk, complexity level, and expected deliverable.
2. Look for an existing platform rule card in `references/platforms/index.md` and `references/platforms/`.
3. If a rule card exists, read it and list the constraints that affect this design.
4. If no rule card exists, stop workflow design and run the platform discovery pass first. Use `references/platform-rule-template.md`.
5. Lock business invariant rules with the user before node design.
6. Confirm data sources, trigger inputs, per-turn inputs, state persistence, and external dependencies.
7. Design the state machine and role/responsibility boundaries.
8. Produce mechanical node DSL and acceptance cases.
9. Ask for DSL freeze confirmation before build automation. If requirements change after freeze, run change impact review first.
10. Produce automation/build instructions only after the DSL and acceptance cases are stable.
11. Test main paths, abnormal paths, state changes, and regression risks. Log every issue and retest.

## Platform Rule Lookup

Always check `references/platforms/` by normalized platform name. Examples:

- Coze / Kouzi / 扣子: read `references/platforms/coze.md`.
- Unknown or new platform: create a platform rule card from `references/platform-rule-template.md` as a deliverable before implementation.

If the user says "just build it", still verify whether a rule card exists. If platform rules are missing, explain that the discovery pass prevents repeated rebuilding and ask only for access or screenshots that cannot be obtained independently.

## Confirmation Gates

Use full gates for complex workflows. For lightweight single-run workflows, combine gates but keep platform-rule lookup and production safety.

1. Business invariant confirmation: core experience, locked scope, forbidden transitions, human confirmations, and what the model cannot decide.
2. Platform rule confirmation: platform card, critical node limits, variable persistence, output references, import/API/browser automation method, and evidence quality.
3. Data and state confirmation: initial inputs, per-run/per-turn inputs, variables, knowledge/data sources, model outputs, code outputs, and frontend/backend contracts.
4. State machine confirmation: states, allowed inputs, route owner, model calls, variable writes, abnormal inputs, and next states.
5. Node DSL freeze confirmation: node ids, names, types, upstreams, inputs, outputs, config, connections, and validation.

After DSL freeze, do not apply local fixes directly when the user adds or changes an invariant. First report the changed rule, affected states, affected nodes, affected variables, affected tests, automation impact, and whether a new version is required.

## Responsibility Boundaries

Separate these responsibilities explicitly for every platform:

- Business invariant rules: what must not change during implementation.
- Platform capability rules: what the platform can actually express, import, save, test, and expose through API/UI.
- Data contract: trigger inputs, runtime inputs, field names, variable types, and external APIs.
- State model: where cross-run or cross-turn state lives and how it is serialized.
- Node responsibility: which node type owns routing, transformation, model calls, output, persistence, and error handling.
- Model responsibility: LLMs may do semantic judgement, intent classification, role replies, feedback, summaries, and copy generation; deterministic state changes and irreversible actions require code, router logic, platform deterministic nodes, or human confirmation.
- Automation method: official import/API first, browser automation second, manual operator steps last.
- Acceptance tests: user-visible outputs plus state transitions and persistence checks.

## Hard Stops

Pause and report instead of guessing when:

- The platform import/API capability is unknown.
- A node type cannot reference the required upstream output.
- A variable cannot persist in the required scope or type.
- The user changes an invariant after DSL freeze.
- A live production workflow could be modified.
- The acceptance result conflicts with the frozen business rule.
- UI automation cannot find a required field or node setting.
- The real data/knowledge format conflicts with parsing logic.
- Model output cannot be parsed deterministically by downstream code.

When paused, report: current blocker, confirmed facts, missing evidence, what the user or platform must provide, DSL impact, and recommended next step.

## Production Safety

Default to read-only discovery or a new test workflow. Do not click publish, overwrite a production workflow, delete nodes, delete variables, delete knowledge bases, modify online config, modify production APIs/databases, send real messages, take payments, create orders, or execute irreversible actions without explicit approval.

For formal production changes, confirm the object, scope, backup/copy, publish permission, rollback plan, and failure recovery path.

## Evidence Standard

Critical platform rules must be backed by evidence. Use `references/evidence-levels.md`.

- A: actual trial run.
- B: platform UI screenshot.
- C: official documentation or API response.
- D: inference only.

Do not use D-level inference for critical design. Final release should have A-level validation on critical paths whenever possible.

## Anti-Rework Rules

- Do not design nodes before platform rules are known.
- Do not let LLM nodes control critical state transitions unless the invariant explicitly allows it.
- Do not put business output text into routing-only nodes.
- Do not invent a JSON/DSL import format before verifying official support.
- Do not silently rename fields, variables, node outputs, or states.
- Do not fix one test by weakening another invariant.
- Do not mark delivery complete without a test matrix and issue log.

## Complexity Mode

Use lightweight mode for single-run flows with no cross-turn state, no production change, no complex knowledge base, and no build automation. Deliver platform-rule readout, simplified node DSL, and minimum tests.

Use complex mode for multi-turn dialogue, cross-turn state, knowledge base retrieval, LLM judgement, production risk, external APIs/databases, publishing, or automation build. Deliver full business rules, platform discovery, data/state plan, state machine, node DSL, automation instructions, acceptance tests, and issue log.

## References

- For platform discovery and reusable rule-card format, read `references/platform-rule-template.md`.
- For delivery checklists, review prompts, acceptance tests, and issue logs, read `references/delivery-checklists.md`.
- For node DSL, state-machine, and handoff templates, read `references/templates.md`.
- For evidence levels, read `references/evidence-levels.md`.
- For platform migration or workflow replication, read `references/migration-template.md`.
- For available platform cards, read `references/platforms/index.md`.
- For Coze-specific rules from the prior delivery, read `references/platforms/coze.md`.
