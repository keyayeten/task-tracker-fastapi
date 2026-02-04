# Task Management REST API

REST API для управления задачами и комментариями, построенный на FastAPI с использованием асинхронного PostgreSQL (SQLAlchemy 2.0).

## 🚀 Функциональность

### Сущности
- **User** - пользователи системы
- **Task** - задачи с статусами и назначениями
- **Comment** - комментарии к задачам

### API Эндпоинты

#### Пользователи
- `POST /api/v1/users` - создать пользователя
- `GET /api/v1/users/{id}` - получить информацию о пользователе

#### Задачи
- `POST /api/v1/tasks` - создать задачу
- `GET /api/v1/tasks/{id}` - получить информацию о задаче
- `GET /api/v1/tasks` - список задач с фильтрацией
- `PATCH /api/v1/tasks/{id}` - частичное обновление задачи
- `DELETE /api/v1/tasks/{id}` - удалить задачу

#### Комментарии
- `POST /api/v1/tasks/{id}/comments` - добавить комментарий к задаче
- `GET /api/v1/tasks/{id}/comments` - получить список комментариев задачи

### Фильтрация задач
При запросе списка задач (`GET /api/v1/tasks`) доступны следующие параметры:
- `status` - фильтр по статусу (new, in_progress, done)
- `author_id` - фильтр по автору задачи
- `assignee_id` - фильтр по исполнителю задачи
- `search` - поиск по заголовку задачи (регистронезависимый)

## 🛠 Технологии

- **Python 3.11+**
- **FastAPI** - веб-фреймворк
- **SQLAlchemy 2.0** - асинхронный ORM
- **PostgreSQL** - база данных
- **Alembic** - миграции базы данных
- **Pydantic** - валидация данных
- **Docker & Docker Compose** - контейнеризация

## 📁 Структура проекта
├── alembic/ # Миграции базы данных

├── app/

│ ├── api/ # API эндпоинты и роутеры

│ ├── core/ # Конфигурация, настройки

│ ├── domain/ # Бизнес-логика и модели домена

│ ├── infrastructure/ # Репозитории и модели БД

│ ├── schemas/ # Pydantic схемы (request/response)

│ ├── services/ # Бизнес-сервисы

│ └── utils/ # Вспомогательные утилиты

├── .env.docker # Переменные окружения для Docker

├── .env.local # Переменные окружения для локальной разработки

├── docker-compose.yml # Конфигурация Docker Compose

└── Dockerfile # Конфигурация Docker

## 🚀 Быстрый старт

### Запуск с Docker Compose (рекомендуется)

1. **Клонируйте репозиторий и перейдите в директорию проекта:**
```bash
git clone <repository-url>
cd <project-directory>
```

2. **Запустите приложение с помощью Docker Compose:**
```bash
docker-compose up --build
```

Приложение будет доступно по адресу: http://localhost:8000

3. **Документация API:**
* Swagger UI: http://localhost:8000/docs

* ReDoc: http://localhost:8000/redoc

### Локальная разработка (без Docker)

1. **Установите зависимости:**

```bash
pip install -r requirements.txt
```

2. **Настройте переменные окружения:
Создайте файл .env на основе .env.local:**

    ```bash
    cp .env.local .env
    # Отредактируйте .env при необходимости
    ```

3. **Запустите PostgreSQL:**

    Убедитесь, что PostgreSQL запущен на порту 5432.

4. **Примените миграции:**
    ```bash
    alembic upgrade head
    ```

5. **Запустите приложение:**
    ```bash
    uvicorn app.main:app --reload
    ```

### 🔧 Настройка

Основные переменные окружения (полный список в .env.docker и .env.local):

| Переменная | Описание | Пример |
|------------|----------|--------|
| `ENVIRONMENT` | Окружение (local/docker) | `docker` |
| `DEBUG` | Режим отладки | `True` |
| `POSTGRES_HOST` | Хост PostgreSQL | `db` (docker) или `localhost` (local) |
| `POSTGRES_PORT` | Порт PostgreSQL | `5432` |
| `POSTGRES_DB` | Имя базы данных | `fastapi_db` |
| `POSTGRES_USER` | Пользователь БД | `fastapi_user` |
| `POSTGRES_PASSWORD` | Пароль БД | `fastapi_password` |

### Миграции базы данных

При запуске через Docker Compose миграции применяются автоматически. Для ручного управления:

```bash
# Создание новой миграции
docker-compose exec app alembic revision --autogenerate -m "Описание изменений"

# Применение миграций
docker-compose exec app alembic upgrade head

# Откат миграции
docker-compose exec app alembic downgrade -1
```