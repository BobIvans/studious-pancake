# Быстрый paper-продукт + большая агрегированная flashloan-платформа
## Единый decision & execution plan (RU) — 2026-12-02

**Repository:** `BobIvans/studious-pancake`  
**Audited base:** `0a0c8ad9b58d866eab3e8dbac5e7b9d6c241fb54`  
**Decision:** сначала узкий Solana CPMM paper/research product; параллельно сохранять большой multi-market / multi-chain research scope, но не пытаться квалифицировать все вертикали до первого полезного результата.  
**Status:** documentation/coordination plan only. No runtime, provider, campaign, signing, sending, borrowing, spending or deployment action is authorized by this document.

---

## 1. Резюме решения

Два ранее конкурирующих пути не нужно выбирать как взаимоисключающие.

- **FAST LANE** даёт первый коммерчески полезный результат: read-only Flashloan Route Intelligence для одного узкого Solana CPMM вертикального сценария, затем sender-free paper qualification. Продаётся аналитика, evidence, replay, сравнение котировок и экономика маршрутов — не обещание доходности и не live-исполнение.
- **AGGREGATED MASTER LANE** сохраняет исходный масштаб проекта: Dynamic Universe, Universal Arbitrage / Economic Graph, много DEX и источников данных, несколько lender families, nonlinear amount solver, Sui, CLOB, EVM и дополнительные экономические интеграции.
- **Одна общая платформа и один набор владельцев:** FAST LANE использует подмножество существующих owners и инфраструктуры. Большой scope расширяет те же владельцы; не создаёт параллельные графы, журналы событий, планировщики, resolver-ы, quote engines или benchmark harness.

**Выбор:** запускать FAST LANE как первую release-цель, а AGGREGATED MASTER LANE вести как параллельную исследовательскую программу с независимыми worktrees и PR. Не блокировать узкий MVP на завершении всех chain/venue integrations; не считать MVP достаточным основанием для LIVE.

## 2. Восстановленный контекст и ограничения

Этот план согласован с сохранёнными решениями проекта и текущими репозиторными документами:

1. Текущая фаза — Qualification Campaign, не production trading.
2. Runtime fail-closed: `live_enabled=false`, `sign_enabled=false`, `send_enabled=false`, `execution_authority=NONE`.
3. Не создавать accounts, ATAs, obligations или positions; не подписывать/отправлять транзакции; не занимать и не тратить средства; не активировать платные providers; не развертывать sender.
4. Fixture, synthetic response, docs-only receipt и simulated result не являются live evidence. Unknown никогда не превращать в 0.
5. Flash capacity — отдельная ось от TVL, рекламируемой ликвидности и наличия интерфейса lender. Нужны source/resource-specific доказательства и matching builder.
6. Сохранять максимальный research universe. Не исключать актив из исследований только потому, что он не flash-borrowable; financing — отдельное измерение графа.
7. Не создавать второй RepoIntel graph, data/evidence journal, strategy graph, asset registry, market-state store, quote schema/engine, capital ledger, amount solver, transaction kernel, scheduler, task ledger, simulation engine или release authority.
8. Пользовательский Windows PC не является локальным MI300X. GPU benchmark выполняется только на реально доступной MI300X, после отдельного разрешения, и результат отделяется от симуляций.
9. Цель 30M output tokens/hour = 8,333.33 output tokens/sec остаётся исследовательской целью. Токены входа, prefill, cache, rejected speculative output и синтетические токены не засчитывать как принятый полезный coding output.
10. TON не возвращать в первую очередь исполнения без доказанного atomic borrow → swap → repay пути. Первичная коммерческая вертикаль — Solana.

### Уже имеющиеся опорные PR

| PR | Назначение | Текущее значение для плана |
|---|---|---|
| #679 | CAMPAIGN_START + Windows hardening task pack | Предсетевой gate и native Windows — P0 |
| #683 | Главный Data-to-Paper DAG/backlog | Канонический dependency DAG; не создавать новый |
| #714 | DATA-01 durable per-attempt intake | Доказуемый intake, cursor/gap accounting, replay |
| #715 | ASSET-01 safe identity / HARD_BOUND | Безопасная идентификация; exact route admission |
| #716 | DISC-01 source-stage receipts | Знаменатели, source capability и независимость |
| #706 | W10 runtime event capture | Есть findings: реальный producer wiring и environment attribution |
| #713 | W20 performance diagnostics | Есть findings по cohort attribution и terminal evidence |
| #717 | Strategy research / Web3 trace tools | Есть review receipt на исторический SHA; требуется review актуального HEAD |
| #718 | Strategy/data/capital readiness audit | Честно показывает, что CAPTURED/RUNTIME_OBSERVED ещё не доказаны |
| #719 | Function → problem → tool index | Навигация к существующим владельцам |
| #720–#723 | Voice intake, двухрепозиторный runbook, handoff и RepoIntel capsule | Использовать для подготовки точных task packs, не для торговых полномочий |

Все перечисленные PR проверялись как открытые/не слитые в момент составления. Их статусы, SHA и CI необходимо перепроверить перед каждой dispatch/merge операцией.

