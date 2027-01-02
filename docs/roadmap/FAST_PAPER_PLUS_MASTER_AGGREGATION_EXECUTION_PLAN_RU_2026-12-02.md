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

**Detailed capital-efficiency model:** `docs/roadmap/CAPITAL_EFFICIENCY_AND_LENDER_READINESS_RU_2026-12-02.md`. It separates acquisition cost, all-in cost of debt, restricted compute/grants and dilution; adds current EuroHPC/LIAA/ALTUM checks, GPU-utilization sensitivity, DSCR and lender data-room acceptance criteria. Use this addendum as the detailed source; do not create a second capital tracker.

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


---

## 12. Market-integrity-first Web3 price intelligence and liquidity product (RU)

**Product decision:** build cross-chain market data, price-discovery, payment-quote and market-integrity software. It measures markets and calculates disclosed quotes; it does not try to control, fix or artificially move prices on third-party venues.

### 12.1 Hard legal and product boundary

MiCA Article 91 prohibits attempted market manipulation, including trades, orders or other behaviour that give false/misleading supply, demand or price signals, secure an abnormal/artificial price level, use fictitious devices or disseminate knowingly/ought-to-be-known false information. The Article also discusses dominant-position price fixing, misleading order placement/cancellation and undisclosed conflicts when promoting an asset after taking a position.

Do not implement, facilitate or advertise:
- wash trading, self-trading or fabricated volume;
- spoofing, layering, quote stuffing or bait orders;
- coordinated pump/dump, undisclosed paid promotion or false rumours;
- flashloan-funded oracle manipulation or temporary reserve distortion;
- artificial cross-exchange price alignment or price fixing;
- fake liquidity, synthetic holders, fake TVL/supply or deceptive ticker listings;
- trades designed to create false market signals rather than execute genuine risk-bearing transactions.

A quote displayed inside our own payment service can be calculated using a transparent, time-limited reference price, fee/spread and slippage policy. It must not be presented as the external market price or as a guaranteed execution price.

### 12.2 Allowed product: Cross-Chain Price Intelligence

**Sell data quality, not control of markets.** Build a read-only intelligence API/dashboard:

1. **Canonical Asset Identity:** chain ID + contract/mint/program address + decimals + issuer/bridge metadata. A ticker/name is display-only, never a unique identifier. Wrapped/bridged assets are linked but remain distinguishable from the canonical asset.
2. **Source Adapter Registry:** approved DEX pool/CLMM/DLMM/CLOB sources; licensed CEX APIs where contracts permit; public/oracle reference sources such as Pyth and Chainlink where relevant feeds exist; persist source terms, attribution, rate limits and redistribution rights.
3. **Normalized Observation:** price, quote/base asset, source, chain, market/pool/book ID, timestamp, block/slot, liquidity/depth, volume window, confidence interval, decimals, finality and raw evidence hash/reference.
4. **Robust Price Index:** independent-source median or trimmed aggregation with liquidity/depth weighting, freshness limits, outlier checks, duplicate-source/correlation grouping and a minimum number of independent sources. Do not treat a thin pool as equal to a deep market.
5. **Manipulation/Anomaly Sentinel:** detect short-lived reserve changes, thin-pool spikes, abnormal spread/depth, suspicious volume patterns where observable, stale feeds, bridge depegs, source disagreement and oracle deviation. Alert/quarantine; do not trade to force the market back to a target price.
6. **Transparent Quote Service:** payment conversion quote = selected reference index + disclosed service fee/spread + explicit slippage/expiry. Return source, timestamp, confidence, quote expiry and maximum execution slippage.
7. **Ticker Publisher:** publish verifiable data through REST/WebSocket/Telegram alerts; optional on-chain attestations only after security, licence, governance and oracle-design review. A ticker is a measurement, not a lever over market price.

Reuse the existing Studious Pancake owners for asset identity, intake, evidence provenance and market graph. Do not create another price graph, scheduler, task ledger, evidence journal, asset resolver or solver.

Technical references:
- Chainlink Data Feeds aggregate observations from data sources and independent node operators; consumers must read feed decimals and freshness rather than hardcode precision or assume streaming: https://docs.chain.link/data-feeds/price-feeds and https://docs.chain.link/data-feeds/overview
- MiCA Article 91 market-manipulation prohibition: https://www.esma.europa.eu/publications-and-data/interactive-single-rulebook/mica/article-91-prohibition-market-manipulation

### 12.3 Lawful liquidity and treasury experimentation

Research experiments remain sandboxed and reproducible:
- **Offline replay:** replay historical pool/order-book observations and calculate spreads, inventory and execution slippage without submitting orders.
- **Devnet/testnet synthetic market:** deploy test tokens/pools on a non-production network with clearly labelled synthetic liquidity; test price-index robustness, quote expiries, risk limits and circuit breakers.
- **Transparent liquidity simulation:** model genuine two-sided quotes with max inventory, spread, exposure and loss limits. Any later real market-making requires venue permission, legal review, a written mandate, conflict disclosure where required, independent reference-price guard, logs, human approval and emergency kill switch. Never self-cross or trade with related wallets to fabricate volume.
- **Flashloan gate:** retain live_enabled=false, sign_enabled=false, send_enabled=false, execution_authority=NONE. Flashloans may only be researched as transaction-atomic financing for genuine, independently evidenced economic routes after exact state/quote/repayment/fee simulation. No flashloan may manipulate an oracle, create an artificial last price, wash trade or push a public ticker.

No public-market experiment is authorised by this documentation.

### 12.4 Monetisation

Candidate paid offers (prices are hypotheses to validate, not market facts):
- **Market Data API:** free local/devnet sandbox; paid developer/pro tiers for history, provenance, independent-source price indices and alerts.
- **Institutional Price/Depth Feed:** paid API/WebSocket, SLA, custom asset coverage, audit export and source-rights documentation.
- **Web3 Payment Quote API:** per-request or monthly subscription for independent conversion quotes, expiry, slippage protection and reconciliation.
- **Treasury/Market Integrity Dashboard:** subscription for exposure, source divergence, suspicious-liquidity alerts and incident replay.
- **Research/Paper API:** replayable route economics and capital availability evidence, clearly separated from execution and investment advice.

No guaranteed profit, price target, arb or manipulation service may be advertised. Verify commercial redistribution rights before reselling market data; a free endpoint does not automatically grant resale rights.

---

## 13. Consent-first Telegram + desktop voice-to-code automation (RU)

**Product decision:** one user-controlled assistant converts explicitly selected Telegram content, microphone speech and permitted desktop-app recordings into transcripts, task specifications and reviewable code changes. Reuse Miniature Inference as the sole task orchestrator and Studious RepoIntel as the read-only, SHA-bound context provider.

### 13.1 Capture scope and privacy

- Telegram: accept direct messages sent to the bot and voice/file messages deliberately sent to it. In groups, process messages only when explicitly addressed/replied to or when the group has intentionally configured the bot and informed participants. Keep group privacy mode enabled by default.
- Do not scrape accounts or unrelated chat history, bypass protected content, or collect messages from groups/channels without authorization. Secret chats are not a bot-ingestion source. Protected, unavailable and deleted messages stay unavailable.
- Telegram Bot API getFile is the documented download path; the hosted Bot API documents a 20 MB bot-download limit. Use user-initiated uploads/approved self-hosted handling for larger files, not scraping.
- Desktop audio: optional OBS Studio app-audio capture (for example a selected Chrome/Telegram window) and a separate microphone track. Show a persistent recording indicator, source, start time, visible stop/pause control and post-recording review.
- Do not record other people or meetings without the required notice, permission and lawful basis. No hidden always-on recording, credential capture, keylogging, background screenshots or unrelated windows.
- Store audio/transcripts in an encrypted user-controlled folder with configurable retention, deletion/export, access audit and redaction. Default to delete raw audio after transcript approval/retention window unless the user chooses otherwise.
- Redact passwords, API keys, wallet seeds/private keys, payment card data and authentication codes before LLM context.

### 13.2 Zero-per-minute-cost speech pipeline

Free/local route:
1. Telegram voice/file → Bot API getFile after explicit user send/forward.
2. Desktop audio/microphone → OBS app capture with separate tracks; save a local audio file.
3. Audio normalisation/VAD → local Whisper or faster-whisper → timestamped transcript and language detection.
4. User review/edit → secret/PII redaction → create task.
5. Only when local capacity is insufficient and separately approved, route a selected task to an approved cloud/GPU endpoint with usage cap.

OpenAI Whisper code and model weights are MIT-licensed; faster-whisper is MIT-licensed. Local inference avoids per-minute transcription API charges but still consumes CPU/GPU, storage, electricity and operator time. On the Windows i7/16 GB RAM development PC, benchmark tiny/base/small model profiles first; larger models may be slow or memory-constrained. Do not assume the PC contains an MI300X.

Primary references:
- Telegram Bot API getFile: https://core.telegram.org/bots/api#getfile
- Telegram bot privacy mode and group-message visibility: https://core.telegram.org/bots/features
- Telegram content protection: https://core.telegram.org/api/content-protection
- OBS application-audio capture on Windows 10/11: https://obsproject.com/kb/application-audio-capture-guide
- Whisper source/model licence: https://github.com/openai/whisper
- faster-whisper licence: https://github.com/SYSTRAN/faster-whisper/blob/master/LICENSE

### 13.3 Voice-to-code agent pipeline

Explicit user capture → consent check → transcript → secret/PII redaction → intent classifier → task proposal → user approval → RepoIntel exact-SHA context capsule → Miniature Inference task DAG/worker lease → isolated worktree → allowlisted tools → tests/lint/replay → independent evaluator → diff + evidence → human approval → Draft PR.

The assistant can:
- translate Russian/English voice commands into structured tasks;
- retrieve selected Telegram messages and user-approved local recordings;
- summarise and extract decisions, dates, budgets and action items;
- create coding task packs for both repositories;
- open allowlisted projects/files/apps, edit in an isolated worktree, run approved tests and prepare a Draft PR;
- generate payment/invoice drafts and reconciliation summaries, but never move money without a separately authorised payment workflow;
- expose visible recording stop, pause workers, revoke app permissions and terminate tasks through a kill switch.

It cannot execute arbitrary shell commands from raw speech; use transcripts as authority to trade/sign/borrow/pay/deploy/merge; treat audio as legal/financial approval; sign wallet messages or transactions; reveal credentials; or auto-merge/promote LIVE.

### 13.4 Telegram payments policy

For digital goods/services sold inside Telegram bots or Mini Apps, Telegram's bot documentation instructs using Telegram Stars (XTR). Do not build direct crypto checkout for in-Telegram digital services as the default. Use Telegram Stars for the in-Telegram digital-service flow; assess a regulated PSP or properly authorised/partnered payment flow separately for off-platform services. Wallet connection should be optional, non-custodial and identity/entitlement-only until a separate legal/security review permits more.

Reference: https://core.telegram.org/bots/features

### 13.5 Reuse and ownership

