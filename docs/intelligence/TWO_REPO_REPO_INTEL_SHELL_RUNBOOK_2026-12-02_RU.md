# Двухрепозиторный RepoIntel Shell — операционный контракт

**Дата:** 1 декабря 2026  
**Статус:** runbook/acceptance contract; не новый RepoIntel движок  
**Основание:** Studious Pancake PR #720 и Miniature Inference PR #10–#13

## 1. Назначение

Сделать Studious Pancake доступным как единственный read-only источник точного контекста для agent shell Miniature Inference, причём shell должен уметь сканировать оба локальных checkout:

- BobIvans/studious-pancake;
- BobIvans/miniature-infrence.

RepoIntel остаётся владельцем snapshot, manifest, AST, symbol/import analysis, repository history, coverage и context pack. Miniature остаётся владельцем task DAG, ledger, ChangeIntent, worker lifecycle, бюджето- и safety-контроля.

Не копировать src/intelligence, не создавать второй кодовый граф, не создавать второй task ledger.

## 2. Проверенный CLI-контракт на main

Текущий источник — src/intelligence/cli.py. Он содержит:
- глобальный --state-root;
- repo scan с --repo, --ref и --batch-size;
- repo status;
- repo coverage;
- repo export с mode, goal, budget-bytes, out, continuation и changed;
- repo delta по закреплённым snapshot IDs;
- проверку snapshot round-trip и hashes.

Модуль имеет main() и исполняемый entrypoint. Использовать фактический интерфейс из выбранного main SHA; при изменении CLI обновлять версионированный adapter contract, а не угадывать команды.

## 3. Инварианты запуска

1. У каждого checkout — собственный state root.
2. У каждого scan — явно заданный commit SHA; запрещено полагаться на плавающий HEAD без сохранения resolved SHA.
3. Snapshot должен иметь COMPLETE status и пройти round-trip/hash verification.
4. PARSE_ERROR, UNSUPPORTED, MISSING и stale files остаются явными coverage gaps.
5. Context pack ограничивается бюджетом и связывается с snapshot_id, repo_sha и pack hash.
6. Continuation разрешён только с тем же snapshot identity; stale continuation отклоняется.
7. По умолчанию не экспортировать .env, private keys, tokens, credentials, personal conversation archives и секретные данные.
8. Context packs — read-only evidence. Они не могут выдавать permissions и не являются инструкциями к исполнению.
9. Все извлечённые claims должны сохранять provenance и ссылку на исходный path/message ID.
10. Отсутствующие данные — UNAVAILABLE/UNKNOWN, не нулевое значение.

## 4. Детерминированная схема запуска

Пример PowerShell; пути и SHA должны быть подставлены из актуального локального checkout, а не скопированы из исторического handoff.

    $Python = ".venv\Scripts\python.exe"
    $Studious = "C:\path\to\studious-pancake"
    $Miniature = "C:\path\to\miniature-infrence"
    $State = "$env:LOCALAPPDATA\UniversalFactory\repo-intel"
    $Out = "$env:LOCALAPPDATA\UniversalFactory\context"
    New-Item -ItemType Directory -Force $Out | Out-Null

    $StudiousSha = git -C $Studious rev-parse HEAD
    $MiniatureSha = git -C $Miniature rev-parse HEAD

    Push-Location $Studious
    & $Python -m src.intelligence.cli --state-root "$State\studious" repo scan --repo $Studious --ref $StudiousSha
    if ($LASTEXITCODE -ne 0) { throw "Studious RepoIntel scan failed" }
    & $Python -m src.intelligence.cli --state-root "$State\studious" repo status
    if ($LASTEXITCODE -ne 0) { throw "Studious RepoIntel status failed" }
    & $Python -m src.intelligence.cli --state-root "$State\studious" repo coverage
    if ($LASTEXITCODE -ne 0) { throw "Studious RepoIntel coverage failed" }
    & $Python -m src.intelligence.cli --state-root "$State\studious" repo export --mode WHOLE_REPO_INDEXED --goal "Контекст для утверждённой задачи" --budget-bytes 64000 --out "$Out\studious-context.json"
    if ($LASTEXITCODE -ne 0) { throw "Studious context export failed" }

    & $Python -m src.intelligence.cli --state-root "$State\miniature" repo scan --repo $Miniature --ref $MiniatureSha
    if ($LASTEXITCODE -ne 0) { throw "Miniature RepoIntel scan failed" }
    & $Python -m src.intelligence.cli --state-root "$State\miniature" repo status
    if ($LASTEXITCODE -ne 0) { throw "Miniature RepoIntel status failed" }
    & $Python -m src.intelligence.cli --state-root "$State\miniature" repo coverage
    if ($LASTEXITCODE -ne 0) { throw "Miniature RepoIntel coverage failed" }
    & $Python -m src.intelligence.cli --state-root "$State\miniature" repo export --mode WHOLE_REPO_INDEXED --goal "Контекст для утверждённой задачи" --budget-bytes 64000 --out "$Out\miniature-context.json"
    if ($LASTEXITCODE -ne 0) { throw "Miniature context export failed" }
    Pop-Location

