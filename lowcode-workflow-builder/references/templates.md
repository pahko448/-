# Templates

## State Machine

State:
Purpose:
Entry condition:
Allowed input:
Action owner:
Next state:
State writes:
Output owner:
Failure branch:

## Node DSL

Each node must be written mechanically:

Node id:
Node name:
Node type:
Purpose:
Upstream:
Inputs:
Outputs:
Configuration:
State reads:
State writes:
Next nodes:
Validation:

Rules:

- Do not use tables for final node DSL if the platform operator will copy node by node.
- Do not merge multiple nodes into one unless confirmed by platform rules and user approval.
- Router/condition nodes only contain conditions and branches.
- Output nodes must reference code/model/variable/tool outputs supported by the platform.

## Automation Handoff

Task:
Platform:
Target workspace:
Workflow name:
Source artifacts:
Build method:
Known platform rules:
Frozen invariants:
Node DSL path:
Test matrix path:
Do-not-change list:
Pause-and-report conditions:
Final report format:

## Version Delta

Version:
Reason for change:
Changed invariant:
Changed state:
Changed node:
Changed test:
Regression risk:
User approval:

## Change Impact Review

New or changed rule:
Why it appeared:
Affected states:
Affected nodes:
Affected variables:
Affected tests:
Automation impact:
Production risk:
Requires new version:
Recommended change:
User approval:

## Platform Rule Card

Platform:
Rule card path:
Applicable workflow types:
Verified environment:
Last updated:
Overall evidence level:
Critical unknowns:
Must-read before design:

## Project Memory Card

Project:
Platform:
Workflow:
Frozen business rules:
Platform rules used:
Data contract:
State model:
Node DSL version:
Known risks:
Test status:
Production status:
