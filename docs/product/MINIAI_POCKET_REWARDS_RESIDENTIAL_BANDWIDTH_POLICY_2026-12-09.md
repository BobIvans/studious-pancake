# MiniAI Pocket — student access, rewards and residential-bandwidth policy
## Product opportunity and advertising guardrails

**Date:** 9 December 2026  
**Status:** product proposal / risk policy. No residential proxy service, reward programme, government compute allocation, student payment or model-performance claim is established by this document.

## 1. Product proposition

**MiniAI Pocket** can be a mobile companion to Miniature: affordable coding assistance, learning workflows, approved AI tools, project memory and portable access to a user's Miniature workspace.

A credible user promise is:
- access approved coding and research assistants through transparent cost-aware routing;
- use free starter credits or subsidised compute only where a named programme or Miniature-funded promotion actually exists;
- complete optional learning, benchmark, evaluation or quality tasks;
- receive clearly described product credits or payment under a published, funded and legally reviewed programme.

Keep the mobile app's primary identity as a learning and AI productivity product. Do not make network egress or selling a student's IP address an undisclosed prerequisite.

## 2. Residential IP sharing is not an MVP feature

The source idea proposes that students share a phone's residential IP and receive $3–$4 per day / up to $120 per month.

Do not ship or advertise this arrangement as currently available.

A third-party proxy network can make a student's connection the apparent origin of someone else's traffic. That creates material risks: misuse by customers, abuse reports, blocked IP reputation, ISP/carrier contract violations, privacy and security incidents, unclear traffic attribution, device/battery/data costs and difficult cross-border liability.

A phone's cellular connection is not necessarily a fixed residential IP; carrier-grade NAT, dynamic addressing and mobile network policies may apply. Do not advertise "residential IP" unless the exact provider/network has verified that characterization.

### Platform policy screening

- Google Play's Device and Network Abuse policy says apps facilitating proxy services to third parties may do so only when that is the app's primary, user-facing core purpose; unauthorized interference with devices, networks or APIs is not allowed. This is a material obstacle if proxying is only a side feature of a student AI app: https://support.google.com/googleplay/android-developer/answer/18265346
- Apple's App Review Guideline 5.4 requires VPN apps to use NEVPNManager, be offered by an organization-enrolled developer and disclose collection/use before user action; it also restricts disclosure of VPN-user data to third parties: https://developer.apple.com/app-store/review/guidelines/
- Whether a particular bandwidth relay is classified as a proxy/VPN, and whether it is compatible with the mobile platform, telecom/ISP contracts, privacy law and local law, requires a specialist review before design approval.

### Non-negotiable conditions if researched later

- Off by default; separate, informed, revocable opt-in.
- Exact disclosure of whose traffic, destinations, protocols, purpose, retention and customer identity.
- No arbitrary customer traffic, local-network access, traffic interception, ad fraud, credential harvesting or policy circumvention.
- Allowlisted workloads and destinations, quotas, bandwidth/data caps, battery/thermal limits and session expiry.
- Abuse monitoring, incident response, rapid user suspension and clear liability allocation.
- Age and jurisdiction screening, carrier/ISP permission review and privacy impact assessment.
- Independent security assessment and public documentation.
- Fair compensation measured after real network, data, battery and tax costs.
- No service launch until legal counsel and each app store / carrier route approve the exact design.

Even with consent, a vague "share your residential IP" checkbox is not adequate informed consent.

## 3. Reward model: start with safer value exchange

Preferred pilot:
1. Give users a small, clearly disclosed starter allocation funded by Miniature or an identified provider.
2. Offer optional benchmark labeling, bug reproduction, coding challenge evaluation, documentation quality review or learning tasks.
3. Pay only for accepted, non-duplicative tasks under a written ruleset.
4. Track cash rewards separately from non-cash AI credits.
5. Provide task acceptance reasons, appeal path, minimum payout threshold, fees, timing, taxes and country eligibility.
6. Do not imply that participation guarantees income or employment.

On-device compute may be explored separately for local inference or privacy-preserving test workloads, but do not imply that idle smartphones can train frontier models meaningfully without measured evidence.

## 4. Earnings claims: what can and cannot be said

The proposed numbers "$3–$4 every day" and "up to $120/month" are earnings claims. Do not publish them before a representative pilot has enough data to substantiate the claim.

The FTC's general advertising-substantiation policy says advertisers should possess substantiation for express and implied objective claims before dissemination: https://www.ftc.gov/legal-library/browse/ftc-policy-statement-regarding-advertising-substantiation

The FTC Business Opportunity Rule (16 CFR Part 437) has specific earnings-claim requirements when the offer meets its definition of a business opportunity; applicability depends on the commercial arrangement and needs counsel. For covered offers, the rule requires a reasonable basis, written substantiation and disclosures including dates and the number/percentage achieving the represented earnings: https://www.govinfo.gov/content/pkg/CFR-2026-title16-vol1/xhtml/CFR-2026-title16-vol1-part437.html

Before any numerical claim, record:
- the complete eligible cohort, including users who earned zero;
- country, age band, date range and eligibility criteria;
- median and percentile net earnings, not only the top result;
- share of users who achieved the advertised amount;
- hours, data, battery and other costs;
- rejected tasks, outages, fees and payout delays;
- whether rewards were cash, credits, prizes or reimbursements;
- a reproducible method and independent review.

"Up to" does not make an unsupported number safe. $4 × 30 days = $120, while $3 × 30 days = $90; those are arithmetic illustrations, not a forecast of earnings.

## 5. AI credits and compute claims

