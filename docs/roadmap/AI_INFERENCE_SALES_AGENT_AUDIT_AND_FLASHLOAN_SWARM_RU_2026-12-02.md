# AI inference sales, consent-based agent telemetry, lawful DEX distribution and flashloan swarm execution
## Execution addendum — 2026-12-02

**Parent:** Studious Pancake PR #724 — https://github.com/BobIvans/studious-pancake/pull/724  
**Purpose:** Turn the two-repository strategy into a measurable commercial workflow while protecting user data, IP rights, funds and market integrity.

**Status:** documentation-only. No token sale, DEX mainnet, customer traffic capture, residential proxy, model retraining, paid inference, GPU provision, wallet connection, borrow, signing, sending or LIVE operation is enabled by this document.

---

## 1. Product decision: sell two independent services, not one uncontrolled bot

### Product A — managed AI inference and coding automation

Sell a metered service composed of:
- OpenAI-compatible inference API for models whose weights/licences permit commercial hosting;
- a coding worker / CLI / IDE integration;
- voice-to-task intake with explicit approval before code changes;
- isolated task execution, tests, independent evaluation and evidence receipts;
- private deployment / customer-owned keys where commercially and contractually available.

Commercial packaging:
1. **Developer** — pay-as-you-go API, usage caps and clear model/runtime identifiers.
2. **Team** — shared workspaces, task ledger, code review receipts, RBAC, budgets and audit export.
3. **Private deployment** — customer-owned repository and compute, agreed retention, DPA, support and IP terms.
4. **Voice automation** — separate permission for microphone, desktop/window capture and every external connector.

Price from actual unit economics, not the headline GPU-hour:
- input and output tokens by model;
- GPU seconds / reserved capacity / idle time;
- cache, queue, retries and failed tasks;
- storage, bandwidth, orchestration, evaluation and support;
- payment processing, tax and platform fees;
- human review and customer support cost.

Only publish a speed/quality comparison with a named model after a pinned independent benchmark. Do not market the unverified 30M coding tokens/hour target as achieved throughput or “Sonnet-level” quality. A $1.99/hour or $2/hour quote is not the full model/API cost unless the provider's invoice proves it includes the complete inference workload.

Do not resell a consumer subscription, shared account, account login or API key. Use:
- your own legally licensed open-weight model;
- your own model or a model whose licence permits commercial hosting;
- customer BYOK where provider terms permit the integration; or
- a signed reseller/embedded inference agreement with the model/API provider.

**Provider-output distillation restriction:** Anthropic's current help guidance says customers may not use Claude outputs to train/develop competing AI models without written permission. OpenAI's Terms of Use similarly prohibit using outputs to develop models that compete with OpenAI. Do not pipe Claude/OpenAI responses into a student-model training set or automate this through agent swarms unless a written agreement expressly permits it. Re-check the precise commercial/API terms for each account, product and date before launch.

### Product B — DEX / crypto market intelligence

Split this into two products:
- **Now:** read-only cross-DEX quote, liquidity, slippage, fee, market-integrity and flash-capacity evidence. Sell API/report/dashboard subscriptions; no custody, customer order execution or promises of profitability.
- **Later:** a DEX protocol and front end only after token classification, CASP perimeter, authorisation/partner structure, smart-contract audit and market-abuse controls.

A token's existence does not make its issuer the lawful operator of a trading platform. A user interface that routes, receives, transmits, executes, matches or holds customer orders/assets may create regulated service obligations depending on actual facts.

---

## 2. Selling crypto through a DEX — product and legal sequence

First decide which activity you mean:
- selling your own company's token to the public;
- asking for your token to be admitted to trading;
- running an AMM/DEX so users exchange crypto-assets;
- routing users to a third-party DEX or an authorised CASP;
- selling the company's own treasury holdings through somebody else's exchange.

They are different legal and operational flows. A self-hosted AMM does not automatically make the operator exempt from regulation.

### 2.1 Token issue / admission to trading

