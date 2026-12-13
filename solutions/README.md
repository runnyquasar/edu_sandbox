# Solutions — Полные реализации всех 4 сервисов

## Запуск

```bash
cd solutions
docker compose up --build -d
```

## Проверка

```bash
# Health check
curl http://localhost:8081/healthz
curl http://localhost:8082/healthz
curl http://localhost:8083/healthz
curl http://localhost:8084/healthz

# E2E прогон (через runner из skeleton)
cd ..
docker compose -f skeleton/compose.yaml run --rm runner e2e --case happy
docker compose -f skeleton/compose.yaml run --rm runner e2e --case denied
```

## Сервисы

| Сервис | Карточка | Метод |
|--------|----------|-------|
| catalog | A | GET /courses/{courseCode}/intake |
| eligibility | B | POST /eligibility-checks |
| applications | C | POST /applications |
| confirmations | D | POST /confirmations |
