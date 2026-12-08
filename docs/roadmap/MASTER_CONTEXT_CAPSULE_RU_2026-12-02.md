# MASTER CONTEXT CAPSULE — AI Factory + Web3 Research
## Короткая память решений и запусков двух репозиториев — 2026-12-02

> Назначение: компактный входной контекст для ChatGPT/Codex/локальных coding agents. Это курированное резюме доступной истории общения и проверенных PR, а не дословная копия всех сообщений. При расхождении источников приоритет у актуального кода, AGENTS.md, текущих SHA, canonical docs и свежих evidence receipts.

## 1. Единая бизнес-миссия

Построить латвийскую/европейскую AI-software компанию с дешёвым, измеряемым inference и управляемыми агентами; продавать сначала B2B voice-to-work/coding automation, safe public-web research и evidence-backed market intelligence. Сохранять возможность масштабирования в США через клиентов и партнёров после доказательства EU product-market fit.

Параллельное Web3-направление — Solana-first read-only DEX/flashloan route intelligence и sender-free paper qualification. Не позиционировать продукт как гарантированно прибыльный бот, инвестиционный продукт или токен с обещанной ценой.

## 2. Два репозитория — жёсткие границы владельцев

### `BobIvans/miniature-infrence`
Единственный canonical owner:
- task DAG, scheduler, task lifecycle, worker runtime;
- orchestration, event/task ledger, budget governor;
- independent evaluator, benchmark harness;
- voice/desktop workflow и согласованные connector actions;
- inference profiles, usage/cost and quality measurement.

### `BobIvans/studious-pancake`
Единственный canonical owner:
- read-only RepoIntel: repo graph/context/AST and SHA-bound capsules;
- Solana/Sui/Web3 source intelligence, market data and strategy research;
- assets/pool identity, venue state, quote comparison and capital evidence;
- flashloan strategy discovery and sender-free paper/replay evidence.

**Не дублировать:** scheduler, graph, task/evidence ledger, memory store, quote engine, amount solver, benchmark harness, evaluator или execution authority. Studious отдаёт context; Miniature планирует и исполняет только approved software tasks.

## 3. Целевой пользовательский поток

Русская голосовая команда → видимый и согласованный desktop/Telegram intake → уточнённая approved задача → SHA-bound RepoIntel context → Miniature task DAG → изолированный Hermes/worker lifecycle → tests → независимая оценка → evidence receipt → human-approved Draft PR.

Web3 research flow: allowed public source → identity/evidence → exact market state → same-time/same-amount quote comparisons → all-in economics → offline replay → read-only API/report → (только после отдельных gates) sender-free paper qualification.

## 4. Подтверждённые ограничения и safety defaults

Всегда соблюдать:
`live_enabled=false`
`sign_enabled=false`
`send_enabled=false`
`execution_authority=NONE`

- Не создавать wallets/accounts/ATAs/obligations; не подписывать/отправлять транзакции.
- Не занимать/тратить средства, не включать paid providers, GPU VMs или API spend без отдельного точного подтверждения.
- Не выпускать token, не создавать mainnet pool, не размещать orders, не менять oracle и не выполнять market-making.
- Не использовать flashloan для искусственного объёма, цены, oracle manipulation, wash/self trades или spoofing.
- Fixtures, synthetic data, docs, mock/replay и прогнозы не являются live evidence.
- `UNKNOWN` не преобразовывать в 0 или PASS.
- Не создавать или merge PR без explicit approval; Draft PR — default.
- Не отправлять приватные репозитории, ключи, секреты, личные данные и закрытые chat history в публичные inference endpoints.
- Платные расходы, запись аудио/видео, desktop automation, network activity и wallet permissions только после явного user grant.

## 5. Измерения: цель ≠ результат

- 30M output tokens/hour = 8,333.33 output tokens/sec — экспериментальная цель, не доказанный факт.
- Не путать raw output with useful coding output, accepted code, successful tests, customer value or revenue.
- Требуются: GPU attestation, model/engine/container/ROCm pins, input/output token accounting, TTFT, p50/p95/p99 latency, concurrency, error rate, soak, quality evaluation and reproducibility.
- $1.99–$2/hour — quoted compute/session price, пока не доказано, что именно включено; model/API charges, storage, network, tax/minimum billing могут быть отдельно.
- $100 AMD promotional credit — non-cash, vendor-limited usage credit, не collateral и не company valuation.
- Dell Latitude Windows PC не является MI300X. Не выдавать локальный mock/CPU run за AMD GPU benchmark.

## 6. Коммерциализация — сначала один доказуемый продукт

**Первый AI offer:** B2B voice-to-work/coding workflow с human approval, reproducible tests, evaluator и task receipts.

**Первый Web3 offer:** read-only Solana CPMM Route Intelligence: data provenance, exact quote comparison, all-in cost, capital evidence (только если proven), replay и dashboard/API. Не гарантировать доходность или flashloan availability.

Коммерческая проверка:
1. Demo с воспроизводимым результатом.
2. 3 оплаченных design-partner pilots.
3. Повторяемый onboarding и metering.
4. Renewal/annual contracts и доказанная gross margin.
5. Только затем расширять команду, инфраструктуру и долг.

Revenue/ARR считать только по фактически оплаченным счетам и подтверждённым продлениям.

## 7. Финансирование: non-dilutive first

