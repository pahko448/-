# Routers

Use these routers after `scope-and-decision.md`. Do not start from an industry-specific checklist.

## Platform Positioning Router

Select primary category and secondary patterns:

- `expert_service_platform`
- `marketplace`
- `content_platform`
- `education_platform`
- `tool_or_ai_product`
- `ecommerce_platform`
- `community_platform`
- `saas_b2b`
- `lead_generation`
- `subscription_membership`
- `local_service`
- `creator_economy`
- `agency_or_managed_service`
- `o2o_service_platform`
- `appointment_booking_platform`
- `classifieds_or_listing`
- `media_or_ad_network`
- `fintech_or_insurance`
- `workflow_or_productivity_tool`
- `ai_agent_platform`
- `knowledge_or_qna_platform`
- `enterprise_marketplace`
- `vertical_community_commerce`

Treat high-trust domains as a horizontal `trust_risk_profile`, not only as a platform type.

```yaml
platform_positioning:
  primary_category:
  secondary_patterns: []
  core_supply:
  core_demand:
  primary_user_intent:
  monetizable_moments: []
  trust_risk_profile:
    high_trust_category: false
    regulated_domain:
    required_trust_mechanisms: []
    compliance_risks: []
  confidence: high | medium | low
  missing_data: []
```

## Business Model Router

Select all visible or plausible patterns, marking evidence and missing data:

- `single_transaction`
- `subscription`
- `commission_or_take_rate`
- `lead_generation`
- `paid_content_or_course`
- `expert_or_service_fee`
- `advertising`
- `freemium`
- `enterprise_contract`
- `membership_rights`
- `data_or_insights_product`
- `hardware_or_goods`
- `success_fee`
- `referral_fee`
- `booking_fee`
- `platform_service_fee`
- `fulfillment_service_fee`
- `supply_chain_margin`
- `financial_revenue_share`
- `usage_based_pricing`
- `credit_or_token_model`
- `certification_or_exam_fee`
- `implementation_fee`
- `maintenance_fee`
- `reseller_or_channel_margin`
- `licensing`
- `donation_or_tip`
- `bundled_package`
- `hybrid`

```yaml
business_model_pattern:
  pattern:
  visible_revenue_surface:
  price_or_value_signal:
  payer:
  beneficiary:
  fulfillment_owner:
  evidence_id:
  confidence: high | medium | low
  missing_data: []
```

## Funnel Model Router

Do not default to AARRR. Select one or more:

- `AARRR`
- `RARRA`
- `Marketplace Funnel`
- `SaaS Funnel`
- `Lead-gen Funnel`
- `Content-to-Commerce`
- `Service Booking Funnel`
- `Education Funnel`
- `Community Funnel`
- `Private-domain Funnel`
- `PLG Funnel`
- `Sales-led B2B Funnel`
- `O2O Funnel`
- `Local Service Funnel`
- `Creator Economy Funnel`
- `Expert Marketplace Funnel`
- `AI Tool Funnel`
- `Credit Consumption Funnel`
- `Community-to-Commerce Funnel`
- `Content-to-Private-domain Funnel`
- `Consultation Funnel`
- `High-trust Decision Funnel`

```yaml
recommended_funnel_models:
  - model:
    why:
    required_evidence: []
    unavailable_metrics: []
```

## Trust / Compliance Router

Run for all analyses at low/medium/high intensity. It is mandatory for psychology, health, finance, legal, education, minors, expert services, strong-claim products, and high-ticket services.

```yaml
trust_compliance:
  trust_risk_level: low | medium | high
  sensitive_domain:
  required_disclosures: []
  qualification_or_license_signal:
  expert_verification:
  privacy_boundary:
  refund_or_dispute_policy:
  user_protection:
  claim_risk:
  ethical_risk:
  evidence_id:
  confidence: high | medium | low
  missing_data: []
  cannot_prove: []
```

High-trust analyses must consider qualifications, privacy, refund/dispute mechanisms, boundary clarity, claim risk, and user protection before conversion recommendations.

