# ventry-engineering-architecture — карта репозитория

Реестры, зависимости и публичная панель архитектуры Ventry Engineering. Карта охватывает основные точки входа ветки `main`.

## Где искать по задаче

| Задача | С чего начать |
|---|---|
| Текущее состояние интеграций | [STATUS.md](docs/STATUS.md) → [integration-evidence.json](registry/integration-evidence.json) → [engines.yaml](registry/engines.yaml) |
| Схемы и валидация реестра | [schemas/](schemas) → [validate_registry.py](scripts/validate_registry.py) → [test_registry.py](tests/test_registry.py) |
| Панель и данные GitHub | [github_sync.py](scripts/github_sync.py) → [generate_dashboard.py](scripts/generate_dashboard.py) → [browser_dashboard.py](tests/browser_dashboard.py) |

## Дерево ключевых файлов

- [.github/workflows/](.github/workflows)
- [docs/STATUS.md](docs/STATUS.md)
- [README.md](README.md)
- [registry/](registry)
  - [engines.yaml](registry/engines.yaml)
  - [integration-evidence.json](registry/integration-evidence.json)
- [schemas/](schemas)
- [scripts/](scripts)
  - [generate_dashboard.py](scripts/generate_dashboard.py)
  - [github_sync.py](scripts/github_sync.py)
  - [validate_registry.py](scripts/validate_registry.py)
- [tests/](tests)
  - [browser_dashboard.py](tests/browser_dashboard.py)
  - [test_registry.py](tests/test_registry.py)

## Как продолжить работу

Чтобы посмотреть остальные отслеживаемые файлы выбранной части проекта, выполните из корня:

```sh
git ls-files -- docs
```

Структура сверена с коммитом `49747450ac8a`. Чтобы найти добавленные, перенесённые и удалённые файлы после этой ревизии:

```sh
git diff --name-status --diff-filter=ADR -M 49747450ac8a HEAD
```

При переносе указанного файла или появлении нового основного модуля обновите его маршрут в карте вместе с изменением.