| Capability | Canonical owner |
|---|---|
| Telegram connector, transcript review UI, desktop visible capture | Miniature Inference integration layer |
| Voice/task lifecycle, task DAG, workers, budget governor, event ledger | Existing Miniature Inference owners |
| Repo snapshots, AST/import/dependency graph, exact-SHA context packs | Existing Studious Pancake RepoIntel |
| Asset identity, source evidence, price observations, market graph | Existing Studious Pancake canonical owners |
| Customer billing/entitlements | Commercial gateway in Miniature Inference; licensed PSP/Telegram Stars where required |
| Independent transcript/code/evidence validation | Existing evaluator/task verification owners |

No second scheduler, task/event ledger, RepoIntel graph, price graph or benchmark harness may be introduced.

---

## 14. Revised funding and free-compute snapshot for these product lanes (RU)

**Snapshot date:** 2026-12-02. Programme caps are published maximums, not cash received, confirmed eligibility, guaranteed awards or values that can all be added together. Recheck availability before applying.

### 14.1 Highest-value non-dilutive cash/grant routes

| Programme | Maximum headline | What the number actually means | Fit / next gate |
|---|---:|---|---|
| EIC Accelerator grant component | Below €2.5m | Grant-only route is distinct from blended finance; EIC also has an equity component which is excluded by this no-dilution policy. 2027 dates include 20 Jan, 17 Mar, 1 Sep and 4 Nov. | Only a high-TRL, commercially mature breakthrough (typically TRL 6–8) with capacity/resources to scale without EIC Fund equity. Not a docs-only MVP grant. |
| Horizon Europe HORIZON-CL4-2027-04-DATA-03 | Around €17.5m EU contribution per selected project; 2 expected, €35m total topic budget | Whole consortium project's contribution, not a single startup's grant. Call opened 17 Nov 2026 and closes 18 Mar 2027. Topic: decentralised, federated and sustainable AI data processing. | Potential fit for portable inference / privacy-preserving voice processing / distributed compute only with credible research-industry consortium and work package. |
| Horizon Europe HORIZON-CL4-2027-04-DATA-09 | €9–10m per selected project; 4 expected, €39m topic budget | Whole consortium project contribution, not applicant's individual award. Deadline 18 Mar 2027. | Only if the work genuinely advances AI data-centre energy efficiency/sustainability, with data-centre/energy/research partners. |
| LIAA Start-up Support | Programme cap up to €300,000; 45% of eligible highly qualified employee remuneration | Wage reimbursement/tax relief under programme conditions, not unrestricted founder cash. Requires innovative Latvian startup and qualifying innovation/first-customer testing or other permitted route. Current balance is time-sensitive and is not assumed available here. | P0 eligibility inquiry when product is testable by first customers; prepare role-by-role scope and timesheets. |
| LIAA Support for Knowledge-Intensive Start-ups | Up to €150,000, up to 80%; possible advance up to 50% after contract | For genuine commercialisation of technology developed by a qualifying research institution with qualifying IP relationship; not ordinary independently written code without that relationship. | Conditional only if the research-institution IP chain genuinely exists. |
| NLnet CodeSupply | €5,000–€50,000 | Non-dilutive for qualifying open-source software supply-chain/open-internet-stack work. Deliverables must be released under recognised FOSS licence. Deadline: 3 Jan 2027, 12:00 CET. | Separate Studious RepoIntel package: SBOM, provenance, dependency and licence metadata; keep proprietary trading/agent runtime out. |
| LIAA Innovation Voucher | Up to €25,000, support intensity 45–100% depending on voucher type | Voucher supports eligible external provider costs; introductory voucher up to €10k at 100%, classic up to €25k at 85%, design up to €5k at 85%, HQP support up to €25k at 45%. Open while funds remain; project deadline 29 Feb 2028. | Strong first Latvia application for a genuinely eligible AI/software feasibility, R&D, design or certification package. Written confirmation needed for activity/NACE boundary: financial intermediation is excluded. |
| LIAA Export Aid Action Plan | Up to €40,000 per year at 60% | Reimbursement for eligible export costs. Also capped at 30% of net turnover in last closed financial year; new/no-turnover businesses do not qualify; requires at least 9 self-assessment points and no tax debt over €1,000. Apply by 31 Dec 2026 or while funding lasts. | Only with eligible Latvian entity, completed financial year and sufficient net turnover. At least about €133,334 prior-year turnover is needed to reach €40k cap; actual eligible costs must be at least about €66,667 at 60%. |
| LIAA Idea Cup | Cash prizes up to €10,000 | Competition, not always-open grant. Current page lists next competition as planned for August 2027. | Optional founder-level idea competition; exclude from operating cash forecast. |

Primary sources:
- EIC 2027 Work Programme: https://eic.ec.europa.eu/document/download/ed9ab103-1ffb-4d5f-a6ad-168ac3b36900_en?filename=EIC-2027-Work-Programme.pdf
- Horizon Europe DATA-03 call: https://ec.europa.eu/info/funding-tenders/opportunities/portal/screen/opportunities/topic-details/HORIZON-CL4-2027-04-DATA-03
- Horizon Europe DATA-09 call: https://ec.europa.eu/info/funding-tenders/opportunities/portal/screen/opportunities/topic-details/HORIZON-CL4-2027-04-DATA-09
- LIAA Start-up Support: https://liaa.business.gov.lv/en/support-opportunities/start-support
- LIAA Knowledge-Intensive Start-ups: https://liaa.business.gov.lv/en/support-opportunities/support-knowledge-intensive-start-ups
- LIAA Innovation Vouchers: https://liaa.business.gov.lv/en/support-opportunities/aid-innovation-vouchers
- LIAA Export Aid: https://liaa.business.gov.lv/en/support-opportunities/export-aid-action-plan
- LIAA Idea Cup: https://liaa.business.gov.lv/en/support-opportunities/ideas-and-start-ups
- NLnet CodeSupply: https://nlnet.nl/CodeSupply/

### 14.2 Maximum published cloud / compute offers (non-cash)

| Programme | Maximum headline | Important restriction |
|---|---:|---|
| Google for Startups Cloud funded tiers | Up to $350,000 over 2 years | Funded tiers target qualifying pre-seed–Series A startups; Start tier is up to $2,000 for very early startups with MVP/business model. Regulated-sector, crypto-mining, token-distribution and other restrictions apply. Web3 analytics must obtain written eligibility confirmation. |
| AWS Activate | Up to $5,000 for eligible self-funded founders; up to $200,000 for qualifying Portfolio startups; AI additional credits invite-only | $200k needs an Activate Provider Org ID. Paid-tier AWS account and prior-credit rules apply. Credits cover eligible AWS services only. |
| Microsoft for Startups | Up to $150,000 Azure credits over time | Unlocks based on verified startup progress, service adoption and sustained Azure usage; not cash. |
| EuroHPC AI Factories | Free-of-charge access time through selected EuroHPC calls | Latvia is listed as eligible. Access requires applying for a specific system allocation and passing call-specific review; users have reporting/dissemination obligations. Compute allocation has no cash value and cannot pay salaries. |
| AMD Developer Cloud | Initial $100 credit for eligible developers | Third-party hosted MI300X access; credit expires 30 days after deposit unless email states otherwise. Powered-off instances may still bill; destroy resources and monitor spend. |
| NVIDIA Inception | Free programme membership; no equity and no cash-grant guarantee | Training, ecosystem/partner benefits and potential discounts; eligibility exclusions include crypto-related business categories, so obtain written confirmation for the applicant entity/activity. |

Primary sources:
- Google for Startups: https://cloud.google.com/startup
- AWS Activate: https://aws.amazon.com/startups/credits/
- Microsoft for Startups: https://www.microsoft.com/en-us/startups
- EuroHPC AI Factories FAQ (Latvia eligibility and free access calls): https://www.eurohpc-ju.europa.eu/ai-factories/faqs-ai-factories_en
- AMD Developer Cloud: https://www.amd.com/en/developer/resources/cloud-access/amd-developer-cloud.html
- NVIDIA Inception: https://www.nvidia.com/en-eu/startups/

### 14.3 Do not invent a combined total

There is no valid "maximum cash pile" obtained by adding programme headlines:
- Horizon amounts are consortium-wide; only the assigned beneficiary work package belongs to the startup.
- Google/AWS/Microsoft/AMD/EuroHPC are restricted service credits or allocations, not cash.
- LIAA schemes have distinct applicant, cost, turnover, IP, co-financing, state-aid and no-double-funding rules.
- EIC grant-only demands high maturity and capacity to scale; do not combine it with an equity component while following no-dilution policy.
- NLnet requires open-source deliverables and cannot quietly fund proprietary product features.
- Export Aid is reimbursement and requires historical turnover.

Use a per-cost funding map: every employee hour, invoice, device, model-training task and deliverable has exactly one declared funding source unless the programme explicitly allows complementary state aid. Maintain the de minimis ledger and co-funding evidence in the existing application evidence pack.

### 14.4 Revised no-equity priority order

1. Apply for relevant free allocations/vendor credits: EuroHPC AI Factory access, Microsoft startup credits, AWS Activate Founders, Google Start tier, AMD $100 (only if workload/eligibility fits).
2. Ask LIAA for written eligibility on the exact AI automation/market-intelligence product scope and NACE code; submit the appropriate Innovation Voucher package.
3. Submit NLnet CodeSupply before 2027-01-03 for a separate, genuinely open-source RepoIntel supply-chain module.
4. Pursue LIAA Start-up Support once the product is demonstrably ready for first-customer testing; Knowledge-Intensive support only if actual research-institution IP conditions are met.
5. Apply for Export Aid only before 2026-12-31 if last-year turnover and self-assessment conditions are already satisfied.
6. Form a Horizon Europe consortium only for DATA-03 or DATA-09 if the genuine R&D scope, partner roles and cost model match.
7. Treat EIC grant-only as a later high-TRL route; exclude EIC equity/blended finance from the no-dilution plan.
8. Convert the product into paid pilots and recurring subscriptions; only later use receivables/equipment/project finance supported by customer cash flows.
9. Founder private-share-backed borrowing remains last-stage; no present collateral value or credit capacity is assumed.

**No funding applications, exchange orders, liquidity actions, token issuance, oracle deployment, recordings, Telegram bot, PC automation, payment flow, cloud credits or GPU instances were activated by this plan update. No live trading, signing, borrowing, spending or merge is authorised.**


---

## 15. Unified creator media, adult web, music, wallet security and AI inference product (RU)

**Product concept:** one platform identity, account system, entitlement service and backend for creator media, music, voice tools, Web3 market intelligence and non-custodial payments. "One platform" does not mean one binary/store listing/payment processor: distribution and payments must be separated by content category and platform rules.

### 15.1 Distribution architecture — one platform, policy-compliant surfaces

| Surface | Permitted product role | Explicit boundary |
|---|---|---|
| 18+ web/PWA surface | Lawful, consensual adult creator content, age verification, licensed music/media and account subscriptions | Adult-content processor and age-assurance provider must approve the actual business. No app-store policy evasion or hidden purchase steering. |
| App Store / Google Play companion | Non-explicit music tools, voice inbox, coding assistant, market-data dashboard and account/security controls | No porn, sexually gratifying content, adult-content storefront, promotion, or in-app route to prohibited material. Store approval remains platform-controlled. |
| Telegram bot / Mini App | User-selected voice notes/files, transcription, task intake, alerts and support | Do not use it as the default adult-content storefront. Digital goods/services sold inside Telegram must use Stars (XTR); Telegram says crypto cannot replace Stars for these in-bot digital transactions. |
| Web3 wallet / payment adapter | Optional wallet connection, user-initiated non-custodial payments and payment status | Never assume custody, exchange, remittance or transfer services are unregulated. No platform-held seed phrase or unilateral transfer authority. |
| Shared backend | Accounts, consent, age/entitlement status, media metadata, AI routing, audit and customer support | Use separate access scopes, data retention and payment ledgers per surface; do not merge adult and non-adult processor accounts or disguise merchant category. |

