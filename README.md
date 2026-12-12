# Сервис распределения вариантов заданий

Простой сервис для честной раздачи вариантов заданий студентам.

## Как это работает

1. Отправляешь ссылку студентам в чат
2. Каждый студент нажимает "Получить вариант"
3. Сервер отдаёт вариант, который был выдан меньше всего раз (равномерное распределение)
4. Cookie защищает от повторного получения

## Локальный запуск

```bash
cd variant-distributor
pip install -r requirements.txt
python main.py
```

Открой http://localhost:8000

## Деплой на Render.com (бесплатно)

### 1. Создай репозиторий на GitHub

```bash
cd variant-distributor
git init
git add .
git commit -m "initial commit"
git branch -M main
git remote add origin https://github.com/USERNAME/variant-distributor.git
git push -u origin main
```

### 2. Подключи к Render

1. Зайди на https://render.com
2. Войди через GitHub
3. Нажми **New +** → **Web Service**
4. Выбери репозиторий `variant-distributor`
5. Настройки:
   - **Name**: `variant-distributor` (или любое)
   - **Region**: Frankfurt (ближе к России)
   - **Branch**: `main`
   - **Root Directory**: оставь пустым
   - **Runtime**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`
   - **Plan**: **Free**
6. Нажми **Create Web Service**

Через 2-3 минуты сервис будет доступен по адресу вида:
```
https://variant-distributor-xxxx.onrender.com
```

### 3. Настрой варианты

Открой `main.py`, найди секцию `VARIANTS` и впиши свои ссылки:

```python
VARIANTS = [
    {"id": 1, "title": "Вариант 1", "url": "https://твоя-ссылка-1"},
    {"id": 2, "title": "Вариант 2", "url": "https://твоя-ссылка-2"},
    {"id": 3, "title": "Вариант 3", "url": "https://твоя-ссылка-3"},
    {"id": 4, "title": "Вариант 4", "url": "https://твоя-ссылка-4"},
]
```

Закоммить и запушь — Render автоматически пересоберёт сервис.

## Важные нюансы

- **Счётчик сбрасывается при рестарте** — на free-плане Render засыпает через 15 мин без трафика. Для семинара это не проблема: студенты кликают активно, сервер не спит.
- **Cookie на 24 часа** — студент не получит второй вариант, пока не очистит cookies или не пройдёт день.
- **Студенты видят только свой вариант** — список всех вариантов скрыт.
