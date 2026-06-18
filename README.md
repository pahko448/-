# Low-code Workflow Builder Skills

This repository contains reusable Codex skills for low-code workflow delivery.

## Skills

- `lowcode-workflow-builder`: General workflow for validating platform rules, freezing business invariants, designing state machines, producing node DSL, guiding automation, and testing low-code workflows.
- `coze-workflow-builder`: Compatibility entry for Coze / Kouzi requests. It delegates the main process to `lowcode-workflow-builder` and requires reading the Coze platform rule card first.

## Core Method

Lock business rules, verify platform rules, define state, write node DSL, automate build, then test and log fixes.

## Platform Rules

Platform-specific rules live under:

```text
lowcode-workflow-builder/references/platforms/
```

Current seeded platform card:

- Coze / Kouzi / 扣子: `lowcode-workflow-builder/references/platforms/coze.md`
