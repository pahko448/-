import argparse
from pathlib import Path


SKILL_ROOT = Path(__file__).resolve().parents[1]
TEMPLATE_DIR = SKILL_ROOT / "assets" / "templates"

DIRECTORIES = [
    "evidence",
    "screenshots",
    "reports",
]

TEMPLATE_FILES = [
    "router_summary.yaml",
    "platform_positioning.yaml",
    "business_model_pattern.yaml",
    "recommended_funnel_models.yaml",
    "channel_acquisition.yaml",
    "ad_funnel_validation.yaml",
    "private_domain_funnel.yaml",
    "unit_economics.yaml",
    "trust_compliance.yaml",
    "evidence_register.yaml",
    "missing_data_register.yaml",
    "assumption_log.yaml",
    "anti_copycat_check.yaml",
    "experiment_recommendation.yaml",
    "business_funnel_report.md",
]


def render_template(content: str, project_name: str, mode: str) -> str:
    return content.replace("{{PROJECT_NAME}}", project_name).replace("{{MODE}}", mode)


def main() -> None:
    parser = argparse.ArgumentParser(description="Create a business funnel intelligence project.")
    parser.add_argument("--out", required=True, help="Output project directory.")
    parser.add_argument("--name", required=True, help="Platform or project name.")
    parser.add_argument(
        "--mode",
        default="quick_scan",
        choices=["quick_scan", "decision_support", "strategic_intelligence"],
        help="Default report mode.",
    )
    args = parser.parse_args()

    root = Path(args.out)
    root.mkdir(parents=True, exist_ok=True)

    for directory in DIRECTORIES:
        (root / directory).mkdir(exist_ok=True)

    for filename in TEMPLATE_FILES:
        template_path = TEMPLATE_DIR / filename
        if not template_path.exists():
            raise FileNotFoundError(f"Missing template: {template_path}")
        target = root / filename
        if not target.exists():
            content = template_path.read_text(encoding="utf-8")
            target.write_text(render_template(content, args.name, args.mode), encoding="utf-8")

    print(f"Created business funnel project at {root}")


if __name__ == "__main__":
    main()
