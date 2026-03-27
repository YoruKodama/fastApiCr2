# Контрольная работа №2 — FastAPI

## Установка зависимостей

```bash
pip install -r requirements.txt
```

## Запуск заданий

Каждое задание запускается из соответствующей папки:

```bash
# Задание 3.1
uvicorn task_31.app:app --reload --port 8001

# Задание 3.2
uvicorn task_32.app:app --reload --port 8002

# Задание 5.1
uvicorn task_51.app:app --reload --port 8003

# Задание 5.2
uvicorn task_52.app:app --reload --port 8004

# Задание 5.3
uvicorn task_53.app:app --reload --port 8005

# Задание 5.4
uvicorn task_54.app:app --reload --port 8006

# Задание 5.5
uvicorn task_55.app:app --reload --port 8007
```

Документация Swagger доступна по адресу: `http://127.0.0.1:<port>/docs`

---

## Задание 3.1 — POST /create_user

```bash
curl -X POST http://127.0.0.1:8001/create_user \
  -H "Content-Type: application/json" \
  -d '{"name":"Alice","email":"alice@example.com","age":30,"is_subscribed":true}'
```

## Задание 3.2 — Products

```bash
# Get product by ID
curl http://127.0.0.1:8002/product/123

# Search products
curl "http://127.0.0.1:8002/products/search?keyword=phone&category=Electronics&limit=5"
```

## Задание 5.1 — Cookie Auth

```bash
# Login
curl -c cookies.txt -X POST http://127.0.0.1:8003/login \
  -H "Content-Type: application/json" \
  -d '{"username":"user123","password":"password123"}'

# Get user (with cookie)
curl -b cookies.txt http://127.0.0.1:8003/user
```

## Задание 5.2 — Signed Cookie Auth

```bash
curl -c cookies.txt -X POST http://127.0.0.1:8004/login \
  -H "Content-Type: application/json" \
  -d '{"username":"user123","password":"password123"}'

curl -b cookies.txt http://127.0.0.1:8004/profile
```

## Задание 5.3 — Dynamic Session Lifetime

```bash
curl -c cookies.txt -X POST http://127.0.0.1:8005/login \
  -H "Content-Type: application/json" \
  -d '{"username":"user123","password":"password123"}'

curl -b cookies.txt http://127.0.0.1:8005/profile
```

Логика продления сессии:
- Прошло < 3 мин → кука НЕ обновляется
- Прошло 3–5 мин → кука обновляется (новые 5 мин)
- Прошло > 5 мин → 401 Session expired

## Задание 5.4 — Request Headers

```bash
curl http://127.0.0.1:8006/headers \
  -H "User-Agent: Mozilla/5.0" \
  -H "Accept-Language: en-US,en;q=0.9"
```

## Задание 5.5 — CommonHeaders Model

```bash
curl http://127.0.0.1:8007/headers \
  -H "User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64)" \
  -H "Accept-Language: en-US,en;q=0.9,es;q=0.8"

curl http://127.0.0.1:8007/info \
  -H "User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64)" \
  -H "Accept-Language: en-US,en;q=0.9,es;q=0.8"
```
