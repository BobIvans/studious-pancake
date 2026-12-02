# Снижение стоимости капитала и подготовка к финансированию
## Практическая модель для Latvia/EU AI Factory — 2026-12-02

**Назначение:** сократить потребность в привлечённом капитале и полную стоимость финансирования до того, как брать крупный долг или продавать долю. Документ дополняет раздел 11 master roadmap и не заменяет его список программ.

**Статус:** план и модель для проверки. Юридическое лицо, NACE, оборот, собственность IP, банковский остаток, customer contracts, физический MI300X и право на программы пока не считаются подтверждёнными. Документ не подаёт заявки, не запрашивает кредиты, не создаёт облачные ресурсы и не разрешает расходы.

---

## 1. Что именно оптимизируем

Не смешивать четыре разные величины:

1. **Стоимость привлечения капитала (fundraising/acquisition cost):** юристы, бухгалтерия, заявка, аудит, due diligence, комиссии и время команды на одну фактически полученную единицу финансирования.
2. **Цена капитала (cost of funds):** проценты, комиссии, обязательные остатки/страхование, гарантийная комиссия, FX hedge и иные денежные платежи. Считать по денежным потокам, а не только по рекламной ставке.
3. **Стоимость неденежной поддержки:** реальная стоимость допустимого вычисления или услуги, которую award/credit действительно заменил. Это экономия расходов, но не деньги на зарплату или аренду.
4. **Стоимость размывания (dilution):** отдельная оценка переданной доли и прав инвестора. Не прятать warrants, convertibles или token rights в «низкую процентную ставку».

**Главная цель:** минимизировать сумму внешних денег, необходимых для достижения следующего доказанного коммерческого milestone. Сначала уменьшаем burn и доказываем спрос; затем подбираем минимально достаточную сумму финансирования.

## 2. Рекомендуемая очерёдность капитала

| Очередь | Источник | Почему снижает стоимость | Что не считать гарантированным |
|---|---|---|---|
| P0 | Бесплатные EuroHPC AI Factory allocations для подходящего AI workload | Может заменить оплачиваемые GPU-hours без займа и dilution | Не cash, не гарантия MI300X, не свободный доступ без заявки/технической оценки |
| P0 | LIAA Innovation Voucher для действительно подходящей разработки | Субсидирует определённые eligible R&D/тестовые расходы | Не unrestricted cash; часть расходов/поставщика может не подходить |
| P0 | 1–3 оплачиваемых B2B design-partner pilots и customer-funded R&D | Деньги приходят вместе с проверкой спроса; нет передачи доли | Есть договорное обязательство выполнить работу; нельзя расходовать аванс как свободную прибыль |
| P1 | LIAA Start-up Support на eligible HQ employee costs | Снижает конкретную часть затрат на квалифицированную инженерную команду | Не грант на GPU, founder salary или любые расходы |
| P1 | LIAA Export Aid, только при наличии прошлогоднего оборота и выполнении score | Может возместить часть уже оплаченной допустимой экспортной активности | Не подходит для нового бизнеса без turnover; это reimbursement, а не стартовый cash |
| P1 | Vendor credits / скидки и in-kind support | Снижает конкретные eligible cloud/API charges | Вендорные ограничения, expiration, регионы и services; не cash и не collateral |
| P2 | ALTUM / банк + гарантия / equipment lease | Может снизить collateral barrier и стоимость покупки оборудования по сравнению с необеспеченным долгом | Требует underwriting и repayment capacity; гарантия не освобождает заёмщика от погашения |
| P2 | Receivables/project finance | Опирается на уже принятые счета и контракты | Fees, recourse, assignment clauses и концентрация покупателей |
| Последняя очередь | Founder-level private-share-backed loan или JPY debt | Может стать вариантом при зрелой компании и enforceable security | Частные акции могут не принять в залог; FX/юридические расходы могут уничтожить видимую экономию |

Не планировать долг ради покупки GPU до появления customer contract, который объясняет загрузку, оплату и источник обслуживания долга.

## 3. Самый дешёвый вычислительный капитал: EuroHPC AI Factories

На дату проверки официальная EuroHPC FAQ говорит, что время доступа, выделенное через AI Factory access calls, предоставляется бесплатно; в списке допустимых стран есть Latvia. Условия и критерии зависят от конкретного call.

- **Playground:** для SMEs, стартапов и начинающих пользователей с небольшими вычислительными потребностями; короткие allocations на 1–3 месяца, rolling application и быстрый onboarding.
- **Fast Lane:** для SMEs/startups, которым нужен средний объём; до 50,000 GPU-hours максимум на 3 месяца; technical assessment.
- **Large Scale:** более 50,000 GPU-hours для industrial innovation workloads; заявки проходят экспертную оценку и cut-off schedule.

