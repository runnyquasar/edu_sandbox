# Контракт общего сценария

## Направление вызовов

```
D → A → B → C → D
```

## Эндпоинты

| Сервис | Метод | Путь | Порт |
|--------|-------|------|------|
| A (catalog) | GET | `/courses/{courseCode}/intake` | 8081 |
| B (eligibility) | POST | `/eligibility-checks` | 8082 |
| C (applications) | POST | `/applications` | 8083 |
| D (confirmations) | POST | `/confirmations` | 8084 |

## Передача данных

| Шаг | Откуда → Куда | Передаваемые поля |
|-----|--------------|-------------------|
| 1 | D → A | `courseCode` (вход) |
| 2 | A → B | `courseId`, `cohortId` (из A) + `learnerId` (вход) |
| 3 | B → C | `learnerId`, `courseId`, `cohortId` + `decision`, `eligibilityId` (из B) |
| 4 | C → D | `applicationId`, `applicationStatus` (из C) |

## Соглашения

- `X-Trace-Id` — общий ID трассы, передаётся во всех вызовах
- Таймаут HTTP: 3 секунды
- При DENIED на шаге B цепочка останавливается, C и D не вызываются
- Все сервисы: `GET /healthz`, `GET /openapi.json`

## Фиксированные входы

| Профиль | courseCode | learnerId |
|---------|-----------|-----------|
| happy | SYS-API | learner-001 |
| happy2 | SYS-API | learner-003 |
| denied | SYS-API | learner-002 |

## Сетевое взаимодействие

Каждый сервис работает на своём компьютере. Для вызова реального сервиса соседа:

1. **Пробрось свой сервис** через ngrok: `ngrok http <порт>`
2. **Отправь свой URL** команде, которая вызывает тебя
3. **Получи URL соседа** и передай его клиенту через переменную окружения:
   ```bash
   NEIGHBOR_URL=https://xxx.ngrok-free.app python clients/team-X/client.py
   ```

Для полного прогона (вариант D) передай все 4 URL:
```bash
CATALOG_URL=... ELIGIBILITY_URL=... APPLICATIONS_URL=... CONFIRMATIONS_URL=... python run_scenario.py --case happy
```
