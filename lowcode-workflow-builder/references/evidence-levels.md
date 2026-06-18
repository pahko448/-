# Evidence Levels

Use evidence levels for platform capability claims. Platform rules should not be treated equally when some are observed facts and others are guesses.

## Levels

- A: Actual trial run. Examples: node created successfully, variable read/write worked, import succeeded, test case passed.
- B: Platform UI screenshot. Examples: node configuration screenshot, variable type screenshot, output field screenshot, import entry screenshot.
- C: Official documentation or API response. Examples: official node docs, official API docs, official variable docs.
- D: Inference or experience. Examples: "should support", "looks like", "most platforms have this".

## Rules

- Critical workflow design can use A, B, or C.
- D-level evidence is only a hypothesis and must remain a blocker if the capability is critical.
- Final production release should have A-level evidence for critical paths whenever possible.
- If A-level evidence is impossible, document why and keep the residual risk visible.

## Capabilities Requiring Evidence

- Official import/export/API support.
- Browser automation viability.
- Variable persistence scope.
- Variable type support.
- Output/end node reference rules.
- Router/condition node limits.
- LLM JSON output behavior and downstream parsing.
- Code node input/output declaration behavior.
- Knowledge/database/tool output structure.
- Publish, rollback, and versioning behavior.