Практический порядок:
1. Подать короткое описание реального AI workload и требуемого размера allocation; подтвердить статус компании, VAT/организационные данные и допустимость use case по выбранному call.
2. Запросить у выбранной AI Factory письменное подтверждение системы, доступной архитектуры, лимитов, хранения, egress, software stack, onboarding и отчётности.
3. До allocation выполнить portable benchmark plan на локальной/доступной среде и подготовить container/model pins. Не объявлять MI300X совместимым, пока конкретная AI Factory не подтвердит выбранный accelerator.
4. Сравнить **cost per accepted task** на allocation с тем же workload на платном GPU. Считать экономию только на фактически предоставленном и использованном времени.
5. Не отправлять закрытые репозитории, персональные данные или запрещённые provider outputs без отдельной правовой и договорной проверки.

**Финансовое правило:** даже бесплатные GPU-hours имеют ограничения, административную стоимость, latency/queue и migration cost. Показывать отдельно cash cost, стоимость переноса и shadow price; не включать grant/compute allocation в cash runway или ARR.

## 4. Latvia funding: что реально проверять первым

### 4.1 LIAA Innovation Voucher

Официальная страница на 2 декабря 2026 показывает открытую подачу, до €25,000, поддержку 45–100%, проектный срок до 29 февраля 2028 при наличии средств. Программа предполагает подходящего внешнего service provider для многих видов работ. Подходит для конкретной технико-экономической проверки, industrial research, experimental development, design, IP protection или certification/testing, если компания, NACE, продукт, поставщик и расходы соответствуют правилам.

Проверки перед заявкой:
- получить письменный ответ LIAA по реальному NACE и разделению AI software от любых потенциально финансово-посреднических Web3-операций;
- подтвердить отсутствие двойного финансирования, de minimis headroom и налоговой задолженности;
- получить независимые supplier offers и зафиксировать conflict-of-interest / related-party checks;
- учесть co-financing, VAT и сроки reimbursement/settlement. Не считать максимальный размер ваучера фактически доступным cash.

### 4.2 LIAA Start-up Support

Официальная программа описывает до €300,000 и до 45% eligible remuneration highly qualified employees. Для допуска требуется латвийский innovative/high-growth startup и предусмотренное программой условие: квалифицированная VC-инвестиция **или** продукт, готовый к тестированию с первыми клиентами. Это не свободный грант на compute, любые зарплаты или личные расходы. Подтвердить актуальный остаток бюджета и exact eligible hours перед наймом/заявкой.

### 4.3 LIAA Export Aid — срочная, но условная ветка

Официальная страница указывает подачу до **31 декабря 2026** или исчерпания средств; до 60% eligible costs, максимум €40,000 за календарный год, дополнительно не более 30% net turnover последнего завершённого финансового года. Нужны как минимум 9 баллов self-assessment. Новые компании и компании без оборота в последнем завершённом финансовом году не допускаются. Это возмещение после выполнения и оплаты подходящей деятельности.

На 2 декабря это имеет смысл только при уже существующей компании с прошлогодним оборотом и документами. Не тратить деньги ради потенциального reimbursement, если собственный cash заранее не выделен.

### 4.4 ALTUM Start-up Loan и Credit Guarantee

Публичные ALTUM-страницы на момент проверки не дают единого числа, пригодного для финансового прогноза:
- английская страница Start-up Loan указывает «fixed interest rate from 4.9%» и до €250,000;
- страница ALTUM «Types and conditions» показывает стартовую ставку от 6.5% и диапазон €2,000–€150,000.

Это существенное расхождение публичных страниц. Не закладывать 4.9% как гарантированную ставку и не строить долговую модель по headline. Запросить индивидуальный written offer и действующий fee schedule.

ALTUM Credit Guarantee может покрывать часть principal и выступать дополнительным обеспечением, если у компании недостаточно collateral. Латвийская страница показывает финансовые ориентиры: adjusted equity ratio не ниже 20%, net liabilities/EBITDA не выше 5, DSCR не ниже 1.2 (для отдельных real-estate developer projects — 1.4). Это требования конкретной программы/оценки, а не обещание, что стартап автоматически получит гарантию. Заявку готовит и подаёт финансирующая организация. Заёмщик по-прежнему должен погасить весь кредит. Не использовать истёкшую 30 июня 2026 акцию 0% guarantee premium в будущей модели; запросить текущий тариф.

**Правило:** сравнивать минимум три письменных предложения на одинаковую валюту, сумму, срок, график и обеспечение: effective APR/IRR, arrangement fee, guarantee fee, legal/appraisal fees, required balances, covenants, personal guarantees, prepayment, default interest и FX hedge.

## 5. Customer-funded growth — дешёвый источник реального cash

Первый продаваемый продукт — B2B inference/coding workflow с независимой оценкой и прозрачной unit economics. Предлагать:
- платный fixed-scope design-partner pilot с milestones и acceptance criteria;
- annual subscription prepayment со скидкой, ограниченной реальной экономией на CAC/financing;
- reserved inference capacity с minimum commitment и usage overage;
- implementation/on-prem support и customer-funded R&D.

