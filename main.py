from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
import random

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
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }

        :root {
            --bg: #fafafa;
            --surface: #ffffff;
            --text: #0f172a;
            --text-secondary: #64748b;
            --accent: #6366f1;
            --accent-hover: #4f46e5;
            --accent-light: #e0e7ff;
            --border: #e2e8f0;
            --success: #10b981;
            --radius: 16px;
        }

        body {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            background: var(--bg);
            color: var(--text);
            padding: 1rem;
        }

        .card {
            width: 100%;
            max-width: 420px;
            background: var(--surface);
            border-radius: var(--radius);
            border: 1px solid var(--border);
            padding: 2.5rem 2rem;
            text-align: center;
            box-shadow: 0 1px 3px rgba(0,0,0,0.04), 0 4px 24px rgba(0,0,0,0.06);
        }

        .icon {
            width: 56px;
            height: 56px;
            margin: 0 auto 1.5rem;
            background: var(--accent-light);
            border-radius: 14px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.6rem;
        }

        .icon.done {
            background: #d1fae5;
        }

        h1 {
            font-size: 1.35rem;
            font-weight: 700;
            margin-bottom: 0.5rem;
            letter-spacing: -0.02em;
        }

        .subtitle {
            color: var(--text-secondary);
            font-size: 0.9rem;
            line-height: 1.5;
            margin-bottom: 2rem;
        }

        .btn {
            display: inline-flex;
            align-items: center;
            justify-content: center;
            gap: 0.5rem;
            width: 100%;
            padding: 0.875rem 1.5rem;
            font-size: 0.95rem;
            font-weight: 600;
            font-family: inherit;
            color: #fff;
            background: var(--accent);
            border: none;
            border-radius: 12px;
            cursor: pointer;
            transition: all 0.15s ease;
        }

        .btn:hover:not(:disabled) { background: var(--accent-hover); transform: translateY(-1px); }
        .btn:active:not(:disabled) { transform: translateY(0); }
        .btn:disabled { opacity: 0.5; cursor: default; }

        .spinner {
            display: none;
            width: 18px;
            height: 18px;
            border: 2px solid rgba(255,255,255,0.3);
            border-top-color: #fff;
            border-radius: 50%;
            animation: spin 0.6s linear infinite;
        }

        @keyframes spin { to { transform: rotate(360deg); } }

        .result {
            margin-top: 1.5rem;
            padding: 1.25rem;
            background: var(--bg);
            border-radius: 12px;
            border: 1px solid var(--border);
            display: none;
        }

        .result.visible { display: block; animation: fadeUp 0.3s ease; }

        @keyframes fadeUp {
            from { opacity: 0; transform: translateY(8px); }
            to { opacity: 1; transform: translateY(0); }
        }

        .result-label {
            font-size: 0.8rem;
            color: var(--text-secondary);
            text-transform: uppercase;
            letter-spacing: 0.05em;
            margin-bottom: 0.5rem;
        }

        .result-title {
            font-size: 1.1rem;
            font-weight: 600;
            margin-bottom: 1rem;
        }

        .result-link {
            display: inline-flex;
            align-items: center;
            gap: 0.4rem;
            padding: 0.6rem 1.2rem;
            background: var(--accent);
            color: #fff;
            text-decoration: none;
            font-size: 0.875rem;
            font-weight: 500;
            border-radius: 8px;
            transition: background 0.15s;
        }

        .result-link:hover { background: var(--accent-hover); }

        .done-message {
            margin-top: 1.5rem;
            padding: 1.25rem;
            background: #d1fae5;
            border-radius: 12px;
            border: 1px solid #a7f3d0;
            display: none;
        }

        .done-message.visible { display: block; animation: fadeUp 0.3s ease; }

        .done-message p {
            color: #065f46;
            font-weight: 600;
            font-size: 0.95rem;
            margin-bottom: 0.75rem;
        }

        .done-message .result-link {
            background: var(--success);
        }

        .done-message .result-link:hover {
            background: #059669;
        }

        .footer {
            margin-top: 2rem;
            font-size: 0.75rem;
            color: var(--text-secondary);
        }

        .hidden { display: none !important; }
    </style>
