# Delivery Checklists

## Standard Deliverables

For complex workflow projects, prepare these deliverables as separate sections or files:

- Business invariant rules.
- Platform capability discovery result.
- Data source and state persistence plan.
- State machine design.
- Node DSL build list.
- Automation build instructions.
- Test cases and acceptance checklist.
- Issue log and fix history.
- Platform rule card.
- Project memory card.

The essential deliverables are business invariants, platform capability rules, data/state plan, state machine, node DSL, and tests.

## Review Summary

When reviewing a previous failed or repetitive build, separate issues into:

- Agent execution problems: premature implementation, platform assumptions, partial fixes, missing tests, weak handoff.
- User-side coordination gaps: evolving invariants, missing data contract, late backend constraints, unclear acceptance examples.
- Shared process problems: no platform rule card, no frozen state machine, no issue log, no regression matrix.

## Business Invariant Lock

Before node design, capture:

- Core user experience.
- Roles or actors and who controls switching.
- Locked scenario/task/scope.
- Allowed and forbidden transitions.
- Required output order and wording constraints.
- Quantitative or persistent state requirements.
- Safety, fallback, and abnormal user input behavior.

Ask for confirmation before proceeding. If the user changes this later, treat it as a new version and record the delta.

Suggested confirmation: "Please confirm these business invariant rules are frozen. After confirmation, I will move to platform capability and state design. I will not start node design before this is confirmed."

## Platform Capability Gate

Before architecture, answer:

- Can the platform import or create workflows through API/DSL?
- If not, is browser automation reliable enough?
- What node types are actually available?
- What can persist between runs or turns?
- Which nodes can reference which upstream outputs?
- Which node types can produce final user-visible output?
- What testing and publish controls exist?

Suggested confirmation: "Please confirm these platform rules will be used as this design's basis. Any unresolved platform capability needs screenshot, official docs, API result, or trial-run evidence before it can drive critical design."

## Data And State Gate

Before state-machine design, answer:

- What does the backend or trigger pass on first entry?
- What is passed on every turn or run?
- What is the user input field?
- What does the platform variable store?
- What does the knowledge base or database store?
- What does the model generate?
- What does code calculate?
- What does the frontend or downstream service read?

Suggested confirmation: "Please confirm this data source and state persistence plan is frozen. After confirmation, I will design the state machine."

## State Machine Gate

Before node DSL, confirm:

- All states.
- Allowed inputs per state.
- Route owner per state.
- Whether a model call is allowed.
- Whether a variable write is allowed.
- Next state.
- Abnormal input behavior.

Suggested confirmation: "Please confirm this state machine is frozen. After confirmation, I will produce node DSL."

## Node DSL Gate

Before automation build, confirm:

- Node id.
- Node name.
- Node type.
- Upstream source.
- Input source.
- Output fields.
- Configuration.
- Next connection.
- Validation method.

Suggested confirmation: "Please confirm this node DSL is frozen. If a new invariant is added after this point, I will run a change impact review rather than patching nodes locally."

## Acceptance Matrix

Every workflow needs:

- Main path tests.
- Invalid input tests.
- Boundary value tests.
- State persistence tests.
- Regression tests for previously fixed issues.
- External dependency failure tests.
- Final publish or handoff verification.

Record for each test:

Test id:
Input:
Expected output:
Expected state:
Actual output:
Actual state:
Pass/fail:
Evidence:
Fix:
Retest:

## Standard Test Coverage

At minimum, test:

- First entry.
- Invalid input.
- Valid input.
- Data or knowledge retrieval.
- Main workflow output.
- Unmet condition or failed quality check.
- Met condition without unintended auto-advance.
- Explicit user confirmation where required.
- Final completion.
- Summary or final output.
- Identity or capability question.
- Stuck user.
- Off-topic user.
- Switch-scope request.
- Safety-risk input when relevant.
- State abnormality.
- Data/knowledge miss.

## Issue Log

Use this format for every defect:

Issue id:
Found at:
Location:
Trigger input:
Expected:
Actual:
Impact:
Root cause:
Fix:
Changed files/nodes:
Regression risk:
Retest result:
Closed:

## Pre-Publish Check

Before publishing or modifying production:

- Test workflow or backup exists.
- Frozen invariants are still valid.
- Critical platform rules have A/B/C evidence.
- Main path tests pass.
- Abnormal path tests pass.
- State persistence tests pass.
- Regression tests pass.
- Rollback plan exists.
- User explicitly approved production publish/change.
