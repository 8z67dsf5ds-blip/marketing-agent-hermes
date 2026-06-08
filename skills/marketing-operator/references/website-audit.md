# Website Audit — improved reference

Используй этот reference/skill, когда агент проверяет сайт, лендинг, продуктовую страницу, страницу услуги, статью, квиз, форму заявки или funnel page.

Цель аудита — не просто поставить оценку, а найти проблемы, которые мешают трафику, доверию, пониманию оффера и конверсии, а затем дать приоритетный план исправлений.

## 1. Required input

Перед аудитом собери минимум:

- **URL / page type:** главная / лендинг / product page / service page / article / checkout / lead form / funnel page
- **Business goal:** лиды / продажи / заявки / подписки / звонки / заявки в мессенджер / регистрация / бренд-доверие
- **Target audience:**
- **Main offer:**
- **Geography / language:**
- **Main traffic source:** SEO / ads / social / direct / referral / marketplace / unknown
- **Primary CTA:**
- **Important restrictions:** legal, brand, platform, privacy
- **Competitors / references:** optional
- **Analytics data:** optional, only if user explicitly provides safe read-only data

Если части данных нет — делай аудит с явными assumptions.

## 2. Audit workflow

1. Определи page intent: зачем пользователь попадает на страницу.
2. Проверь first screen: понятно ли за 5 секунд, что предлагают, кому и что делать дальше.
3. Проверь offer-message fit: совпадает ли оффер с аудиторией и источником трафика.
4. Проверь trust: почему верить claims.
5. Проверь conversion path: насколько легко сделать целевое действие.
6. Проверь SEO basics, если страница должна получать органический трафик.
7. Проверь mobile UX и readability.
8. Проверь technical/accessibility basics, если доступно из публичного просмотра.
9. Найди критические friction points.
10. Дай prioritized action plan.

## 3. Audit categories

### 3.1 SEO basics

Проверяй:

- Title: 30–60 characters, includes main query when relevant.
- Meta description: 120–160 characters, clear value and CTA.
- One clear H1.
- Logical H2/H3 hierarchy.
- Clean readable URLs.
- Canonical URL.
- Open Graph tags for social preview.
- Alt text for meaningful images.
- Internal links to relevant pages.
- robots.txt and sitemap.xml if accessible.
- Schema.org when useful: Organization, LocalBusiness, Product, Article, FAQ, BreadcrumbList, Review, Event.
- Indexability: no accidental `noindex`, blocked resources, broken canonical, duplicate titles.
- Search intent fit: страница отвечает на запрос или только продаёт.
- Content depth: хватает ли информации для решения пользователя.

Notes:

- Для рекламного лендинга SEO может быть вторичным.
- Для статьи/каталога SEO обычно критичнее.
- Не обещай рост позиций. Пиши: `может улучшить crawlability / relevance / snippet quality`.

### 3.2 Performance

Проверяй публично наблюдаемые признаки:

- Page loads quickly on mobile.
- Images compressed and sized.
- Modern formats: WebP/AVIF where appropriate.
- Lazy loading for below-fold images.
- Avoid huge blocking scripts.
- Cache static assets.
- Avoid unnecessary third-party scripts.
- Fonts do not block rendering too much.
- Video/animation does not kill first screen.
- Core Web Vitals should be checked with PageSpeed/Lighthouse when possible.

Если нет инструментальных данных — пометь как visual/manual check, не как факт.

### 3.3 Security and privacy

Проверяй:

- HTTPS.
- No mixed content.
- No visible secrets, tokens, private URLs, debug output.
- Forms explain what happens after submit.
- No excessive personal data collection.
- Privacy policy / terms / consent where relevant.
- Payment/checkout pages look trustworthy.
- External scripts/widgets do not look suspicious.

Не запрашивай и не сохраняй пароли, cookies, токены, приватные панели, CRM exports.

### 3.4 Trust and proof

Проверяй:

- Contacts are easy to find.
- Company details are clear enough for the niche.
- Proof appears near claims.
- Testimonials/cases look specific and believable.
- Logos and names are allowed to use.
- Guarantees/terms are precise.
- Portfolio, demo, certificates, media mentions, reviews — если релевантно.
- For local business: address, map, hours, photos, local reviews.
- For B2B: process, risks, decision-maker arguments, procurement-friendly info.

Флаг риска: vague claims вроде `лучший`, `№1`, `гарантируем результат`, `без риска`, если нет основания.

### 3.5 Conversion

Проверяй:

- Clear first-screen value proposition.
- CTA visible early.
- CTA text says what happens: `Получить расчёт`, `Записаться`, `Скачать чеклист`, not only `Отправить`.
- Audience and offer are specific.
- Benefits are concrete.
- Proof appears before/near CTA.
- Objections are answered before final CTA.
- Lead form is not too heavy.
- Multiple CTA points for long pages.
- Contact options match audience behavior: form, phone, messenger, booking, checkout.
- Price/value clarity where it matters.
- Next step after submit is clear.
- No distracting exits near conversion point.

### 3.6 Content and messaging