Считать предоплату дешевле кредита только если:
- gross margin после труда, inference, поддержки и доработок остаётся положительной;
- стоимость скидки меньше стоимости альтернативного финансирования и риска;
- delivery dates и liability покрыты cash plan;
- deferred revenue и refund obligations отражены корректно.

LOI и неоплаченный pipeline — не деньги. Revenue/ARR признавать только по реальным счетам и правилам бухгалтерского учёта; прогнозы не являются collateral.

## 6. Финансовая модель: одинаковые формулы для каждого предложения

### 6.1 Стоимость получения средств

`Capital acquisition cost = (legal + accounting + application + diligence + arrangement + founder/team hours) / net cash actually funded`

Показывать также отдельную сумму fees в EUR и количество дней от первой заявки до cash-in. Не включать pending awards, невыбранные credits или LOIs в funded capital.

### 6.2 Полная цена долга

Считать IRR денежных потоков: чистая сумма, реально доступная компании после удержанных комиссий, против всех principal/interest payments, fees, required balances, insurance, guarantee charges и обязательных платежей. FX conversion/hedge считать отдельно и затем включать в all-in сценарий. Warrants/convertibles/equity kickers не маскировать процентом — показать dilution отдельной строкой и не принимать по умолчанию.

### 6.3 Поддержка и compute credits

`Net grant benefit = actually reimbursed eligible spend × confirmed support rate − co-financing cost − application/audit/financing cost`

`Compute cash avoided = paid GPU spend genuinely displaced − migration/storage/egress/support cost`

Не оценивать поддержку по объявленному максимальному размеру. Для кредита учитывать только использованную eligible часть до expiry. Для гранта — только awarded и реально reimbursed/available amount. Показать cash co-financing и неeligible VAT отдельно.

### 6.4 Долговая нагрузка

`DSCR = cash flow available for debt service / scheduled principal + interest`

`Maximum affordable debt service = downside-case cash flow available for debt service / lender-required DSCR`

Считать base, downside и severe-downside сценарии. Не брать долг, когда источник repayment зависит от ещё не подписанных клиентов, будущей оценки компании или неутверждённых грантов.

### 6.5 GPU utilization — сценарная чувствительность

При условии, что аренда тарифицирует все 720 часов 30-дневного месяца, а продаваемая загрузка составляет долю этих часов:

`GPU-only cost per sold GPU-hour = quoted hourly rate / utilization`

| Utilization | При входной цене $1.99/GPU-hour | При входной цене $2.39/GPU-hour |
|---:|---:|---:|
| 40% | $4.98 | $5.98 |
| 60% | $3.32 | $3.98 |
| 80% | $2.49 | $2.99 |

$1.99 и $2.39 здесь — два сценарных input, обсуждавшихся в рабочих материалах, а не подтверждённая оферта или текущая универсальная цена. Модель не включает CPU/RAM, storage, egress, API/model charges, taxes, support и idle minimums. Если провайдер не тарифицирует idle time, заменить формулу реальным invoice schedule.

**Главный коммерческий KPI:**

`Cost per accepted task = (inference + GPU/CPU + storage/network + tools + support + independent review + allocated overhead) / independently accepted tasks`

Неподтверждённая цена = UNPRICED, не ноль. Ошибочные/rejected tasks и rework остаются в расходах, но не в знаменателе accepted tasks.

## 7. Что нужно подготовить для lender data room

Один evidence pack, собираемый через canonical Miniature Inference task/evidence control plane и SHA-bound RepoIntel context, без второго scheduler/CRM/ledger:

- регистрация компании, NACE, owners/UBO, corporate authority, tax status и банковские выписки;
- cap table, IP assignment/chain of title, model/data/software licences и employee/contractor IP agreements;
- годовые/промежуточные accounts, P&L, balance sheet, cash-flow, debt schedule, 12–24-month forecast;
- actual invoices, paid pilots, bank receipts, customer concentration, churn, renewal and signed backlog;
- product demo, accepted-task receipts, benchmark pins, security/privacy evidence, cost per accepted task и gross margin;
- supplier quotes, GPU SKU, invoiceable usage, storage/egress, utilisation, credits and their expiry;
- eligible-cost map, grants/credits approved vs pending, co-financing, VAT and de minimis register;
- debt uses, milestones, downside case, DSCR, collateral list and legal enforceability;
- three comparable lender offers and signed terms.

Каждое финансовое число должно иметь источник, currency, as-of date, owner и status: `FORECAST`, `QUOTED`, `CONTRACTED`, `INVOICED`, `PAID`, `AWARDED`, `REIMBURSED`. Не смешивать эти состояния.

## 8. Конкретный execution queue

