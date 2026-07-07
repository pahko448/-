---
name: business-funnel-intelligence
description: Lightweight business funnel and competitor intelligence router for platform positioning, business model diagnosis, growth funnel selection, channel acquisition, private-domain handoff, unit-economics assumptions, evidence boundaries, anti-copycat checks, and product experiment recommendations. Use when Codex must decide what to inspect, what evidence is needed, what cannot be concluded, whether a competitor pattern is worth learning from, or how to turn competitor observations into product decision options.
---

# Business Funnel Intelligence

Use this skill as the upstream business router before deep competitor automation. Determine what decision the analysis supports, which business/funnel model applies, what evidence is needed, what is missing, and what small experiment could validate the opportunity.

## Not For

- Do not use this skill as the screenshot or automation executor. Use `competitor-product-intelligence-decision` for App/Web/H5/mini-program capture, manifest creation, and current-product comparison.
- Do not use it to scrape third-party market data, ad libraries, private communities, BI systems, or long-term monitoring.
- Do not use it to calculate real CAC, LTV, ROI, conversion rate, retention, margin, or revenue without provided evidence.
- Do not use it to bypass ad platform permissions, simulate private ad backends, scrape unauthorized ad account data, or infer competitor clicks/spend/conversions as fact.

## Division Of Work

- `business-funnel-intelligence`: decide what to inspect, why it matters, which evidence can support it, which conclusions are out of bounds, whether the pattern is worth learning from, and what minimum experiment should test it.
- `competitor-product-intelligence-decision`: collect concrete evidence through screenshots, paths, automation scripts, manifests, benchmark comparisons, and product decision reports.

## Hard Gates

- Start with Decision / Scope Router; do not start from an industry template.
- Do not default to AARRR; select the funnel model after platform and business-model routing.
- Keep conclusion scope no larger than evidence scope.
- Mark invisible data as `missing_data`, `proxy_data`, `assumption`, or `low_confidence_inference`.
- Separate ad data into `authorized_first_party_ads_data`, `public_competitor_ad_signal`, and forbidden `unauthorized_ads_data`.
- Label every key conclusion with `claim_type`, `evidence_tier`, `evidence_id`, `confidence`, `missing_data`, `evidence_scope`, and `cannot_prove`.
- Run Anti-copycat before recommendations: competitor did it does not mean it worked, and even if it worked, it may not fit us.
- For high-trust domains, evaluate trust, compliance, privacy, claims, refunds, disputes, and ethics before conversion recommendations.

## Safety Boundaries

- Do not bypass login, captcha, payment, privacy permissions, private groups, platform risk controls, or access restrictions.
- Do not enter non-public communities, private conversations, paid groups, or user-private spaces unless the user explicitly provides authorized evidence.
- Do not infer personal sensitive data or treat third-party estimates as internal truth.
- Do not collect or use unauthorized ad-account data from login bypassing, packet capture, private API simulation, credential misuse, or bulk scraping of non-public ad backends.
- Stop before checkout, payment, sensitive personal data, risk-control screens, or private-domain areas that require unauthorized access.

## Workflow

1. Define the decision scope.
2. Route the analysis object and platform positioning.
3. Route business model and funnel model.
4. Inspect channel acquisition and private-domain handoff if relevant.
5. Identify unit-economics assumptions and missing data.
6. Run trust/compliance checks, mandatory for high-trust domains.
7. Register evidence, confidence, missing data, and assumptions.
8. Run Anti-copycat.
9. Convert observations into experiment recommendations.
10. Output `quick_scan`, `decision_support`, or `strategic_intelligence` scope.

## Reference Navigation

- `references/scope-and-decision.md`: first-step decision scope, object granularity, and conclusion boundaries.
- `references/routers.md`: analysis object, platform positioning, business model, funnel model, and trust-risk routing.
- `references/channel-private-domain.md`: public acquisition, account matrix, paid/organic signals, and private-domain handoff.
- `references/unit-economics.md`: visible unit-economics signals, missing metrics, proxies, and assumptions.
- `references/evidence-and-confidence.md`: evidence tiers, claim schema, missing data, assumption log, and proof limits.
- `references/anti-copycat-and-experiment.md`: anti-copycat checks and minimum product experiment outputs.
- `references/output-templates.md`: report modes and reusable output structures.

## Project Bootstrap

For a reusable project folder, run:

```powershell
python C:\Users\34760\.codex\skills\business-funnel-intelligence\scripts\bootstrap_project.py --out <project-dir> --name <platform-name>
```

Use `quick_scan` for lightweight judgment, `decision_support` for complete decision reports, and `strategic_intelligence` only as a scoped future research entry.