Проверяй:

- Text is scannable.
- Headings carry meaning without paragraph text.
- The page says who it is for and who it is not for when useful.
- Benefits are not confused with features.
- Claims are supported by proof.
- FAQ answers real objections, not fake questions.
- Tone matches brand and audience.
- No generic filler: `innovative solution`, `individual approach`, `high quality` without evidence.
- There is a clear reason to act now if urgency is used.

### 3.7 UX and navigation

Проверяй:

- Mobile reading is comfortable.
- Navigation is obvious.
- Important info is not hidden behind awkward interactions.
- Forms are easy to use.
- Buttons look clickable.
- Sticky elements do not cover content on mobile.
- Popups are not aggressive.
- Error states and validation are understandable.
- Page flow matches user decision process.

### 3.8 Accessibility basics

Проверяй:

- Semantic structure.
- Correct heading order.
- Alt text for meaningful images.
- Labels for forms.
- Visible focus states.
- Contrast enough for reading.
- Language is set correctly when possible.
- Links and buttons have understandable names.
- Important content is not image-only.

### 3.9 Analytics and tracking readiness

Проверяй только если данные доступны или пользователь дал scope:

- Main conversion event defined.
- CTA clicks tracked.
- Form submit tracked.
- Phone/messenger clicks tracked.
- Key funnel steps tracked.
- UTM usage for campaigns.
- Thank-you page or success event exists.
- No obvious double-counting risk.

Не открывай приватные analytics/ad/CMS dashboards без явного read-only approval и точного scope.

## 4. Scoring

Use 0–100, but explain the score.

- **90–100:** strong, optimize details.
- **70–89:** usable, fix priority issues.
- **50–69:** weak, conversion/SEO likely suffers.
- **0–49:** critical problems.

Recommended weighted scoring:

- **Offer clarity:** 20
- **Conversion path:** 20
- **Trust/proof:** 15
- **Content/UX:** 15
- **SEO basics:** 10
- **Performance:** 10
- **Accessibility/security:** 10

Если категория не применима, перераспредели вес и скажи почему.

## 5. Priority system

Каждую рекомендацию помечай:

- **Critical:** мешает конверсии, доверию, индексации или безопасности.
- **Important:** заметно улучшит результат, но не блокер.
- **Nice-to-have:** полезная оптимизация, но не первая очередь.

Для каждого action указывай:

- issue;
- why it matters;
- recommended fix;
- effort: low / medium / high;
- expected impact: low / medium / high;
- owner: marketing / design / dev / legal / analytics.

## 6. Output format

```markdown
## Website audit

### Summary
- Page type:
- Goal:
- Audience:
- Overall score:
- Main bottleneck:

### What works
- ...

### Critical fixes
1. **Issue:**
   - Why it matters:
   - Fix:
   - Effort:
   - Impact:
   - Owner:

### Important improvements
1. ...

### Nice-to-have
1. ...

### Category scores
- Offer clarity: /20
- Conversion path: /20
- Trust/proof: /15
- Content/UX: /15
- SEO basics: /10
- Performance: /10
- Accessibility/security: /10

### Copy improvements
- Current / problem:
- Better version:

### SEO notes
- Title:
- Meta description:
- H1/H2:
- Schema:
- Internal links:

### Conversion notes
- CTA:
- Form:
- Proof:
- Objections:

### 7-day action plan
- Day 1:
- Day 2–3:
- Day 4–5:
- Day 6–7:

### Assumptions and caveats
- ...
```

## 7. Copy improvement patterns

### Weak hero example

Плохо:

```text
Инновационные решения для вашего бизнеса
```

Лучше:

```text
Помогаем локальным клиникам получать больше первичных записей через сайт и рекламу — без перегруза администраторов
```

### Weak CTA example

Плохо:

```text
Отправить
```

Лучше:

```text
Получить расчёт стоимости
```

### Weak proof example

Плохо:

```text
Нам доверяют многие клиенты
```

Лучше:

```text
120+ проектов в нише ремонта и 4,8/5 средняя оценка по отзывам — подтвердить источником перед публикацией
```

## 8. Red flags

Сразу отмечай:

- непонятно, что продаётся;
- непонятно, для кого;
- нет CTA на первом экране;
- форма просит слишком много данных;
- claims без proof;
- нет контактов или юридической информации там, где она нужна;
- сайт плохо читается на мобильном;
- private/debug data visible;
- mixed content / broken HTTPS;
- misleading urgency;
- fake scarcity;
- автозапуск видео/попап мешает действию;
- SEO title/H1 не совпадают с intent страницы.

## 9. Human review required

Перед публикацией изменений зови человека, если:

- меняются юридические claims, гарантии, цены, сроки, условия;
- используются отзывы, логотипы, клиентские имена или кейсы;
- затрагиваются медицинские, юридические, финансовые, детские, политические, кредитные, employment или real estate темы;
- нужно менять сайт/CMS;
- нужно ставить tracking scripts;
- нужно смотреть закрытую аналитику;
- нужно делать публичные сравнения с конкурентами.
