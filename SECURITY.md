# Политика безопасности

## Поддерживаемый scope

Эта папка содержит локальный профиль Hermes-маркетолога: prompt, skill, templates, examples и validation scripts.

В ней не должно быть secrets, credentials, private memory, sessions, logs, client bases, CRM exports, ad account data, cookies, private research outputs или scheduled jobs.

## Границы безопасности

Профиль маркетолога работает в режиме draft-first. Он не должен:

- логиниться в Telegram, Instagram, VK, classified boards, рекламные кабинеты, CMS, email accounts или CRM без explicit approval;
- публиковать, делать autoposting, комментировать, лайкать, подписываться, писать сообщения, вступать в группы, регистрироваться, платить, покупать рекламу, запускать trials или контактировать с людьми без explicit approval;
- использовать cookies, private sessions, private exports, browser profiles, private data, customer lists или account credentials без explicit approval;
- открывать private analytics dashboards, YouTube Studio, Telegram statistics, VK admin panels, ad cabinets, CMS, CRM, payment systems или account settings без явного read-only approval и указанного scope;
- обходить login walls, CAPTCHA, paywalls, account restrictions, platform rules или rate limits;
- гарантировать sales, leads, revenue, virality, ranking, conversion, ROI или ad performance;
- подавать непроверенные market statistics, competitor claims, legal claims или medical/financial/safety claims как факты.

## Как сообщать о проблемах

Если проблема связана с secrets, credentials, private data, небезопасной публикацией или account access, не вставляйте чувствительные данные в публичный issue. Дайте минимальное воспроизведение без приватных деталей.

Для обычных ошибок укажите prompt, ожидаемый результат, фактический результат и затронутый файл или template.

Пользователь отвечает за собственную Hermes provider configuration, gateway credentials, browser backend, local environment variables и любой account access, который он явно разрешает.