| Приоритет | Задача | Acceptance / stop |
|---|---|---|
| P0 | Проверить юридическое лицо, NACE, VAT, UBO, IP chain, actual accounts и tax status | Если отсутствуют — только eligibility discovery, не loan application |
| P0 | Проверить Playground/Fast Lane call под действующий AI workload и system fit | Нет fee, нет GPU provisioning; получить written call guidance |
| P0 | Письменный eligibility check LIAA Innovation Voucher по AI software scope | Не подавать Web3/financial-intermediation costs как обычное ПО |
| P0 | Подготовить два платных pilot SOW и usage-based price sheet | Не учитывать LOI как revenue; нужен подписанный договор/платёж |
| P1 | Проверить LIAA Export Aid до 31.12.2026 | Только при qualifying prior-year turnover, score ≥9 и собственном cash на upfront costs |
| P1 | Проверить LIAA Start-up Support для реальных eligible HQP hours | Продукт должен быть готов к первому customer test или выполнен альтернативный VC criterion |
| P2 | ALTUM + банки: одинаковый пакет и минимум три term sheets | Сравнить all-in APR/IRR, collateral, DSCR, fees and FX |
| P2 | Leasing/receivables after real contract/invoices | Не финансировать пустую capacity или speculative fleet |

## 9. Два репозитория — один финансовый результат, разные owners

Техническая спецификация измерений и receipt contract находится в Miniature Inference PR #21: `docs/finance/CAPITAL_EFFICIENCY_AND_INFERENCE_UNIT_ECONOMICS_RU_2026-12-02.md`. Она переиспользует существующий benchmark/budget/evaluator ownership и не создаёт второй ledger.

- **Miniature Inference** владеет фактическими usage/cost receipts, GPU benchmark, task acceptance, quality-adjusted goodput и lender-ready inference economics.
- **Studious Pancake** владеет read-only Web3 market/capital evidence и своим отдельным market product. On-chain flashloan capital в `FlashCapitalGraph` не является корпоративным капиталом и не смешивается с банковским долгом/грантом AI компании.
- Общий coordinator собирает ссылки и проверенные artifacts, но не создаёт второй ledger, scheduler, CRM или evaluator.

## 10. Источники и дата проверки

Проверено 2026-12-02; статус и eligibility должны быть перепроверены непосредственно перед подачей.

- EuroHPC AI Factories Playground: https://www.eurohpc-ju.europa.eu/ai-factories/ai-factories-access-modes/playground-access-ai-factories_en
- EuroHPC AI Factories Fast Lane: https://www.eurohpc-ju.europa.eu/ai-factories/ai-factories-access-modes/fast-lane-access-ai-factories_en
- EuroHPC AI Factories Large Scale: https://www.eurohpc-ju.europa.eu/ai-factories/ai-factories-access-modes/large-scale-access-ai-factories_en
- EuroHPC AI Factories FAQ (free access time; eligible countries): https://www.eurohpc-ju.europa.eu/ai-factories/faqs-ai-factories_en
- LIAA Innovation Voucher: https://liaa.business.gov.lv/en/atbalsta-iespejas/inovaciju-vauceru-atbalsts
- LIAA Start-up Support: https://liaa.business.gov.lv/en/support-opportunities/start-support
- LIAA Export Aid: https://liaa.business.gov.lv/en/atbalsta-iespejas/eksporta-atbalsta-darbibu-plans
- ALTUM Start-up Loan: https://www.altum.lv/en/services/enterprises/loan-for-starting-a-business/
- ALTUM published types and conditions: https://www.altum.lv/pakalpojumi/biznesam/veidi-un-nosacijumi/
- ALTUM Credit Guarantees (Latvian criteria): https://www.altum.lv/pakalpojumi/biznesam/kredita-garantijas/

**No grant application, credit request, loan, share pledge, paid subscription, GPU VM, provider activation or merger was initiated by this document.**


## 11. Krypton Capital Desk, private-equity boundary and valuation evidence

### 11.1 Что допускается в первой версии приложения

Capital Desk может быть единым интерфейсом для корпоративного treasury/evidence management:
- cash runway, AP/AR, invoices, debt schedule and covenant calendar;
- гранты и compute credits с состояниями PENDING / APPLIED / AWARDED / AVAILABLE / USED / REIMBURSED / EXPIRED;
- cap table, dilution scenarios, board/investor reporting и data-room checklist;
- сравнение банковских/лизинговых/ALTUM offers по полной стоимости;
- portfolio monitoring только как пользовательский read-only dashboard или учёт собственного имущества, если это разрешено договором и законом.

Первая версия не должна принимать деньги от сторонних инвесторов, хранить их активы, самостоятельно выбирать/покупать ценные бумаги или доли, размещать ордера, обещать доходность либо выступать нелицензированным фондом. Software dashboard, аналитика и fund administration не эквивалентны лицензии на управление инвестициями.

### 11.2 AIFM / MiFID perimeter в Латвии

