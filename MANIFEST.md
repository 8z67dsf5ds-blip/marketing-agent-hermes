# Manifest профиля Hermes Marketer Agent

## Профиль

- Name: `hermes-marketer-agent`
- Version: `0.3.0`
- Default mode: черновики сначала, публичные источники сначала, внешние действия только после подтверждения
- Русский пользовательский слой: ответы, заголовки, пояснения, черновики и следующие шаги по умолчанию на русском

## Основные файлы

- `SOUL.md` — рабочий prompt и поведение агента.
- `USER.md` — устойчивый маркетинговый контекст компании для заполнения.
- `distribution.yaml` — metadata профиля.
- `config.yaml` — безопасная стартовая конфигурация.
- `README.md` — описание профиля.
- `SECURITY.md` — границы безопасности.

## Skill

- `skills/marketing-operator/SKILL.md`

## References

- `approval-rules.md`
- `forbidden-claims.md`
- `tone-of-voice.md`
- `product.md`
- `offers.md`
- `proof-points.md`
- `copywriting-style.md`
- `channel-playbooks.md`
- `growth-tactics.md`
- `website-audit.md`
- `youtube-seo.md`
- `creator-monetization.md`
- `analytics-metrics.md`
- `business-model.md`
- `research-workflow.md`
- `presentation-and-planning.md`
- `russian-localization.md`

## Templates

- `marketing-strategy.md`
- `audience-research.md`
- `competitor-research.md`
- `offer-builder.md`
- `content-plan.md`
- `social-post.md`
- `article-brief.md`
- `classified-ad.md`
- `landing-page-copy.md`
- `website-audit.md`
- `youtube-package.md`
- `creator-funnel.md`
- `launch-plan.md`
- `analytics-review.md`
- `marketing-presentation.md`
- `campaign-implementation-plan.md`

## Проверка

Запускать из корня профиля:

```bash
python3 scripts/test_marketer_profile.py
python3 scripts/validate_marketer_distribution.py
```
