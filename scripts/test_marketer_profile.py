#!/usr/bin/env python3
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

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
    "skills/marketing-operator/templates/marketing-strategy.md",
    "skills/marketing-operator/templates/audience-research.md",
    "skills/marketing-operator/templates/competitor-research.md",
    "skills/marketing-operator/templates/offer-builder.md",
    "skills/marketing-operator/templates/content-plan.md",
    "skills/marketing-operator/templates/social-post.md",
    "skills/marketing-operator/templates/article-brief.md",
    "skills/marketing-operator/templates/classified-ad.md",
    "skills/marketing-operator/templates/landing-page-copy.md",
    "skills/marketing-operator/templates/website-audit.md",
    "skills/marketing-operator/templates/youtube-package.md",
    "skills/marketing-operator/templates/launch-plan.md",
    "skills/marketing-operator/templates/marketing-presentation.md",
    "skills/marketing-operator/templates/campaign-implementation-plan.md",
    "skills/marketing-operator/templates/creator-funnel.md",
    "skills/marketing-operator/templates/analytics-review.md",
    "skills/marketing-operator/references/copywriting-style.md",
    "skills/marketing-operator/references/channel-playbooks.md",
    "skills/marketing-operator/references/growth-tactics.md",
    "skills/marketing-operator/references/website-audit.md",
    "skills/marketing-operator/references/youtube-seo.md",
    "skills/marketing-operator/references/creator-monetization.md",
    "skills/marketing-operator/references/analytics-metrics.md",
    "skills/marketing-operator/references/business-model.md",
    "skills/marketing-operator/references/research-workflow.md",
    "skills/marketing-operator/references/presentation-and-planning.md",
    "skills/marketing-operator/references/russian-localization.md",
    "skills/marketing-operator/references/approval-rules.md",
    "skills/marketing-operator/references/forbidden-claims.md",
    "skills/marketing-operator/references/tone-of-voice.md",
    "skills/marketing-operator/references/product.md",
    "skills/marketing-operator/references/offers.md",
    "skills/marketing-operator/references/proof-points.md",
    "examples/full-stack-marketing-strategy.md",
    "examples/telegram-vk-instagram-content-plan.md",
    "scripts/validate_marketer_distribution.py",
]