Официальные страницы Latvijas Banka, проверенные 02.12.2026, указывают:
- зарегистрированный AIFM: активы под управлением ниже €500m при соблюдении режима без leverage и без redemption rights в течение 5 лет от первого инвестирования; минимальный начальный капитал €15,000; регистрация сама по себе не даёт трансграничного права;
- лицензированный внешний AIFM: минимальный начальный капитал €125,000;
- лицензированный внутренний AIFM: минимальный начальный капитал €300,000;
- инвестиционные услуги, включая управление портфелем финансовых инструментов, относятся к отдельному authorization perimeter.

Это только ориентиры по начальным капиталовым требованиям; конкретная структура фонда/менеджера, asset classes, investors, leverage, redemption terms, depositary, valuation, risk management, governance, AML/KYC, marketing and cross-border permissions требуют письменной квалификации юристом и pre-application discussion с Latvijas Banka. Не выбирать режим по одному только размеру фонда.

В продукте следует реализовать feature flag INVESTMENT_MANAGEMENT=false. После юридического допуска интегрировать отдельного authorised AIFM/firm по договору; не превращать приложение в кастодиана или discretionary manager по умолчанию.

### 11.3 $1B — целевой сценарий, не доказанная оценка

$1bn valuation нельзя получить из целевого TPS, числа coding tokens, размера GPU, pending grant, LOI без оплаты или суммы заявленного займа. Инвестиционная/кредитная презентация должна показывать диапазоны и фактическую доказательную базу:
1. Paid customer pilots, actual cash collected, renewals, churn and signed contracted backlog.
2. ARR/MRR quality, gross margin after GPU, tools, support, review and rework, customer concentration.
3. independently accepted coding tasks/hour, quality benchmark, cost per accepted task, service reliability and security.
4. IP chain of title, licences, team, distribution, customer references, governance and audited financials.
5. Cap table, historic rounds, dilution, liquidation preferences, debt and outstanding warrants.

Построить downside/base/upside valuation sensitivities по сопоставимым публичным и частным компаниям с указанием даты и выборки. Не подбирать единственный multiple для достижения желаемой цифры и не использовать forecast valuation как collateral.

### 11.4 Крупный долг и валюта займа

Цель — не максимальная номинальная сумма займа, а максимальная сумма, которую downside cash flow устойчиво обслуживает без валютного/ликвидного кризиса.

- Для компании с EUR revenue and EUR payroll/equipment bills базовый comparison начинается с EUR debt: currency match уменьшает валютный риск.
- JPY/CHF/USD debt сравнивается только после all-in FX hedge quote, stress test и учёта natural hedges. Более низкая policy rate в другой стране не означает более низкую all-in стоимость займа в EUR.
- Считать fixed/floating rate, reference-rate reset, origination/commitment/arrangement fees, guarantee fee, mandatory balances, insurance, legal/appraisal cost, collateral haircuts, covenants, personal guarantees, prepayment penalties и hedging/basis costs.
- Сравнить debt-service в исходной валюте и EUR при сценариях +/−10%, +/−20% FX shock, higher benchmark rate, lower utilisation and delayed customer payment.
- Письменные term sheets минимум от трёх сопоставимых lenders важнее headline rate из рекламной страницы.

На срезе ECB от 02.12.2026 ключевые ориентиры ECB: deposit facility 2.50%, main refinancing 2.65%, marginal lending 2.90%; Bank of Japan показывает ставку complementary deposit facility 1.25% с 24.09.2026 и guideline около 1.25%. Это денежно-кредитные ориентиры центральных банков, а не цены, доступные конкретной компании. ECB reference rate 02.12.2026 показывает примерно 1 EUR = 175.17 JPY; движение курса может многократно превысить процентную экономию. Не делать валютный арбитраж на кредитном балансе.

### 11.5 Lender capacity / collateral evidence

- ALTUM credit guarantee screening assesses borrower creditworthiness, project viability, source of funds, collateral and project risk.
- Опубликованные финансовые ориентиры ALTUM include adjusted equity ratio >=20%, net liabilities/EBITDA <=5 and DSCR >=1.2 (with separate threshold for certain property projects). Это требования конкретной программы/оценки, не автоматическое право на деньги.
- Loan size должна следовать из DSCR/downside cash flow, actual invoices, paid customers, equipment resale value and enforceable collateral; projected €1bn valuation или token throughput не заменяют эти элементы.
- Grants, AMD credits, free compute, stablecoin TVL, expected flashloan liquidity and uncollected receivables are never debt-service cash.
- Не использовать personal guarantee/house pledge or cross-currency loan without written downside analysis and independent legal advice.

### 11.6 Управление инвестициями и заработок приложения

Позиционирование продукта: "AI Capital Operations & Evidence Desk" — автоматизация учёта, отчётности, risk monitoring, research and workflow. Не обещать "AI earns for you"; алгоритм может показывать сценарии и риски, но размещение капитала и управление сторонними активами требуют лицензированного лица, клиентских соглашений, suitability/appropriateness and conduct controls.

## 12. Дополнительные официальные источники, проверено 2026-12-02