Источники проекта:
- `AGENTS.md`
- `CODEX_START_HERE.md`
- `docs/roadmap/data-to-paper-readiness-2026-11-22/TASK_BACKLOG_V1.json` в PR #683
- `docs/roadmap/data-to-paper-readiness-2026-11-22/READINESS_GATES_AND_DAG_RU.md` в PR #683
- readiness matrix и audit в PR #718
- Master flashloan integration и Build Bigger Universe archive documents.

## 3. Сравнение двух вариантов

| Критерий | FAST LANE — узкий MVP | AGGREGATED MASTER LANE |
|---|---|---|
| Первый результат | Один проверяемый Solana CPMM research/paper сценарий | Полный multi-market/multi-chain system |
| Источники | Один разрешённый discovery intake + direct state/quote sources по необходимости | Много независимых источников и venue families |
| Capital | Один доказанный R02 resource + matching R03 builder; до этого UNKNOWN | Несколько lender families и funding primitives |
| Стратегии | Один-два local atomic candidate patterns | 2–5 hop, AMM/CLOB, LST, lending-aware, cross-market signals и др. с разными execution classes |
| Qualification | CAPTURE_ONLY → exact market → R02/R03 → R04/R05/R06 → paper | Тот же gate для каждого отдельного вертикального направления |
| Коммерческий offer | API/отчёт/мониторинг/replay/paper evaluation | Единый institutional research and routing intelligence platform |
| Риск scope creep | Низкий при жёстком ограничении | Высокий, если требовать полную завершённость до первой продажи |
| Архитектурная цена | Низкая, потому что повторно использует owners | Большая, но допустима как последовательное расширение |
| Рекомендация | **Первая release-цель** | **Параллельная долгосрочная программа** |

FAST LANE выбирается не потому, что broad research бесполезен, а потому что у него меньше зависимостей до доказуемой пользы для первого клиента.

## 4. FAST LANE — shortest evidence path

### F0. Baseline и ownership freeze

Coordinator перед каждой задачей:
- получить точный текущий `main` SHA;
- сверить все открытые PR, base/head SHA, CI и review findings;
- проверить, не закрывает ли задачу уже существующая ветка;
- выбрать одного canonical owner и один isolated worktree;
- не считать старый handoff текущим фактом.

### F1. Закрыть gate prerequisites

Owner: #679 CAM/WIN lane и уже существующая dependency ancestry.

- Закрыть CAMPAIGN_START проверки до открытия транспорта.
- Связать operator authorization с immutable manifest/profile/config/code/source/policy/budget digests.
- Разделить PREFLIGHT_PASS, CAPTURE_AUTHORIZED, CS06_PENDING_CAPTURE и CAMPAIGN_QUALIFICATION_PASS.
- Проверить физический attempt/storage budgets через restart.
- Native Windows: исправить и проверить только принадлежащие текущему owner проблемы uvloop marker, Proactor/socket isolation и SQLite handle cleanup.
- Убедиться, что ни одна проверка не открывает network до валидного operator envelope.

**Stop:** отсутствие signature/approval, stale SHA, неполный allowlist, превышенный budget или неразрешённый источник означает BLOCKED.

### F2. Durable intake + identity + discovery

Использовать существующие PR и owners:
- #714 DATA-01: durable per-attempt trace, raw evidence hash/reference, source generation, cursor chain, gap detection, replay и typed commit blockers.
- #715 ASSET-01: безопасная предварительная идентификация; неизвестные mint/program/decimals/Token-2022 остаются UNKNOWN. HARD_BOUND обязателен до exact quote/route admission.
- #716 DISC-01: request/attempt/response/normalize/candidate/reject denominators, latency, quota, schema drift, capability checks и independent-source correlation groups.

Три ветки можно проверять параллельно, поскольку владельцы и file scopes различаются; ancestry/rebase/merge порядок задаётся фактическими зависимостями PR, а не произвольным одновременным merge.

### F3. Первый разрешённый capture

Первая кампания должна быть минимальной и discovery-only, если этого достаточно:
- ограниченный набор источников и бюджет;
- не включать rooted-state reads, если для конкретной задачи они не нужны;
- только read-only методы из подписанного manifest;
- только после отдельного подтверждения точного manifest/profile/budget;
- raw evidence, cursor, source identity, timestamp, gaps и replay receipt сохраняются;
- paid providers остаются выключенными без отдельного согласования.

Discovery capture не даёт exact-market qualification. Если single-source или no-rooted-state, отчёт должен честно оставить BLOCKED_SINGLE_SOURCE / exploratory status.

### F4. Один exact CPMM market path

Сузить первый exact-market эксперимент до:
- одного идентифицированного pool и двух сторон;
- проверенной token/pool/vault identity;
- одного raw input amount на первом тесте, затем ограниченной amount-grid;
- актуального rooted state, когда его требует стратегия;
- прямой venue-specific quote/state evidence;
- независимой cross-check котировки там, где она нужна;
- полной экономики: fees, slippage, borrow premium, rent/compute/priority cost и все другие подтверждённые расходы.

Не использовать TVL как executable depth. Не масштабировать snapshot quote умножением; каждый amount пересчитывать по свежему состоянию.

CLMM/DLMM и другие venue types не добавлять в FAST LANE до доказанного owner-specific account closure и amount-specific quotes. Их исследование остаётся в AGGREGATED MASTER LANE.

### F5. Один financing leg + matching builder