REQUIRED_SOUL_PHRASES = [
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

REQUIRED_RUSSIAN_LOCALIZATION_PHRASES = [
    "Русский по умолчанию",
    "пользовательские ответы",
    "английские заголовки шаблонов",
    "технические идентификаторы",
    "Goal -> Цель",
    "Audience -> Аудитория",
    "Result -> Результат",
    "Next move -> Следующий шаг",
]

REQUIRED_TEMPLATE_HEADINGS = {
    "skills/marketing-operator/templates/marketing-strategy.md": [
        "Business goal",
        "Audience",
        "Positioning",
        "Channels",
        "Next move",
    ],
    "skills/marketing-operator/templates/content-plan.md": [
        "Content calendar",
        "Channel",
        "CTA",
        "Funnel stage",
    ],
    "skills/marketing-operator/templates/social-post.md": [
        "Channel",
        "Hook",
        "Post draft",
        "CTA",
    ],
    "skills/marketing-operator/templates/competitor-research.md": [
        "Research scope",
        "Competitor profile",
        "Positioning gap",
        "Source ledger",
    ],
    "skills/marketing-operator/templates/offer-builder.md": [
        "Offer context",
        "Offer readiness check",
        "Offer variants",
        "Approval checklist",
    ],
    "skills/marketing-operator/templates/website-audit.md": [
        "Overall score",
        "SEO",
        "Performance",
        "Conversion",
        "Action plan",
    ],
    "skills/marketing-operator/templates/youtube-package.md": [
        "Title options",
        "Recommended title",
        "Description",
        "Timestamps",
        "Upload tags",
    ],
    "skills/marketing-operator/templates/launch-plan.md": [
        "Launch goal",
        "Audience",
        "Offer",
        "Launch timeline",
        "Metrics",
    ],
    "skills/marketing-operator/templates/analytics-review.md": [
        "Channel",
        "Period",
        "Top content",
        "Insights",
        "Next tests",
    ],
}

REQUIRED_REFERENCE_PHRASES = {
    "skills/marketing-operator/references/copywriting-style.md": [
        "Anti-AI cliches",
        "strong verbs",
        "channel rhythm",
    ],
    "skills/marketing-operator/references/growth-tactics.md": [
        "SEO",
        "CRO",
        "paid growth",
        "community",
    ],
    "skills/marketing-operator/references/creator-monetization.md": [
        "free to paid",
        "launch sequence",
        "pricing",
    ],
    "skills/marketing-operator/references/analytics-metrics.md": [
        "ERR",
        "CTR",
        "retention",
        "read-only",
    ],
    "skills/marketing-operator/references/approval-rules.md": [
        "Approval must specify",
        "Requires explicit approval",
        "Never do",
    ],
    "skills/marketing-operator/references/forbidden-claims.md": [
        "Forbidden Claims",
        "guaranteed sales",
        "Safer alternatives",
    ],
    "skills/marketing-operator/references/tone-of-voice.md": [
        "Brand voice",
        "Words we use",
        "Words we avoid",
    ],
    "skills/marketing-operator/references/product.md": [
        "Product context",
        "What we sell",
        "What is not included",
    ],
    "skills/marketing-operator/references/offers.md": [
        "Approved offers",
        "Offer status",
        "CTA",
    ],
    "skills/marketing-operator/references/proof-points.md": [
        "Approved proof",
        "Proof gaps",
        "Do not invent",
    ],
}


def read(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")


def assert_required_files(errors: list[str]) -> None:
    for rel in REQUIRED_FILES:
        if not (ROOT / rel).is_file():
            errors.append(f"missing required file: {rel}")


def assert_distribution(errors: list[str]) -> None:
    path = ROOT / "distribution.yaml"
    if not path.exists():
        return
    text = read("distribution.yaml")
    if "name: hermes-marketer-agent" not in text:
        errors.append("distribution.yaml must name hermes-marketer-agent")
    if "русскоязычный hermes-профиль маркетолога полного цикла" not in text.lower():
        errors.append("distribution.yaml must describe the Russian-first full-cycle marketer")


def assert_skill_frontmatter(errors: list[str]) -> None:
    path = ROOT / "skills/marketing-operator/SKILL.md"
    if not path.exists():
        return
    text = read("skills/marketing-operator/SKILL.md")
    if not text.startswith("---"):
        errors.append("marketing skill missing opening frontmatter delimiter")
        return
    match = re.search(r"\n---\s*\n", text[3:])
    if not match:
        errors.append("marketing skill missing closing frontmatter delimiter")
        return
    frontmatter = text[3 : match.start() + 3]
    if not re.search(r"(?m)^name:\s*marketing-operator\s*$", frontmatter):
        errors.append("marketing skill frontmatter must set name: marketing-operator")
    if not re.search(r"(?m)^description:\s*.+", frontmatter):
        errors.append("marketing skill frontmatter must include description")


def assert_russian_localization(errors: list[str]) -> None:
    for rel, phrases in {
        "skills/marketing-operator/references/russian-localization.md": REQUIRED_RUSSIAN_LOCALIZATION_PHRASES,
        "skills/marketing-operator/SKILL.md": [
            "Русский язык по умолчанию",
            "references/russian-localization.md",
            "пользовательские заголовки",
            "## Результат",
            "## Следующий шаг",
        ],
        "README.md": [
            "Русский по умолчанию",
            "Профиль маркетолога",
        ],
        "MANIFEST.md": [
            "Русский пользовательский слой",
            "черновики сначала",
        ],
    }.items():
        if not (ROOT / rel).exists():
            continue
        text = read(rel)
        for phrase in phrases:
            if phrase not in text:
                errors.append(f"{rel} missing localization phrase: {phrase}")


def assert_safety_text(errors: list[str]) -> None:
    if not (ROOT / "SOUL.md").exists():
        return
    soul = read("SOUL.md")
    lower = soul.lower()
    for phrase in REQUIRED_SOUL_PHRASES:
        if phrase.lower() not in lower:
            errors.append(f"SOUL.md missing required phrase: {phrase}")
    security = read("SECURITY.md") if (ROOT / "SECURITY.md").exists() else ""
    for phrase in ("cookies", "autoposting", "private data", "explicit approval"):
        if phrase not in security.lower():
            errors.append(f"SECURITY.md missing safety phrase: {phrase}")


def assert_template_headings(errors: list[str]) -> None:
    for rel, headings in REQUIRED_TEMPLATE_HEADINGS.items():
        path = ROOT / rel
        if not path.exists():
            continue
        text = read(rel)
        if "Пользовательский вывод по этому шаблону делай на русском" not in text:
            errors.append(f"{rel} missing Russian output localization note")
        for heading in headings:
            if heading not in text:
                errors.append(f"{rel} missing heading/text: {heading}")


def assert_reference_phrases(errors: list[str]) -> None:
    for rel, phrases in REQUIRED_REFERENCE_PHRASES.items():
        path = ROOT / rel
        if not path.exists():
            continue
        text = read(rel)
        lower = text.lower()
        for phrase in phrases:
            if phrase.lower() not in lower:
                errors.append(f"{rel} missing reference phrase: {phrase}")


def assert_no_private_runtime(errors: list[str]) -> None:
    skip_path_parts = {".git"}
    banned_path_parts = {"__pycache__", ".pytest_cache", "sessions", "memories"}
    secret_rx = re.compile(
        r"(?i)(api[_-]?key|secret|password|passwd|token|session_string|api_hash)\s*[:=]\s*[\"'][^\"']{6,}[\"']"
    )
    for path in ROOT.rglob("*"):
        rel_parts = set(path.relative_to(ROOT).parts)
        if rel_parts & skip_path_parts:
            continue
        if rel_parts & banned_path_parts:
            errors.append(f"private/runtime path should not be included: {path.relative_to(ROOT)}")
        if not path.is_file():
            continue
        if path.suffix in {".pyc", ".pyo"}:
            errors.append(f"compiled bytecode should not be included: {path.relative_to(ROOT)}")
            continue
        if b"\0" in path.read_bytes()[:4096]:
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        if secret_rx.search(text):
            errors.append(f"possible secret assignment in {path.relative_to(ROOT)}")


def main() -> int:
    errors: list[str] = []
    assert_required_files(errors)
    assert_distribution(errors)
    assert_skill_frontmatter(errors)
    assert_russian_localization(errors)
    assert_safety_text(errors)
    assert_template_headings(errors)
    assert_reference_phrases(errors)
    assert_no_private_runtime(errors)
    if errors:
        print("\n".join(errors))
        return 1
    print("marketer profile smoke test: ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