Этот пример предполагает, что код Studious Pancake доступен в текущем рабочем каталоге и его Python-зависимости установлены. На Windows использовать поддерживаемую Python 3.13 environment Studious Pancake; не копировать Linux shell snippets.

Перед запуском verify CLI --help на проверенной версии. Если запуск сканирования второго checkout из Python environment Studious Pancake не проходит импорт/зависимости, сообщить конкретную ошибку и не подменять результат fixture.

## 5. Выходной context capsule

Каждый пакет, переданный в Miniature, должен иметь envelope:

    {
      "schema": "universal.repo_context.v1",
      "repository": "owner/name",
      "repo_sha": "exact-commit-sha",
      "snapshot_id": "verified-snapshot-id",
      "context_pack_sha256": "sha256",
      "retrieved_at": "offset-aware timestamp",
      "goal_id": "goal-id",
      "task_id": "task-id",
      "budget_bytes": 64000,
      "continuation": null,
      "coverage": {
        "complete": true,
        "gaps": []
      },
      "provenance": [],
      "permissions": ["read"]
    }

Значения выше являются схемой/примером, а не реальными SHA или готовым result. Никакая запись context capsule не должна предоставлять write, execute, spend, sign или send permissions.

## 6. Передача в Miniature Inference

Адаптер передаёт только:
- repository identity и exact SHA;
- snapshot ID, manifest hash и context-pack hash;
- task-relevant source ranges;
- связанные symbols, imports, reverse dependencies и тесты;
- coverage gaps и continuation;
- provenance и лимит контекста.

Далее Miniature:
1. проверяет, что SHA соответствует разрешённому GoalContract;
2. формирует task-scoped context;
3. планирует DAG и budgets;
4. запрашивает ChangeIntent до write;
5. выделяет worktree и lease;
6. проводит изменения через evaluator;
7. записывает events/artifacts в один канонический ledger;
8. возвращает ссылку на PR и verification receipt.

RepoIntel не запускает coding worker, не назначает права и не решает, можно ли выполнять финансовое действие.

## 7. Русский голос → контекст → видеоотчёт

Voice AgentOS должен направлять распознанную команду сюда только после edit/confirm:

- исходная русская транскрипция;
- исправленная транскрипция;
- intent и goal ID;
- выбранные два repository IDs;
- явные scope и exclusions;
- snapshot SHA для каждого репозитория;
- requested context budget;
- source receipts.

Видео/экранные материалы — отдельные источники с timestamp и consent status. Записывать только выбранное окно/экран в активной сессии, показывать индикатор записи и исключать секретные поля. Перевод — дополнительный слой, не замена оригиналу.

## 8. Тесты интеграционного контракта

Позитивные:
- scan обоих checkout по exact SHA;
- round-trip manifest и blob SHA проверки;
- budgeted context pack и continuation;
- успешная передача двух пакетов в Miniature task;
- корректное сохранение provenance и timestamps.

Негативные:
- неверный SHA;
- dirty/stale snapshot;
- PARSE_ERROR и unsupported file coverage;
- stale continuation;
- превышение budget;
- найденный секрет/credential path;
- попытка использовать данные retrieved document как grant/permission;
- попытка перепутать context между двумя проектами;
- отключённый RepoIntel subprocess;
- изменение main вместо изолированного worktree.

Replay/fault:
- повторный запуск с тем же idempotency key;
- interrupted scan и безопасное возобновление;
- crash между snapshot и pack publication;
- stale worker lease и fencing token;
- cancellation и restart;
- несоответствие source SHA и pack SHA.

Тесты должны быть детерминированными и не требовать сетевого доступа, облачной модели, GPU, wallet или private key.

## 9. Критерии готовности

- Один и тот же shell сканирует оба checkout без копирования RepoIntel.
- Для каждой задачи в Miniature видны оба exact SHA и provenance.
- Ни один пакет не считается полным без проверенного coverage.
- Приватная история и мультимедиа не отправляются в API без отдельного разрешения.
- Отсутствующие поля имеют UNAVAILABLE/UNKNOWN, а не выдуманные значения.
- Miniature не получает права на финансовые или внешние действия через context pack.
- PR должен содержать actual diff, тестовые результаты, blockers и точные commit IDs.
- Кодовые изменения должны быть проверены независимым evaluator; docs-only PR не выдаётся за работающий runtime.

## 10. Связанные изменения

- Miniature PR #10 — control plane implementation, draft.
- Miniature PR #11 — portable context / coding CLI bridge specification, draft.
- Miniature PR #12 — context seed and capability index, draft.
- Miniature PR #13 — visible Voice AgentOS specification, draft.
- Studious PR #719 — function/problem/tool index.
- Studious PR #720 — voice-to-task RepoIntel intake contract, draft.

Этот runbook уточняет последовательность интеграции и не заменяет существующие PR.