Для первого paper маршрута:
- сравнить уже существующие R02 readers Project 0 / Jupiter / Kamino по реальным доказательствам, не по TVL/marketing;
- выбрать только первый resource с доказанной amount-specific capacity, fee/premium, deployment, caller eligibility, repayment semantics и current rooted state;
- использовать только соответствующий этому же lender R03 builder;
- если ни одна пара R02/R03 не квалифицирована, paper route не заявлять; продолжать продавать read-only research/data product.

Не требовать одновременно все три lender integrations. Не подменять отсутствие evidence нулевым балансом или предположением о доступности.

### F6. Route → exact simulation → paper

Последовательность из #683:
1. EXACT_MARKET_PASS.
2. Один из R02 CAPITAL-01/02/03 PASS.
3. Matching R03 builder PASS.
4. R04 candidate selection.
5. R05 exact full-message / transaction simulation на согласованном состоянии.
6. R06/QPR + installed paper composition.
7. Durable OBS/PAPER events, restart/replay, no silent drops.
8. MPR-05 soak — если применим.

До выполнения gate это остаётся research или simulation, а не qualified paper outcome.

### F7. Превратить доказательства в продукт

Первый продаваемый offer:
- market/strategy discovery reports;
- exact quote comparison и source provenance;
- all-in route economics;
- capital availability evidence, если оно реально квалифицировано;
- replayable paper reports;
- read-only API/dashboard;
- exportable evidence pack.

Никакого обещания гарантированной доходности, автоматического исполнения или инвестиционной рекомендации.

## 5. AGGREGATED MASTER LANE — сохраняем полный размер проекта

FAST LANE не сокращает исходный master backlog. После закрытия интерфейсов и владельцев продолжать исследования и реализации по независимым work packages.

### Исходное пространство исследований

Историческая инвентаризация из архива:
- 519 первоначальных pair seeds;
- 1,147 V3 symbolic candidates;
- 838 V4 pair candidates;
- 2,998 world nodes и 11,523 world edges в историческом V4 снимке;
- 86 V3 source profiles;
- 33 direct venue families;
- 17 funding candidates;
- 25 prior-chat strategy families.

**Все эти числа — исторические research inventories, не актуальные рынки, не точная ликвидность и не исполняемые маршруты.** Их нужно сверять с текущими registry, source dossiers, verified IDs, pool/book IDs, source licenses, exact market state и quote evidence.

### Высокоуровневый порядок расширения

1. MASTER-00 — archive/pair/source/strategy crosswalk и текущий ownership reconciliation.
2. P0 — Solana market intake, direct CPMM/CLMM/DLMM state, quote and capital evidence.
3. Sui — отдельные native state and funding/transaction semantics.
4. CLOB — order-book/IOC/full-fill/partial-fill/settlement evidence.
5. Один EVM pilot — один chain/venue/funding path с точными PoolKey/contract/ABI/accounting checks.
6. Additional economic integrations — только после отдельной classification и atomicity/settlement review.

### Общие engine dimensions

- Dynamic Universe / AssetResolver / ResearchEconomicGraph / UniversalArbitrageGraph.
- Discovery, identity, exact state, quote, capital, builder, exact simulation, paper states.
- Jupiter + 0x and later qualified providers for same-time/same-amount quote comparison.
- Raydium, Orca, Meteora and other DEX sources via the canonical venue-specific owners.
- FlashCapitalGraph with resource-level evidence.
- PR118 nonlinear sizing; re-quote each raw amount.
- Event-driven market-state changes, durable evidence, replay and provenance.
- Shadow-only multi-hop evaluation; no synthetic multiplier extrapolation.
- Strategy execution classes kept distinct: LOCAL_ATOMIC_CANDIDATE, CONDITIONAL_HYPEREDGE, HEDGED_NON_ATOMIC, SIGNAL_ONLY, EXCLUDED_OR_REFERENCE_ONLY, CONTROL_PLANE.

No asynchronous cross-chain bridge, CEX/oracle signal, tokenized equity, delayed redemption or LST cooldown may be mislabeled as a local atomic flashloan route.

## 6. Параллельная работа и coding-token budget

Использовать существующий orchestration в `miniature-infrence`:
- Studious RepoIntel — read-only graph/snapshot/AST/context retrieval and SHA-bound capsule producer.
- Miniature Inference — existing task DAG, scheduler, worker runtime, task/event ledger, budget governor and independent evaluator.
- Hermes workers only through their already-gated task lifecycle and approved tool capabilities.
- Do not create another orchestrator in Studious.

### Рабочая параллельная матрица

| Lane | Назначение | Ограничение |
|---|---|---|
| Coordinator | SHA, PR DAG, owner map, task dispatch | Не редактирует worker-owned paths |
| Gate/WIN | #679 prerequisites | Не запускает capture автоматически |
| DATA | #714 | Только собственный durable intake owner |
| ASSET | #715 | Только canonical resolver owner |
| DISC | #716 | Только discovery receipt/independence owner |
| Runtime observability | исправления #706/#713 | Одно изменение на одного owner; не объявлять wired без реального producer |
| Capital/builder | первый viable matching R02/R03 pair | Один lender leg, никакого provider activation без approval |
| Independent evaluator | tests, replay, evidence and cost review | Не исправляет собственный implementation patch |

### Token allocation

Не расходовать 30M токенов на повторное чтение всего репозитория и всеобщую генерацию патчей.