**Store policy gate:** Apple App Review Guideline 1.1.4 bars overtly sexual/pornographic material, and guideline 1.2 says UGC services used primarily for pornography do not belong on the App Store. Google Play's Sexual Content and Profanity policy prohibits apps containing/promoting pornography or sexually gratifying content. Therefore a porn-first native iOS/Android app is not a realistic distribution target. The store companion must remain genuinely non-adult and must not act as a hidden adult-content unlocker. Use a separately operated web product for lawful adult content, with its own age and payment compliance.

Primary rules:
- Apple App Review Guidelines: https://developer.apple.com/app-store/review/guidelines/
- Google Play Inappropriate Content / Sexual Content policy: https://support.google.com/googleplay/android-developer/answer/9878810

### 15.2 Adult creator-content safety, consent and rights

The adult surface is strictly 18+ and must implement:
- privacy-preserving over-18 age assurance appropriate to user jurisdiction; age verification is separate from wallet login or device biometrics;
- creator identity and age checks, evidence of consent and documented rights/releases for every depicted real participant;
- prohibition on minors, child sexual abuse material, coercion, trafficking, non-consensual intimate imagery, revenge porn, hidden-camera content and sexual deepfakes of real people;
- AI-generated adult media only where the depicted subjects are verified fictional adults or real adults with explicit, documented, use-specific consent; visible AI-content labelling and provenance;
- content moderation before publishing, user reporting, rapid takedown, repeat-offender controls, appeals, evidence retention with access restrictions and lawful authority escalation;
- copyright clearance for music compositions, recordings, samples, lyrics, artwork and voice likeness; separate master/publishing/performance rights where applicable;
- deletion, export, retention, privacy and lawful-basis workflows; minimise identity-document retention and do not store raw biometric templates.

The European Commission's age-verification approach is intended to let users prove they are over 18 for legally age-restricted content such as pornography using privacy-preserving methods. Do not equate Face ID/Touch ID/Optic ID with legal proof of age:
https://digital-strategy.ec.europa.eu/en/policies/eu-age-verification

### 15.3 Wallet unlock and transaction authorization

**Security principle:** biometrics unlock a cryptographic operation on the user's device; our servers never receive a fingerprint, face/iris image, biometric template or device passcode.

- iOS: use system LocalAuthentication and Keychain/Secure Enclave access controls. Face ID, Touch ID, and supported system biometrics (such as Optic ID on compatible devices) produce an OS authentication result; application code does not receive raw biometric data.
- Android: use BiometricPrompt + Android Keystore hardware-backed key where available, requiring BIOMETRIC_STRONG and/or the device credential according to the policy. Do not create a camera-based face/iris matcher.
- Device credential fallback: prefer the device's OS passcode/password. A custom four-digit app PIN may unlock a low-risk app session only; it must not by itself authorize a high-value wallet transaction or expose a seed/private key. Apply retry throttling and lockout.
- Transaction approval: show chain/network, token, amount, recipient, fees, expiry and contract/method in human-readable form; verify destination and chain; require fresh OS authentication for each high-risk signing operation.
- Wallet design: non-custodial by default; keys generated/stored on the device or in a hardware wallet. Seed phrase/private key never sent to AI, Telegram, Notion, backend, crash logs or support staff. Account recovery must be explicit, user-controlled and tested.
- Optional wallet connection can be identity/entitlement only (e.g. SIWS); wallet login is not permission to move assets. A valid signature for an authentication message must not be re-used as a transaction signature.
- Separate payment authentication (Apple Pay/Google Pay/3DS) from wallet transaction signing. They are distinct payment rails and authorisation events.

Official security references:
- Apple LocalAuthentication / Secure Enclave: https://developer.apple.com/documentation/localauthentication
- Apple Keychain biometric access control: https://developer.apple.com/documentation/localauthentication/accessing-keychain-items-with-face-id-or-touch-id
- Android Keystore: https://developer.android.com/privacy-and-security/keystore
- Android BiometricPrompt: https://developer.android.com/reference/androidx/biometric/BiometricPrompt

### 15.4 Payments: do not assume one processor can underwrite every category

| Channel / product | Payment design | Restriction |
|---|---|---|
| Native iOS/Android companion | Use relevant App Store / Play billing requirements for digital features that are permitted in those apps | The adult product itself cannot be made store-compliant merely by changing payment processor. Regional store rules vary; check at submission. |
| Telegram bot / Mini App digital goods and services | Telegram Stars (XTR) only | Telegram's current Bot Payments API says digital goods/services inside bots and Mini Apps must be paid exclusively in Stars; crypto and third-party providers are not substitutes for those in-Telegram transactions. |
| Web adult-content subscriptions/creator payouts | An adult-content-capable high-risk acquiring/merchant provider with explicit written underwriting for the exact content and payout model | Stripe says it cannot currently support businesses selling/offering adult content or services. Do not route porn/adult content through Stripe or mislabel the merchant category. Processor must expressly confirm supported countries, cards, chargebacks, reserves, creator payouts and Apple Pay/Google Pay eligibility if wanted. |
| Non-adult AI SaaS / market data | Stripe or another PSP only after its compliance team has approved the actual product, legal entity and business model | Stripe lists cryptocurrency wallets/exchanges and financial services as limited-availability/restricted, requiring contact/approval. Do not assume approval from an ordinary SaaS account. |
| Web3 non-custodial payment | User signs a payment to the verified recipient/contract; platform provides invoice, quote, receipt and reconciliation | Avoid holding customer assets, swapping, custody, operating an exchange or transmitting crypto for others unless appropriately authorised/partnered. |

Sources:
- Stripe Restricted Businesses, updated 2026-09-22: https://stripe.com/legal/restricted-businesses
- Stripe adult-content FAQ: https://support.stripe.com/questions/prohibited-and-restricted-business-list-faqs
- Telegram Bot Payments for Digital Goods/Services: https://core.telegram.org/bots/payments-stars
- Google Pay developer documentation (processor fees/rules still apply): https://developers.google.com/pay/api

Any business providing regulated crypto-asset services in Latvia on a professional basis requires the relevant authorisation under MiCA from Latvijas Banka or another competent authority with valid EU passporting. Get written legal classification before enabling custody, exchange, execution, order transmission, transfer or client crypto payments:
https://www.bank.lv/en/operational-areas/licensing/crypto-asset/crypto-asset-service-providers

### 15.5 AI inference versions and content isolation

Provide one stable inference API with explicit selectable profiles:
- local_free: local Whisper/faster-whisper speech-to-text and a quantised open-weight model for low-risk summaries/classification; no per-token vendor bill, but CPU/GPU, disk and electricity still cost money.
- budget_cloud: low-cost hosted model for approved ordinary coding, translation and summaries, with per-user quotas, per-task caps, provider policy checks and opt-in data routing.
- quality_cloud: higher-quality model for complex coding/review/multimodal tasks only with visible estimated cost and approval thresholds.
- private_gpu: self-hosted AMD MI300X or another qualified GPU, only after hardware/runtime benchmark, security review, budget and destruction/TTL controls.
- batch_offline: asynchronous queued summarisation, transcription and indexing to use spare/free allocations efficiently.
- sensitive_local: adult-media metadata and other high-sensitivity content remain on-device or in an approved isolated/self-hosted environment; do not upload intimate images/audio to a general-purpose inference API unless its terms, lawful basis, consent, security controls and data-processing agreement explicitly permit the exact use.

A router chooses model tier based on task, sensitivity, latency, quality threshold, available credits and total cost. The UI discloses model/provider, data route, cost estimate, retention and whether content leaves the device. Never claim "free" for local compute; measure cost per accepted task. No AI model may generate sexual likenesses of real people without explicit documented consent or any sexual content involving minors.

### 15.6 One account and shared entitlement model

- One identity/account layer with separate roles: customer, creator, moderator, developer, admin and support.
- Separate scopes: public_music, adult_18plus, voice_inbox, market_data, wallet_identity, payment_method, creator_payout.
- Age-verification token grants only the adult scope and has expiry/revocation; it is not a payment or wallet credential.
- Payment provider tokens are stored in the provider's hosted vault/tokenisation system; never store raw PAN/CVV.
- Wallet public address can be linked voluntarily. User signatures are transaction-specific and scoped.
- Audit every entitlement grant, content upload, moderation action, payout instruction, wallet connect and privileged AI task.
- Separate ledgers and reconciliation for card, Apple Pay, Google Pay, Telegram Stars and on-chain payments; do not net or commingle creator funds with company funds.

### 15.7 Implementation order

1. Product/legal map: split 18+ web surface, non-adult app-store companion and Telegram voice assistant; obtain written policy/payment/acquirer reviews.
2. Content & age safety: moderation/report/takedown, creator and rights verification, age assurance token and retention.
3. Account + wallet security: platform biometric APIs, secure key store, device credential fallback, transaction preview and recovery.
4. AI routing: local/budget/quality/private/batch profiles with cost and privacy controls.
5. Payments: Stars for Telegram digital goods; high-risk acquirer for adult web if approved; separate PSP for non-adult SaaS; wallet payments only under a separately reviewed legal model.
6. Creator/media layer: lawful licensed music, original audio, adult media with consent provenance, payout reconciliation.
7. Independent security review: threat model, transaction signing audit, wallet recovery test, privacy review, age gate bypass test, payment dispute test and incident response.
8. Pilot: closed non-adult AI/voice pilot first; adult web pilot only after age, moderation, content-rights and acquirer approvals.

No production payment, content upload, adult-service launch, wallet custody, key signing, creator payout or store submission is authorised by this plan.

---

## 16. JPY borrowing vs EUR capital — cheapest all-in cost, not lowest headline rate (RU)

**Snapshot date:** 2026-12-02. Reference policy rates are not corporate loan offers.

- Bank of Japan's operating guidance is to keep the uncollateralised overnight call rate around **1.25%**; the BOJ page says the next monetary policy meeting is 17–18 December 2026.
- ECB key rates effective 16 September 2026 are: deposit facility **2.50%**, main refinancing operations **2.65%**, marginal lending facility **2.90%**.
- These are central-bank policy rates/standing-facility rates, not prices at which a Latvian startup can borrow. A corporate JPY loan would add bank credit spread, arrangement fees, collateral/covenants, legal costs and FX conversion/hedging.

Official rate pages:
- BOJ: https://www.boj.or.jp/en/
- ECB key rates: https://www.ecb.europa.eu/stats/policy_and_exchange_rates/key_ecb_interest_rates/html/index.en.html

### 16.1 Why a low yen rate can become expensive

