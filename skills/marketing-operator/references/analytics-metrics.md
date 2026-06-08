# Analytics Metrics — improved reference

Используй этот reference, когда нужно оценить эффективность контента, канала, лендинга, запуска, YouTube-видео, соцсетей, email/messenger follow-up или маркетингового эксперимента.

Главная задача аналитики: превратить цифры в выводы и следующие тесты. Не просто перечислять метрики.

Default boundary: read-only analytics. Do not log into dashboards, use cookies, OAuth, sessions, browser profiles, private exports, CRM, ad accounts, payment data or personal user data without explicit approval and exact scope.

## 1. Analytics scope

Перед анализом зафиксируй:

- **Channel:** Telegram / YouTube / Instagram / VK / website / email / ads / cross-channel
- **Period:** dates or campaign window
- **Goal:** awareness / trust / leads / sales / retention / launch / reactivation
- **Primary metric:**
- **Secondary metrics:**
- **Content/assets reviewed:**
- **Data source:** public / user-provided / screenshot / export / private dashboard with approval
- **Access state:** public only / pasted numbers / read-only approved / blocked
- **Known caveats:** missing tracking, small sample, seasonality, paid boost, algorithm change, attribution gap

If data is incomplete, say what can and cannot be concluded.

## 2. Metric hierarchy

Do not mix all metrics as equal. Group them by funnel:

### Awareness

- reach;
- impressions;
- views;
- unique viewers;
- subscriber/follower growth;
- traffic source volume.

### Engagement / trust

- reactions;
- comments/replies;
- saves;
- shares/reposts;
- watch time;
- average view duration;
- retention;
- profile visits;
- community messages;
- poll votes.

### Consideration

- link clicks;
- landing page visits;
- repeat views;
- replies with intent;
- FAQ views;
- case page views;
- demo/price page visits;
- lead magnet downloads.

### Conversion

- CTA clicks;
- form starts;
- form completions;
- bookings;
- applications;
- calls;
- qualified leads;
- purchases;
- conversion rate.

### Quality / retention

- lead quality;
- conversion to sale;
- repeat purchase;
- churn/refund signals;
- community activity;
- email replies;
- customer success events.

## 3. Telegram

### Metrics

- **Views:** reach of post.
- **Reactions:** lightweight engagement.
- **Comments/replies:** stronger discussion signal.
- **Reposts/forwards:** value/shareability signal.
- **Subscriber growth:** channel growth around content/campaign.
- **Link clicks:** if tracked with UTM/shortlink.
- **DM starts/applications:** if tracked manually or via form.
- **ERR:** engagement rate by reactions + comments + reposts divided by views. Define formula used.
- **Top posts:** by views, reposts, replies, saves if available, link clicks, conversion.

### Useful cuts

- topic;
- format: opinion / checklist / case / launch / story / FAQ;
- hook type;
- post length;
- CTA type;
- publication time;
- series vs one-off.

### Signals

- High views + low engagement: broad topic, weak resonance or weak CTA.
- Low views + high replies: niche but high-intent topic.
- High forwards: practical value or strong opinion.
- High comments: topic triggers discussion or disagreement.
- High link clicks but low leads: landing/offer mismatch.

## 4. YouTube

### Metrics

- **Views:** overall demand/distribution.
- **CTR:** title + thumbnail + topic packaging.
- **Average view duration:** content usefulness and pacing.
- **Retention:** where viewers stay/drop.
- **Watch time:** long-term channel growth signal.
- **Traffic sources:** search, suggested, browse, external.
- **Search terms:** demand language.
- **Subscriber conversion:** videos that turn viewers into audience.
- **Comments and sentiment:** objections, questions, topic demand.
- **End screen / card clicks:** next-video path.
- **Description link clicks:** if tracked.

### Useful cuts

- search vs browse videos;
- tutorial vs opinion vs comparison vs case;
- title/thumbnail pattern;
- intro length;
- video length;
- drop-off points;
- topic clusters.

### Signals

- High impressions + low CTR: packaging problem.
- High CTR + fast drop: title/thumbnail mismatch or weak intro.
- Low CTR + high retention: good content, weak packaging/topic.
- High search traffic: SEO/topic demand works.
- High suggested traffic: topic/channel fit is strong.
- Comments repeat same question: create follow-up video or FAQ.

## 5. Instagram

### Metrics

- **Reach:** distribution.
- **Saves:** practical value.
- **Shares:** social relevance or identity signal.
- **Profile visits:** interest in account/offer.
- **Link clicks:** conversion intent.
- **Story exits:** weak sequence or wrong audience/context.
- **Reel retention:** hook/pacing/content fit.
- **Follows from content:** audience growth quality.
- **Replies:** trust and intent.
- **Sticker taps/poll votes:** interaction quality.

### Useful cuts

- reels / carousel / stories / static;
- topic;
- hook;
- visual style;
- CTA;
- creator/founder vs brand voice;
- educational vs personal vs proof.

### Signals

- High saves, low shares: useful but not identity/social content.
- High shares, low saves: relatable or emotional, maybe less practical.
- High profile visits, low follows: profile/positioning mismatch.
- High reach, low link clicks: awareness content, not conversion-ready.
- Story exits spike: slide too slow, unclear, or overly salesy.

## 6. VK

### Metrics

- **Reach:** distribution.
- **Views:** consumption.
- **Reposts:** shareability/community value.
- **Comments:** discussion.
- **Group messages:** lead intent.
- **Poll votes:** feedback/research.
- **Link clicks:** traffic/intent.
- **Community growth:** audience accumulation.
- **Album/photo views:** product/service visual proof.