1. RepoIntel формирует небольшой exact-SHA task context pack для каждого владельца.
2. Каждый worker получает только его файлы, tests, интерфейс, зависимости и acceptance criteria.
3. Крупный контекст используется для coordinator/evaluator, а не копируется всем агентам.
4. Сначала offline tests/replay; внешнее исследование — только для реально меняющихся official API/SDK contracts.
5. Считать отдельно input tokens, output tokens, verified useful output, accepted code, rejected code, cache, prefill, queue/wait, wall time и стоимость.
6. MI300X benchmark проводится отдельно через существующий gated benchmark PR в `miniature-infrence`, с разрешением, физическим GPU attestation и pinned runtime/model.

**Не запускать неограниченную конкуренцию агентов на одних и тех же файлах.** Максимальная скорость достигается независимыми worktrees и frozen interfaces, а не дублированием одного task.

## 7. CLI handoff: единый триггер для Codex

После чтения обязательных инструкций и проверки точных SHA использовать этот copy-ready task brief:

```text
Ты — coordinator для BobIvans/studious-pancake.

MISSION:
Выполни одновременно FAST LANE до первого воспроизводимого Solana CPMM paper/research product и AGGREGATED MASTER LANE без потери исходного universe scope.

FIRST:
- Прочитай AGENTS.md и оба CODEX_START_HERE.md.
- Получи свежий main SHA, open PR/base/head, CI, branch ownership и exact changed paths.
- Пересобери актуальный dependency graph из #683 и readiness evidence #718.
- Проверь #714/#715/#716 и ancestry (#694/#697 и CAM owners) до dispatch.
- Проверь актуальный review state #706/#713/#717; старые review receipts не считать актуальными для новых HEAD SHA.
- Прочитай Master Flashloan Market Integration + Build Bigger Universe archive crosswalk/workpackages.

FAST LANE:
- Закрой exact pre-network authorization/CAMPAIGN_START and native Windows prerequisites.
- Закрой DATA-01, ASSET-01, DISC-01 в их существующих owners.
- Разреши только минимальный discovery-only CAPTURE_ONLY при отдельном операторском подтверждении exact signed manifest/profile/budget.
- После реального source evidence квалифицируй один Solana CPMM pool/amount path.
- Затем ищи один resource-level R02 lender + matching R03 builder.
- Только затем R04 → R05 → R06/QPR sender-free paper.
- Если R02/R03 matching pair или exact state отсутствуют — остановись на read-only research SaaS и запиши typed blockers.

AGGREGATED MASTER LANE:
- Сохрани pair/source/strategy archive inventory и crosswalk.
- Параллельно делай только независимые research/offline workpackages в изолированных worktrees.
- Сохрани полный scope P0 → Sui → CLOB → EVM → additional integrations.
- Reuse canonical graph, resolver, journals, correlation, capital graph, amount solver, simulation, paper and diagnostics owners.

PARALLEL EXECUTION:
- One coordinator + narrow workers + separate evaluator.
- One worker per canonical owner/path set.
- Reuse Miniature Inference task DAG, scheduler, budget governor and event ledger.
- RepoIntel is read-only and SHA-bound.
- Pin task context to current repository SHA and bounded token budget.
- Never duplicate graph/scheduler/ledger/benchmark.
- Re-quote every raw input amount; do not scale snapshots.

HARD SAFETY:
live_enabled=false
sign_enabled=false
send_enabled=false
execution_authority=NONE
No accounts/ATAs/obligations, signing, sending, borrowing, spending, paid provider calls, tips, deployments or LIVE.
No campaign/capture/provider activation without exact human approval.
Fixtures are not live evidence. Unknown is not zero.
No merge/auto-merge/production promotion.

OUTPUT:
- Exact current base/head SHA and PR dependencies.
- Fast lane: completed/tested/blocked gates.
- Aggregated lane: inventory delta and independent workstreams.
- Exact changed files, tests, replay, review, CI and evidence hashes.
- Cost/token usage and verified coding goodput.
- One next task with one owner.
- Draft PR only. Do not merge.
```

Этот trigger — единая координационная задача, а не разрешение на выполнение внешних финансовых действий.

## 8. Коммерческая проверка и цена

Первый продукт следует продавать как evidence-backed analytics/research API, а не как гарантированно прибыльный flashloan bot.

Гипотезы для ценовых тестов:
- Developer: €99–199/month.
- Professional: €399–799/month.
- Team: €1,500–3,000/month.
- 4-week paid pilot: €1,500–3,000.
- Private deployment: €8,000–20,000 once-off, только после доказуемой повторяемой установки.

Сначала 3 платных pilot clients и реальные повторяемые данные по использованию. Не заявлять revenue/ARR, пока деньги фактически не поступили и продления не подтверждены.

### Export video / marketing budget

В отдельной LIAA экспортной заявке:
- видео — только разрешённая категория и соответствующая стадия (например, макет/storyboard, если именно это предусмотрено правилами);
- продвижение/материалы/мероприятия — только подтверждённые допустимые расходы;
- не считать грант доступным cash до письменного подтверждения eligibility и решения LIAA;
- запросить три независимых supplier offers, проверить VAT, procurement/related-party ограничения, turnover cap и срок;
- финансировать только тот scope, который реально относится к экспорту этого продукта.

