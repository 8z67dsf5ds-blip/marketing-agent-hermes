#!/usr/bin/env python3
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP_DIRS = {".git", "__pycache__", ".pytest_cache"}

REQUIRED_FILES = [
    "distribution.yaml",
    "config.yaml",
    "SOUL.md",
    "README.md",
    "SECURITY.md",
    "CONTRIBUTING.md",
    "NOTICE.md",
    "USER.md",
    "MANIFEST.md",
    "skills/marketing-operator/SKILL.md",
]

REQUIRED_TEMPLATES = [
    "marketing-strategy.md",
    "audience-research.md",
    "competitor-research.md",
    "offer-builder.md",
    "content-plan.md",
    "social-post.md",
    "article-brief.md",
    "classified-ad.md",
    "landing-page-copy.md",
    "website-audit.md",
    "youtube-package.md",
    "launch-plan.md",
    "marketing-presentation.md",
    "campaign-implementation-plan.md",
    "creator-funnel.md",
    "analytics-review.md",
]

REQUIRED_REFERENCES = [
    "copywriting-style.md",
    "channel-playbooks.md",
    "growth-tactics.md",
    "website-audit.md",
    "youtube-seo.md",
    "creator-monetization.md",
    "analytics-metrics.md",
    "business-model.md",
    "research-workflow.md",
    "presentation-and-planning.md",
    "russian-localization.md",
    "approval-rules.md",
    "forbidden-claims.md",
    "tone-of-voice.md",
    "product.md",
    "offers.md",
    "proof-points.md",
]

PATTERNS = {
    "secret_assignment": re.compile(
        r"(?i)(api[_-]?key|secret|password|passwd|token|session_string|api_hash)\s*[:=]\s*[\"'][^\"']{6,}[\"']"
    ),
    "private_runtime": re.compile(r"(?i)(auth\.json|state\.db|sessions/|memories/|cron/output|gateway\.log|client-data|crm-exports)"),
    "unsafe_autonomy": re.compile(r"(?i)(guarantee sales|guaranteed leads|auto[- ]?post by default|use cookies by default)"),
}


def frontmatter_value(fm_text: str, key: str) -> str | None:
    match = re.search(rf"(?m)^{re.escape(key)}\s*:\s*(.+?)\s*$", fm_text)
    if not match:
        return None
    return match.group(1).strip().strip('"\'')


def validate_skill_frontmatter(errors: list[str]) -> None:
    path = ROOT / "skills/marketing-operator/SKILL.md"
    if not path.exists():
        errors.append("missing skill file")
        return
    content = path.read_text(encoding="utf-8")
    if not content.startswith("---"):
        errors.append("skill missing opening frontmatter delimiter")
        return
    match = re.search(r"\n---\s*\n", content[3:])
    if not match:
        errors.append("skill missing closing frontmatter delimiter")
        return
    fm_text = content[3 : match.start() + 3]
    for key in ("name", "description"):
        value = frontmatter_value(fm_text, key)
        if not value:
            errors.append(f"skill missing {key}")
    if frontmatter_value(fm_text, "name") != "marketing-operator":
        errors.append("skill name must be marketing-operator")
    description = frontmatter_value(fm_text, "description") or ""
    if len(description) > 1024:
        errors.append("skill description exceeds 1024 chars")
    body = content[match.end() + 3 :].strip()
    if not body:
        errors.append("skill body is empty")


def validate_required_files(errors: list[str]) -> None:
    for rel in REQUIRED_FILES:
        if not (ROOT / rel).is_file():
            errors.append(f"missing required file: {rel}")
    template_dir = ROOT / "skills/marketing-operator/templates"
    for name in REQUIRED_TEMPLATES:
        if not (template_dir / name).is_file():
            errors.append(f"missing template: {name}")
    reference_dir = ROOT / "skills/marketing-operator/references"
    for name in REQUIRED_REFERENCES:
        if not (reference_dir / name).is_file():
            errors.append(f"missing reference: {name}")


