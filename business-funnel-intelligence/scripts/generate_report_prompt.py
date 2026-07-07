import argparse
from pathlib import Path


REPORT_MODES = {
    "quick_scan": [
        "analysis object and conclusion boundary",
        "platform positioning",
        "business model initial judgment",
        "main funnel path",
        "visible evidence",
        "missing data",
        "initial opportunity / risk / next step",
    ],
    "decision_support": [
        "decision summary",
        "analysis object and conclusion boundary",
        "platform positioning",
        "business model",
        "recommended funnel model",
        "channel acquisition",
        "private-domain handoff",
        "unit-economics assumptions",
        "trust / compliance / ethics risk",
        "evidence tiers and missing data",
        "anti-copycat check",
        "product opportunity judgment",
        "minimum experiment recommendation",
        "decision readiness explanation",
    ],
    "strategic_intelligence": [
        "strategic intelligence scope",
        "evidence plan",
        "future monitoring suggestion",
    ],
}


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate a report-writing prompt.")
    parser.add_argument("--project", required=True, help="Project directory.")
    parser.add_argument(
        "--mode",
        required=True,
        choices=sorted(REPORT_MODES),
        help="Report mode.",
    )
    args = parser.parse_args()

    project = Path(args.project)
    sections = "\n".join(f"- {item}" for item in REPORT_MODES[args.mode])
    prompt = f"""Use $business-funnel-intelligence to write a {args.mode} report for this project:
{project}

Read the project YAML files, preserve evidence boundaries, and include these sections:
{sections}

Every key conclusion must include claim_type, evidence_tier, evidence_id, confidence, missing_data, evidence_scope, and cannot_prove.
Do not infer CAC, LTV, ROI, conversion rate, retention, revenue, ad spend, or margin without evidence.
Run Anti-copycat before making recommendations and convert recommendations into minimum experiments when possible.
"""
    print(prompt)


if __name__ == "__main__":
    main()
