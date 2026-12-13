# Контракт общего сценария

## Направление вызовов

```
D → A → B → C → D
```

## Эндпоинты

| Сервис | Метод | Путь | Описание |
|--------|-------|------|----------|
| A (catalog) | GET | `/courses/{courseCode}/intake` | Получить открытый набор курса |
| B (eligibility) | POST | `/eligibility-checks` | Проверить допуск learner |
| C (applications) | POST | `/applications` | Зарегистрировать заявку |
| D (confirmations) | POST | `/confirmations` | Подтвердить приём |

## Передача данных

| Шаг | Откуда → Куда | Передаваемые поля |
|-----|--------------|-------------------|
| 1 | D → A | `courseCode` (вход) |
| 2 | A → B | `courseId`, `cohortId` (из ответа A) + `learnerId` (вход) |
| 3 | B → C | `learnerId`, `courseId`, `cohortId` + `decision`, `eligibilityId` (из ответа B) |
| 4 | C → D | `applicationId`, `applicationStatus` (из ответа C) |

## Соглашения

- `X-Trace-Id` — общий ID трассы, передаётся во всех вызовах
- Таймаут HTTP: 10 секунд
- При DENIER на шаге B цепочка останавливается, C и D не вызываются
- Все сервисы: `GET /healthz`, `GET /openapi.json`

## Фиксированные входы

| Профиль | courseCode | learnerId |
|---------|-----------|-----------|
| happy | SYS-API | learner-001 |
| happy2 | SYS-API | learner-003 |
| denied | SYS-API | learner-002 |
