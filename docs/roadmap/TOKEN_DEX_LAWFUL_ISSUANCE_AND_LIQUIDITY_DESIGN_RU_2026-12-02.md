# Законный выпуск токена, DEX-ликвидность и безопасная flashloan-архитектура
## Дополнение к master roadmap — 2026-12-02

**Связанные PR:** [Studious Pancake #724](https://github.com/BobIvans/studious-pancake/pull/724), [Miniature Inference #21](https://github.com/BobIvans/miniature-infrence/pull/21), [MI300X benchmark #19](https://github.com/BobIvans/miniature-infrence/pull/19), [Hermes worker #18](https://github.com/BobIvans/miniature-infrence/pull/18), [RepoIntel capsule consumer #16](https://github.com/BobIvans/miniature-infrence/pull/16).

**Тип документа:** исследовательский и продуктовый дизайн; не юридическое заключение, не заявка CASP, не white paper, не распоряжение на эмиссию, не разрешение на торговлю или заём.

**Текущий статус:** documentation-only. Не выпускать токен, не создавать пул, не размещать ордера, не подключать кошелёк, не запускать flashloan, не подписывать/отправлять транзакции, не заказывать GPU/облачную машину и не тратить кредиты без отдельного подтверждения.

---

## 1. Главное решение: компанией можно управлять, рыночную цену нельзя «назначить»

Нужно разделить три разных вещи:

1. **Контролируемые параметры продукта:** эмиссия по заранее опубликованным правилам, vesting, treasury governance, комиссии протокола, лимиты риска, circuit breakers, версии контрактов, порядок обновления и остановки.
2. **Рыночное ценообразование:** цена формируется встречным спросом/предложением, резервами AMM, заявками и арбитражем. Эмитент может задать прозрачную начальную цену/соотношение резервов при создании пула, но после открытия рынка не может законно обещать или искусственно поддерживать выбранную котировку.
3. **Запрещённое воздействие:** фиктивный объём, self-trading, wash trades, spoofing/layering, вводящие в заблуждение ордера/отмены, скрытая координация связанных кошельков, ложные заявления о резервах/спросе/доходности, искусственное закрепление цены и манипуляция oracle.

MiCA Article 91 запрещает действия и попытки манипулирования, в том числе ложные/вводящие в заблуждение сигналы спроса, предложения или цены, искусственный ценовой уровень, фиктивные устройства/сделки и вводящую в заблуждение публичную информацию. Это не становится допустимым оттого, что токен выпущен самой компанией или сделки выполняются через собственный DEX.

**Принцип проекта:** не строить «команду управления ценой». Строить прозрачную token-governance, bona-fide liquidity, независимое price discovery и защиту пользователей/оракулов.

---

## 2. Сначала определить правовую классификацию токена

Нельзя выбирать режим по маркетинговому названию «utility», «governance», «community» или «DEX token». Анализируются реальные права держателя, обещания, экономика, механика погашения, лицо эмитента, способ предложения, листинг и роль компании.

### 2.1 Токен, отличный от ART и EMT

Если это fungible token, не привязанный к корзине активов или одной официальной валюте, он может попадать в категорию иных crypto-assets по MiCA. Для публичного предложения или допуска к торгам обычно нужна юридическая persona эмитента, crypto-asset white paper, уведомление компетентного органа и публикация документов/маркетинговых материалов в установленном порядке. Существуют только конкретные законные исключения; проверять их нужно по фактической структуре предложения, а не считать применимыми заранее.

Latvijas Banka обновила свой порядок для иных токенов 1 октября 2026 года. Её текущая инструкция указывает на white paper по Article 6 и уведомление по Article 8 MiCA перед публичным предложением или запросом допуска к торгам.

### 2.2 Asset-referenced token и e-money token

Если токен пытается поддерживать стабильную стоимость через корзину активов/прав или одну официальную валюту, он может стать ART или EMT. Для них действует отдельный режим эмитента и авторизации; EMT не является обычным utility token. Не проектировать «стейблкоин» под видом utility token.

### 2.3 Возможный финансовый инструмент

Если токен фактически даёт права на акции, долговые требования, долю прибыли, дивиденды, доход от управленческих усилий или иные инвестиционные права, он может оказаться финансовым инструментом вне MiCA и подпасть под MiFID II, правила предложения ценных бумаг и инвестиционных услуг. Не обещать держателям токена долю выручки/прибыли компании без отдельного анализа классификации и prospectus/placement режима.

### 2.4 DEX не автоматически исключён из MiCA

MiCA не охватывает crypto-asset services, предоставляемые полностью децентрализованно и без посредника. Но это не автоматическое исключение для проекта, написавшего smart contract:
- ESMA/Еврокомиссия указывают, что листинг токенов на DEX в ЕС может составлять публичное предложение;
- является ли площадка действительно fully decentralised и работает ли она без intermediary, компетентные органы оценивают case-by-case;
- контролируемый фронтенд, административные ключи, управление маршрутизацией/исполнением, custody, fee collection, discretionary order handling, клиентская поддержка и маркетинг могут изменить фактическую оценку роли оператора.

Не публиковать «MiCA не применяется, потому что у нас DEX» без письменного заключения юриста и, где уместно, предварительного обсуждения с Latvijas Banka.

### 2.5 CASP-периметр в Латвии

Latvijas Banka указывает, что профессиональное оказание таких услуг, как custody, эксплуатация торговой платформы, обмен crypto-assets на деньги/другие crypto-assets, исполнение ордеров, размещение, приём/передача ордеров и crypto-asset transfer, требует соответствующей авторизации CASP по MiCA, если не действует применимое исключение.

**P0 до mainnet:** классификационное заключение по токену; карта ролей issuer/operator/developer/front-end/market maker; анализ MiCA/MiFID/AML/sanctions/consumer protection/data protection/tax; письменное подтверждение разрешённой операционной модели. Не запускать custody, exchange, order execution, order transmission или client asset handling до разрешения.

---

## 3. Законная DEX-модель: по этапам, без ручной фиксации цены

### Stage A — read-only market intelligence (предпочтительная первая продажа)

Сначала продавать не токен и не торговлю, а:
- независимую агрегацию публичных рыночных данных с правами на их использование;
- cross-DEX quote comparison для одинакового amount и временного окна;
- slippage/depth/fee/capital evidence;
- flashloan repayment feasibility и exact route-cost analysis;
- исторический replay, risk alerts и market-integrity monitoring;
- API/отчёт/dashboard без подписания и исполнения транзакций.

Это согласуется с FAST LANE из PR #724: один Solana CPMM market, exact evidence, read-only quote comparison, затем sender-free paper. Не заявлять результат как live arbitrage или гарантированную доходность.

### Stage B — testnet/devnet DEX

На тестовой сети можно проверить:
- AMM math и invariant tests;
- initial pool ratio как прозрачную стартовую настройку, без обещания будущей цены;
- LP deposit/withdrawal, fee accounting, slippage limits и minimum-out;
- TWAP/independent-oracle safeguards, staleness and deviation checks;
- circuit breakers, pool pause semantics и timelocked parameter updates;
- события, воспроизводимость, upgrade authority и multisig governance;
- adversarial tests: flashloan price distortion, thin liquidity, oracle staleness, reentrancy, rounding, sandwich/MEV, token extensions.

Testnet liquidity должна быть явно обозначена как synthetic/test liquidity. Она не доказывает mainnet depth, customer demand, production safety или цену.

### Stage C — mainnet только после правовых и технических ворот

Перед mainnet:
1. Юрист письменно классифицировал токен и DEX-роль каждой компании/физлица.
2. Решено, нужна ли CASP authorisation/уведомление white paper/иное разрешение; оно получено до регулируемой деятельности.
3. Независимый security audit и remediation закрыты.
4. Multisig, timelock, disclosed admin powers, emergency stop и incident response прошли rehearsal.
5. Token allocations, vesting, treasury, LP ownership, conflicts of interest и unlock schedule раскрыты.
6. Независимый price reference, liquidity minimums и oracle controls настроены; spot цена одного тонкого пула не считается справедливой стоимостью.
7. Пользовательские средства не принимаются/не хранятся и ордера не исполняются до разрешения на соответствующую услугу.
8. Установлены market-abuse monitoring, logs, escalation и reporting responsibilities, если компания профессионально устраивает/исполняет сделки.

---

## 4. Что допускается в прозрачной tokenomics и liquidity policy

Допустимые направления для проектирования (каждое требует отдельной юридической/налоговой оценки):
- фиксированный или ограниченный maximum supply, публичный mint authority и проверяемые условия изменения;
- предсказуемый emission schedule, vesting и timelock для команды/treasury/investors;
- disclosure всех связанных кошельков, LP-позиций, treasury и конфликтов;
- публичные параметры протокольных комиссий и чёткое описание направления fee revenue;
- bona-fide двухсторонняя ликвидность с опубликованным диапазоном инвентаря, спредом, exposure limits и риском потерь;
- независимые reference prices и проверяемые методики оценки;
- governance через multisig/timelock с публичным журналом действий;
- circuit breakers при устаревшем оракуле, чрезмерном отклонении цены, низкой ликвидности или anomalous flow.

Не включать:
- цель «держать токен на €X» или обещание минимальной рыночной цены;
- скрытый market-making кошельками аффилированных лиц;
- сделки компании между собственными кошельками ради объёма/рейтинга;
- автоматические покупки/сжигания, мотивированные исключительно удержанием искусственного уровня цены;
- манипуляцию spot oracle через flashloan;
- fake TVL/liquidity, wash volume, spoof/cancel patterns, pump groups или вводящую в заблуждение рекламу;
- выпуск токена как замаскированную долю в компании без правовой классификации.

**Market making:** только настоящие, риск-ограниченные, документированные котировки по независимому reference price; раскрывать принципиальные конфликты; не self-cross; не использовать related wallets для создания ложного спроса/оборота. Article 92 MiCA требует у лиц, профессионально организующих/исполняющих crypto-asset transactions, эффективные системы предотвращения/выявления market abuse и уведомления о разумных подозрениях компетентному органу.

---

## 5. Flashloan: только реальная экономика, не «price-control primitive»

Разрешённая исследовательская модель:
- атомарный borrow → swap/route → repay в одной транзакции/эквивалентном атомарном исполнении там, где конкретный протокол это реально поддерживает;
- прибыль считается после всех подтверждённых swap fees, lender premium, slippage, priority/compute fees, rent и иных затрат;
- каждый raw input amount получает новую актуальную котировку; нельзя масштабировать snapshot quote умножением;
- точные pool/token/vault IDs, decimals, token-program semantics, rooted state и transaction simulation обязательны;
- no route считается доступным только на основании TVL, рекламируемой liquidity или документации lender;
- если atomicity, capital capacity или repayment не доказаны — статус UNKNOWN/BLOCKED, а не paper success.

Flashloan нельзя использовать, чтобы:
- временно искажать spot price или oracle;
- создавать фиктивную ликвидность/объём;
- имитировать торговый интерес;
- направлять искусственную цену в другие протоколы;
- проводить self-trading или манипулировать рынком.

Сохранять hard gate:
`live_enabled=false`
`sign_enabled=false`
`send_enabled=false`
`execution_authority=NONE`

---

## 6. Финансирование по фактической стоимости, а не по «максимальной оценке»

### 6.1 30M coding tokens и $2/hour — не обеспечение

30 млн output tokens/hour — пока целевая метрика, равная 8,333 output tokens/sec, а не подтверждённая производительность, полезный код, принятые PR, выручка или залог. Для доказательства нужны измерение физического GPU, attestation, модель/engine/runtime pins, токен-счётчики, latency percentiles, concurrency, error rate, soak, quality evaluation и независимый приёмочный результат.

Котировка $1.99–$2/hour не доказывает стоимость всей AI-сессии, если Anthropic API/model charges, storage, network, minimum billing, tax или другие расходы оплачиваются отдельно. Считать отдельно compute-hour, input/output token fees, verified useful output, accepted code, human review, inference overhead и общую себестоимость. $100 AMD promotional credit — ограниченный non-cash provider credit, не ликвидные деньги, collateral или equity value.

В Miniature Inference PR #19 уже существует узкий approval-gated single-MI300X benchmark path. Он Draft, не запускался и не доказывает 30M/hour. PR #18 и #16 дают worker/context dependencies; PR #21 описывает AI Factory/credit/expansion lane. Пока эти ветки Draft, не объявлять их integrated production service.

### 6.2 Что реально максимизирует debt capacity

Банк не кредитует «максимальную valuation» как простое число. Для заёмного финансирования важны:
- подтверждённая выручка и её повторяемость;
- подписанные B2B контракты, оплаченные пилоты, renewal и customer concentration;
- gross margin и проверяемые unit economics;
- баланс, налоговые декларации, accounting quality и cash conversion;
- покрытие процентов/основного долга при downside сценарии;
- ликвидный залог, права на IP, receivables, оборудование или недвижимость;
- качество governance, чистый cap table и отсутствие неучтённых обременений.

**Быстрый bankability path:** 3 оплаченных B2B pilot → повторяемый кейс → годовые/предоплаченные контракты → чистая бухгалтерия → receivables/equipment/working-capital facility. Размер займа — только из downside cash flow и term sheet, не из прогнозируемой прибыли.

### 6.3 Частные доли компании как обеспечение

Share-backed/private-credit facility против частной SIA — bespoke сделка, не автоматический продукт и не гарантия денег. До переговоров собрать:
- чистый cap table, commercial register и доказательства владения;
- устав, shareholder agreement, transfer/pre-emption/change-of-control clauses;
- отсутствие конфликтующих pledges/liens и подтверждение, что доли можно заложить;
- независимую valuation с методикой и сценариями, не самооценку founder;
- финансовую отчётность, налоговые документы, contracts, bank statements, ARR/revenue evidence;
- проект security agreement, enforceability opinion и процедуру взыскания/продажи доли;
- downside debt-service model и отдельный личный repayment source.

Кредитор может сильно дисконтировать или полностью отвергнуть частные доли из-за неликвидности, ограничений передачи, minority status и отсутствия понятного exit. Не переносить LTV публичных акций на private company. Не придумывать valuation или LTV; запросить письменный indicative term sheet у лицензированного банка/private-credit lender после юридической проверки. Не закладывать весь контроль компании и не перекрёстно обременять все дочерние общества автоматически.

### 6.4 Японская иена

На 2 декабря 2026 года Bank of Japan публикует guidance около 1.25% для uncollateralised overnight call rate и указывает, что ставка по Complementary Deposit Facility 1.25% действует с 24 сентября 2026 года. Это политика центрального банка, не процентная ставка, доступная латвийскому стартапу.

Japan Finance Corporation (JFC) сообщает, что кредитует работающие малые предприятия и стартапы, иногда без залога/гаранта, но услуги предоставляются только на японском языке; требования включают документы бизнеса и финансовую отчётность. Это не доказывает доступность японского кредита для латвийской SIA или иностранного нерезидента. Не регистрировать пустую компанию в Японии ради займа.

Если выручка в EUR/USD, а долг в JPY, укрепление иены увеличит стоимость обслуживания долга в евро. Проверять JPY flat/+10%/+20%, выручку −30%, рост ставки +100/+200 bps, стоимость hedge/rollover и досрочного выхода. JPY имеет смысл только при реальной доступности, японской выручке/операционном основании либо полностью оценённом hedge, который сохраняет преимущество в стрессовом сценарии. Не брать unhedged JPY для оплаты EUR GPU, payroll или облака.

### 6.5 Порядок дешёвого капитала

1. Грант/ваучер, если проект и расходы реально eligible.
2. Бесплатный EuroHPC/AIFA-LAT access или vendor credits, если заявка одобрена; это не cash и не гарантированный MI300X.
3. Оплаченные пилоты, предоплата и customer-funded R&D.
4. ALTUM Start-up Loan (публичная страница: до €250,000, фиксированная ставка от 4.9%, после underwriting и проверки бизнес-плана).
5. EUR equipment/receivables/working-capital finance под активы и потоки; затем bank facility/guarantee, если есть отчётность и repayment capacity.
6. Founder private-share facility — поздний вариант после valuation, collateral diligence и term sheet.
7. JPY debt — только после FX/eligibility проверок, не как первая опция.

Для LIAA Innovation Voucher действующая страница сообщает: до €10,000 introductory voucher при поддержке до 100%, до €25,000 classic до 85%, срок программы до 29.02.2028, заявки принимаются пока есть средства. Допустимые работы включают feasibility, industrial research, experimental development, design, IP protection, certification/testing и qualified staff. Обычно voucher относится к конкретному R&D deliverable с подходящим внешним исполнителем, а не к свободным founder expenses, GPU bills или выплате долга. Финансовое посредничество указано как ограничение в связанных материалах: получить письменную eligibility-позицию LIAA по точному юрлицу/NACE и разделить AI software scope от DEX/financial activity.

EuroHPC подтверждает бесплатный доступ к ресурсам через конкретные calls; Latvia присутствует в списке eligible countries и AIFA-LAT — в списке AI Factory antennas. Доступ, система, срок и объём часов зависят от call и решения; это не обещание MI300X.

---

## 7. CLI / inference route: один измеряемый путь, не параллельная фабрика

Использовать существующие owners:
- **Studious Pancake:** read-only RepoIntel/context/source evidence и Solana/Web3 research.
- **Miniature Inference:** единственный task DAG, scheduler, workers, event/task ledger, budget governor и independent evaluator.
- **PR #16:** SHA-bound Studious context capsule consumer.
- **PR #18:** Hermes worker lifecycle/worktree/evidence integration.
- **PR #19:** approval-gated MI300X measurement path.
- **PR #14/#13:** Voice AgentOS/visible desktop workflow.
- **PR #21:** auth/connectors/network-safe research/EuroHPC and EU→US integration.
- **PR #724:** overarching Studious FAST + aggregate master plan.

Не создавать второй scheduler, graph, ledger, quote engine, memory store или benchmark harness.

### Fastest safe execution order

1. Coordinator получает актуальные main SHA, open PR/base/head, branch ancestry и CI обоих репозиториев.
2. Не сливает Draft PR и не переключает их в production.
3. Закрывает dependency/review blockers в #16/#18/#19 и подтверждает exact stack.
4. Запускает локальный CPU/mock/replay путь, не требующий платного GPU/API.
5. Готовит benchmark manifest: exact AMD GPU ID/attestation, model+engine+container+ROCm pins, token accounting, TTFT, p50/p95/p99, concurrency, quality evaluator, run limits, shutdown/cleanup.
6. Только после отдельного явного разрешения на конкретный provider/account/amount/window допускает один MI300X run в рамках #19. Иначе статус GPU benchmark = BLOCKED_NOT_AUTHORIZED.
7. Независимый evaluator сверяет raw usage, accepted useful output, quality, cost/hour и reproducibility; не считать synthetic/mock tokens.
8. Следующее расширение — customer-facing voice-to-task → approved task → isolated worker → tests/evaluator → evidence receipt → human-approved Draft PR.

### Copy-ready Codex coordinator brief

```text
Ты — coordinator двух репозиториев BobIvans/studious-pancake и BobIvans/miniature-infrence.

MISSION:
Довести один измеряемый B2B AI workflow и один read-only Solana market-intelligence workflow,
не создавая конкурирующих platform owners и не активируя финансовые действия.

FIRST:
- Прочитай AGENTS.md и CODEX_START_HERE.md в обоих репозиториях.
- Обнови точные main SHA, PR DAG, base/head SHA, CI и review findings.
- Используй Studious RepoIntel только как read-only SHA-bound context provider.
- Используй Miniature Inference как единственный scheduler/task DAG/worker/event-ledger owner.
- Проверь #16, #18, #19, #21 и Studious #724; не предполагай, что Draft branches уже integrated.
- Не дублируй scheduler, graph, ledger, quote engine, benchmark или evaluator.

AI FAST PATH:
- Сначала offline/mock/replay и CPU validation.
- Подготовь физический MI300X benchmark manifest и независимую оценку качества.
- Не включай GPU/provider/API spend без отдельного точного подтверждения оператора.
- Отличай raw output tokens от verified useful coding output, accepted code и customer value.
- Русская voice command → user-approved task → isolated worker → tests → independent evaluator → evidence receipt → human-approved Draft PR.

WEB3 FAST PATH:
- Только read-only evidence/quote research и offline replay.
- Один exact Solana CPMM market; exact identities/state/amount/fees и source provenance.
- Не превращай TVL в flash capacity; не масштабируй quotes без re-quote.
- Сохраняй hard denial для signing/sending/borrowing/trading/price-control.

HARD SAFETY:
live_enabled=false
sign_enabled=false
send_enabled=false
execution_authority=NONE
No token issuance, wallet creation, liquidity, orders, oracle deployment, borrow, transfer, paid provider activation or LIVE.
No price support, wash trades, self-cross, spoofing, artificial volume or misleading marketing.
No public repository secrets, private chat history or customer data sent to third-party model endpoints.
No merge/auto-merge/production promotion.

OUTPUT:
- Exact SHAs and dependency DAG.
- Completed / tested / blocked status by PR.
- Tests, replay, independent evidence and real costs.
- One next task per canonical owner.
- Draft PR only. Never merge.
```

---

## 8. Acceptance criteria for this addendum

- [ ] Token classification memo reviewed by Latvian/EU counsel.
- [ ] Issuer, DEX operator, frontend, market maker, oracle and treasury roles mapped to actual legal entities.
- [ ] Latvijas Banka perimeter question documented; authorisation/notification requirements resolved before regulated activity.
- [ ] No promise or mechanism to hold a target public price.
- [ ] All liquidity is genuine, disclosed, risk-limited and independently benchmarked.
- [ ] Oracle resistant to thin-pool/flashloan price distortion; independent sources and freshness thresholds documented.
- [ ] Token allocations, vesting, admin powers, LP/treasury positions and related-party conflicts disclosed.
- [ ] Mainnet contract audit, multisig/timelock, emergency procedure and incident response passed.
- [ ] Revenue, valuation, GPU throughput, customer traction and collateral are labelled VERIFIED only when supported by independent evidence.
- [ ] All financial/market execution stays hard-disabled until a separate, explicit governance and legal approval.

---

## 9. Official source register

- MiCA Regulation (EU) 2023/1114, EUR-Lex: https://eur-lex.europa.eu/eli/reg/2023/1114/oj/eng
- ESMA MiCA Article 91 — prohibition of market manipulation: https://www.esma.europa.eu/publications-and-data/interactive-single-rulebook/mica/article-91-prohibition-market-manipulation
- ESMA MiCA Article 92 — prevention and detection of market abuse: https://www.esma.europa.eu/publications-and-data/interactive-single-rulebook/mica/article-92-prevention-and-detection-market
- ESMA Q&A 2671 — DEX listing / fully decentralised assessment case-by-case: https://www.esma.europa.eu/publications-data/questions-answers/2671
- Latvijas Banka — CASP authorisation: https://www.bank.lv/en/operational-areas/licensing/crypto-asset/crypto-asset-service-providers
- Latvijas Banka — issuing tokens other than ART/EMT: https://www.bank.lv/en/operational-areas/licensing/crypto-asset/issuing-other-tokens
- Latvijas Banka — crypto-asset classification: https://www.bank.lv/en/operational-areas/licensing/crypto-asset/classification-of-crypto-assets
- LIAA Innovation Voucher: https://liaa.business.gov.lv/en/atbalsta-iespejas/inovaciju-vauceru-atbalsts
- ALTUM Start-up Loan: https://www.altum.lv/en/services/enterprises/loan-for-starting-a-business/
- EuroHPC AI Factories: https://digital-strategy.ec.europa.eu/en/policies/ai-factories
- EuroHPC AI Factories FAQ / access: https://www.eurohpc-ju.europa.eu/ai-factories/faqs-ai-factories_en
- Bank of Japan: https://www.boj.or.jp/en/
- Japan Finance Corporation — loan overview: https://www.jfc.go.jp/n/english/operations/mbis/loans.html

**Freshness:** source pages checked 2026-12-02. Programme budgets, call windows, rates and law implementation guidance can change; refresh before an application or launch.

**Final status:** this addendum does not create legal authorisation, issue a token, control a market price, start a DEX or flashloan, allocate a loan, confirm private-share collateral value, provision a GPU or run an inference job. It defines the compliant decision path and evidence gates only.


---

## 10. U.S. token issuance, minors and anti-dump market integrity (2026-12-02)

This is a jurisdictional checklist for counsel, not permission to sell a token in the United States. Classification depends on token rights, issuer/promoter promises, transaction structure, purchaser type, distribution and actual services. A ticker, "utility" label or decentralised branding does not settle the legal analysis.

### 10.1 Current federal securities-law framework

On March 17, 2026 the SEC issued a Commission interpretive release joined by the CFTC; the release became effective March 23, 2026. It describes five broad categories: digital commodities, digital collectibles, digital tools, stablecoins and digital securities. A token's category is not the end of the analysis: an otherwise non-security crypto asset may be offered or sold subject to an investment contract where the issuer/promoter makes relevant representations or promises about future essential managerial efforts and purchasers reasonably expect profits from those efforts.

The SEC Division of Corporation Finance FAQ was updated November 2, 2026. The FAQ expressly says it represents staff views, is not a rule or Commission-approved statement, and has no legal force or effect. Use the actual March 2026 Commission interpretation, statutes/rules and transaction facts as the primary legal analysis; treat FAQs as staff explanatory guidance only.

Before a U.S. offer/sale:
- Prepare a written rights-and-promises matrix: governance, redemption, income, yield, treasury claims, ownership rights, access/utility, future development promises, issuer dependencies and transfer limitations.
- Analyse both the token itself and the specific offer/transaction as a possible security/investment contract.
- If a security is involved, securities counsel must determine registration or a specific valid exemption, purchaser eligibility, resale limits, disclosures, filings, antifraud obligations and any broker/dealer, exchange, ATS, transfer-agent or custody implications. Do not rely on a "no-action" assumption or foreign incorporation as an exemption.
- Keep marketing factual. Do not promise appreciation, a floor, guaranteed liquidity, profit sharing or managerial work that has not been legally reviewed and can actually be delivered.
- Document the distinct issuer, foundation, developer, promoter, treasury, exchange, frontend and market-maker roles; do not assume decentralisation removes liability for an identifiable promoter or intermediary.

### 10.2 FinCEN, state money-transmission and operating roles

FinCEN's 2013 virtual-currency guidance distinguishes a user from an administrator/exchanger. A user is generally not an MSB solely for using virtual currency; an administrator or exchanger that accepts and transmits convertible virtual currency, or exchanges it for others, may be a money transmitter/MSB unless a limitation or exemption applies. The guidance also describes a creator who sells units of decentralised convertible virtual currency for real currency as engaging in money transmission in the stated fact pattern.

That analysis is activity-specific. Before operating a token sale, swap interface, custody, payment rail, treasury desk or exchange-like service, obtain a U.S. federal BSA/FinCEN and state-by-state money-transmitter / virtual-currency licensing analysis. State securities, consumer-protection, privacy, sanctions, tax and unclaimed-property rules may apply separately. Do not infer that merely deploying a smart contract, using a DEX aggregator or taking payment in crypto removes the operator from the perimeter.

### 10.3 Minors and the Elon Musk / crypto stories

There are two different stories that should not be conflated:

- **MAX, November 11–12, 2026:** reporting describes an X account presenting itself as Saxon James Musk and pointing followers to a Solana token named MAX. The token launch and on-chain trading can be checked, but the account's real-world identity and whether Elon Musk's child personally created, controlled or sold the token remain unverified. A follow/unfollow relationship or a self-claimed bio is not identity proof. Treat this as an unverified attribution, not proof that a Musk child legally sold crypto.  
- **QUANT, November 20, 2024:** The Block, The Verge and Decrypt reported that a teenager launched a Pump.fun token, sold a large holding during a livestream for roughly US$30,000, and then launched other meme coins. This is a separate story with no established connection to Elon Musk's family. Reporting that an on-chain sale occurred does not establish that the transaction complied with every applicable law or platform term.

A minor's ability to own or receive digital assets is different from the minor's ability to open an exchange account, enter enforceable contracts, operate a business, or conduct a public token offering:

- **Exchange account:** Coinbase's U.S. User Agreement currently requires an individual account holder to be at least 18 and to use their own account, subject to the agreement's terms. A permissionless DEX transaction may be technically possible from a wallet without a centralized exchange account, but that does not make every related offer, sale, promotion or business activity lawful.
- **Contract and custody:** state law governs a minor's contractual capacity, guardianship and custodial property. UGMA/UTMA may provide a custodial structure for eligible assets, but counsel must confirm the specific state's statute, asset type, control and transfer rules. Do not use a parent/guardian account as a false front or evade KYC/age terms.
- **Token offering:** the SEC/CFTC March 17, 2026 interpretation classifies crypto assets into five broad categories, but also explains that an otherwise non-security crypto asset may be offered as part of an investment contract where the issuer's/promoter's representations and promises of essential managerial efforts lead purchasers reasonably to expect profits. The facts of the specific offer matter; a meme/utility label or minor issuer does not create an exemption.
- **Money transmission:** FinCEN's 2013 guidance says that, in the described facts, a person who creates decentralized convertible virtual currency and sells units for real currency or its equivalent can be a money transmitter. That is a federal BSA analysis only; it is not a complete securities, state licensing, consumer-protection or tax opinion.
- **Tax:** IRS treats digital assets as property for federal tax purposes. Sales/exchanges can create reportable gain/loss; special rules for a child's income and filing responsibility require tax advice.

Do not use a child's account, identity or wallet as a nominee for an adult issuer/trader. Any minor-related creator sale, endorsement, compensation or commercial project needs separate U.S. securities, state contract/custody, child-protection, platform, BSA/AML and tax review. No story about a child making an on-chain sale should be used as a legal precedent.

### 10.4 Protect investors from dumps without controlling market prices

Do not build a system to hold a target market price, block lawful selling, coordinate buying, fake demand, manufacture volume, mislead traders or fight sellers with wash trades/self-cross/spoofing. Such behaviour can turn an investor-protection effort into market manipulation. The CFTC specifically describes pump-and-dump scams in which organisers hype thinly traded tokens and sell into the induced demand.

Build transparent **market-integrity and rug-pull resistance**, not price control:

1. **Token allocation and vesting:** publish insider/team/investor/treasury allocations, cliff and vesting schedules, unlock dates, beneficiary categories and any exceptions. Put enforceable vesting in audited contracts or disclosed custody arrangements; do not claim a lock where tokens can bypass it.
2. **Admin and supply controls:** disclose mint/freeze/pause/upgrade authorities, multisig signers, quorum, timelock, emergency keys, maximum supply and change procedures. Provide a public event feed for all privileged changes.
3. **Liquidity transparency:** disclose pool addresses, LP ownership, incentives, market-maker relationships, treasury-controlled liquidity and withdrawal rights. Monitor material LP removals; do not market an LP lock as a guarantee against price declines or fraud.
4. **No guaranteed floor:** explain that liquidity can disappear and price can fall to zero. Any buyback, treasury sale, market-making, redemption or price-support programme requires separate legal review and honest disclosure. Never advertise it as guaranteed profit or a guaranteed minimum price.
5. **On-chain AI early-warning:** monitor top-holder and beneficial-control concentration where reasonably attributable; supply changes; insider transfers; vesting unlocks; common funding sources; cluster changes; pool reserve/liquidity withdrawals; large net flows; unusual volume/depth divergence; repeated self-trading patterns; oracle/price divergence; suspiciously coordinated social promotion and contract upgrades. Preserve raw transaction IDs, block/slot, timestamps, code/version and methodology.
6. **False-positive handling:** label outputs as `RISK_SIGNAL`, `NEEDS_REVIEW` or `INSUFFICIENT_DATA`; do not automatically label a wallet/person a scammer from clustering or heuristics. Require independent evidence and human investigation before public allegations or enforcement actions.
7. **Incident response:** if a vulnerability or privileged-key compromise is supported by evidence, use only disclosed, legally authorised protocol controls (e.g. pausing the affected protocol function) with independent approval and public incident updates. Do not use emergency controls to suppress ordinary secondary-market selling.
8. **Reporting and coordination:** preserve evidence, notify affected users/venues and consult counsel/compliance on reports to exchanges, regulators or law enforcement. Do not secretly coordinate a coordinated buy programme to offset sellers.

AI's job is to detect, explain, preserve and escalate evidence. It is not to set a price, punish wallets autonomously or create artificial demand.

### 10.5 Keep U.S. token distribution separate from the Solana flashloan qualification

The first flashloan deliverable remains one evidence-backed, sender-free Solana CPMM paper route. It does not need a new token launch, U.S. token distribution, market-making or price-support system.

- Finish the canonical campaign/data/asset/discovery gates.
- Qualify one exact pool, exact token/vault identity, coherent current market state and same-time direct quote for every tested raw input amount.
- Prove one effective lender resource and its matching builder; advertised TVL/flash capacity is not proof.
- Calculate complete route economics and exact simulation on the same state; replay and independent evaluation must reproduce the result.
- If any dependency is missing, status is BLOCKED/UNKNOWN/NO_TRADE. No synthetic PASS.
- Keep `live_enabled=false`, `sign_enabled=false`, `send_enabled=false`, `execution_authority=NONE`.

### 10.6 U.S. official source register

- SEC/CFTC, March 17, 2026 — crypto-asset interpretation: https://www.sec.gov/newsroom/press-releases/2026-30-sec-clarifies-application-federal-securities-laws-crypto-assets
- Federal Register, 91 FR 13714, effective March 23, 2026: https://www.govinfo.gov/content/pkg/FR-2026-03-23/html/2026-05635.htm
- SEC Division of Corporation Finance crypto FAQs, updated November 2, 2026 (staff views only): https://www.sec.gov/about/divisions-offices/division-corporation-finance/faqs-crypto-assets
- FinCEN FIN-2013-G001 virtual currency guidance: https://www.fincen.gov/resources/statutes-regulations/guidance/application-fincens-regulations-persons-administering
- CFTC — Digital Asset Frauds / pump-and-dump: https://www.cftc.gov/LearnAndProtect/digitalassetfrauds
- Coinbase U.S. User Agreement (18+ eligibility example; platform-specific): https://www.coinbase.com/legal/user_agreement/united_states
- IRS — Digital Asset transactions and reporting: https://www.irs.gov/filing/digital-assets
- IRS — Digital asset transaction FAQs: https://www.irs.gov/individuals/international-taxpayers/frequently-asked-questions-on-digital-asset-transactions
- U.S. Social Security Administration POMS — UTMA custodial property overview (regional policy reference; check governing state law): https://secure.ssa.gov/apps10/poms.nSf/lnx/0501120205CHI

**U.S. status:** no token has been classified or offered, no U.S. purchaser has been solicited, no MSB/state licensing conclusion has been made, and no market-making or price-support action has been implemented. Obtain U.S. securities, BSA/AML, state licensing and tax counsel before any U.S. offer or regulated service.


**Additional reporting references for the two separate stories:**
- MAX / alleged Saxon Musk account, November 2026: https://www.kucoin.com/blog/in-max-meme-coin-crash-saxon-musk-rumors-on-chain-analysis (secondary reporting; explicitly says identity/involvement remains unverified).
- Earlier MAX account report: https://coinpost.ai/en/topics/295940 (secondary reporting; no family confirmation).
- QUANT teenager Pump.fun sale, November 20, 2024: https://www.theblock.co/news/ecosystems/2024-11-20-pump-fun-memecoin-rug-327395
- Further QUANT report: https://www.theverge.com/2024/11/22/24303149/teen-streamer-dumped-quant-meme-coin-doxxed
