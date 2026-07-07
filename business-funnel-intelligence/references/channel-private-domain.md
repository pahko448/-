# Channel Acquisition And Private Domain

Use this reference when the decision involves traffic, account matrix, public acquisition, landing paths, WeChat/private-domain handoff, or nurture-to-conversion.

## Channel Acquisition Router

Channel types:

- `organic_content`
- `paid_ads`
- `search_traffic`
- `social_matrix`
- `influencer_affiliate`
- `partnership_channel`
- `referral_fission`
- `app_store_acquisition`
- `community_seeding`
- `platform_recommendation`
- `offline_to_online`

```yaml
channel_acquisition:
  channel_type:
  observed_entry:
  content_theme:
  content_format:
  cta:
  landing_destination:
  public_signal:
  evidence_id:
  confidence: high | medium | low
  missing_data: []
  cannot_prove: []
```

Public account samples can prove content style, topics, CTA, destinations, and visible engagement at capture time. They cannot prove complete traffic structure, paid-vs-organic share, audience quality, CAC, or private-domain conversion.

## Ad Funnel Validation

Use this lightweight router when ads, sponsored posts, paid landing pages, or campaign links are visible. It evaluates ad-chain structure and validation needs; it does not prove competitor ad performance.

Ad data classes:

- `authorized_first_party_ads_data`: the user's own authorized ad account data, backend exports, official APIs, or reporting data.
- `public_competitor_ad_signal`: public competitor ad material, sponsored labels, landing pages, public ad-library entries, public engagement, and repeated public creatives.
- `unauthorized_ads_data`: clicks, spend, conversions, account reports, or backend data obtained through login bypassing, packet capture, private API simulation, credential misuse, or bulk scraping of non-public ad backends. This is forbidden.

```yaml
ad_funnel_validation:
  ad_data_class:
  observed_ad_angle:
  creative_format:
  offer_or_hook:
  cta:
  landing_path:
  handoff_to_private_domain:
  conversion_target:
  visible_tracking_signal:
  structural_judgment:
  evidence_id:
  confidence: high | medium | low
  cannot_conclude:
    - true_clicks
    - true_spend
    - true_cpc
    - true_cac
    - true_conversion_rate
    - true_roi
    - true_ltv
  required_first_party_data:
    - impressions
    - clicks
    - ctr
    - cpc
    - spend
    - landing_page_conversion
    - form_submit_rate
    - add_wechat_rate
    - valid_lead_rate
    - sales_followup_rate
    - close_rate
    - average_order_value
    - refund_rate
    - repeat_purchase
  minimum_test:
    budget:
    duration:
    success_metric: []
    guardrail_metric: []
    stop_condition:
```

Public competitor ad signals can support strategy and chain hypotheses, such as "this competitor repeatedly uses assessment-led ads that hand off to private-domain consultation." They cannot prove the funnel works or is profitable. Use first-party authorized campaigns or small-budget tests to validate real performance.

## Private-domain Router

Private-domain handoff types:

- official account
- enterprise WeChat
- group/community
- mini-program
- App
- phone
- CRM
- livestream
- guide/resource pack
- assessment report
- advisor or consultant
- coupon
- training camp
- repurchase reminder

```yaml
private_domain_funnel:
  entry_point:
  entry_motivation:
  promised_value:
  contact_method:
  handoff_surface:
  nurturing_mechanism:
  conversion_owner:
  conversion_asset:
  follow_up_cycle:
  trust_building:
  risk_boundary:
  evidence_id:
  confidence: high | medium | low
  missing_data: []
  cannot_prove: []
```

Only record public or user-authorized private-domain evidence. Do not enter non-public communities, private conversations, paid groups, or bypass captcha, payment, risk-control, or privacy boundaries.