Не включать speculative GPU token throughput или live arbitrage ROI в коммерческое обещание.

## 9. Definition of Done

### FAST LANE ready for paid pilot
- current-SHA code and source contracts pinned;
- exact data evidence and identity provenance;
- one market/pool and exact amount quotes;
- source/license/terms and quota reviewed;
- all-in cost and negative outcomes recorded;
- replay deterministic;
- all unsupported states remain UNKNOWN/BLOCKED;
- read-only API/report available;
- client can reproduce the evidence;
- pricing/usage meter measured;
- security/privacy/contract limitations documented.

Paper route qualification is a separate advanced gate after the research product. LIVE is outside this document and remains hard-denied.

### AGGREGATED MASTER ready for expansion
- canonical universe crosswalk reconciled;
- per-dimension evidence completeness is reported;
- each additional chain/venue/lender has an owner and source dossier;
- strategy execution class is justified by atomicity and settlement evidence;
- no unverified archive candidates promoted to production;
- same test/replay/evidence quality applied as FAST LANE.

## 10. Decision and next action

**Primary release target:** FAST LANE, one Solana CPMM evidence-backed research/paper vertical.

**Parallel preservation:** AGGREGATED MASTER LANE, full multi-market/multi-chain discovery and research, with independent tasks only.

**Next execution action:** refresh current SHA and PR ancestry, then close the first dependency-closed set: CAM/WIN prerequisites + DATA-01 + ASSET-01 + DISC-01. In parallel, prepare the first paid pilot specification and client demo using only proven read-only capabilities.

No merges are authorized by this plan.


---

## 11. Non-dilutive capital, free technology credits and debt roadmap (RU)

**Snapshot date:** 2026-12-02. This is a curated, source-checked shortlist for a Latvia/EU-based AI software and Web3 research startup, not a guarantee of eligibility, award or a complete global database. Recheck each call, budget, state-aid ceiling, terms and application window immediately before submitting.

### 11.1 Capital policy

The financing order is:

1. Free/non-cash support and narrowly scoped grants.
2. Paid pilots, annual prepayments, implementation contracts and customer-funded R&D.
3. Cloud/GPU credits and vendor discounts, with hard spend controls.
4. Business loans, equipment leasing, receivables finance and project finance supported by company cash flows/assets.
5. Founder personal borrowing secured by private shares only after independent valuation, stable liquidity and a lender-approved legal structure.

**Do not sell or issue equity as the default financing path.** Exclude ordinary equity rounds, SAFE/convertible notes, warrants, token sales that transfer economic rights, and venture funds unless the founder separately approves dilution. A grant, credit or loan is not equivalent to cash in the bank.

Do not mix:
- Grant = non-repayable support for eligible project costs, subject to award, co-financing, audit and state-aid rules.
- Cloud/API credit = vendor-specific usage balance; not payroll, rent, cash or a transferable asset.
- Loan/lease/factoring = repayable financing with interest, fees, covenants and default risk.
- Founder share-backed facility = personal debt secured by the founder's own shares; not an early-stage grant and not a substitute for operating revenue.

### 11.2 Latvia: first applications to qualify

| Instrument | Published support | What it can fund / hard conditions | Priority |
|---|---:|---|---|
| LIAA Innovation Voucher | Exploration up to €10,000 at 100%; classic up to €25,000 at 85%; design up to €5,000 at up to 85%; HQ employee support up to €25,000 at 45% | Product/technology feasibility, industrial research, experimental development, design, IP protection, certification/testing and qualified staff. External service-provider/research-organisation involvement is part of the scheme. Open while funding remains; project completion no later than 2028-02-29 on the current programme page. No tax debt above €150. The page lists financial intermediation as excluded: get written confirmation of the correct NACE/activity and eligible scope before presenting any Web3/flashloan activity as eligible. | P0 |
| LIAA Start-up Support | Up to €300,000 programme cap; up to 45% of eligible highly qualified employee remuneration, calculated from actual eligible hours; tax incentives also available | Latvian high-growth innovative startup; either qualified VC investment in the startup/parent/subsidiary or an innovative product already ready for first-customer testing. Standard period 12 months; up to 24 months where qualified VC investment is at least €150,000. Open until funds exhausted, no later than 2027-04-30. This is wage co-financing, not unrestricted cash for the founder. | P0 after first-customer test readiness |
| LIAA Science-intensive Start-up support | 50% of eligible costs, up to €150,000 per application | Only where the commercial entity (not older than five years) commercialises technology developed by a registered scientific institution and has the required IP transfer/licence or qualifying scientist-shareholder connection. Eligible cost types include staff, outsourcing, prototype materials, foreign events and indirect costs. Open while funds remain, no later than 2027-04-30. Do not manufacture an artificial university/IP relationship; pursue only if genuine. | Conditional P1 |
| LIAA Export Aid Action Plan | 60% of eligible costs, up to €40,000 per calendar year, additionally capped at 30% of last completed financial year's net turnover | Latvian-registered SME, at least one completed financial year, at least 9 quality points, no tax debt above €1,000. Can support eligible export events, conferences, matchmaking, certification and marketing materials/layout work. Current English programme page says apply by 2026-12-31 or while funds remain. It is reimbursement after eligible activity and payment request, not advance cash. The page notes a fintech exception to the general financial-intermediation exclusion; obtain written confirmation that the actual proposed activity and NACE qualify. | P0 only if turnover + docs already exist |
| LIAA pre-incubation | Free, non-financial support | Business consultations, mentoring and training for Latvian innovative/export-oriented businesses up to three years old preparing for incubation. Open until 2027-06-30 per the current idea/start-up page. No grant cash. | P2 |
| ALTUM Start-up Loan | €2,000–€250,000; published fixed rate from 4.9% | Repayable business loan. Working capital up to 3 years; equipment/investment up to 10 years; real estate up to 15 years. Can apply before company formation with a clear business plan; company/business eligibility and credit assessment apply. This is not a personal loan against the founder's private shares. | P1 after credible business plan |
| ALTUM Credit Guarantee | Up to 80% of financing principal, up to €25m and up to 10 years (programme headline limits) | A state guarantee can help a creditworthy company with insufficient collateral access a bank loan. It does not erase the company's repayment obligation and is not cash paid to the founder. A published 0% guarantee-premium promotion applied only to applications through 2026-06-30 and is expired as of this snapshot; obtain today's fee/price list and confirmation of remaining programme availability before modelling it. | P1 after positive financial history |