If the company earns EUR/USD but the debt principal and interest are JPY, a yen appreciation increases the EUR amount required for every repayment. A 10% JPY appreciation can add roughly 10% to the EUR value of an unhedged JPY liability before considering interest/fees. FX forwards/swaps can reduce that mismatch, but their forward points, collateral and bank spread may consume the apparent interest-rate advantage.

Compare only the all-in EUR-equivalent financing cost:

EUR effective cost = JPY coupon + fees + FX conversion/hedge cost + collateral/liquidity cost + tax/accounting cost + expected FX stress.

Stress at minimum: JPY flat, +10% and +20% against EUR; interest reset +100/+200 bps; revenue -30%; early repayment/hedge break cost. Do not borrow unhedged JPY to pay EUR/USD GPU, payroll or cloud bills without a natural JPY revenue stream.

### 16.2 Japan funding access and eligibility

Japan Finance Corporation publishes fixed-rate loans for business operators and start-ups, including some loans without collateral or guarantors; however its English page says applications/services are provided in Japanese only and describes businesses operating a business. It is not evidence that a Latvia-only SIA or a non-resident founder can access the same terms.

- JFC loan information: https://www.jfc.go.jp/n/english/operations/mbis/loans.html
- Obtain written eligibility confirmation from JFC or a Japanese bank before incorporating a Japan entity or paying advisers.
- A Japanese subsidiary must have a genuine business rationale, governance, accounting, tax filings, local substance and repayment source; do not create an empty shell to obtain subsidised credit.
- A Japanese bank may consider an overseas borrower or JPY facility only under its actual cross-border policy and credit underwriting. No rate or approval is assumed.

### 16.3 Capital ranking for this Latvia/EU startup

1. Grant / free compute / customer prepayment: cheapest when genuinely eligible because there is no loan FX exposure; note delivery obligations and restrictions.
2. EUR working-capital or equipment finance matched to EUR revenue/assets, including ALTUM-backed options where eligible.
3. EIB/EIF/European guarantee-backed debt where the company meets maturity and risk criteria; compare actual bank offers and fees.
4. JPY debt only if there is stable JPY revenue, Japanese operating substance or a fully priced hedge with a lower stressed EUR cost.
5. Founder personal borrowing against private shares remains a later-stage and separate personal liability; never treat low BOJ policy rates as access to a cheap founder loan.

No yen borrowing, FX derivative, guarantee, loan application or personal pledge is authorised here.

**Decision:** do not label yen "the cheapest capital on earth". It is currently a low policy-rate currency compared with the cited euro-area facilities, but the company's real cost depends on lender access, credit margin and FX risk. Я не финансовый советник; obtain comparable written term sheets and have the currency hedge reviewed before taking foreign-currency debt.


---

## 17. Consent-based network measurement, safe public-web research and credit/card architecture (RU)

### 17.1 Product decision: no open residential proxy network

The platform may offer opt-in network diagnostics from a participant's own residential connection, but it must not turn participant devices into unrestricted proxy exits for AI agents or third parties.

Allowed model:
- A user installs or opens a clearly identified client, sees the exact one-shot test target (a company-controlled endpoint), purpose, expected bytes, duration and data fields before opting in.
- The device runs only a fixed, signed diagnostic job: DNS resolution, TLS reachability, latency, throughput to our own test endpoint and coarse route/ASN/region measurement where lawful.
- The client has a persistent visible active state for any longer test, an immediate stop button, per-job byte/time caps and a revocation/deletion route.
- The backend stores aggregate network-quality results and coarse geography/ASN only when justified; it does not retain the participant's raw residential IP as a product dataset. Raw connection IP is transient at the ingress edge, access-restricted, excluded from analytics and redacted from application logs.
- Do not pay participants per GB or sell their IP/reputation. Any incentive should be a non-transferable, non-cash service discount/usage benefit, subject to legal review and a clear no-e-money classification.
- Consent is separate, granular, informed, purpose-specific and revocable. Refusal must not degrade unrelated product functions. No hidden SDK enrolment, VPN bundling, background proxying or vague terms-of-service consent.

Prohibited:
- generic HTTP/SOCKS proxying, residential exit-node rental or arbitrary third-party traffic through users' devices;
- rotating residential IPs to evade site rate limits, bans, CAPTCHAs, paywalls, account restrictions or geographic access controls;
- using participant connections for credential stuffing, scraping behind login, bot traffic, fake accounts, ad fraud, market manipulation or network scanning;
- allowing agents/customers to choose arbitrary URL, port, protocol or destination through a participant node;
- storing, brokering or reselling a raw residential-IP pool.

The FBI warns that residential proxy networks can turn enrolled devices into infrastructure used by criminals, including where SDK-based enrolment is hidden or consent is unclear. An explicit opt-in screen does not by itself make unrestricted proxying safe or lawful. Reference: https://www.fbi.gov/investigate/cyber/alerts/2026/evading-residential-proxy-networks-protecting-your-devices-from-becoming-a-tool-for-criminals

### 17.2 GDPR treatment of IP and network metadata

IP address may be personal data under GDPR where it relates to an identifiable person; pseudonymised or hashed IP data can remain personal data if re-identification is reasonably possible. Treat IP, precise network location, ISP, device ID and timestamp as personal data unless a documented assessment establishes otherwise.

Required controls:
- data protection impact assessment before any distributed edge/measurement pilot;
- documented purpose, lawful basis, transparent notice, data minimisation and retention schedule;
- raw IP not stored in business analytics; redact proxy/CDN/application logs, or keep tightly restricted security logs only for a documented short retention period;
- separate security telemetry from product analytics; encrypt in transit/at rest and restrict operator access;
- aggregate output by sufficiently large cohorts; suppress small cells that could identify a household;
- process access/deletion/objection requests and revoke participant job credentials immediately;
- assess processors, international transfers, subprocessors and whether an Article 28 DPA is required.

European Commission GDPR guidance explicitly includes IP addresses among examples of personal data:
https://commission.europa.eu/law/law-topic/data-protection/data-protection-explained_en

### 17.3 "Open space" for AI agents: public-web research sandbox, not the entire internet

Do not promise agents can explore the entire internet or discover all data leaks for free. The product is a governed public-web research environment, scoped to lawfully accessible content and explicitly authorised assets.

Allowed:
- public webpages, public documentation, public sitemaps/RSS, open datasets and APIs whose terms permit automated use;
- transparent crawling with a stable crawler identity, cache, source URL, fetch time, provenance and retention metadata;
- honoring RFC 9309 robots rules, published crawl policies, site terms, rate limits and takedown requests; robots.txt is a crawler convention, not a substitute for access permission or a licence;
- user-approved research queries, domain scopes and budgets;
- vulnerability/exposure checks only for domains and assets the customer owns or is explicitly authorised to test;
- passive exposure monitoring for the customer's own domains using DNS, TLS/certificate, public repository and approved threat-intelligence signals. For accidental credential exposure, retain only a redacted indicator/fingerprint and notify the responsible owner; never test, use or republish the credential.

Prohibited:
- bypassing authentication, paywalls, CAPTCHAs, technical access controls or account restrictions;
- crawling private chats, protected Telegram content, private repositories, personal cloud drives or non-public databases;
- collecting, indexing, selling or redistributing leaked passwords, session cookies, API keys, private keys, payment data, personal intimate files or doxxing records;
- scanning arbitrary public IP ranges, port ranges or services without explicit scope/authorization;
- exploiting vulnerabilities, attempting login with discovered credentials, exfiltrating files or downloading malware/executables;
- treating public accessibility as proof of lawful reuse, redistribution or copyright permission.

**Network egress guard** for every agent/browser/connector:
1. Only HTTP/HTTPS to approved public-domain scopes, or separately registered customer-authorised domains.
2. Resolve and validate every destination before connection and after every redirect; bind the connection to the validated IP to mitigate DNS rebinding.
3. Block loopback, RFC1918/private, link-local, multicast, unspecified, reserved and IPv4-mapped IPv6 destinations, plus cloud metadata endpoints and internal control planes.
4. Deny arbitrary ports/protocols, raw sockets, SMTP, SSH, RDP, SMB, database protocols, browser extension installs and local-file access.
5. Strip ambient cookies, Authorization headers, browser session state and client certificates; use isolated ephemeral browser profiles.
6. No form submission, state-changing HTTP method, purchase, account creation, message send, upload or other external write without a separately defined and approved workflow.
7. Apply domain concurrency caps, requests/second, pages/job, bytes/job, timeouts, redirect caps, crawl depth and a global spend/token budget.
8. Check robots policy and site terms before crawl. RFC 9309 explains that the Robots Exclusion Protocol is not an access-authorisation mechanism; permission and legal basis must be established separately.

References:
- IETF RFC 9309 Robots Exclusion Protocol: https://www.rfc-editor.org/rfc/rfc9309
- European Commission GDPR personal-data guidance: https://commission.europa.eu/law/law-topic/data-protection/data-protection-explained_en

### 17.4 Safe IP-leak / exposure product

Sell exposure detection for customers' own digital assets, not a general database of compromised people.

- Customer proves domain/organisation control before a scan is scheduled.
- Use passive sources and approved scanners in a declared scope; no arbitrary internet-wide port scan.
- Identify exposed secrets by type and cryptographic fingerprint; do not retain full credential values, private keys, cookies or passwords.
- Do not validate a discovered credential by attempting login or API calls. Notify the customer with redacted evidence and recommended rotation/revocation.
- For third-party exposure discovered incidentally, do not download further data; capture minimum redacted metadata, stop collection and follow responsible disclosure/legal guidance.
- Keep an evidence receipt, scope authorisation, data-source licence, timestamps, severity, owner notification and remediation status.
- Prevent agent-generated summaries from reproducing the leaked secret. Apply DLP scanning to outputs, logs and PR content.

### 17.5 Digital credits vs virtual payment cards

Keep three products distinct:

**A. Internal AI usage credits (first MVP):**
- non-transferable, non-cash, non-withdrawable units representing only a disclosed quantity of our own inference/transcription/research service;
- cannot be sold, redeemed for fiat/crypto or used to pay unrelated merchants;
- ledger has issue, consume, expire, refund/adjust and audit events;
- clear expiry/refund rules and a zero-negative-balance policy;
- legal review must confirm the design does not constitute e-money, a payment account, stored value or a regulated payment instrument. Avoid calling them "cash", a bank balance or a credit card.

**B. Company virtual expense cards (later, via issuer):**
- use an authorised card-issuing/BaaS partner; the partner handles programme eligibility, account-holder/cardholder onboarding, card network, safeguarding/settlement and regulatory duties according to contract;
- Stripe Issuing offers live-mode access only after a separate application and eligibility review; Stripe's support page says commercial Issuing is supported in the US, UK and certain EU countries, and test mode does not imply live approval. Historical Stripe launch material explicitly included Latvia among European launch countries; confirm current Latvian entity/cardholder eligibility directly with Stripe before relying on it;
- Adyen Issuing documents virtual and physical Visa/Mastercard issuance in the EEA and requires onboarding through its sales process;
- cards should be business expense/debit/prepaid instruments funded from an approved company balance, with per-card merchant category, amount, time and country controls. Do not promise consumer revolving credit or lending.
- do not create or display card PAN/CVV in our own application; use issuer-hosted tokenisation/embedded components. No raw card data in AI prompts, logs or repository.

