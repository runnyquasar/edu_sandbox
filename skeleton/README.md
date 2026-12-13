# EdTech — Учебный стенд API

Семинар по автодокументированию API и интеграционному тестированию.

## Результат подготовки

- URL репозитория: https://github.com/runnyquasar/edu_sandbox
- Четыре каркаса сервисов с healthz и экспортом OpenAPI
- Docker Compose для запуска всего стека
- HTTP-клиенты команд и общий сценарий (оркестратор)
- Фикстуры и контракты стыков

## Требования к окружению

- Docker >= 24
- Docker Compose >= 2.20
- Python 3.12+ (для локальной разработки)

## Структура

```
├── compose.yaml              # Docker Compose: 4 сервиса + runner
├── .env.example              # Переменные окружения
├── services/
│   ├── catalog/              # Сервис A — Каталог
│   ├── eligibility/          # Сервис B — Проверка допуска
│   ├── applications/         # Сервис C — Регистрация заявки
│   └── confirmations/        # Сервис D — Подтверждение приёма
├── clients/
│   ├── team-a/               # Клиент A → B
│   ├── team-b/               # Клиент B → C
│   ├── team-c/               # Клиент C → D
│   └── team-d/               # Оркестратор D → A → B → C → D
├── contracts/                # Карта стыков и соглашения
├── fixtures/                 # Тестовые данные
├── scripts/                  # preflight, export-openapi, e2e
├── runner/                   # Контейнер для CLI-команд
├── artifacts/
│   ├── openapi/              # Экспортированные OpenAPI-спецификации
│   └── runs/                 # Трассы прогонов
└── tests/                    # Тесты
```

## Команды запуска

| Команда | Эффект |
|---------|--------|
| `docker compose up --build -d` | Собрать и поднять 4 API |
| `docker compose run --rm runner preflight` | Проверить доступность API |
| `docker compose run --rm runner export-openapi` | Сохранить OpenAPI в artifacts/openapi/ |
| `docker compose run --rm runner e2e --case happy` | Позитивный прогон |
| `docker compose run --rm runner e2e --case denied` | Прогон с отказом на B |
| `docker compose down -v` | Сбросить состояние стенда |

## Порты и адреса

| Сервис | Docker DNS | Host порт |
|--------|-----------|-----------|
| catalog | `http://catalog:8080` | 8081 |
| eligibility | `http://eligibility:8080` | 8082 |
| applications | `http://applications:8080` | 8083 |
| confirmations | `http://confirmations:8080` | 8084 |

Внутри Docker Compose сервисы доступны по DNS-именам. С хоста — через `localhost:<порт>`.

## Чистый клон

```bash
git clone https://github.com/runnyquasar/edu_sandbox.git
cd edu_sandbox
cp .env.example .env
docker compose up --build -d

# Проверка
docker compose run --rm runner preflight
```

## Диагностика

```bash
# Проверить health всех сервисов
curl http://localhost:8081/healthz
curl http://localhost:8082/healthz
curl http://localhost:8083/healthz
curl http://localhost:8084/healthz

# Посмотреть логи
docker compose logs catalog
docker compose logs eligibility

# Сбросить и пересобрать
docker compose down -v && docker compose up --build -d
```

## Фиксированные входы

| Профиль | courseCode | learnerId | Ожидание |
|---------|-----------|-----------|----------|
| happy | SYS-API | learner-001 | 4 вызова, CONFIRMED |
| happy2 | SYS-API | learner-003 | 4 вызова, CONFIRMED |
| denied | SYS-API | learner-002 | Остановка после B |

## Ветвление

| Ветка | Назначение |
|-------|-----------|
| main | Каркас и общие файлы |
| team/a | Реализация команды A |
| team/b | Реализация команды B |
| team/c | Реализация команды C |
| team/d | Реализация команды D |
| integration | Слияние перед прогоном |

## Лицензия

Учебный проект. Не для продакшена.