Official pages:
- LIAA Innovation Vouchers: https://liaa.business.gov.lv/en/atbalsta-iespejas/inovaciju-vauceru-atbalsts
- LIAA Start-up Support: https://liaa.business.gov.lv/en/atbalsta-iespejas/jaunuznemumu-atbalsts
- LIAA ideas/start-ups (pre-incubation and science-intensive support): https://liaa.business.gov.lv/en/support-opportunities/ideas-and-start-ups
- LIAA Export Aid: https://liaa.business.gov.lv/en/atbalsta-iespejas/eksporta-atbalsta-darbibu-plans
- ALTUM Start-up Loan: https://www.altum.lv/en/services/enterprises/loan-for-starting-a-business/
- ALTUM Credit Guarantees: https://www.altum.lv/en/services/enterprises/credit-guarantees/

**Eligibility guardrail:** the two repositories contain Web3/flashloan research as well as AI/software work. Do not misclassify regulated financial intermediation as generic software to pass a grant eligibility test. Apply for a genuinely distinct AI infrastructure/software product only where the entity's real activity, NACE code, cost allocation, IP rights and programme rules support it. Ask LIAA for a written eligibility view before incurring costs.

### 11.3 Open-source and EU non-dilutive calls

| Programme | Published support / timing | Fit and restriction |
|---|---|---|
| NLnet CodeSupply | €5,000–€50,000; call deadline 2027-01-03 at 12:00 CET | Strong candidate for a separate, reusable open-source software supply-chain module: dependency/provenance metadata, SBOM, licence intelligence, package integrity and open standards. Funded results must be released under a recognised free/open-source licence. The NLnet application form asks applicants to disclose generative-AI assistance and provide prompts/unedited output; the proposal must be the team's own human-authored application. Do not put proprietary flashloan strategy IP or paid inference runtime into the open-source work package. |
| EIC Accelerator 2027 — grant-only option | Grant component below €2.5m for eligible innovation activities, generally TRL 6–8; 2027 cut-offs listed as 2027-01-20, 2027-03-17, 2027-09-01 and 2027-11-04 | EU startup/SME can apply. Grant-only is available only under cumulative conditions, once per beneficiary over Horizon Europe 2021–2027; applicant must show capacity and resources to commercialise/scale without EIC Fund equity. Select grant-only explicitly. Blended finance includes direct equity or quasi-equity/convertible instruments and is outside the no-dilution default. Requires substantially more mature technology, traction and commercial plan than a documentation-only MVP. |
| Horizon Europe 2027 AI/data calls | Examples open 2026-11-17 and close 2027-03-18: HORIZON-CL4-2027-04-DATA-03 (decentralised/federated/sustainable AI data processing) and DATA-09 (energy efficiency of AI data processing in data centres) | Consortium research/innovation calls, not a solo-founder quick loan. Build a consortium with a university, research organisation, AI infrastructure operator or data-centre/energy partner. Published expected EU contribution is per funded project, not money for one startup. Only join if the call text and work package match the real product. |
| LIAA Science-intensive Startup | See Latvia table above: 50%, up to €150,000 | Relevant only for genuine commercialisation of research-institution IP; a normal independent codebase does not qualify automatically. |

Official pages:
- NLnet CodeSupply: https://nlnet.nl/CodeSupply/
- NLnet application / AI-use requirements: https://nlnet.nl/propose/
- EIC 2027 programme: https://eic.ec.europa.eu/eic-funding-opportunities/eic-funding-opportunities-2027_en
- EIC Accelerator grant-only rules: https://eic.ec.europa.eu/eic-funding-opportunities/eic-accelerator_en
- EU Funding & Tenders call search: https://ec.europa.eu/info/funding-tenders/opportunities/portal/screen/opportunities/calls-for-proposals

### 11.4 Free or low-cost technology programmes (not cash)