**C. General-purpose stored value / redeemable credit:**
- if users pay us funds and we issue monetary value that is stored, represents a claim against us and is accepted by third parties, it may be e-money under Latvian law.
- Latvijas Banka says an authorisation is required for e-money issuance as a general rule. A registered small EMI has narrow closed-loop/Latvia-only conditions and is not a shortcut for a widely accepted card balance. A card usable at merchants outside the closed loop changes the analysis.
- Do not launch reloadable transferable balances, card-linked stored value or cash-out until Latvijas Banka/legal counsel classifies the exact structure and the issuer/EMI arrangement is signed.

Official references:
- Latvijas Banka e-money services (updated 2026-06-03): https://www.bank.lv/en/component/content/article/681-services/760-services-for-fintechs/17697-e-money-services
- Latvijas Banka licensed EMI (updated 2026-07-15): https://www.bank.lv/en/operational-areas/licensing/electronic-money-institutions/licensed-electronic-money-institution
- Latvijas Banka registered EMI limitations (updated 2026-07-15): https://www.bank.lv/en/operational-areas/licensing/electronic-money-institutions/registered-electronic-money-institution
- Stripe Issuing application and country conditions: https://support.stripe.com/questions/how-to-apply-for-issuing
- Stripe Issuing European launch information: https://stripe.com/gb/newsroom/news/stripe-issuing-launches-in-europe
- Adyen Issuing EEA documentation: https://docs.adyen.com/issuing/

### 17.6 Commercial models

- Public-Web Research API: subscription based on accepted public-domain/source scope, requests/pages, retention and export rights.
- Customer Exposure Monitor: monthly domain/asset coverage, alerts and evidence receipts for owned/authorised domains.
- Residential Network Quality Insights: aggregate latency/availability by coarse region/ASN from opt-in one-shot probes to our own endpoints; never sell raw IP or route customer traffic through participants.
- AI Usage Wallet: purchase service units for our own inference/transcription tasks; no cash-out/transfer by default.
- Corporate Expense Card Console: later issuer-integrated admin controls and reconciliation; do not issue cards ourselves before regulatory and sponsor approval.

### 17.7 Implementation order / acceptance

1. Build public-web agent sandbox without residential proxying: outbound firewall, safe URL fetch, SSRF/DNS-rebinding defenses, robots/terms and rate-budget controls.
2. Add own-domain proof-of-control and passive exposure monitoring; output redacted signals only.
3. Add optional residential network measurement client restricted to fixed first-party endpoints, explicit consent and short-lived raw-IP processing; default OFF.
4. Add non-cash internal service-credit ledger (not an externally redeemable wallet); legal review before public sale.
5. Only then assess Stripe Issuing/Adyen for company expense cards; test-mode success is not live issuance approval.
6. Before any stored-value/card wallet or customer money flows, obtain Latvijas Banka perimeter advice and agree an authorised issuer/EMI/payment partner.

Acceptance tests:
- Participant device cannot be used as an arbitrary proxy; requests to non-allowlisted domains fail closed.
- Raw IP is absent from application analytics, agent prompts and task output; retention is documented and testable.
- All network tests display purpose/destination/bytes and have a working stop/revoke path.
- Agent cannot access localhost, private networks, cloud metadata, local files, cookies, secrets or arbitrary ports.
- Crawler uses a named identity, caches robots policy, observes rate budgets and logs source provenance.
- Leak-monitor only scans proven owned/authorised assets; secrets are redacted; no credential testing occurs.
- Internal credits cannot be transferred, redeemed or spent at third parties.
- Virtual cards can only be provisioned in issuer sandbox until written live approval; cardholder/KYC/merchant-category and per-card risk controls are tested.

**No residential proxy pool, internet-wide IP scanner, leaked-credential database, payment card, credit balance, card account, issuance programme, cloud resource or agent internet access has been activated by this documentation change. No external scan, proxy traffic, funding action or merge is authorised.**


---

## 18. EU-built, US-scaled strategy and technology experiment portfolio (RU)

### 18.1 Investor pitch — Latvia/EU as the build base, USA as the scale market

**One-line pitch**

We are building a Europe-founded, globally deployable AI and Web3 infrastructure company: privacy-first agent automation, portable inference, trusted cross-chain market intelligence and programmable payment workflows. We develop and validate in Latvia/EU, then commercialise in the United States through customers, channel partners and a local go-to-market presence when traction justifies it.

**60-second investor narrative**

Europe is our engineering, research and trust base; the United States is our scale and customer-acquisition market. Latvia gives the company an EU home, euro-area operating environment and access to European customers, talent, research partners and cross-border innovation programmes. The European Commission's Startup and Scaleup Strategy explicitly targets better finance, market uptake, talent and infrastructure, while EuroHPC's AI Factory network includes the Latvian AIFA-LAT antenna. Eligible organisations can apply for AI Factory resources; EuroHPC access time under its calls is free of charge but allocation is reviewed and not guaranteed.

Our first wedge is not an all-in-one consumer super-app. It is a sellable B2B platform: voice-to-work automation + evidence-backed public-web research + cross-chain market-data integrity + portable inference. Miniature Inference orchestrates agents and model routing; Studious Pancake provides source provenance and Web3/market intelligence. We measure cost per accepted task, evidence quality, privacy leakage, latency and customer value rather than headline token throughput.

We then use SelectUSA Tech and the Enterprise Europe Network to identify US sectors, customers, partners and locations. SelectUSA Tech is designed for eligible international technology startups planning US expansion within 2–3 years and offers counselling/networking, but does not guarantee introductions, funding or market access. We expand after paid pilots and repeatable unit economics, not before.

**Positioning rule:** describe us as "EU-founded / Latvia-based" only once the legal entity and actual operations support that statement. Do not say "EU-funded", "EU-backed", "venture-backed", "EuroHPC-backed" or "US-backed" until a specific award, allocation, investment or signed partnership exists. A €5bn Scaleup Europe Fund headline is an equity growth-financing initiative, not a non-dilutive grant or funding already committed to this company.

### 18.2 Why Latvia/EU first

- **Regulatory home and market:** an EU-established company can build an EU compliance programme once and sell across the Single Market in accordance with the applicable rules. For crypto-asset services, a Latvian CASP authorisation may enable EEA cross-border service by notification; it is not US authorisation and does not automatically cover every token/payment activity.
- **Compute access:** AIFA-LAT is listed as Latvia's AI Factory Antenna. Eligible applicants can apply for free-of-charge EuroHPC access time through specific calls, subject to technical and programme review, reporting and dissemination conditions. It is an allocation opportunity, not a guaranteed GPU grant.
- **Research/industry network:** collaborate with Latvian universities, research institutions, EDIHs, AI factories and SMEs; test privacy-preserving AI, inference efficiency, cyber resilience and market data quality with real partners.
- **Funding ecosystem:** LIAA, ALTUM, Horizon Europe, EIC grant-only routes and NLnet offer different instruments. Distinguish cash grants/reimbursement, wage support, vendor credits, compute allocation, loans and equity. EIC Fund/Scaleup Europe equity is not part of the zero-dilution base plan.
- **Cost and focus:** start with a small engineering team and shared infrastructure, benchmark local/open compute and free allocations first, and purchase external capacity only when a workload justifies it.
- **Trust as a differentiator:** GDPR, consent-first recording, scoped agent permissions, auditable provenance, rights-cleared content and non-custodial wallet design are product features—not claims that EU residence alone guarantees compliance.

Official sources:
- EU Startup and Scaleup Strategy and implementation: https://research-and-innovation.ec.europa.eu/strategy/strategy-research-and-innovation/jobs-and-economy/eu-startup-and-scaleup-strategy_en
- EuroHPC AI Factories; AIFA-LAT is listed: https://digital-strategy.ec.europa.eu/en/policies/ai-factories
- Free-of-charge EuroHPC access calls and Latvia eligibility: https://www.eurohpc-ju.europa.eu/ai-factories/faqs-ai-factories_en
- Latvijas Banka MiCA/CASP authorisation and passporting: https://www.bank.lv/en/operational-areas/licensing/crypto-asset/crypto-asset-service-providers

### 18.3 USA expansion: beachhead, not immediate relocation

**Recommended sequence**

1. **Remote validation from Latvia:** interview US developer tools, fintech infrastructure, Web3 analytics, cybersecurity and media workflow buyers. Choose one high-value buyer/use-case; do not pitch all product verticals at once.
2. **SelectUSA Tech:** apply if the startup meets the programme's eligibility criteria and plans expansion within 2–3 years. Use counselling, location research, federal-agency/Economic Development Organisation connections and programming. No grant or investor introduction is guaranteed.
3. **Enterprise Europe Network:** use local Latvian EEN contact for international market advice, partner search and US distribution/channel relationships; companies receive services but do not become network members.
4. **Paid US design partners:** run time-boxed B2B pilots with data-processing/security terms, clear deliverables, US-dollar pricing and support boundaries. Use a US distributor/reseller or cloud marketplace where it reduces sales friction.
5. **US entity only when justified:** establish a US subsidiary/Delaware entity only when customer contracts, hiring, investor requirements, tax nexus, liability separation or payments justify the cost. Keep the Latvian/EU parent and IP ownership structure coherent; do not create an empty shell for grants/loans.
6. **Regulatory perimeter before money movement:** obtain US legal analysis before custody, exchange, receiving/transmitting customer crypto, fiat payout, money transmission or card/stored-value activity. FinCEN treats certain virtual-currency exchanger/administrator models as money transmission; separate state money-transmitter and other federal/state requirements may apply. Use a licensed/registered partner until the business has a documented legal path. EU CASP passporting is not a US passport.

Official market-entry sources:
- SelectUSA Tech: https://www.trade.gov/selectusa-tech
- SelectUSA Tech eligibility and benefits: https://www.trade.gov/selectusa-tech (eligible international startups planning US expansion in 2–3 years; no guaranteed funding or connections)
- Enterprise Europe Network: https://een.ec.europa.eu/about-enterprise-europe-network
- FinCEN convertible virtual currency guidance: https://www.fincen.gov/resources/statutes-regulations/guidance/application-fincens-regulations-persons-administering

### 18.4 Product sequencing for investors

Do not lead an institutional investor pitch with adult content, token-price control, residential proxies or a speculative flashloan bot. Lead with the auditable technology and an urgent B2B buyer problem. Keep higher-risk/consumer surfaces separate and later.

| Phase | Commercial product | Primary customer |
|---|---|---|
| 1 | Voice-to-work / coding agent with approved connectors and reproducible task receipts | Software teams, agencies, developer-tool teams |
| 2 | Public-web research and customer-owned exposure monitoring | Cybersecurity teams, SaaS operators, compliance teams |
| 3 | Cross-chain price data, source provenance and payment quote API | Web3 infrastructure, wallets, payment providers, market-data teams |
| 4 | Portable inference router and compute scheduler | AI application developers and teams with inference workloads |
| 5 | Creator/music workflow and compliant 18+ web product | Rights-cleared creators/platform partners; separate risk, age and payment stack |