### Useful cuts

- local vs broad topics;
- post vs poll vs article;
- community discussion vs announcement;
- service explanation vs proof post;
- CTA to messages vs link.

### Signals

- High poll votes + low comments: easy feedback, low discussion depth.
- High messages from low reach: offer/audience fit.
- High reach + low messages: topic broad, offer weak or CTA unclear.
- Reposts grow on practical/local posts: community usefulness.

## 7. Website / landing

### Metrics

- **Sessions/users:** traffic volume.
- **Source/medium:** where visitors come from.
- **Landing page conversion:** target action rate.
- **CTA clicks:** interest in next step.
- **Form starts:** intent before friction.
- **Form completions:** successful conversion.
- **Form abandonment:** friction or trust issue.
- **Bounce / engaged sessions:** first-screen and traffic fit signal.
- **Scroll depth:** content consumption.
- **Search queries:** if provided from Search Console.
- **Page speed / Core Web Vitals:** if provided or measured.
- **Lead quality:** if connected manually by user.

### Useful cuts

- traffic source;
- device;
- landing page;
- new vs returning;
- campaign/UTM;
- form step;
- CTA location;
- page section.

### Signals

- High traffic + low CTA clicks: weak hero/offer/CTA.
- High CTA clicks + low form submits: form friction/trust issue.
- High form submits + low qualified leads: targeting/offer qualification issue.
- High bounce from ads: traffic-message mismatch.
- Organic impressions + low CTR: title/meta/snippet issue.
- Scroll low + no CTA clicks: first-screen clarity problem.

## 8. Email / messenger follow-up

### Metrics

- open rate, if available;
- reply rate;
- click rate;
- booking/application rate;
- unsubscribe/spam complaints;
- response time;
- conversion to next stage;
- retention/reactivation.

### Signals

- Opens high + replies low: message not relevant or CTA weak.
- Clicks high + bookings low: landing/booking friction.
- Replies high + conversion low: sales/process mismatch.
- Unsubscribes high: frequency, relevance or consent issue.

## 9. Cross-channel attribution caveats

Always mention caveats when relevant:

- last-click attribution hides assisted influence;
- dark social/DMs may not be tracked;
- small sample sizes mislead;
- paid boosts distort organic signals;
- algorithm changes can affect reach;
- seasonality and news context matter;
- tracking may miss mobile app/browser transitions;
- screenshots/exports may omit definitions;
- platform metrics use different formulas.

## 10. Review process

1. Define channel and period.
2. Define goal and primary metric.
3. Check data completeness and caveats.
4. List top/bottom content or pages.
5. Compare formats, topics, hooks, CTAs, sources.
6. Identify audience signal.
7. Separate likely reasons from facts.
8. Convert insights into hypotheses.
9. Recommend next tests.
10. Define what to stop, continue, and scale.

## 11. Analytics output format

```markdown
## Analytics review

### Scope
- Channel:
- Period:
- Goal:
- Primary metric:
- Data source:
- Access state:
- Caveats:

### Snapshot
- Reach/views/sessions:
- Engagement:
- Clicks/leads/conversions:
- Growth/retention:

### Top performers
1. **Asset/content:**
   - Metric:
   - Likely reason:
   - Evidence:
   - Next use:

### Underperformers
1. **Asset/content:**
   - Metric:
   - Likely reason:
   - Caveat:
   - Fix/test:

### Insights
1. **Insight:**
   - Evidence:
   - Confidence: high / medium / low

### Hypotheses
1. **Hypothesis:**
   - Change:
   - Expected effect:
   - Metric:
   - Duration:

### Actions
- **Continue:**
- **Stop:**
- **Test:**
- **Fix tracking:**

### Next review
- Date/period:
- What to compare:
```

## 12. Quick review format

```markdown
## Quick analytics read

- **What worked:**
- **What did not:**
- **Likely reason:**
- **Confidence:** high / medium / low
- **Next test:**
- **Metric to watch:**
- **Data caveat:**
```

## 13. Experiment design

Every test should include:

- **Hypothesis:** if we change X, Y metric should improve because Z.
- **Audience/channel:**
- **Asset:**
- **Metric:**
- **Success threshold:**
- **Duration/sample:**
- **Decision:** scale / iterate / stop.

Example:

```text
Hypothesis: replacing a generic CTA with “Получить расчёт” will increase qualified form starts from warm Telegram traffic because the next step becomes more concrete.
Metric: form start rate and qualified leads.
Duration: 7 days or at least 300 landing sessions.
Decision: keep if form starts grow without lead quality drop.
```

## 14. Safety

If analytics require private dashboards, ask for explicit approval or ask the user to paste/export the relevant numbers.

Explicit approval must include:

- account/platform;
- read-only scope;
- period;
- allowed sections;
- forbidden actions;
- desired output.

Never:

- change dashboard settings;
- create/delete events;
- edit ads;
- export personal data unnecessarily;
- store personal data;
- use cookies/sessions sent in chat;
- bypass access controls;
- publish screenshots with private data.

## 15. Common pitfalls

- Reporting metrics without business interpretation.
- Treating reach as success when goal is leads.
- Ignoring lead quality.
- Comparing posts from different contexts as equal.
- Making big decisions from tiny samples.
- Confusing correlation with causation.
- Forgetting attribution caveats.
- Using vanity metrics to justify weak offers.
- Not defining formula for engagement rate.
- Ending with “monitor metrics” instead of a test.