| Provider / programme | Published offer | Eligibility, limitation and operating rule |
|---|---:|---|
| AMD Developer Cloud | Initial $100 AMD Developer Cloud credit for eligible AMD AI Developer Program members | MI300X usage only, hosted through a third-party cloud. Credits expire 30 days after deposit unless the confirmation states otherwise. A payment method can be charged automatically after credits run out; powered-off GPU instances continue to incur charges until destroyed. Use a short approved benchmark window, budget cap, alerts and a destroy-instance check. Do not treat earlier Token Lab points as the same $100 grant. |
| AWS Activate — Founders | Starts at $1,000, selected self-funded startups may receive up to $5,000 | Pre-Series B, founded within 10 years, paid-tier AWS account and prior-credit eligibility conditions. Apply as self-funded if genuinely bootstrapped. Portfolio tier up to $200,000 requires an Activate Provider Org ID; extra AI-startup credits are invite-only after Portfolio. Credits only offset eligible AWS charges. Published response estimate: 5–10 business days after application. |
| Google for Startups Cloud | Start tier up to $2,000; funded scale tiers up to $200,000, with up to $350,000 for qualified AI startups | Start tier is for very early companies with a working MVP and clear business model. Higher tiers require verifiable pre-seed–Series A funding and age/credit-use criteria. Not cash and not portable; restrictions include crypto mining, certain regulated sectors, consultancies/dev shops and token distribution contrary to local rules. Get written eligibility confirmation for the Web3 research product. |
| Microsoft for Startups | Advertised up to $150,000 in Azure startup credits | Application/tier based; credits fund Azure usage, not salaries or cash expenses. Confirm current eligibility and expiry/usage terms in the application before budgeting. |
| NVIDIA Inception | Free programme; no application or membership fee and no equity requirement | Offers training, technical ecosystem, preferred pricing and partner offers, not a guaranteed cash grant or GPU allocation. Public eligibility includes an incorporated company, website, at least one developer and under 10 years old. NVIDIA lists cryptocurrency-associated companies among exclusions, so do not assume Studious Pancake qualifies; get written confirmation for any truly separate AI entity without misrepresenting the group. |

Official pages:
- AMD Developer Cloud: https://www.amd.com/en/developer/resources/cloud-access/amd-developer-cloud.html
- AMD AI Developer Program: https://developer.amd.com/
- AWS Activate: https://aws.amazon.com/startups/credits/
- Google for Startups Cloud: https://cloud.google.com/startup
- Google programme FAQ: https://cloud.google.com/startup/faq
- Microsoft for Startups: https://www.microsoft.com/en-us/startups
- NVIDIA Inception: https://www.nvidia.com/en-eu/startups/

**Credit hygiene:** use separate provider budgets, maximum spend caps, billing alerts, resource auto-shutdown where supported, storage/egress checks and explicit destruction of metered GPU instances. Credits cannot be added together as if they were cash: they are provider-specific, expire, may exclude some services/regions, and often cannot be transferred or resold. Do not commit the product architecture to one vendor merely to use a large credit headline.

### 11.5 Commercial capital that does not dilute founder ownership

These are usually the fastest sources of real operating cash once there is a product to sell:

1. Paid design-partner pilots with a fixed statement of work, acceptance criteria, data/security terms and payment milestones.
2. Annual SaaS prepayment in exchange for a transparent discount; book revenue and deferred service obligations correctly.
3. Paid enterprise integration, on-premise deployment and support agreements.
4. Research/engineering contracts and consortium subcontracting where the customer funds a defined deliverable.
5. Invoice/receivables finance against accepted invoices from creditworthy customers, once recurring invoices exist; check recourse, fees and assignment clauses.
6. Hardware leasing or equipment finance secured by the actual servers, with a matching customer contract or utilisation plan.
7. Project finance/SPV for a later data-centre or GPU cluster, secured by project equipment, contracted utilisation and project cash flows; keep recourse/parent guarantees explicit.

These are not free: customer prepayment creates a delivery obligation; a loan/lease creates repayment and default risk; factoring may be with recourse. They generally preserve equity but require real contracts, margins and a credible repayment source.

### 11.6 Founder personal loan secured by private shares — late-stage only

This is deliberately separated from the company-level funding stack.

- It is a bespoke private-bank/private-credit transaction, not a generally advertised Latvian startup subsidy.
- A private company's headline valuation is not a liquid collateral value. A lender may heavily discount the shares or decline them entirely.
- Before a lender can price it, the founder must have clear title, a clean cap table, assignable/pledgeable shares, no conflicting liens, enforceable security under the issuer's law, independent valuation, financial statements, audited or otherwise lender-accepted accounts, material customer contracts and a sustainable debt-service source.
- Lender diligence will test transfer restrictions, pre-emption rights, shareholder agreements, change-of-control clauses, minority/majority rights, exit routes, distributions, governance and the process for selling shares after default.
- No universal LTV is assumed. Do not apply a public-listed-stock SBLOC haircut to private shares. No credit amount is assumed until a real lender issues a term sheet.
- Keep this as a future founder-level facility; do not make a HoldCo guarantee, cross-collateralise all subsidiaries or pledge 100% of voting shares by default.
- Proceeds for buying more securities/shares may be prohibited or heavily constrained by the loan agreement. Never build a circular levered-buyback model or assume the lender approves it.
- A founder personal loan remains the founder's personal liability even if proceeds are on-lent to the company. Use documented shareholder-loan/equity paperwork, arm's-length terms, tax advice and board approvals.

### 11.7 Application and readiness pack — canonical evidence, no duplicate trackers