The same account/backend may support several surfaces, but each customer segment, risk class, content category and regulated activity has a separate entitlement, payment route, data policy and operating company analysis.

### 18.5 Additional technology experiments — reproducible, low-cost and defensible

Each experiment must have a hypothesis, baseline, dataset/source licence, benchmark, threat model, spend ceiling, stop condition and a reproducible result. Use synthetic data/devnets first; do not expose customer secrets or perform public-market actions in a research experiment.

| Experiment | What to test | Success evidence / safe boundary |
|---|---|---|
| Portable inference router | Same coding/transcription tasks across local CPU, open models, approved cloud and EuroHPC/AMD GPU | Cost per accepted task, latency, quality, failover correctness; never compare raw token speed alone |
| Quantisation + speculative decoding | INT8/4-bit, KV cache, speculative decoding, continuous batching | Correctness retention, memory, throughput and joules/accepted task; pin model/runtime/ROCm digests |
| Federated / edge inference | Keep voice/audio data local and send only minimal embeddings/gradients or approved summaries | Privacy leakage tests, task quality, network bytes and client battery/CPU; opt-in nodes only |
| Confidential inference | Trusted execution environments or confidential VMs for selected sensitive workloads | Attestation chain, side-channel threat model, key isolation, cost/latency; never claim encryption eliminates all leakage |
| Privacy-preserving telemetry | Differentially private aggregate network quality and consented endpoint measurements | Re-identification risk, utility vs privacy budget, deletion/revocation; no household-level IP dataset or proxy exit nodes |
| Public-web agent containment | Browser isolation, egress allowlists, SSRF/DNS-rebinding defenses, prompt-injection-resistant tool permissions | Blocked private/metadata routes, no ambient cookies, reproducible scope audit and budget enforcement |
| Secret-exposure monitor | Passive scanning of verified customer-owned domains/repos and approved sources | Redacted indicators, owner notification, secret rotation; never attempt login or store/use exposed credentials |
| Verifiable data provenance | Signed source receipts, immutable hashes, timestamps and licence metadata for each data observation | Replay reproduces source lineage; user can distinguish source data from model inference |
| Cross-chain price integrity | Independent-source index, pool depth, confidence/freshness, outlier quarantine and manipulation detection | Backtest false-positive/false-negative, quote deviation and oracle stress on simulated/devnet events; no price fixing |
| Flashloan economic stress lab | Offline/devnet simulations of fees, liquidity, liquidation, repayment and atomicity | Exact state and full repayment proof; no live borrow/sign/send or oracle manipulation |
| Passkey + wallet session keys | OS biometrics, hardware-backed key release, short-lived spend-limited session keys and transaction previews | Phishing/replay/recovery tests; no biometric template/seed at server; human approval for each high-risk transfer |
| Privacy-preserving age/credential proof | EU age-verification blueprint / verifiable credential proof that reveals only threshold or entitlement | Verify issuer, expiry, revocation and replay resistance; do not equate device biometrics to legal age proof |
| Creator media provenance | C2PA/content credentials, licence metadata, consent receipts and audio watermark/fingerprint | Detect missing rights/AI provenance, takedown and attribution; only lawful rights-cleared source media |
| Speech pipeline | Local VAD, Whisper/faster-whisper, diarisation (only with consent), streaming partial transcripts and transcript correction | Word error rate by language/noise, latency, speaker consent and data-retention tests |
| Agent memory isolation | Per-user/per-project memory namespaces, source citations, retention and deletion | Cross-tenant leakage tests, stale-memory tests, provenance; no raw credential indexing |
| Payment sandbox / card controls | Provider-hosted tokenisation, 3DS/Apple Pay/Google Pay sandbox, ledger reconciliation and issuer card controls | Idempotency, chargeback/refund tests, no PAN/CVV in app; production only after provider/legal approval |
| Energy-aware compute scheduler | Queue batch work to local/off-peak/allocated compute; defer low-priority inference | Cost and energy per accepted task, queue SLO and no unapproved spend |
| Agent-to-agent capability economy | Signed task manifests, scoped capabilities, metered service credits and audit trails | No transfer/cash-out of internal credits; no agent may grant itself new permission or spend authority |

### 18.6 Experimental method and acceptance gate

For every experiment:
- publish a one-page experiment card: hypothesis, owner, baseline, environment, pinned versions, input rights, expected benefit, max spend, privacy/safety classification and abort condition;
- test offline or on devnet first; synthetic fixtures never count as production evidence;
- keep one owner per canonical component and use isolated worktrees;
- independent evaluator verifies correctness and safety from a separate harness;
- record raw inputs/outputs only where lawful and necessary; hash/source receipts and redact secrets;
- publish a concise benchmark including failure cases and negative results;
- graduate from experiment to product only when repeatable, commercially useful and legally reviewable.

**Investor proof points:** paid pilots, renewal intent, useful task completion rate, cost per accepted task, inference availability, source provenance coverage, security test results, data-rights documentation, gross margin and customer acquisition cost. Do not claim EU backing, grant approval, venture investment, EuroHPC allocation, US customer traction or regulatory authorisation until independently evidenced.

### 18.7 US expansion readiness gate

Before spending on a US office/entity, require:
- a narrow buyer profile and at least three serious design-partner discussions; paid pilot or written procurement path is stronger than general interest;
- US pricing, support timezone, sales tax/VAT analysis, contract terms, DPA/security questionnaire and product liability review;
- IP chain-of-title and export-control/sanctions screening where relevant;
- state-by-state legal analysis for payments, crypto and adult-content activities;
- an approved merchant/acquirer/issuer and chargeback/fraud plan for each payment rail;
- budget for incorporation, annual filings, tax/accounting, insurance, legal, employment and customer support;
- board/shareholder approval of subsidiary, intercompany IP/licence, transfer pricing and data transfer arrangements.

**Decision:** remain Latvia/EU-founded and EU-operated for R&D and first commercial validation. Use EEN and SelectUSA Tech to build a measured US go-to-market path. Create US operating substance only when signed customers or a material strategic requirement justify it. No assumption of free US capital or automatic US regulatory permission.


---

## 19. Verified token economics, fastest LIAA voucher route and bankable credit ladder (RU)

**Verified snapshot:** 2026-12-02. Re-check programme balances and provider pricing at application/order time. The figures below are not an award or a loan offer.

### 19.1 Sonnet 5.5: distinguish tokens, API pricing and hourly compute

Anthropic's official Claude Platform model page lists Claude Sonnet 5.5, model ID \`claude-sonnet-5-5\`, at:
- Input: USD 2 / million tokens.
- Output: USD 10 / million tokens.
- 1M context window; max output 128K.

A quoted USD 1.99/hour is not the published Anthropic Sonnet 5.5 token price. Treat it as a third-party runtime/compute/session quote until its invoice/terms prove exactly what is included. API token charges may be additional. If the USD 1.99/hour represents a VM/worker, 100 hours = USD 199, 500 hours = USD 995, 720 hours = USD 1,432.80, before storage/network/tax and any model API charges.

At official base rates, token cost is:

