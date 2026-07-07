# Unit Economics

Use this reference to identify what economic data is needed for the model to be credible. Do not calculate real CAC, LTV, ROI, margin, retention, or conversion unless the user provides evidence.

## Required Output

```yaml
unit_economics:
  revenue_unit:
  payer:
  beneficiary:
  visible_price:
  monetization_moment:
  variable_costs:
    - fulfillment_cost
    - expert_cost
    - content_cost
    - ai_compute_cost
    - sales_cost
    - refund_cost
    - platform_fee
  acquisition_cost_proxy:
  ltv_proxy:
  margin_proxy:
  payback_risk:
  missing_data:
    - metric:
      why_needed:
      why_unavailable:
      decision_impact: high | medium | low
      possible_proxy:
  assumptions:
    - assumption:
      basis:
      confidence: high | medium | low
      validation_needed:
  decision_impact:
```

## Rules

- If true data is missing, output only unit-economics assumptions that need validation.
- Do not state CAC, LTV, ROI, true conversion rate, gross margin, ad spend, retention, refund rate, or revenue as fact without evidence.
- Distinguish visible price from margin.
- Distinguish acquisition-cost proxy from actual CAC.
- Distinguish repeat-purchase signal from actual LTV.

