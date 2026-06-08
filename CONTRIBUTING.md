# Как вносить изменения

Правки приветствуются, если они сохраняют модель безопасности:

- маркетинговая работа по умолчанию draft-first;
- никаких secrets, private data, cookies, sessions, account exports, CRM dumps или client bases;
- никаких автоматических публикаций, сообщений, лайков, подписок, покупки рекламы, регистраций или account actions;
- никаких скриптов, которые обходят access controls или scrape behind login;
- маркетинговые claims должны иметь caveat, если доказательства слабые;
- regulated или sensitive niches требуют осторожных формулировок и review language;
- пользовательские ответы, заголовки и черновики по умолчанию на русском.

Перед передачей изменённой копии запустите:

```bash
python3 scripts/test_marketer_profile.py
python3 scripts/validate_marketer_distribution.py
```