- Latvijas Banka — Alternative investment fund managers: https://www.bank.lv/en/operational-areas/licensing/alternative-investment-fund-managers
- Latvijas Banka — Investment service providers: https://www.bank.lv/en/operational-areas/licensing/financial-instrument-market/investment-service-providers
- Latvijas Banka — Registered AIFM (Latvian): https://www.bank.lv/darbibas-jomas/licencesana/alternativo-ieguldijumu-fondu-parvaldnieki/registrets-alternativo-ieguldijumu-fondu-parvaldnieks
- Latvijas Banka — Licensed AIFM: https://www.bank.lv/darbibas-jomas/licencesana/alternativo-ieguldijumu-fondu-parvaldnieki/licencets-alternativo-ieguldijumu-fondu-parvaldnieks
- Latvijas Banka — Investment management companies: https://www.bank.lv/en/operational-areas/licensing/investment-management-companies
- ALTUM — Credit guarantees: https://www.altum.lv/pakalpojumi/biznesam/kredita-garantijas/
- ECB — Key interest rates: https://www.ecb.europa.eu/stats/policy_and_exchange_rates/key_ecb_interest_rates/html/index.en.html
- ECB — Euro foreign exchange reference rates: https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html
- Bank of Japan — Market operations and interest rates: https://www.boj.or.jp/en/

**No investment-management company or fund was formed, no fund was marketed, no investor money was collected, no portfolio/order was managed, and no debt/guarantee/FX hedge was requested by this document.**


## 13. Кредитование под доли непубличной компании (private-share-backed lending)

### 13.1 Сначала определить, чьи именно акции и кто заёмщик

Это три разных сделки:
1. **Founder personal loan:** физическое лицо закладывает принадлежащие ему акции/доли. Заёмщик — физлицо; деньги и долг не являются cash компании.
2. **Parent/holding loan:** холдинговая компания закладывает принадлежащие ей акции дочерних компаний. Кредитор получает security interest над долями/акциями и, при дефолте, потенциально право enforcement.
3. **Operating company loan:** компания заимствует под собственные активы, receivables, подписанные контракты, equipment или IP. Доля компании, которой владеет основатель, автоматически не принадлежит самой компании и не становится её залогом.

Нельзя записывать личный share-backed loan как корпоративную выручку или свободный cash runway.

### 13.2 Формула и реальный верхний предел

Универсального максимума нет. Рабочая формула:

Potential loan = max(0, independently accepted collateral value × lender advance rate − prior liens − reserves − fees)

где:
- independently accepted collateral value — не founder headline valuation, а оценка именно заложенного класса акций с учётом preference stack, dilution, transfer restrictions, customer/revenue health, cash runway, exit path and enforceability;
- lender advance rate — решение конкретного specialist lender, не тариф, установленный законом;
- из суммы вычитаются старшие залоги, расходы на legal/security/custody, reserves и FX/hedge costs.

На дату проверки один specialist lending market source публикует лишь indicative private-share LTV около **15–25%** для early-stage/minority holdings и **25–40%** для established private companies with solid financials; более высокий advance рассматривается индивидуально. Это не универсальный рынок, не term sheet и не гарантированный диапазон. Другой share-backed lender прямо объясняет, что его стандартный Lombard продукт принимает только listed/free-trading shares, а unlisted private company shares — нет. Следовательно, у обычного банка реальный advance rate может быть **0%**.

Практический пример только для арифметики: если независимый кредитор принимает заложенный пакет за €5m и письменно предлагает advance rate 20%, исходный gross ceiling будет €1m до старших залогов, комиссий и иных удержаний. Этот пример не является прогнозом для компании или offer.

### 13.3 Что кредитор потребует

- полный cap table fully diluted, share class, preference waterfall and shareholder agreement;
- articles/bylaws, board/shareholder pledge consent, ROFR/pre-emption, transfer/encumbrance restrictions, change-of-control clauses;
- audited financial statements, ARR/revenue quality, gross margin, cash runway, churn, customer concentration and signed contracts;
- independent valuation and last funding round documents; explain why preferred round price is not necessarily fair value of founder ordinary shares;
- shareholder/title chain, beneficial ownership, sanctions/AML, tax residence and source of wealth;
- clear exit/secondary market/structured buyback scenario, enforcement mechanics and local perfection/registration of the pledge;
- downside debt-service, margin call, forced-sale, dilution and insolvency analysis.

A lender may take control-oriented covenants, board vetoes, negative pledge, personal guarantee, equity kicker or a repayment date linked to a liquidity event. These terms must be reflected in the economic cost; do not compare only headline interest.

### 13.4 Maximum financing strategy

Do not optimize for maximum debt against a forecast $1bn valuation. Sequence:
1. Prove the value and transferability of the exact pledged shares.
2. Obtain written pre-screen from specialist private-credit lenders in the jurisdiction where the shares are issued and held.
3. Compare lender advance rate, all-in APR/IRR, fees, security perfection, margin calls and enforcement.
4. First compare a loan against contracted receivables, cash flows, equipment or customer contracts; these may be more financeable than founder shares.
5. Keep personal and company liabilities, accounts and ledgers separate.

