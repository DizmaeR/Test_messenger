
REST API для управления чатами и сообщениями.  
Построено на **FastAPI**, **async SQLAlchemy**, **PostgreSQL** и **Docker**.

---
## Требования системы

- **Python 3.10+**
- **PostgreSQL 12+**
- **Docker** и **Docker Compose** (для локальной разработки)

---

## Быстрый старт

### Запуск через Docker (рекомендуется)

```bash
# Сборка и запуск всех сервисов
docker-compose up --build

# Приложение будет доступно по адресу:
# http://localhost:8000
```

> База данных автоматически инициализируется, миграции применяются при старте.

### Локальная разработка (без Docker)

```bash
# 1. Активация виртуального окружения
python -m venv .venv
source .venv/bin/activate  # Linux/macOS

# 2. Установка зависимостей
pip install -r requirements.txt

# 3. Применение миграций
alembic upgrade head

# 4. Запуск сервера
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```
---

## Структура проекта

```
test_messenger/
├── 📁 src/                          # Исходный код приложения
│   ├── 📁 application/              # Слой приложения (DTO, схемы, enums)
│   │   ├── 📁 errors/               # HTTP исключения
│   │   ├── 📁 schemas/              # Pydantic модели
│   ├── 📁 core/                     # Ядро системы
│   │   └── 📄 config.py             # Конфигурация приложения
│   ├── 📁 infrastructure/           # Слой инфраструктуры
│   │   ├── 📁 postgres/             # PostgreSQL (модели, гейтвеи)
│   ├── 📁 services/                 # Бизнес-логика
│   │   ├── 📁 chat/                 # Работа с чатами
│   │   ├── 📁 message/              # Работа с сообщениями
│   ├── 📁 presentation/             # Слой представления
│   │   └── 📁 fastapi/              # FastAPI маршруты
│   └── 📄 main.py                   # Точка входа приложения
├── 📁 tests/                        # Тесты
├── 📁 alembic/                      # Миграции базы данных
├── 📁 docker/                       # Docker конфигурации
├── 📄 docker-compose.yml            # Docker Compose файл
├── 📄 requirements.txt              # Python зависимости
├── 📄 .env.example                  # Пример переменных окружения
├── 📄 alembic.ini                   # Конфигурация Alembic
└── 📄 README.md                     # Этот файл
```

---

## API Endpoints

| Метод | Путь | Описание |
|-------|------|----------|
| `POST` | `/chats/` | Создать новый чат |
| `GET`  | `/chats/{id}` | Получить чат и последние N сообщений (`?limit=20`) |
| `DELETE` | `/chats/{id}` | Удалить чат и все его сообщения |
| `POST` | `/messages/` | Создать новое сообщение |

### Примеры запросов

**Создать чат**
```bash
curl -X POST http://localhost:8000/chats/ \
  -H "Content-Type: application/json" \
  -d '{"title": "Мой чат"}'
```

**Создать сообщение**
```bash
curl -X POST http://localhost:8000/messages/ \
  -H "Content-Type: application/json" \
  -d '{"chat_id": 1, "text": "Привет!"}'
```

---

## Валидация и обработка ошибок

### Валидация входных данных
- Название чата: от 1 до 200 символов, не может быть пустым
- Текст сообщения: от 1 до 5000 символов, не может быть пустым

### Обработка ошибок
| Ситуация | HTTP-статус | Ответ |
|---------|-------------|-------|
| Невалидные данные | `422` | `{ "detail": [...] }` |
| Чат не найден | `404` | `{ "detail": "Chat not found" }` |
| Внутренняя ошибка | `500` | `{ "detail": "Internal Server Error" }` |

---

## Тестирование

```bash
# Запуск всех тестов
python -m pytest

# Запуск с покрытием кода
python -m pytest --cov=src

# Запуск с подробным выводом
python -m pytest -v
```

## База данных

### Схема
- **chats** — таблица чатов (`id`, `title`, `created_at`)
- **messages** — таблица сообщений (`id`, `chat_id`, `text`, `created_at`)
- Связь: `ON DELETE CASCADE` — сообщения удаляются при удалении чата

---

## Документация API

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