def validate_content(errors: list[str]) -> None:
    distribution = (ROOT / "distribution.yaml").read_text(encoding="utf-8") if (ROOT / "distribution.yaml").exists() else ""
    if "name: hermes-marketer-agent" not in distribution:
        errors.append("distribution.yaml must set name: hermes-marketer-agent")
    if "русскоязычный hermes-профиль маркетолога полного цикла" not in distribution.lower():
        errors.append("distribution.yaml must describe the Russian-first marketer profile")
    soul = (ROOT / "SOUL.md").read_text(encoding="utf-8") if (ROOT / "SOUL.md").exists() else ""
    required = [
        "маркетолог полного цикла",
        "Пользовательский язык по умолчанию — русский",
        "Не выводи пользователю английские заголовки шаблонов",
        "Технические имена файлов, YAML-ключи, команды",
        "Telegram",
        "Instagram",
        "VK",
        "classified",
        "website audit",
        "YouTube SEO",
        "creator monetization",
        "read-only analytics",
        "launch plan",
        "генератор постов",
        "First pilot rule",
        "do not log into accounts",
        "do not publish",
        "do not guarantee sales",
    ]
    lower = soul.lower()
    for phrase in required:
        if phrase.lower() not in lower:
            errors.append(f"SOUL.md missing required phrase: {phrase}")
    localization = ROOT / "skills/marketing-operator/references/russian-localization.md"
    if localization.exists():
        localization_text = localization.read_text(encoding="utf-8")
        for phrase in (
            "Русский по умолчанию",
            "пользовательские ответы",
            "английские заголовки шаблонов",
            "Goal -> Цель",
            "Result -> Результат",
        ):
            if phrase not in localization_text:
                errors.append(f"russian-localization.md missing required phrase: {phrase}")
    skill = (ROOT / "skills/marketing-operator/SKILL.md").read_text(encoding="utf-8") if (ROOT / "skills/marketing-operator/SKILL.md").exists() else ""
    for phrase in ("Русский язык по умолчанию", "references/russian-localization.md", "## Результат", "## Следующий шаг"):
        if phrase not in skill:
            errors.append(f"SKILL.md missing localization phrase: {phrase}")
    template_dir = ROOT / "skills/marketing-operator/templates"
    for name in REQUIRED_TEMPLATES:
        path = template_dir / name
        if path.exists() and "Пользовательский вывод по этому шаблону делай на русском" not in path.read_text(encoding="utf-8"):
            errors.append(f"{name} missing Russian output localization note")


def audit_public_distribution(errors: list[str]) -> None:
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        rel = path.relative_to(ROOT).as_posix()
        if path.suffix in {".pyc", ".pyo"}:
            errors.append(f"compiled bytecode file: {rel}")
            continue
        data = path.read_bytes()
        if b"\0" in data[:4096]:
            continue
        text = data.decode("utf-8", errors="ignore")
        for name, rx in PATTERNS.items():
            if rel in {"scripts/validate_marketer_distribution.py", "scripts/test_marketer_profile.py"}:
                continue
            if name == "private_runtime" and rel in {".gitignore", "README.md", "SECURITY.md", "CONTRIBUTING.md", "skills/marketing-operator/references/analytics-metrics.md"}:
                continue
            if name == "unsafe_autonomy" and rel in {"SOUL.md", "README.md", "SECURITY.md", "skills/marketing-operator/SKILL.md", "skills/marketing-operator/references/forbidden-claims.md"}:
                continue
            if rx.search(text):
                errors.append(f"{name}: {rel}")


def main() -> int:
    errors: list[str] = []
    validate_required_files(errors)
    validate_skill_frontmatter(errors)
    validate_content(errors)
    audit_public_distribution(errors)
    if errors:
        print("\n".join(errors))
        return 1
    print("marketer distribution validation: ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