- An API credit, compute entitlement, coupon, grant or cloud allocation is non-cash value unless it is legally redeemable and actually paid.
- Name the exact programme, provider, geography, award date, eligibility, quota, expiration and restrictions before claiming access.
- Do not claim "free compute from U.S., EU and Russian governments" as one combined supply source. There is no verified universal allocation under that description in this proposal.
- Do not say a government funds, endorses or supplies MiniAI unless a signed award/contract and permission to publicize it exist.
- Do not claim coding-token access is cheaper than every competitor without current, workload-specific price measurement including cache, retries, tool costs and accepted-result quality.

## 6. Model-performance claims

Claude Sonnet 5.5 was officially released on 28 September 2026 according to Anthropic. Miniature has no evidence in this document that its routing, model mix or product is more capable than Sonnet 5.5.

Permitted positioning before comparative evidence:
"Miniature routes supported tasks across available models and tools, and measures quality, latency and cost on the user's actual workload."

Not permitted without independent results:
- "smarter than Sonnet 5.5";
- "the world's cheapest coding tokens";
- "frontier-level intelligence for free";
- any percentage improvement with no benchmark, denominator, date and test conditions.

Benchmark protocol is defined in UNIVERSAL_GOAL_EVALUATOR_AND_SOTA_BENCHMARK_PROTOCOL_2026-12-09.md.

## 7. Safer campaign copy — only after the actual programme is funded and operational

> **MiniAI Pocket — learn, build and earn AI credits.**  
> Use affordable coding assistants, save your projects and take part in optional, reviewed learning and evaluation tasks. Available credits and rewards depend on eligibility, task acceptance and programme funding. Credits are not cash and are not guaranteed income. See current terms, limits and country availability.

This copy does not promise daily earnings, residential-IP income, government allocations or a specific model-ranking result.

## 8. Evidence gates before launch

- [ ] Product definition, user benefit and primary purpose approved.
- [ ] Terms, privacy notice, consent, retention and deletion flow reviewed.
- [ ] App-store policy classification completed for each proposed network feature.
- [ ] ISP/carrier and jurisdiction review completed.
- [ ] Reward budget funded and payment/tax obligations mapped.
- [ ] Pilot cohort, acceptance rules, payout and appeal process documented.
- [ ] Earnings claims tested against full cohort and independently substantiated.
- [ ] API/model price benchmark and model capability evaluation reproduced.
- [ ] Security test and abuse response passed.
- [ ] Public copy reviewed against the evidence ledger.

Until all required gates pass, market the AI learning/workspace proposition only, not IP sharing or cash earnings.


## 9. Founder follow-up — $5/day maximum task reward experiment (9 December 2026)

The product ambition is updated from the earlier $3–$4/day idea to a proposed **up to $5/day ceiling** for qualifying users. This is a task-reward design, not payment for residential-IP access.

### Proposed campaign wording — after the programme is funded and operational

> **MiniAI Pocket — earn up to $5/day on approved AI tasks.**  
> Help test coding assistants, reproduce bugs, review multilingual outputs and verify AI results. Get paid for accepted work under published task rules. Availability depends on your country, age eligibility, task supply and acceptance. Daily rewards are capped; income is not guaranteed.

Do not publish this wording until there is:
- an actual funded task-bounty pool;
- live task availability and fixed acceptance rules;
- a working payment provider for the target countries;
- a published median/percentile earnings report and percentage of users reaching the cap;
- legal, tax, consumer and app-store review.

### Reward-budget arithmetic

At a full $5/day payout ceiling for 365 days:

| Fully active earning cohort | Maximum daily budget | Maximum annual budget |
|---:|---:|---:|
| 1,000 users | $5,000 | $1.825M |
| 10,000 users | $50,000 | $18.25M |
| 100,000 users | $500,000 | $182.5M |
| 1,000,000 users | $5M | $1.825B |

These figures are maximum exposure illustrations, not expected participation or payout forecasts. The real budget is driven by accepted tasks, country eligibility, task supply and the number of days users qualify.

### Funding sources for the reward pool

- Corporate-sponsored coding and model-evaluation bounties.
- Research grants and approved university/industry projects.
- Paid benchmark, localisation, bug reproduction and quality-review contracts.
- Enterprise subscriptions that explicitly subsidise a student task pool.
- Philanthropic or education sponsorships with published terms.
- Clearly labelled advertising revenue allocated to rewards only after it has actually been earned.

The payment ledger must distinguish gross sponsor budget, task acceptance, payout owed, payout completed, fees, withholding/tax and unused funds. Compute/API credits remain separate from cash compensation.

### Eligible task examples

- Reproduce a documented software bug in a clean environment.
- Run a supplied test suite and report exact outcomes.
- Verify citations and provenance against permitted sources.
- Evaluate translation quality or accessibility.
- Review model outputs against a fixed rubric.
- Label licensed, permitted benchmark data.
- Validate a workflow's behaviour on a low-end device.
- Submit reproducible safety/usability findings.

No rewards for silent collection of private data, undisclosed model training, account sharing, credential access, residential proxy traffic or circumventing platform rules.

### Local compute contribution — separate opt-in research

A future opt-in PC/laptop compute programme may test bounded, sandboxed jobs on user-owned hardware. It requires visible workload descriptions, allowlisted tasks, fixed resource caps, power/thermal controls, revocation, security review and a clear compensation formula. It is not a mobile residential-IP resale network and must not be a condition of using MiniAI Pocket.

### Claims audit

Before publishing earnings claims, report the whole eligible cohort, including participants who earned zero:
- median and percentile net payouts;
- share of users earning anything;
- share reaching the $5 maximum;
- time spent, task rejection and payout delays;
- costs and fees;
- the time period and countries covered.

The words "up to" do not replace substantiation or make a typical-earnings impression accurate when most users receive materially less.