A $1bn target valuation, model token throughput, pending AMD credits, grant applications, TVL or unsigned LOIs are not collateral values.

## 14. International company group: staged, not six simultaneous shell companies

### 14.1 Group principle

A multinational is normally a parent/holding company with separately incorporated local operating subsidiaries/branches, not one company automatically licensed and banked in all countries. A reasonable planning hypothesis, **only if management, IP ownership and principal operations are genuinely in Latvia**, is:

- Latvia/EU: initial parent/HQ and core engineering/IP governance.
- United States: customer-contracting/sales or R&D subsidiary only after real US payroll, customer demand, fundraising or a material contracting requirement.
- United Kingdom: local subsidiary only when customers, staff, regulated activity or local contracting makes it useful.
- Canada: local entity when hiring, tax presence or material customer/partner contracts require it.
- Australia: separate APAC subsidiary only when operational substance/customers and local tax/GST/employment needs justify it.
- Russia: separate BLOCKED_FOR_AUTOMATIC_EXPANSION lane; no entity, payment route, technology transfer, shareholder financing or shared treasury enabled until sanctions, export-control, banking and local-law counsel confirm the exact facts and counterparties.

Do not form five dormant subsidiaries merely to look global. A group can start with one real parent and foreign customers through lawful cross-border contracting, then add a subsidiary when a tax/legal/commercial trigger is documented.

### 14.2 Country-by-country gates

| Jurisdiction | What a local entity may solve | Mandatory before launch |
|---|---|---|
| Latvia / EU | Real HQ, engineering employment, IP governance and EU customer contracting | Company substance, VAT/CIT, beneficial ownership, transfer pricing, employment, GDPR, grants eligibility, CASP/financial perimeter if applicable |
| UK | Local contracting, staff and sales presence | Companies House/PSC, corporation tax, VAT, transfer pricing, employment, data protection, sanctions and financial-services permissions |
| US | Local customer contracting, hiring, US fundraising and provider/merchant onboarding | Federal/state registrations, tax nexus, CFC/withholding review, sales tax, employment, export controls, OFAC screening, securities/investment/adviser rules |
| Canada | Local hiring, customer sales, R&D and incentives | Federal/provincial incorporation, CRA/provincial tax, GST/HST/PST, employment, sanctions, privacy and foreign-investment review where applicable |
| Australia | APAC contracting, staff, local billing/operations | ASIC/company obligations, ATO, GST, payroll/superannuation, transfer pricing, sanctions, privacy and local financial-services rules |
| Russia | No default operational role in initial group | Direct sanctions/export-control screening for all parties/owners/banks/services, banking/payment feasibility, technology and IP controls, local advice and separate approval |

The table is a decision checklist, not a legal opinion or a blanket permission to conduct business in each country.

### 14.3 Parent, IP and cash-flow controls

- Parent owns or licenses IP only where there is a real chain of title; employee/contractor invention assignments and third-party open-source/model licenses must be documented.
- Each subsidiary has local books, contracts, bank accounts, payroll, tax registrations and authorised signatories as applicable.
- Intercompany services, R&D, IP royalties, cost sharing and loans require written agreements and arm's-length transfer pricing documentation.
- Do not use artificial management/IP relocation to claim grants or tax treatment. Place of effective management, people, decisions and permanent-establishment facts matter.
- Separate treasury and approval authority. A local director or bank account must not provide autonomous ability to move group funds or circumvent sanctions.
- Customer, telemetry and media data flows require a lawful basis, data processing agreements, cross-border transfer assessment and retention control.
- Run country-specific banking, licensing and sanctions checks before onboarding any payment provider or lender.

Latvia's current corporate tax model generally taxes profits on distribution/deemed distribution rather than retained reinvested profit; this is one factor, not a reason by itself to place all IP or management in Latvia. The current Latvian tax and transfer-pricing rules must be modelled against real facts and counterparties.

### 14.4 Russia sanctions: no bypass by using a third-country subsidiary

As of 2 December 2026:
- European Commission consolidated Russia/Belarus sanctions FAQs were updated on **2 December 2026**. EU operators need to check the latest Regulation 833/2014 / 269/2014 obligations and asset-freeze/ownership-control rules for each person, entity, bank, service and item.
- UK guidance restricts certain new loans/credit to relevant Russia-connected entities, and also covers ownership/control, payments and financial institutions.
- US OFAC debt/equity restrictions apply to defined Russia-related entities and specified transactions; scope depends on the applicable directive/sanctions list and US nexus.
- Canada amended its Russia Regulations on **30 November 2026**; the regime includes asset freezes, dealings prohibitions and financial prohibitions, with specified sectoral restrictions.
- Australia prohibits certain loans/credit and dealings in instruments issued by specified Russian banks/companies and prohibits making assets available to designated persons/entities.

