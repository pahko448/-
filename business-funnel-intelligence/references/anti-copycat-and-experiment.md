# Anti-copycat And Experiment

Use this reference before turning competitor observations into product recommendations.

## Anti-copycat Check

```yaml
anti_copycat_check:
  competitor_pattern:
  observed_success_signal:
  why_it_may_work_for_them:
  hidden_prerequisites: []
  our_missing_prerequisites: []
  risks_if_copied: []
  why_it_may_fail_for_us:
  lower_cost_alternative:
  decision_fit: adopt | adapt | test | reject | monitor
  smallest_safe_test:
  confidence: high | medium | low
  missing_data: []
```

Required questions:

- Does the pattern fit our user intent?
- Does it fit our supply, brand, ethics, trust requirements, and unit economics?
- What hidden prerequisites may the competitor have?
- What prerequisites are we missing?
- Where could direct copying fail?
- Is there a lower-cost alternative?
- What should be tested before rollout?
- What should explicitly not be copied?

## Experiment Recommendation

```yaml
experiment_recommendation:
  observation:
  hypothesis:
  target_user:
  change_to_test:
  minimum_scope:
  success_metric:
  guardrail_metric:
  required_data:
  cost_level: low | medium | high
  risk_level: low | medium | high
  duration:
  rollout_condition:
  stop_condition:
  evidence_basis:
  assumptions: []
```

Write experiments as testable hypotheses, not generic advice. Include success metrics and guardrail metrics.

