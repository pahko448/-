# Evidence And Confidence

Use this reference for every key conclusion, recommendation, missing-data statement, or experiment.

## Evidence Tiers

- `Tier 0`: user-authorized first-party internal or backend data, such as BI, analytics, CRM, orders, App Store Connect, Google Play Console, or mini-program backend.
- `Tier 1`: first-hand observed evidence, such as screenshots, recordings, tested prices, tested paths, step counts, popups, CTAs, and page structure.
- `Tier 2`: official public evidence, such as official website, app-store page, official account, announcement, help center, job description, or public pricing page.
- `Tier 3`: public channel samples, such as Douyin, Xiaohongshu, WeChat public posts, public videos, public ads, landing pages, and public comments.
- `Tier 4`: third-party reports or estimated data, such as industry reports, traffic estimates, download estimates, ad intelligence, or rankings.
- `Tier 5`: multi-source inference from combined public signals.
- `Tier 6`: model assumption; record only in `assumption_log` and do not use alone to support decisions.

## Claim Schema

```yaml
claim:
  statement:
  claim_type: observed_ui | observed_public_channel | observed_landing_path | public_fact | third_party_estimate | inferred_strategy | missing_data | decision_recommendation
  evidence_tier:
  evidence_id:
  confidence: high | medium | low
  missing_data: []
  evidence_scope:
  cannot_prove: []
```

## Proof Limits

Screenshots can prove a page, CTA, price, copy, flow, or trust signal existed at capture time. Screenshots cannot prove conversion rate, CAC, ROI, revenue, retention, ranking algorithms, ad spend, or channel scale.

Public account samples can prove sampled content style, topics, CTAs, destinations, and visible engagement at capture time. They cannot prove complete traffic mix, paid-vs-organic share, audience quality, private-domain conversion, or sales close rate.

Tier 4 estimates must not be treated as internal truth. Tier 5 inference must explain the source chain. Tier 6 assumptions must be validated before supporting a decision.

## Registers

```yaml
evidence_register:
  - evidence_id:
    evidence_tier:
    source:
    captured_at:
    surface:
    description:
    file_or_url:
    proves: []
    cannot_prove: []
```

```yaml
missing_data_register:
  - metric_or_fact:
    why_needed:
    why_unavailable:
    impact_on_decision: high | medium | low
    possible_proxy:
    recommended_next_step:
```

```yaml
assumption_log:
  - assumption:
    basis:
    risk:
    confidence: high | medium | low
    validation_needed:
```