These rules are not accurately summarized as "all Russian people or all Russian companies are prohibited." Nor can a group assume a third-country sub removes an EU/UK/US/Canadian/Australian prohibition. Need ownership/control analysis, designated-party screening, sector/transaction/service/technology checks, payment path and a documented legal decision. No routing via crypto, related parties or proxies to evade a restriction.

## 15. Sources and date checks

Private-share finance market references (indicative market commentary, not regulatory rules or offers):
- Enness Global, 4 September 2026 update: https://www.ennessglobal.com/us/insights/blog/can-you-borrow-against-private-company-shares-how-share-backed-lending-works
- Lombard Financing, 28 October 2026 update: https://lombardfinancing.com/insights/borrow-against-private-company-shares

Government / official legal sources checked 2026-12-02:
- European Commission consolidated Russia sanctions FAQs (updated 2 Dec 2026): https://finance.ec.europa.eu/publications/consolidated-version_en
- UK Russia sanctions statutory guidance: https://www.gov.uk/government/publications/russia-sanctions-guidance/russia-sanctions-guidance
- US OFAC Russia-related new debt/equity FAQ: https://ofac.treasury.gov/faqs/984
- Canada Russia sanctions and amendments: https://www.international.gc.ca/world-monde/international_relations-relations_internationales/sanctions/russia-russie.aspx?lang=eng
- Canada financial-sector sanctions guidance: https://www.international.gc.ca/world-monde/international_relations-relations_internationales/sanctions/financial-sector-secteur-financier.aspx?lang=eng
- Australia Russia sanctions framework: https://www.dfat.gov.au/international-relations/security/sanctions/sanctions-regimes/russia-sanctions-framework
- Australia designated-person financial asset guidance: https://www.dfat.gov.au/international-relations/security/sanctions/guidance/financial-transactions-involving-designated-persons-and-entities
- Latvia corporate tax: https://www.fm.gov.lv/en/corporate-income-tax

**No company or subsidiary was incorporated, shares pledged, lender approached, collateral valued, credit line requested, FX trade or cross-border payment initiated by this document.**


## 16. Japan-first collateral and regulated-fintech companion

Detailed source-backed analysis is in docs/roadmap/JAPAN_FIRST_CAPITAL_COLLATERAL_AND_FINTECH_PLAN_RU_2026-12-03.md (issue #727).

Important correction for lender-facing claims:
- Rakuten Bank's advertised securities-backed loan is a personal product for eligible Japan residents, requires Rakuten account/custody, allows up to 60% of eligible domestic listed securities and up to JPY 100m within the no-additional-review band; the product expressly excludes business use.
- PRESTIA Gold Premium publicly advertises up to JPY 500m with eligible listed securities/funds/deposits, but also expressly excludes business-purpose funds and is subject to daily collateral valuations/margin requirements.
- These are not available startup corporate loan commitments. They demonstrate personal wealth liquidity only.
- Japanese corporate financing should prioritize contracted receivables/ABL, audited cash flow, eligible equipment and paid customers. DBJ publishes an ABL framework based on inventory, receivables and cash/deposits.
- Physical bullion collateral is a separate specialist valuation/custody facility; one Japanese provider advertises precious-metal collateral lending, but its corporate borrower eligibility and rates must be verified directly.
- Private shares, AI/IP and crypto are not automatically accepted because an asset has a headline valuation. Keep assets and legal owners separate.


## 17. Private-share loan capacity and JPY funding / FX risk addendum

Detailed Capital Desk model is maintained in Miniature Inference PR #21 at docs/finance/PRIVATE_SHARE_COLLATERAL_AND_FX_TREASURY_RISK_RU_2026-12-03.md (issue #30).

- An issuer's own issued shares belong to shareholders and are not an asset it can pledge to itself. Distinguish shareholder-backed loan, holding-company facility, operating-company ABL, guarantees and separately documented on-lending.
- For a €2.5m target, indicative 15–25% private-share LTV needs €10m–€16.67m of accepted pledged-share value; 25–40% requires €6.25m–€10m. These are non-binding specialist-market scenarios only. The lender may accept no unlisted collateral.
- ALTUM's innovation-product loan had a €300k–€5m headline and up to €1.5m capital rebate, but its official page currently reports applications suspended. Do not book as open funding.
- BOJ policy reference around 1.25%, ECB deposit facility 2.50%, Fed 3.75–4.00% do not represent startup borrowing quotes. Include spreads, fees, FX forwards, cross-currency basis, collateral and repayment-currency mismatch.
- Short-JPY / yen-carry scenario is a paper-only stress test; 5–10% adverse JPY appreciation on €2.5m equivalent creates approx. €125k–€250k FX loss before interest and fees.
- No live broker API, FX order, margin, short, auto-hedge, treasury transfer, collateral pledge or loan application.
