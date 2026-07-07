# Scope And Decision

Use this reference before any platform or competitor analysis. The first output must define what decision the work supports.

## Decision Types

- `business_model`: what the platform relies on to make money.
- `funnel_validity`: whether a visible growth funnel appears coherent.
- `channel_investment`: whether a channel or account matrix is worth studying or testing.
- `private_domain_learning`: whether a private-domain handoff pattern is worth learning from.
- `feature_decision`: whether a feature pattern is worth building, adapting, testing, rejecting, or monitoring.
- `market_entry`: whether a platform, segment, or business line is worth entering.
- `competitor_pattern_fit`: whether a competitor model fits our users, supply, brand, trust constraints, and unit economics.
- `next_experiment`: what minimum experiment should be run next.

## Object Granularity

Choose the smallest defensible object:

- `company`
- `platform`
- `app_or_surface`
- `business_line`
- `funnel_or_journey`
- `feature`
- `channel`
- `account_matrix`

Rule: conclusion scope cannot exceed evidence scope.

## Required Output

```yaml
decision_scope:
  decision_needed:
  analysis_object:
  object_granularity: company | platform | app_or_surface | business_line | funnel_or_journey | feature | channel | account_matrix
  decision_type:
  evidence_needed: []
  evidence_available: []
  expected_output: quick_scan | decision_support | strategic_intelligence
  conclusion_boundary:
  cannot_conclude: []
```

## Boundary Examples

- Seeing one App search path cannot prove the company's total growth strategy works.
- Seeing public account content cannot prove complete traffic structure or paid-vs-organic share.
- Seeing a conversion page cannot prove true conversion rate.
- Seeing a competitor feature cannot prove the feature has been validated.