Create one dated funding evidence pack in the existing Miniature Inference task/evidence control plane and link it from the two repository roadmaps. Do not create a second scheduler, CRM, ledger or RepoIntel graph.

Required pack:
- legal entity and ownership documents; beneficial-owner/KYC pack; company age, country and correct NACE activity;
- founder CVs, team roles, employment contracts and timesheets for wage support;
- product one-pager, architecture, demo, roadmap, TRL rationale and first-customer testing plan;
- IP chain of title for all code, models, data, trademarks and third-party licences;
- security/privacy, sanctions, data protection, AI governance and regulated-activity analysis;
- customer LOIs/contracts, paid-pilot receipts, invoices, churn/retention and pipeline evidence;
- 12–24-month budget, unit economics, forecast, cash runway, debt service coverage and downside case;
- itemised eligible cost plan, supplier quotations, procurement/related-party checks, VAT treatment and cost-allocation map;
- EDS de minimis statement/register and other state-aid disclosures;
- source page URL, checked date, call deadline, remaining budget if published, application owner, submitted evidence hash, decision, grant agreement, milestones and reimbursement status.

Prevent double funding: the same invoice, employee hours, equipment or deliverable must not be charged to two programmes. Record co-financing and de minimis/state-aid accumulation before every application.

### 11.8 Two-repo funding allocation and execution order

| Funding target | Canonical product/work owner | Proposed use |
|---|---|---|
| First customer cash and annual prepayments | Miniature Inference commercial gateway | Voice/coding agent pilot, API usage metering and support |
| Cloud credits | Miniature Inference inference-provider adapter | Portable benchmark and inference testing; keep vendor routing abstract |
| LIAA Innovation Voucher | The genuinely eligible AI/software product work package | Independent feasibility, prototype test, certification or research provider work; exclude any ineligible financial-intermediation activity |
| LIAA Start-up Support | Miniature Inference engineering/R&D roles | Eligible HQ employee hours on distinct technical problems and product R&D |
| NLnet CodeSupply | A deliberately separate open-source Studious RepoIntel supply-chain module | SBOM, provenance, dependency and licence tooling released openly; no proprietary trading strategy code |
| EIC/Horizon Europe | Cross-repository research proposal, with research/industry consortium as needed | Trustworthy AI agents, decentralised/federated AI processing or sustainable AI compute only when the exact topic and TRL match |
| ALTUM / bank / leasing | Company or project borrower, not founder's personal share collateral | Working capital or hardware backed by business plan, equipment and contracted cash flows |
| Founder share-backed finance | Founder personally | Only after credible private-share valuation/liquidity, lender term sheet and independent legal/tax review |

### 11.9 Dated priority queue

| When | Action | Stop/acceptance criterion |
|---|---|---|
| 2026-12-02 to 2026-12-09 | Check company/NACE/ownership eligibility with LIAA; assemble export-aid and Innovation Voucher eligibility pack; make a no-cost NVIDIA/AWS/Google/Microsoft/AMD application inventory | No paid subscription or cloud provisioning without owner approval; written eligibility for finance/Web3 boundaries |
| Before 2026-12-31 | Submit LIAA Export Aid only if the company has the prior completed financial year, turnover, quality score and eligible export costs | Do not rush an ineligible or incomplete request |
| Before 2027-01-03 12:00 CET | Human-led NLnet CodeSupply proposal for a separable open-source supply-chain component | Team confirms public licence, scope, budget and own proposal text |
| 2027-01-20 / 2027-03-17 | EIC Accelerator short/full proposal pathway, grant-only only, if TRL 6–8 and scale-up resources exist | Do not request blended finance/equity under the no-dilution policy |
| By 2027-03-18 | Horizon Europe consortium decision for the matching AI/data processing calls | Join only with named consortium roles, real R&D content and a costed work package |
| Before 2027-04-30 | LIAA Start-up Support and science-intensive support (only if actual IP conditions are met) | Eligible product, first-customer testing evidence, time sheets and no double funding |
| Ongoing after first invoices | ALTUM/bank debt, invoice finance and equipment lease | Repayment supported by downside-tested cash flow; compare APR, fees, security and guarantees |
| Later stage only | Founder private-share facility | Independent valuation + lender's written indicative terms + legal enforceability + conservative debt-service case |

### 11.10 Financing DoD and hard exclusions

The capital plan is ready for an application only when:
- the actual legal applicant, activity, owners and IP chain are identified;
- current official rules and deadline have been rechecked;
- the specific work package is eligible and separable from other funded tasks;
- cash grant, reimbursement, vendor credit, loan and personal credit are distinguished;
- full co-financing, VAT, tax/de minimis, deadlines, audit and repayment obligations are recorded;
- no revenue, valuation, award, credit balance or loan commitment is described as received before actual evidence;
- any credit card, subscription, GPU VM or paid provider activation requires a separate explicit operator approval.

**Prohibited default assumptions:** no guaranteed approval; no adding published cloud-credit headline values into cash runway; no using grant money for founder personal debt service or unapproved share purchases; no double-funded invoices/hours; no use of ALTUM business loans as personal share-backed liquidity; no automatic warrants or convertible equity; no loan secured by private shares until a real lender validates the collateral.

**No funding applications, credit requests, subscriptions, loans, collateral pledges, cloud VMs or paid provider accounts are submitted or activated by this documentation change. No PR merge is authorised.**