\`cost_USD = (input_tokens × 2 + output_tokens × 10) / 1,000,000\`

Illustrations for 30M total tokens:
- 30M input + 0 output: USD 60.
- 24M input + 6M output (80/20): USD 108.
- 15M input + 15M output (50/50): USD 180.
- 30M output + 0 input: USD 300.

These calculations exclude cache, batch discounts, retries, tools, images, other model/provider charges and hourly runtime. A 30M token allocation is not cash, collateral, revenue or a company valuation. Before using USD 1.99/hour in an investor or grant budget, record provider, endpoint, model ID, token-in/token-out counters, included/excluded services, rate limits, taxes, overage and cancellation terms.

Primary pricing sources:
- Sonnet 5.5 model overview: https://platform.claude.com/docs/en/models/sonnet-5-5/overview
- Claude Platform full pricing: https://platform.claude.com/docs/en/about-claude/pricing

### 19.2 The fastest LIAA tech-voucher route (current application window)

**Aid for Innovation Vouchers is currently shown as open for applications.** The current English LIAA page describes it as support for Latvian companies developing new products/technologies in cooperation with research institutions. Published support:
- Exploration voucher: up to €10,000 at 100%.
- Classic voucher: up to €25,000 at 85%.
- Design voucher: up to €5,000 at up to 85%.
- Highly qualified employee support: up to €25,000 at 45%.
- Eligible work includes techno-economic feasibility, industrial research, experimental development, industrial product design, IP protection, certification/testing and designer services.
- Applicants must be Latvian-registered micro/small/medium companies, have no tax debt above €150, not be insolvent, meet de minimis requirements if applicable, and develop a new product/technology with justified demand, competitive benefit and a product-development/business plan in RIS3 areas.
- The voucher works as a guarantee/partial-payment letter to the service provider; it is not unrestricted working-capital cash.
- The implementation period is up to 12 months and must end by 29 February 2028 according to the current expanded programme page.
- November 2026 LIAA update expanded programme funding to €7,215,930 and confirms applications while funds remain; the Latvian programme page showed remaining funds of €1,385,122.16 as at 16 November 2026. Treat that balance as a dated snapshot, not an assurance of current availability.
- For classic support at 85%, confirm the exact eligible-cost base and maximum subsidy calculation in the live application/contract. Do not assume the gross project budget equals the aid amount.

Official sources:
- LIAA Innovation Voucher current English page: https://liaa.business.gov.lv/en/support-opportunities/innovation-vouchers
- LIAA November 2026 update: https://liaa.business.gov.lv/en/news/funding-innovation-vouchers-has-been-increased-and-support-options-have-been-expanded
- LIAA current programme in Latvian: https://liaa.business.gov.lv/atbalsta-iespejas/inovaciju-vauceru-atbalsts

**Important exclusion:** LIAA's published voucher conditions list trade and financial intermediation among non-eligible sectors. Do not re-label an actual regulated payment/financial-intermediation activity as generic AI software. Ask LIAA in writing whether the real applicant's NACE and a separately ring-fenced AI developer-tool work package qualify. Keep costs and IP scope genuinely separate, not cosmetically renamed.

### 19.3 The best voucher work package for these repositories

Proposed eligible-scope candidate, subject to LIAA's written confirmation and external-provider eligibility:

**"Evidence-backed AI Coding Agent: Reliability, Privacy and Cost-per-Accepted-Task Validation"**

A standalone 8–12 week R&D/experimental-development package:
1. External technical/economic feasibility and baseline assessment for multi-model code-agent routing.
2. Independent benchmark of local, low-cost and quality-tier models against a fixed, rights-cleared coding task set.
3. RepoIntel exact-SHA context retrieval and source provenance evaluation.
4. Isolated agent execution and browser/SSRF/secret-leakage security testing.
5. Russian/English voice-to-task transcription evaluation with local-first processing.
6. Prototype test report: task correctness, accepted patch rate, regression rate, cost per accepted task, latency, useful token throughput, privacy/security findings and reproducibility.

The applicant must choose an appropriate research institution or qualified external provider under the current programme rules. Define deliverables, measurable baselines, project period, cost plan, work ownership, IP/data rights and conflicts-of-interest declaration before submitting. The November 2026 programme update introduced revised application requirements; use the live checklist rather than an old template.

Do not put the following into the voucher cost plan unless the scheme explicitly confirms them eligible: ordinary API balance, generic cloud credits, unrestricted GPU rental, routine hosting, marketing, founder personal expenses, financial trading capital, flashloan principal or a speculative token budget. The voucher should pay for a defined eligible R&D service/output, not simply buy more tokens.

### 19.4 Additional Latvia/EU non-dilutive resources

- **Digital Accelerator of Latvia / EDIH:** request "Test Before Invest" for AI/HPC/cybersecurity prototyping, technology consultation, digital roadmap, experimentation and access to equipment/software. This is a technical support route, not automatically a cash grant or free unlimited compute. Apply: https://www.digitallatvia.lv/registracija
- **LIAA Start-up Support:** published route for Latvian high-growth innovative startups; up to 45% co-financing of eligible highly qualified employee remuneration based on actual hours, plus tax incentives. The product must be ready for initial-customer testing or the applicant must meet another qualifying route. It is wage support, not unrestricted cash to pay model APIs. Confirm current funds, sector rules and application deadline with LIAA: https://liaa.business.gov.lv/en/support-opportunities/start-support
- **EuroHPC AI Factory:** apply for allocated compute under the relevant open call; allocation is competitive, workload/use restrictions and reporting apply, and compute time cannot be treated as cash: https://www.eurohpc-ju.europa.eu/ai-factories/faqs-ai-factories_en
- **LIAA Commercialisation Support:** the currently published page says applications are closed. Do not put its prior up-to-€300k/50% headline into the immediate funding plan as if a new application were open: https://liaa.business.gov.lv/en/support-opportunities/commercialisation-support

### 19.5 How to obtain the largest sensible loan

Separate the amount of an available instrument from the amount a bank will lend.

**Stage A — pre-revenue / first MVP**
- Primary: grants, LIAA voucher, EDIH/EuroHPC access and paid design-partner pilots.
- Possible debt: ALTUM Start-up Loan up to €250,000 at a fixed rate from 4.9%, subject to underwriting. Working-capital term up to 3 years; investment/equipment up to 10 years; company can apply before it is established with a clear business plan. This is a loan, not a grant. https://www.altum.lv/en/services/enterprises/loan-for-starting-a-business/
- Do not use a personal consumer loan or pledge founder private shares to fund unproven AI-token consumption.

**Stage B — product has customers, invoices and repeatable revenue**
- Approach a commercial bank or leasing provider for a working-capital line, equipment lease, receivables finance or investment loan.
- Ask that lender to structure the application with an ALTUM credit guarantee if collateral is insufficient.
- ALTUM's business credit-guarantee page publishes support up to 80% of financing principal, up to €25m and up to 10 years. It is collateral support for a bank/leasing product, not a €25m cash grant or an automatic €25m loan approval.
- The bank/financier submits the guarantee application. Company remains liable for the full debt and incidental payments.
- ALTUM's current criteria include transparent financial history, positive creditworthiness and assessment of project viability, source of funds and collateral. Published target ratios include adjusted equity ratio >=20%, net debt/EBITDA <=5 and DSCR >=1.2 (with 1.4 for specified real-estate development cases). Check applicable calculation and all current documents with ALTUM and the proposed bank.
- ALTUM says the guarantee can support investment loans, working-capital loans, financial leasing and factoring.

Official details:
- ALTUM credit guarantees: https://www.altum.lv/en/services/enterprises/credit-guarantees/
- ALTUM Latvian eligibility/financial indicators and lender process: https://www.altum.lv/pakalpojumi/biznesam/kredita-garantijas/

**Stage C — larger multi-million corporate finance**
Build a bankable financing package and let the bank size the facility. Do not assume the €25m guarantee headline is the company's borrowing limit or available amount. The credit committee will test:
- audited historical accounts, bank statements, tax status and ownership;
- signed customer contracts, recurring collected revenue, renewal/churn, customer concentration and receivables quality;
- gross margin and actual free cash flow, not only projected net profit;
- equipment invoices/independent valuations and lender's security ranking;
- monthly cash-flow downside case, working-capital cycle and repayment source;
- debt service coverage, existing debt, guarantees and contingent liabilities;
- company/UBO KYC, sanctions, data/security/IP rights and regulatory permissions.

A forecasted million of profit is not a million of repayment capacity. Build a monthly cash-flow model and distinguish ARR, signed backlog, invoices, collected cash, EBITDA and cash available for debt service.

**Illustrative debt service stress (not a lender quote):** €1,000,000 amortising over 5 years at a hypothetical 8% annual rate produces approximately €243,317 annual debt service. At a 1.2 DSCR, the borrower would need roughly €291,980 of annual cash flow available for debt service before additional stresses. If revenue is only forecast, this does not meet the evidential standard of collected recurring cash.

### 19.6 Turn 30M tokens into evidence a lender and grant reviewer can accept

Do not submit "30M coding tokens generated" as a financial asset. Produce this evidence ledger from the two repositories:
- exact model/version/provider and whether tokens were input, output, cached, batch or tool tokens;
- model/API invoice and the separate hourly compute invoice/contract;
- actual usage counters and timestamps; no extrapolation from one benchmark;
- repository base/head SHA for each coding task;
- issue/task ID, accepted diff, tests, independent evaluator receipt and rejected-output count;
- accepted coding hours saved compared with a human baseline;
- cost per accepted task/merged-or-approved PR, bug regression rate and repeatability;
- paid-pilot customer, contract, invoice and cash collection linked to the feature delivered.

The KPI for grants and lenders is **cost per accepted customer outcome**, not raw token volume or generated LOC. Keep user/customer code, licence rights, model terms and personal data properly documented.

### 19.7 30-day execution plan

| Days | Action | Evidence / output |
|---|---|---|
| 1–3 | Confirm Latvian legal entity, SME status, actual NACE activity, tax debt, de minimis headroom and IP ownership | Eligibility pack; written LIAA classification of AI vs Web3/payments scope |
| 1–5 | Apply to Digital Accelerator of Latvia / EDIH for a Test-Before-Invest consultation | Digital maturity/technology roadmap, possible test/prototyping provider |
| 3–7 | Pick one voucher project, identify eligible external research/service provider, define milestones, budget, deliverables and provider independence | R&D statement of work, cost quotes, conflict-of-interest declaration |
| 5–10 | Build the 30M-token usage/cost and accepted-task ledger for exact commits | Reproducible model/cost/quality report |
| 7–14 | Submit LIAA Innovation Voucher through business.gov.lv when the package is complete and eligibility confirmed | Submitted application ID; do not spend assuming approval |
| 7–20 | Prepare ALTUM Start-up Loan or bank/ALTUM guarantee pack in parallel; first seek an indicative lender conversation, not several simultaneous hard-credit applications | Monthly cash-flow, debt sizing, invoice/contracts, downside case |
| 15–30 | Secure 1–3 paid design partners or signed pilot scopes; run bounded MVP and independent acceptance tests | Contract/LOI, invoice/collection, measured gross margin and pilot results |

### 19.8 Funding and execution guardrails

- Grant/innovation voucher supports eligible specified R&D costs, not general runway or loan servicing.
- Do not use the same person-hours, supplier invoice, GPU charge or deliverable twice across LIAA/EU programmes.
- Do not promise millions in profits as fact; label forecasts and assumptions, include downside scenarios.
- Do not inflate ARR, sign fake customer LOIs, create artificial token throughput or double count free/API credits as revenue.
- Do not take a company or personal loan for speculative token generation; debt must be tied to a defined investment/working-capital need and a credible repayment source.
- No equity, warrants, SAFE or convertible instruments are assumed under the founder's no-dilution preference.
- No loan request, guarantee request, LIAA application, voucher contract, compute allocation or paid provider activation is submitted by this document update.

**Decision:** first pursue the open LIAA Innovation Voucher and Digital Accelerator of Latvia technical support; prepare the €250k ALTUM startup-loan route only if the company can service it; after paid recurring contracts and bankable cash flow, use a bank facility with an ALTUM guarantee to seek a larger multi-million amount. The 30M-token budget is an execution accelerator and an evidence source, not collateral.


## 20. Web3 settlement rails, agent payments and new blockchain qualification (RU, snapshot 2026-12-02)

### 20.1 Payment architecture decision

Use **fiat card/bank rails to buy cloud compute** whenever the GPU/API vendor bills through those rails. Use **native USDC rails for customers and agent-to-agent/API payments** where the provider explicitly supports them. A virtual card funded from a bank balance is not a credit line; a USDC wallet is not a card account; vendor cloud credits are neither cash nor collateral.

Keep three distinct owners:
- Miniature Inference: provider registry, card/API/GPU spend limits, usage + price receipts, cost per accepted inference task, invoice reconciliation.
- Studious Pancake: stablecoin identity, chain/asset routing, DEX quotes/market state, flashloan capital/builder and chain-specific paper evidence.
- Human treasury operator: issuing/accepting financial terms, bank/SEPA/FX, funding, redemption, wallet approvals, card creation, borrowing and outbound transfers.

### 20.2 Chains: choose by the actual job, not by novelty

DefiLlama snapshots on 2026-12-02 show Ethereum about $36.4B DeFi TVL, Solana $4.66B and Base $4.65B; these are the most useful general-purpose liquidity baselines among this shortlist. TVL does not prove a specific pool, flashloan facility or executable quote.

| Chain | Snapshot / property | Candidate role | Decision |
|---|---|---|---|
| Solana | ~$4.66B DeFi TVL; ~$12.5B stablecoin supply; large daily DEX activity | Current Studious flashloan qualification, Solana Pay and USDC micro/API payments | **P0. Keep first**; exact CPMM / lender / builder evidence still required |
| Base | ~$4.65B DeFi TVL; ~$4.74B stablecoin supply; native USDC supported | EVM payments, B2B stablecoin acceptance, later EVM DEX research | **P1.** Build payment acceptance only after Solana paper path; EVM flashloan research later |
| Arc | ~$648M DeFi TVL; ~$1.73B stablecoins; ~99% USDC dominance on 2026-12-02. Circle public mainnet launched 2026-09-16, gas paid in USDC, sub-second finality and agentic-payment tooling | Programmable USDC treasury and agent-to-agent settlement experiment | **P1 payment experiment.** Do not mistake new payment traction for mature permissionless DEX/lender liquidity; scrutinise validator governance and issuer/redemption dependencies |
| Sui | ~$407M DeFi TVL on 2026-12-02; native USDC listed by Circle | Existing Studious secondary chain, object-centric execution and DeFi research | **P2.** Preserve existing readers/strategy work; do not displace Solana |
| Stellar | ~$177M DeFi TVL, ~$464M stablecoins and ~$4.46B RWA AUM on 2026-12-02; native USDC listed by Circle | Cross-border payment / tokenised asset settlement research | **P2 payment rail**, not a first flashloan route |
| Monad | ~$750M DeFi TVL, ~$523M stablecoin supply and ~$40M daily DEX volume on 2026-12-02; native USDC listed by Circle | New EVM DEX/liquidity and lending qualification | **Watchlist.** Promote only when a specific pool, lender, builder, reliable RPC and simulation evidence qualify |
| Tempo | ~$90M DeFi TVL and ~$1.04B stablecoins on 2026-12-02, but very low recorded daily DEX volume in the snapshot | Stablecoin-native payment protocol / merchant and agent payment experiment | **Observe, do not add to flashloan route yet**; stablecoin supply is not trading depth |
| Plasma | ~$1.06B stablecoin supply in a 2026-12-01 third-party snapshot, mostly USDT, with 30-day supply decline reported | USDT settlement research | **Monitor only**; not needed for current USDC-first stack |

Circle lists native USDC on 38 networks as of 2026-09-16, including Solana, Base, Arc, Sui, Stellar and Monad. Native issuer support reduces the need to accept arbitrary wrapped copies, but does not remove chain, token, blacklist, redemption, bridge, wallet or counterparty risk.

### 20.3 Payment adapters and receipts

- **Solana Pay:** supports transfer requests and interactive transaction requests. For each invoice, verify mainnet/cluster, native USDC mint, decimals, exact recipient, exact raw amount, unique order reference, transaction signature and sufficient finality before crediting the customer.
- **x402 / pay-per-API:** the official Solana payments guide describes HTTP 402 as an option for pricing API calls. Consider for customer-paid inference or a research API, with idempotent invoice IDs, per-key budgets and human-funded wallet policy. An AI worker may create an unsigned payment request; it cannot sign or send autonomously.
- **Arc / Circle Agent Stack:** evaluate as a separate USDC-denominated payment rail for agents. The Circle Arc mainnet release describes USDC gas, sub-second deterministic finality and payment/agent tooling. Circle's MiCA documentation describes the current validator/governance setup; assess centralisation and redemption terms rather than calling it permissionless by assumption.
- **USDC chain identity:** every accepted asset is pinned by chain + canonical issuer contract/mint + decimals + issuer status. The ticker "USDC" is never sufficient. Bridged/third-party assets require a separate supported-bridge allowlist and reconciliation flow.
- **Fiat off-ramp:** an on-chain receipt is not a bank payout. Conversion, Circle redemption, exchange execution and transfer to an EU bank account require an eligible regulated provider and treasury approval. No automatic transfer to a virtual-card balance.

### 20.4 Native payment rails vs card rails

| Need | Preferred rail | What is not implied |
|---|---|---|
| AMD Developer Cloud / conventional GPU invoice | vendor-supported EUR/USD bank or card funding; use AMD grant credits first if accepted | AMD accepting USDC or a wallet balance |
| Google / model API | provider's official billing route; free tier only for permissible non-confidential data | free tier is suitable for customer secrets or production SLA |
| Other AI APIs | per-provider virtual card/budget + API key quota, or approved invoiced account | one card automatically grants credit or every provider accepts the same payment method |
| B2B customer buys inference/API | EUR bank/card invoice first; optionally native USDC on Solana/Base/Arc with exact invoice verification | unrestricted custody or exchange service |
| Agent-to-agent microcharge | x402 / direct USDC only with capped, delegated, reviewable spend policy | AI agents having open-ended wallet keys or borrowing authority |
| Flashloan DEX path | separate protocol-specific on-chain transaction simulation, paper and governance gates | payment network and DEX payment receipt provide flashloan capital |

### 20.5 New-chain promotion gate

A chain enters the execution universe only when the project can evidence:
- native stablecoin contract/mint, issuer and redemption route;
- active market depth at raw input amounts, not just TVL;
- one exact target pool with complete token/program/vault identity;
- a permissioned data source with rooted/coherent state and slot accounting;
- one resource-specific capital provider and a matching builder;
- supported RPC/indexer limits, retry/backfill and failure receipts;
- exact same-state simulation and deterministic replay;
- complete all-in economics, legal perimeter and operational owner.

For payments-only experiments, replace the lender/builder gate with merchant/provider acceptance, settlement/finality, fraud/refund/error handling, accounting export, on/off-ramp eligibility and independent reconciliation.

### 20.6 Implementation order

1. Finish existing Solana P0 data/asset/discovery and campaign gates; no chain expansion in that critical path.
2. Add native USDC payment verification on Solana as a separate disabled/testnet-only module.
3. Add Base invoice/payment verification with the canonical native USDC contract and exact chain ID.
4. Run Arc payment feasibility evaluation: Circle Wallets/Agent Stack, USDC gas, validator/governance, MiCA redemption and real counterparties.
5. Preserve Sui as the existing secondary Web3 lane; evaluate Stellar for payouts and Monad for EVM markets separately.
6. Keep Tempo/Plasma on a watchlist until real payment counterparties, DEX depth or resource-specific lending are demonstrated.

### 20.7 Safety / economic boundary

- No price floor, wash trading, artificial volume, pump, anti-sell restriction or token-holder manipulation.
- No third-party custody, public token issuance or payment service launch without separate legal/issuer/partner review (MiCA/CASP, payment services, AML/KYC and tax perimeter as applicable).
- No live card issue, credit/loan request, stablecoin conversion, bridge, redemption, treasury sweep, wallet signature, transaction send, paid API/compute spend, deployment or merge from this document.
- Stablecoin supplies, TVL, incentives, grants and provider credits are not company revenue, loan collateral or proof of flashloan availability.

### 20.8 Official / primary references checked 2026-12-02

- DefiLlama chain dashboard: https://defillama.com/chains
- Arc metrics: https://defillama.com/chain/arc
- Monad metrics: https://defillama.com/chain/monad
- Tempo metrics: https://defillama.com/chain/tempo
- Stellar metrics: https://defillama.com/chain/stellar
- Circle native USDC networks: https://www.circle.com/usdc
- Circle Arc public mainnet launch (2026-09-16): https://www.circle.com/pressroom/circle-launches-arc-mainnet-an-economic-operating-system-for-the-internet
- Circle MiCA redemption policy: https://www.circle.com/legal/mica-redemption-policy
- Solana payments / x402 / Solana Pay: https://solana.com/developers/docs/payments


## 21. Private share-backed lending and international group structure

The detailed evidence and decision gates are recorded in docs/roadmap/CAPITAL_EFFICIENCY_AND_LENDER_READINESS_RU_2026-12-02.md §§13–15 and tracked by issue #726.

Key rules:
- Founder personal borrowing against founder-held shares, a parent pledge over subsidiary shares and a loan to the operating company are distinct legal/accounting transactions.
- There is no universal private-share loan maximum. Standard Lombard lenders may decline unlisted shares; specialist advances are bespoke and based on independent share-class valuation, enforceable pledge rights and an exit/repayment path.
- The global group plan starts with real Latvian/EU substance if factually appropriate; US/UK/Canada/Australia subsidiaries are added only when local payroll, tax, contracts or regulatory presence justify them.
- Russia is a separately screened and disabled expansion lane; no routing, ownership or payment structuring to bypass sanctions.
- A projected $1bn valuation, unverified token throughput, TVL or pending grants are not collateral or debt-service cash.


## 22. Japan-first capital, payments and asset-backed finance

The source-backed financial plan is in docs/roadmap/JAPAN_FIRST_CAPITAL_COLLATERAL_AND_FINTECH_PLAN_RU_2026-12-03.md (issue #727). The cross-conversation capability map lives in Miniature Inference PR #21 at docs/strategy/KRYPTON_MASTER_IDEA_AND_CAPABILITY_REGISTRY_RU_2026-12-03.md (issue #27).

- Japan is the first proposed commercial market, not an automatic parent/HQ relocation.
- Separate a company valuation target ($1bn), cash raised, debt, AUM and collateral value.
- Publicly listed equities may support personal securities-backed loans on published bank terms; the example Rakuten Bank product is Japan-resident personal borrowing, capped in its default band, and prohibits business use.
- PRESTIA's up-to-JPY 500m product also restricts business-purpose use. Do not market these personal facilities as company startup credit.
- Corporate financing prioritizes paid contracts, eligible receivables/ABL and audited cash flow. Private equity, physical gold, AI/IP and crypto are separate lender-specific collateral classes.
- Japan fund/fintech activities require FSA classification and authorized partners; software-only Capital Desk must not custody investor money, manage portfolios or issue financial products.
- Japan virtual card design is issuer-led, tokenized and KYB-controlled. Agent budget sublimits do not expose PAN/CVV or create credit.
- Residential IP is not treated as an anonymity layer; use private overlay networking and owned fixed egress, not proxy pools or IP-rotation evasion.


## 23. Non-dilutive capital and Agent Arena

- Miniature Inference PR #21 adds docs/funding/EU_JAPAN_US_NON_DILUTIVE_FUNDING_2027_RU_2026-12-03.md and docs/benchmark/AGENT_ARENA_MODEL_IDENTIFICATION_AND_HOURLY_INFERENCE_RU_2026-12-03.md.
- Funding priority is Latvia/EU vouchers + EuroHPC free compute → EIC grant-only → Japanese NEDO/Tokyo future calls → US grants only if applicant ownership rules are truly met.
- EIC grant-only is the no-equity route; exclude blended/STEP/Scaleup Europe capital from the strict no-dilution scenario.
- Japan NEP 2027 is currently a preliminary announcement; Tokyo cohort application windows identified for 2026 are already closed.
- US NSF SBIR requires qualifying 51% US citizen/permanent-resident ownership/control; EDA B2S funds regional ecosystem entities and cannot be booked as direct startup proceeds.
- Agent Arena adds opt-in selected-session observation, a model-blind guessing game validated only against declared model metadata, and independent coding-quality / cost-per-accepted-task benchmarks.
- Its model/inference reports keep 10M output tokens/day and 30M output tokens/hour as separate targets. 30M/hour implies 8,333 generated tokens/sec across the cluster; no capacity is claimed before benchmark data.
- MI300X pricing examples, AMD credits and 2027 holiday promotions are tracked as estimates/credits; no GPU rental, API spending or auto-purchase is enabled.
- Flashloan Arena consumes Studious data/replay fixtures and remains sender-free PAPER/SHADOW; no live signing or transaction.



## 24. Krypton unified payment and agent spend rail

Miniature Inference PR #21 now adds the complete design in docs/payments/KRYPTON_UNIFIED_FEE_ROUTER_AND_VOICE_SPEND_RU_2026-12-03.md (Miniature issue #31).

- One EUR-denominated usage/budget view aggregates GPU/API/model, storage/network, gas, swaps/bridges, card/FX and tax where known. The owner ledger remains Miniature; Studious verifies exact on-chain payment receipts.
- Voice commands are parsed to typed, editable SpendIntents with per-task and per-agent max spend, recipient, asset, chain, quote expiry, slippage and idempotency.
- Use Kora on Solana, ERC-4337 Paymasters on compatible EVM smart accounts and x402 for API pay-per-call rather than inventing a new settlement protocol.
- A sponsored fee is paid from a capped sponsor pool; it is not free at system level. Show gross cost, sponsor contribution and user payment separately.
- V0 does not issue a KRYPTON coin or stablecoin. Internal usage units are non-transferable ledger entries, not a financial asset or redemption claim. Token issuance is deferred for legal classification and necessity.
- Fiat/card rails remain with a licensed PSP/issuer; no stored PAN/CVV, no autonomous card creation.
- No custody, signing, bridge, swap, FX execution, bank transfer, card provisioning or mainnet action. Docs/mock/read-only first; local/devnet/sandbox later.
