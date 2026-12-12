from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
import random
import time

app = FastAPI()

# ============================================================
# НАСТРОЙКИ: впиши сюда свои 4 ссылки/текста для вариантов
# ============================================================
VARIANTS = [
    {
        "id": 1,
        "title": "Вариант 1",
        "url": "https://example.com/variant1",
    },
    {
        "id": 2,
        "title": "Вариант 2",
        "url": "https://example.com/variant2",
    },
    {
        "id": 3,
        "title": "Вариант 3",
        "url": "https://example.com/variant3",
    },
    {
        "id": 4,
        "title": "Вариант 4",
        "url": "https://example.com/variant4",
    },
]

# счётчик выдач (в памяти, сбрасывается при рестарте)
distribution = {v["id"]: 0 for v in VARIANTS}

# cookie живёт 24 часа
COOKIE_MAX_AGE = 86400

HTML_PAGE = """\
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Распределение вариантов</title>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            background: #f5f5f5;
            color: #1a1a1a;
        }
        .container {
            text-align: center;
            padding: 2rem;
            max-width: 480px;
        }
        h1 { margin-bottom: 1rem; font-size: 1.5rem; }
        p { margin-bottom: 1.5rem; color: #555; }
        button {
            background: #2563eb;
            color: white;
            border: none;
            padding: 1rem 2rem;
            font-size: 1.1rem;
            border-radius: 8px;
            cursor: pointer;
            transition: background 0.2s;
        }
        button:hover { background: #1d4ed8; }
        button:disabled { background: #94a3b8; cursor: not-allowed; }
        .result {
            margin-top: 1.5rem;
            padding: 1.5rem;
            background: white;
            border-radius: 8px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
            display: none;
        }
        .result.visible { display: block; }
        .result a {
            display: inline-block;
            margin-top: 1rem;
            color: #2563eb;
            text-decoration: none;
            font-weight: 600;
        }
        .result a:hover { text-decoration: underline; }
        .error { color: #dc2626; font-weight: 500; }
    </style>
</head>
<body>
    <div class="container">
        <h1>Распределение вариантов заданий</h1>
        <p>Нажмите кнопку, чтобы получить свой вариант задания.</p>
        <button id="getBtn" onclick="getVariant()">Получить вариант</button>
        <div class="result" id="result"></div>
    </div>
    <script>
        async function getVariant() {
            const btn = document.getElementById('getBtn');
            const result = document.getElementById('result');
            btn.disabled = true;
            btn.textContent = 'Загрузка...';
            try {
                const resp = await fetch('/get-variant', { method: 'POST' });
                const data = await resp.json();
                if (data.error) {
                    result.innerHTML = '<p class="error">' + data.error + '</p>';
                } else {
                    result.innerHTML =
                        '<p><strong>' + data.title + '</strong></p>' +
                        '<a href="' + data.url + '" target="_blank" rel="noopener">Открыть задание &rarr;</a>';
                }
                result.classList.add('visible');
                btn.textContent = 'Вариант получен';
            } catch (e) {
                result.innerHTML = '<p class="error">Ошибка соединения. Попробуйте ещё раз.</p>';
                result.classList.add('visible');
                btn.disabled = false;
                btn.textContent = 'Получить вариант';
            }
        }
    </script>
</body>
</html>
"""


@app.get("/", response_class=HTMLResponse)
async def index():
    return HTML_PAGE


@app.post("/get-variant")
async def get_variant(request: Request):
    # проверяем cookie — уже получал вариант
    if request.cookies.get("variant_given"):
        return JSONResponse({"error": "Вы уже получили свой вариант задания."})

    # выбираем вариант с минимальным количеством выдач
    min_count = min(distribution.values())
    candidates = [vid for vid, cnt in distribution.items() if cnt == min_count]
    chosen = random.choice(candidates)
    distribution[chosen] += 1

    variant = next(v for v in VARIANTS if v["id"] == chosen)

    response = JSONResponse({"title": variant["title"], "url": variant["url"]})
    response.set_cookie("variant_given", str(chosen), max_age=COOKIE_MAX_AGE, httponly=True)
    return response


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000)