For tokens other than ARTs and EMTs, Latvijas Banka's current instructions (updated 1 October 2026) say the offeror/admission applicant/platform operator must, where applicable:
1. prepare the crypto-asset white paper under MiCA Article 6;
2. notify Latvijas Banka under Article 8 before publication (the Bank's information table specifies 20 working days);
3. publish the white paper and required marketing communications in accordance with Articles 7 and 9;
4. meet the continuing requirements that apply to the offeror/admission applicant.

Latvijas Banka says the white paper is not pre-approved before publication. That is not a substitute for legal review or correctness of disclosures.

MiCA exemptions are narrow and fact-dependent. The Bank lists, among other cases, offers to fewer than 150 persons per Member State, EU consideration not exceeding €1 million over 12 months, or qualified-investor-only offers. A utility-token exemption is limited to a utility token giving access to a good/service that already exists or is operating (or the specific 12-month pre-service case). If the issuer/person on its behalf states an intention to seek admission to trading, those offer exemptions do not apply as described on the Bank's page. Do not rely on an exemption for a planned DEX listing without written legal analysis.

ART/EMT have a different and more demanding issuer/authorisation regime. Do not design a redeemable euro-pegged or asset-backed token as an ordinary utility token to avoid those rules. A token that represents shares, debt, profit rights or another financial instrument may fall under securities/MiFID rules instead of, or in addition to, MiCA.

### 2.2 Operating the DEX / providing crypto-asset services

Latvijas Banka currently lists these activities as crypto-asset services requiring CASP authorisation where provided professionally to customers:
- custody and administration;
- operating a crypto-asset trading platform;
- exchange for funds or other crypto-assets;
- execution of client orders;
- placing crypto-assets;
- receiving/transmitting client orders;
- advice, portfolio management and transfer services.

The published own-funds requirement is €50,000–€150,000 depending on the service category, or a quarter of the preceding year's fixed overheads if that amount is higher. This is a regulatory capital requirement, not a launch budget estimate or a fee paid to obtain a licence. The exact category and the full own-funds / governance / safeguarding / AML requirements must be checked with Latvijas Banka.

MiCA's fully decentralised, no-intermediary perimeter is assessed on actual facts, case by case. ESMA says listing a crypto-asset on a DEX in the Union could constitute a public offer; whether a platform is fully decentralised is assessed by competent authorities case by case. Do not infer an exemption merely from smart contracts, non-custodial wallets or open-source code.

### 2.3 Safest launch sequence

**Step D0 — read-only product:** quote and market-data intelligence, without customer keys, custody, order handling, or transaction signing.

**Step D1 — integration with a licensed provider:** discuss a properly authorised CASP/venue/aggregator partner. The licensed partner must actually own the regulated customer-facing service; contract and front-end responsibilities must be reviewed, because a referral or API wrapper does not automatically remove your own regulatory obligations.

**Step D2 — testnet AMM:** test pools with synthetic balances, explicit test labels, invariant/fuzz tests, fees, slippage, LP accounting, oracle staleness and manipulation resistance. No customer assets.

**Step D3 — mainnet:** only after counsel confirms the issuer and operator perimeter, any required MiCA notification/white paper or CASP authorisation is complete, independent smart-contract audit issues are closed, token allocations and conflicts are disclosed, multisig/timelock and incident response are rehearsed, and market-abuse controls are live.

No promise or mechanism to hold a public token at a target price. No wash trading, self-cross, fake volume, spoofing/layering, false liquidity/TVL, related-wallet demand signals or flashloan oracle distortion. MiCA Article 91 prohibits market manipulation. Article 92 requires persons professionally arranging/executing transactions to have effective prevention/detection arrangements and report reasonable suspicions to the competent authority.

---

## 3. Agent action recording — audit the AI, do not surveil every user

“Record everything” should mean a complete, tamper-evident audit trail of **the AI system's own actions and task outcomes**, not full packet capture, covert screen/audio recording or collection of every user's browsing activity.

### 3.1 Two separate data planes

**A. Agent audit events — ON by default, minimal metadata**
Record:
- task/run ID, parent task ID, agent identity, model/provider/deployment version;
- start/end timestamps, status, budget reservation and actual token/compute cost;
- approved tool name and capability ID, not arbitrary shell/network authority;
- request/response digest, artifact hash and storage reference;
- repository, base/head SHA, changed-file list and patch hash;
- test command, exit code, test report digest and independent evaluator result;
- human approval identity/time/scope for consequential actions;
- failure reason, retry count, rollback/kill-switch event;
- explicit data classification and retention class.

Do not persist secrets, API keys, wallet keys, passwords, full environment variables, raw authorization headers or customer data by default. Sanitise tool arguments before persistence. Store sensitive artifact bytes in a tenant-isolated encrypted object store only where contractually necessary; use digest and access-controlled reference in the event ledger.

**B. Human/session content — OFF by default**
Raw voice, screen recordings, microphone input, full prompts, whole repository contents, browser history and application windows are not required to prove that an agent ran a task. Persist these only when the user/admin separately selects the exact capture scope and the controller has a valid legal basis, transparent notice, access/deletion process, security controls and a justified retention schedule.

Provide a visible recording indicator, per-session start/stop, a clear scope (microphone, chosen window, selected folder, or task transcript), immediate pause, and a way to export/delete. A consent to telemetry is not consent to voice/video capture; consent to capture is not consent to train a model.

### 3.2 GDPR and AI Act boundary

The EDPB identifies names, location, browsing history, photos, video and audio recordings as personal data when they relate to an identifiable person. GDPR requires a lawful basis, specified purpose, data minimisation, transparency, security and storage limitation. Do not retain data “just in case”; an invasive/systematic recording workflow may require a DPIA. Employee/workplace recording is particularly sensitive because consent may not be freely given in an employment relationship.

AI Act Article 12 logging duties are specifically for high-risk AI systems, requiring logs relevant to traceability and risk management; Article 19 requires providers to keep such generated logs under their control for an appropriate period of at least six months, subject to applicable law, including data-protection law. This is not a blanket rule that every general-purpose AI assistant must record every customer interaction for six months.

### 3.3 Residential IP — not an agent logging or proxy network

Do not route general AI agent internet traffic through participating users' home connections. Do not turn customer devices into shared residential exit nodes, IP rotation pools or proxy relays. This creates abuse, attribution, ISP-terms, security and privacy exposure; the FBI warned in March 2026 that residential proxy networks can be used to route criminal activity through home/small-business internet connections.

Use this safer design:
- agent workers use your controlled server/compute egress with domain allowlists and outbound policy;
- client logs reach a fixed first-party HTTPS telemetry endpoint directly;
- optionally collect a one-shot, user-enabled network diagnostic to fixed first-party test endpoints only;
- keep raw IP only as long as needed for security/abuse prevention; aggregate or delete thereafter;
- do not sell, pool or expose raw user IPs; no arbitrary relay, destination, port or protocol selection.

This is consistent with the existing residential-network restriction documented in Miniature Inference PR #21 and Studious Pancake PR #724.

---

## 4. Re-training and distillation — an authorised data factory

Do not make one universal data lake from all users' chats, source code, recordings and AI outputs. Build a rights-aware dataset registry.

### 4.1 Allowed training candidates

Only ingest material when the rights and purpose are documented:
- first-party code, tests, task specifications and developer-authored examples owned by the company;
- synthetic tasks/test cases generated for the purpose, with independent review;
- open-source code and documentation whose licence permits the intended commercial training and redistribution; record licence, attribution, notices and opt-outs;
- customer-provided content covered by an explicit contract/DPA and an affirmative, separate training licence where needed;
- outputs from a teacher model only where the provider's current service terms or separate written agreement explicitly permit the intended distillation/training use.

Commercial text/data mining under EU copyright law is subject to rights-holder reservation/opt-out and other applicable copyright/database/contract rights. A public URL is not the same as a training licence.

### 4.2 Excluded unless separately licensed

- Claude/Anthropic outputs used to train a model that competes with Anthropic, absent written permission;
- OpenAI outputs used to build a model competing with OpenAI, contrary to applicable Terms;
- private customer prompts, code, issue trackers, secrets, logs or recordings without valid rights, a compatible purpose and contractual permission;
- data scraped behind login, paywalls, access controls or contrary to terms;
- third-party code or data where the licence/rights are unclear.

Anthropic's 16 March 2026 guidance explicitly prohibits using Claude outputs to train/develop competing models without written permission. OpenAI's Terms of Use and Services Agreement also restrict training competing models from outputs, subject to any applicable written agreement/permitted exception. Provider-specific commercial contracts take precedence where they lawfully vary public terms; verify each one before use.

### 4.3 Dataset pipeline

1. **Intake registry:** source owner, licence/consent, purpose, data class, jurisdiction, permitted operations, expiry and evidence.
2. **Policy gate:** reject unknown provenance, confidential tenant data without licence, credentials, personal data without approved basis, and provider outputs restricted from distillation.
3. **Sanitise:** secret scanning, PII removal, tenant isolation, copyright/license metadata and duplicate removal.
4. **Curate:** pair task → permitted context → candidate solution → tests → independent quality label; do not treat model self-rating as ground truth.
5. **Train/distil:** only approved open/self-owned model or teacher outputs with explicit rights; record model, dataset and training config hashes.
6. **Evaluate:** locked holdout, contamination checks, code execution in sandbox, security tests, quality and regressions.
7. **Release:** signed dataset/model provenance, model card, rollback and deletion/retraining process for invalidated data.

The commercial value is not “we recorded everything”; it is that the company can demonstrate lawful data lineage, reproducible improvements and lower cost per accepted task.

---

## 5. Safe agent swarm — one DAG, narrow tools, independent evaluation

Use Miniature Inference as the only coordinator/scheduler/task ledger/worker runtime. Use Studious Pancake RepoIntel as a read-only, exact-SHA context provider. Do not create another orchestrator inside Studious.

### 5.1 Swarm roles

| Role | Scope | Hard limit |
|---|---|---|
| Coordinator | Reads current SHA, PR DAG, owners and blockers; dispatches task packs | No edits to worker-owned files; no merge |
| CAM/WIN worker | Campaign start gate, operator envelope, native Windows safety | No provider/capture activation |
| DATA worker | Durable source intake and replay receipts | One canonical intake owner only |
| ASSET worker | Token/pool/vault identity and HARD_BOUND admission | Unknown identity blocks quote |
| DISC worker | Source stage denominators, capability and independence evidence | No paid calls |
| Market worker | One exact Solana CPMM market, fresh state and amount-specific quotes | Read-only and approved sources only |
| Capital worker | One R02 lender resource and its matching R03 builder | Never borrow; no account creation |
| Simulator worker | Exact transaction-message/simulation and full fee/repayment arithmetic | Offline/simulation; no signing or sending |
| Evaluator | Independent tests, adversarial review, replay digest and evidence audit | Cannot approve its own implementation |
| Release worker | Draft PR, test report, docs and handoff | No merge/production promotion |

One worker per canonical owner/path set. The coordinator must refuse overlapping file ownership, unbounded recursion, arbitrary shell/network access, secret exposure and any task lacking a budget or acceptance criteria.

### 5.2 Flashloan completion ladder

“Complete” in this campaign means a reproducible sender-free paper route, not a live flashloan.

**F0 — freeze and inspect**
- Read AGENTS.md and CODEX_START_HERE.md in both repositories.
- Refresh main SHA, open PR/base/head, merge-base, CI, review threads and canonical path owners.
- Check dependency ancestry and current blockers in #679/#683/#691/#694/#697/#714/#715/#716/#717/#718.
- Build a SHA-bound RepoIntel capsule for each worker.
- No dispatch based on stale PR descriptions.

**F1 — prerequisites and safe intake**
- Resolve CAM/WIN authorization gate and durable budget semantics.
- DATA-01: every source attempt has raw evidence hash/reference, typed terminal result, cursor lineage and deterministic replay.
- ASSET-01: exact mint/pool/vault/decimals/token-program identity; unknowns remain UNKNOWN.
- DISC-01: attempts, responses, candidates, rejects, latency, quota, schema drift and independent-source correlation denominators.
- Only a separately authorised exact manifest may open a read-only source capture. No paid source activation by default.

**F2 — one exact market**
- Choose one Solana CPMM market and record exact pool, token, vault and program IDs.
- Obtain fresh rooted state when required and same-time source evidence.
- Quote the same raw amounts through independent sources; account for route freshness, fees, slippage and token semantics.
- Re-quote every amount. Never multiply one snapshot quote to estimate other sizes.
- TVL, displayed LP reserves, token price and advertised lender capacity do not prove executable depth or flash-borrow capacity.

**F3 — one real financing resource**
- Identify one exact lender resource/account/reserve with source-specific evidence of available amount, fee/premium, limits, deployment, caller eligibility and repayment semantics.
- Pair only with the matching builder for that lender and chain.
- No reserve/capacity proof or builder match = BLOCKED/UNKNOWN; do not substitute another lender's builder or simulated capacity.

**F4 — full route economics and simulation**
- Calculate amount-specific output, all DEX fees, borrow premium, price impact, slippage, priority/compute fees, rent and other evidenced charges.
- Check transaction size, account limits, token-program extensions, compute budget, route atomicity and repayment.
- Run exact-message simulation/replay against the pinned state; preserve failed and unprofitable cases.
- Simulation is not a successful live transaction and a paper result is not income.

**F5 — sender-free paper acceptance**
- Deterministic replay across restart.
- Full denominators and evidence references; no silent drop.
- Independent evaluator confirms positive/negative outcomes and all-in economics.
- Runtime observability proves an actual producer path; static call graph or fixture is not runtime evidence.
- Export a customer-readable report and API only for evidence-qualified fields.
- Keep sender excluded and execution authority NONE.

### 5.3 Task completion status

Every lane emits one of:
- IMPLEMENTED + TESTED + REPLAYED;
- DOC_ONLY / TEST_FIXTURE_ONLY;
- BLOCKED_AUTHORIZATION;
- BLOCKED_MISSING_EVIDENCE;
- BLOCKED_MISSING_CAPACITY_OR_BUILDER;
- BLOCKED_RUNTIME_OBSERVABILITY;
- FAILED with reproducible receipt.

No agent may change BLOCKED to PASS by editing a fixture, disabling a negative test, fabricating a source response or relabelling a mock as capture. A separate human approves any external source capture and every financial or production boundary.

---

## 6. Illustrative business valuation and Japan share-backed lending

### 6.1 What creates equity value

The 30M tokens/hour target, a promotional compute credit, a grant application, a codebase or a projected profit are not automatically ARR, EBITDA, collateral or an agreed company valuation.

Valuable evidence is:
- paid and recurring B2B revenue;
- retention, gross margin and customer concentration;
- accepted task volume and quality measured independently;
- contracted workloads and renewal;
- owned/licensed IP and chain-of-title for all contributors;
- security, privacy, regulatory and deployment maturity;
- clean accounts, cap table, tax and governance.

Restricted grants and non-transferable vendor credits reduce eligible project costs; they are not automatically transferable cash or a multiple of ARR.

### 6.2 Market reference — not your valuation

Array Capital's July 2026 report cites 3.1x EV/revenue as the private SaaS M&A median for Q1 2026 (sourced to Aventis Advisors). This is a broad completed-deal reference, not a seed-stage AI company valuation and not a lending quote. Use it only to sanity-check a scenario after the business has real recurring revenue.

| Verified ARR (illustrative only) | At 3.1x EV/Revenue |
|---:|---:|
| €0 | No ARR-based valuation can be derived |
| €100,000 | €310,000 enterprise value |
| €250,000 | €775,000 enterprise value |
| €500,000 | €1,550,000 enterprise value |
| €1,000,000 | €3,100,000 enterprise value |
| €3,000,000 | €9,300,000 enterprise value |
| €5,000,000 | €15,500,000 enterprise value |

Equity value is not the same as enterprise value:
`Equity value = enterprise value - net debt + excess cash`.
Then calculate the founder's shareholding at the fully diluted ownership percentage. IP, cash, convertible instruments, tax liabilities, customer concentration and the quality of ARR may change the result materially.

### 6.3 What a Japanese lender may lend against the shares

A lender must first accept the actual collateral. A Latvian SIA share is not a Japanese listed security. A Japanese bank's ability to lend against it depends on cross-border credit policy, valuation, applicable Latvian company/share-pledge law, perfection/registration, enforcement, transfer restrictions, KYC/AML and a credible repayment source.

Japan Finance Corporation's English page says eligible businesses operating in Japan may qualify for certain business/start-up loans, including some without collateral or guarantors; services are in Japanese. This is not an offer for a Latvian founder to borrow against shares in a Latvian SIA and is not a published private-share-backed facility.

No verified Japanese lender term sheet or universally applicable private-share LTV has been established here. Therefore current committed share-backed borrowing capacity is **unknown and may be €0**.

For planning only, a future lender scenario can be calculated:
`Indicative loan = founder equity value × pledged share fraction × lender-recognised collateral fraction × advance rate`.
The collateral fraction and advance rate must come from an actual lender term sheet; do not assign them from public-stock margin lending rates. Stress-test a full rejection, enforcement costs, FX, default and forced-sale discount. Do not pledge control of all subsidiaries by default.

### 6.4 Practical route to become bankable

1. Confirm the legal borrower (Latvian SIA, Japanese subsidiary, or founder personally) and IP ownership.
2. Secure 3 paid AI/inference pilots and one repeatable subscription deployment.
3. Produce 12 months of clean bank statements, invoices, tax filings and management accounts as they become available.
4. Obtain an independent valuation and legal opinion on the precise shares proposed to be pledged.
5. Ask a Japanese bank/private-credit lender in writing whether it accepts foreign private-company shares and Latvian-law security; obtain all-in JPY/EUR terms.
6. Compare EUR-denominated business debt/ALTUM/receivables/equipment finance against the fully hedged JPY option.
7. Borrow only against downside-tested repayment cash flow; never use a headline valuation as a substitute.

Я не финансовый советник. No credit amount, collateral eligibility, valuation or approval is represented as committed or probable.

---

## 7. Immediate work order for the two repositories

Use existing canonical ownership; do not clone scheduler, memory, ledger or graph components.

1. **Miniature Inference:** finish/verify SHA-bound context consumption (#16), Hermes worker lifecycle (#18), budget/approval boundaries and the single-MI300X benchmark manifest (#19). No benchmark job unless separately approved.
2. **Miniature Inference:** implement/verify agent action ledger and redacted artifact receipts in its existing event/task ledger. No new ledger.
3. **Miniature Inference:** add privacy/consent controls to voice/desktop capture and customer tenant data boundaries. No default raw screen/audio capture.
4. **Studious Pancake:** finish dependency-closed CAM/WIN → DATA/ASSET/DISC → one exact market → one matching capital resource/builder → simulation → sender-free paper path.
5. **Both repos:** independent evaluator validates evidence, privacy and unit economics; all changes in Draft PRs, no merge.
6. **Commercial:** ship one AI inference/coding workflow first; offer Web3 read-only market intelligence second; do not launch the DEX or token ahead of legal readiness.

### Hard configuration

`live_enabled=false`  
`sign_enabled=false`  
`send_enabled=false`  
`execution_authority=NONE`

No unrestricted residential proxy, packet sniffing, silent recording, cross-customer data lake, unlicensed CASP activity, token-price support, wallet keys, borrow, send, paid API/GPU, or automatic merge.

---

## 8. Official source register checked 2026-12-02

- Latvijas Banka — CASP authorisation, covered services and own funds: https://www.bank.lv/en/operational-areas/licensing/crypto-asset/crypto-asset-service-providers
- Latvijas Banka — issue and admission of other tokens, white paper, notification and exemptions: https://www.bank.lv/en/operational-areas/licensing/crypto-asset/issuing-other-tokens
- ESMA — MiCA Q&A 2671 on DEX listing and case-by-case decentralisation: https://www.esma.europa.eu/publications-data/questions-answers/2671
- ESMA — MiCA Article 91 market manipulation: https://www.esma.europa.eu/publications-and-data/interactive-single-rulebook/mica/article-91-prohibition-market-manipulation
- ESMA — MiCA Article 92 prevention/detection/reporting: https://www.esma.europa.eu/publications-and-data/interactive-single-rulebook/mica/article-92-prevention-and-detection-market
- EDPB — GDPR data protection basics: https://www.edpb.europa.eu/sme/learn-the-basics/data-protection-basics_en
- EDPB — compliance, data protection by design and DPIA: https://www.edpb.europa.eu/sme/be-compliant/be-compliant_en
- European Commission IP Helpdesk — commercial TDM and rights-holder opt-out: https://intellectual-property-helpdesk.ec.europa.eu/regional-ip-helpdesks/european-ip-helpdesk/europe-frequently-asked-questions_en
- Anthropic — can Claude outputs be used to train models (16 March 2026): https://support.claude.com/en/articles/12326764-can-i-use-my-outputs-to-train-an-ai-model
- OpenAI — Terms of Use: https://openai.com/policies/terms-of-use/
- OpenAI — Services Agreement: https://openai.com/policies/services-agreement/
- FBI — residential proxy risks (12 March 2026): https://www.fbi.gov/investigate/cyber/alerts/2026/evading-residential-proxy-networks-protecting-your-devices-from-becoming-a-tool-for-criminals
- Japan Finance Corporation — loan overview: https://www.jfc.go.jp/n/english/operations/mbis/loans.html
- Array Capital — B2B SaaS valuation reference, July 2026: https://www.arraycapital.com/insights/saas-valuation-multiples/

## Final status

This document provides a legal/technical and commercial execution plan only. It does not activate a DEX/CASP, token, market making, wallet, user recording, residential network, training job, inference provider, GPU session, flashloan, borrowing, share pledge or LIVE transaction. All such steps remain separate, permissioned and evidence-gated.
