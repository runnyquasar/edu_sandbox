# EdTech — Мастер-репозиторий преподавателя

Семинар по автодокументированию API и интеграционному тестированию.

## Структура

```
├── skeleton/               # Каркас стенда для коллег-преподавателей
│   ├── compose.yaml        # Docker Compose: 4 stub-сервиса + runner
│   ├── services/           # Stub'ы A, B, C, D (healthz + openapi, методы = 501)
│   ├── clients/            # HTTP-клиенты команд A→B, B→C, C→D, D→A(оркестратор)
│   ├── contracts/          # Карта стыков и соглашения
│   ├── fixtures/           # Тестовые данные
│   ├── scripts/            # preflight, export-openapi, e2e
│   ├── runner/             # CLI-контейнер
│   └── artifacts/          # Трассы и OpenAPI-экспорт
├── variant-distributor/    # Сервис раздачи вариантов студентам
│   ├── main.py             # FastAPI + HTML: кнопка → случайный вариант
│   └── requirements.txt
└── solutions/              # Эталонные решения (для преподавателя)
```

## Сервис раздачи вариантов

```bash
cd variant-distributor
pip install -r requirements.txt
python main.py
# http://localhost:8000
```

Студент нажимает кнопку → получает ссылку на свой variant-репо.
Cookie запоминает вариант — повторный заход показывает ту же ссылку.
Распределение равномерное: отдаётся вариант с минимальным количеством выдач.

## Вариантные репозитории (для студентов)

| Вариант | Репозиторий |
|---------|------------|
| A — Каталог | https://github.com/runnyquasar/edu-variant-a |
| B — Допуск | https://github.com/runnyquasar/edu-variant-b |
| C — Заявки | https://github.com/runnyquasar/edu-variant-c |
| D — Подтверждения | https://github.com/runnyquasar/edu-variant-d |

## Быстрый стпуск стенда (skeleton)

```bash
cd skeleton
docker compose up --build -d
docker compose run --rm runner preflight
docker compose run --rm runner e2e --case happy
docker compose run --rm runner e2e --case denied
docker compose down -v
```

## Ссылки на варианты

- Вариант A: https://github.com/runnyquasar/edu-variant-a
- Вариант B: https://github.com/runnyquasar/edu-variant-b
- Вариант C: https://github.com/runnyquasar/edu-variant-c
- Вариант D: https://github.com/runnyquasar/edu-variant-d
