# Coze Platform Rule Card

Use for Coze / Kouzi / 扣子 dialogue flow, workflow, bot flow, and similar Coze node-building tasks.

## Confirmed Rules From Prior Delivery

- Do platform capability research before node design.
- Do not assume one-click import. If Coze has no verified official import/API for the target workflow, use browser automation or manual node-by-node build.
- Dialogue flow targets multi-turn conversation. Workflow is closer to single-run task execution. Do not apply single-run workflow assumptions directly to dialogue flow.
- Start nodes in dialogue flow include `USER_INPUT` and `CONVERSATION_NAME`.
- Custom start fields can be used for business context, but backend per-turn field availability must be confirmed separately.
- User variables are suitable for cross-turn state when serialized as String, for example `practice_state_json`.
- Application variables should not be assumed to persist across new requests or reopened sessions.
- Variable assignment nodes should not be assumed to output business fields; prior delivery observed `isSuccess`-style success output behavior.
- Selector/router nodes should only route. Do not place user-visible copy in selector nodes.
- Output/end nodes should reference supported code/model/variable outputs, not imagined selector content.
- Use output nodes for intermediate conversational output only when the platform path requires it; prefer end nodes for final visible reply.
- If a path should wait for the next user turn, end the path cleanly instead of continuing meaningless execution.
- Knowledge base retrieval should provide source content; code nodes should parse deterministic fields when stability matters.
- Knowledge retrieval output should be treated as `outputList`-style structured results until revalidated in the target workspace.
- LLM nodes can judge semantic quality, role replies, feedback, and summaries, but critical state advancement should be controlled by code/router logic.
- Code node outputs must match declared output fields.
- If a UI/API capability differs from the delivery document, pause and capture evidence instead of guessing.

## Coze Anti-Rework Lessons

- Freeze business invariants first: locked skill, locked scene, role identity rules, output order, and confirmation-before-advance behavior.
- Keep role-play and coaching responsibilities explicit when building practice/dialogue workflows.
- Keep state in one serialized object when platform variable typing is narrow.
- Do not fix a single symptom by weakening the state machine.
- Treat every prompt or node change as a version delta with regression tests.

## Coze Delivery Pattern For Practice Dialogues

Recommended responsibility split:

- Knowledge base: original skill/step content.
- Code nodes: route parsing, score parsing, state read/write, step parsing, progression control.
- LLM nodes: role response, pass/fail semantic judgement, coach feedback, summary.
- Selector nodes: branch only.
- Variable assignment nodes: persist approved state changes.
- End/output nodes: final visible reply.

Variable priority:

- Cross-turn state: user variable String plus JSON serialization, usually `practice_state_json`.
- Single-execution temporary values: node outputs or application variables.
- System information: read-only system variables.
- Complex state: prefer one serialized object over many scattered user variables.

Recommended state object:

```json
{
  "skill_name": "",
  "theme_name": "",
  "scene_name": "",
  "scene_description": "",
  "flow_stage": "wait_baseline_score",
  "current_identity": "coach",
  "currentStep": 0,
  "totalStep": 0,
  "current_step_name": "",
  "current_step_content": "",
  "baseline_score": null,
  "score_again": null,
  "score_diff": null,
  "isStepCompleted": false,
  "finished": false
}
```

Recommended stages:

- `wait_baseline_score`
- `step_fetch`
- `wait_step_response`
- `wait_next_confirm`
- `wait_score_again`
- `summary_pending`
- `finished`

## Debug, Publish, And Automation Rules

- Build in a test flow or copied workflow by default.
- Run test cases before publish.
- Record version notes before publish.
- If modifying an existing flow, create a copy or backup first.
- Do not publish without explicit approval.
- If a UI element, field source, node config, or option cannot be found, pause and screenshot/report.
- Do not guess substitute fields.
- Do not skip nodes.
- Do not mark failed nodes as complete.

Acceptance tests should include first entry, invalid score, valid score, knowledge step retrieval, step coaching output, unmet step, met step without auto-advance, explicit next-step confirmation, final score, summary, identity question, stuck user, off-topic user, switch-skill request, switch-scene request, strong emotion, safety-risk input, abnormal state, and knowledge miss.