Порядок:
1. LIAA innovation voucher / подходящая R&D поддержка — только для реально eligible SME, продукта, расходов и поставщика.
2. Бесплатные EuroHPC AI Factory/AIFA-LAT calls, EDIH support и vendor credits; не считать их cash и не предполагать MI300X availability.
3. Оплаченные пилоты, предоплата, customer-funded R&D.
4. ALTUM Start-up Loan / EUR equipment and working-capital finance при bankable plan и underwriting.
5. Receivables/project finance по контрактам и проверяемым cash flows.
6. Private-share-backed facility — поздно, после независимой оценки, pledgeability, clean cap table, enforceability и repayment source.
7. JPY debt — только при реально доступном lender, японском operating rationale или fully priced FX hedge; низкая BOJ policy rate не равна доступному loan APR.

30M tokens и прогнозируемые миллионы прибыли сами по себе не являются банковским обеспечением. Не придумывать valuation/LTV. Не закладывать весь контроль компании.

## 8. Crypto / DEX legal boundary

- Сначала классифицировать токен по фактическим правам: MiCA other crypto-asset, ART, EMT или потенциальный MiFID financial instrument.
- Для public offer/admission of other crypto-assets проверять white-paper, notification и publication obligations, исключения и роль issuer.
- Для профессионального custody, exchange, trading-platform operation, order execution/transfer и иных регулируемых услуг может требоваться CASP authorisation от Latvijas Banka и собственные средства по соответствующей категории.
- Полностью decentralised protocol без intermediary может быть вне отдельных MiCA CASP rules, но статус оценивается case-by-case; наличие smart contracts само по себе не даёт exemption.
- MiCA Article 91 запрещает market manipulation; Article 92 предусматривает prevention/detection and reporting duties для профессиональных организаторов/исполнителей.
- Компания может устанавливать прозрачные правила supply, vesting, governance, fees, risk controls и circuit breakers; не обещать/не поддерживать искусственную публичную цену.
- Bona-fide market making требует реальных котировок, independent reference price, inventory/exposure limits, logging, conflict disclosure and no self-cross.
- Не запускать token/DEX/mainnet до legal classification, licence/notification review, audit, multisig/timelock, oracle and incident gates.

## 9. Текущие проверенные PR ориентиры на 2026-12-02

### Miniature Inference
- #13/#14 — visible Voice AgentOS / 12-hour Russian voice-to-paper plan (Draft).
- #16 — Studious SHA-bound context capsule consumer (Draft).
- #18 — Hermes worker lifecycle/worktree/evidence integration (Draft).
- #19 — approval-gated single-MI300X live qualification path (Draft; no GPU job launched).
- #21 — EU-US expansion, integrations, EuroHPC and AI experiments (Draft).

### Studious Pancake
- #714 — DATA-01 durable intake; #715 — ASSET-01 hard-bound identity; #716 — DISC-01 source receipts (Draft).
- #717 — strategy/tool intelligence catalogue; #718 — readiness audit.
- #719 — function/problem/tool index.
- #720–#723 — voice intake, two-repo runbook, handoff and RepoIntel context work.
- #724 — master aggregation, capital, funding and EU-US roadmap (Draft; contains the roadmap, capsule and detailed addenda).

Все статусы/SHAs должны быть обновлены перед новым dispatch: старые handoffs не являются актуальным baseline.

## 10. Следующий самый быстрый безопасный маршрут

1. Сверить current main SHA, open PR/base/head, branch ancestry, CI и review findings.
2. Разблокировать dependency-closed set в #16/#18; не объявлять worker production-ready до проверки.
3. Сделать offline/local CPU/replay workflow для voice-to-task → worker → tests → evaluator.
4. Подготовить MI300X manifest и benchmark evaluator по #19; GPU/provider spend остаётся BLOCKED_NOT_AUTHORIZED без отдельного approval.
5. Для Studious — закрыть CAM/WIN and DATA/ASSET/DISC dependencies, затем один exact Solana CPMM read-only path.
6. Подготовить paid pilot offer и LIAA scope для AI product; запросить written eligibility view до затрат.
7. Токен/DEX держать как отдельную legal+testnet research lane, не блокировать на ней первый AI/analytics revenue.
8. Все изменения — отдельные, узкие Draft PR с тестами/evidence; no merge without approval.

## 11. Канонические документы

- `docs/roadmap/FAST_PAPER_PLUS_MASTER_AGGREGATION_EXECUTION_PLAN_RU_2026-12-02.md` — главный полный two-repo roadmap, FAST + aggregate Web3 scope and capital.
- `docs/roadmap/CAPITAL_EFFICIENCY_AND_LENDER_READINESS_RU_2026-12-02.md` — current non-dilutive capital stack, EuroHPC free compute, LIAA/ALTUM eligibility checks, all-in debt cost, GPU utilization model and lender-ready evidence pack.
- `docs/roadmap/MASTER_CONTEXT_CAPSULE_RU_2026-12-02.md` — эта короткая стартовая память.
- `docs/roadmap/TOKEN_DEX_LAWFUL_ISSUANCE_AND_LIQUIDITY_DESIGN_RU_2026-12-02.md` — token classification, MiCA/CASP, lawful liquidity, DEX and flashloan guardrails.
- `docs/roadmap/AI_INFERENCE_SALES_AGENT_AUDIT_AND_FLASHLOAN_SWARM_RU_2026-12-02.md` — AI inference sales, legal agent telemetry, training/distillation rights, safe swarm and flashloan completion gates.

**Unknowns to resolve:** наличие зарегистрированной SIA и её реальный NACE/деятельность; владелец IP и cap table; current AMD credit eligibility/provider terms; подтверждённая физическая MI300X; фактическая производительность; первый B2B customer; legal classification of any proposed token/DEX. Ни один из этих пунктов не считается установленным без документов.

**Status:** strategy/docs only. No token, DEX mainnet, GPU job, paid provider, loan, grant application, collateral pledge or live flashloan was activated by this capsule.