</head>
<body>
    <div class="card">
        <div class="icon" id="icon">📝</div>
        <h1>Варианты заданий</h1>
        <p class="subtitle" id="subtitle">Нажмите кнопку, чтобы получить свой вариант задания.</p>

        <div id="state-new">
            <button class="btn" id="getBtn" onclick="getVariant()">
                <span class="spinner" id="spinner"></span>
                <span id="btnText">Получить вариант</span>
            </button>
        </div>

        <div class="done-message" id="doneMessage">
            <p>Ваш вариант уже был выдан</p>
            <div class="result-title" id="doneTitle" style="margin-bottom: 1rem;"></div>
            <a class="result-link" id="doneLink" href="#" target="_blank" rel="noopener">
                Открыть задание
                <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline d="15 3h6v6"/><line d="10 14L21 3"/></svg>
            </a>
        </div>

        <div class="result" id="result">
            <div class="result-label">Ваш вариант</div>
            <div class="result-title" id="resultTitle"></div>
            <a class="result-link" id="resultLink" href="#" target="_blank" rel="noopener">
                Открыть задание
                <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline d="15 3h6v6"/><line d="10 14L21 3"/></svg>
            </a>
        </div>

        <div class="footer" id="footer">Вариант выдаётся один раз и закрепляется за вами</div>
    </div>
    <script>
        async function getVariant() {
            const btn = document.getElementById('getBtn');
            const spinner = document.getElementById('spinner');
            const btnText = document.getElementById('btnText');
            const result = document.getElementById('result');
            const resultTitle = document.getElementById('resultTitle');
            const resultLink = document.getElementById('resultLink');

            btn.disabled = true;
            spinner.style.display = 'block';
            btnText.textContent = 'Получаю...';

            try {
                const resp = await fetch('/get-variant', { method: 'POST' });
                const data = await resp.json();

                resultTitle.textContent = data.title;
                resultLink.href = data.url;
                result.classList.add('visible');
                document.getElementById('state-new').classList.add('hidden');
            } catch (e) {
                alert('Ошибка соединения. Попробуйте ещё раз.');
                btn.disabled = false;
                spinner.style.display = 'none';
                btnText.textContent = 'Получить вариант';
            }
        }

        async function checkExisting() {
            try {
                const resp = await fetch('/get-variant', { method: 'POST' });
                const data = await resp.json();

                if (data.repeat) {
                    document.getElementById('icon').classList.add('done');
                    document.getElementById('icon').textContent = '\u2705';
                    document.getElementById('subtitle').textContent = '';
                    document.getElementById('state-new').classList.add('hidden');
                    const doneMsg = document.getElementById('doneMessage');
                    document.getElementById('doneTitle').textContent = data.title;
                    document.getElementById('doneLink').href = data.url;
                    doneMsg.classList.add('visible');
                }
            } catch (e) {}
        }

        checkExisting();
    </script>
</body>
</html>
"""


@app.get("/", response_class=HTMLResponse)
async def index():
    return HTML_PAGE


@app.post("/get-variant")
async def get_variant(request: Request):
    already = request.cookies.get("variant_id")
    if already:
        variant = next(v for v in VARIANTS if v["id"] == int(already))
        return {"title": variant["title"], "url": variant["url"], "repeat": True}

    min_count = min(distribution.values())
    candidates = [vid for vid, cnt in distribution.items() if cnt == min_count]
    chosen = random.choice(candidates)
    distribution[chosen] += 1

    variant = next(v for v in VARIANTS if v["id"] == chosen)

    response = JSONResponse({"title": variant["title"], "url": variant["url"], "repeat": False})
    response.set_cookie("variant_id", str(chosen), max_age=COOKIE_MAX_AGE, httponly=True)
    return response


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000)
