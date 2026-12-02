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
