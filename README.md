# Advertisement Service

REST API для объявлений купли-продажи на **FastAPI + PostgreSQL**, разворачивается через **Docker Compose**.

## Возможности

- создание объявления;
- получение объявления по id;
- частичное обновление объявления (PATCH — можно передать одно или несколько полей);
- удаление объявления;
- поиск по списку с фильтрами: `title`, `author`, `price__gte` (цена от), `price__lte` (цена до).

## Запуск

Из корня проекта выполните:

```
docker compose up --build
```

Сервер запустится на `http://localhost:8000`, интерактивная документация (Swagger) — по адресу:

```
http://localhost:8000/docs
```

## Поля объявления

| Поле | Тип | Описание |
|---|---|---|
| `id` | int | присваивается автоматически |
| `title` | string | заголовок объявления |
| `description` | string | описание |
| `price` | number | цена |
| `author` | string | автор объявления |
| `created_at` | datetime | проставляется автоматически |

## Эндпоинты

| Метод | Путь | Назначение | Код успеха |
|---|---|---|---|
| POST | `/advertisement` | создание объявления | 201 |
| GET | `/advertisement/{ad_id}` | получение по id | 200 |
| GET | `/advertisement?title=...&author=...&price__gte=...&price__lte=...` | поиск с фильтрами (все параметры необязательные) | 200 |
| PATCH | `/advertisement/{ad_id}` | частичное обновление | 200 |
| DELETE | `/advertisement/{ad_id}` | удаление | 204 |

Ошибки: `404` — объявление не найдено, `422` — некорректное тело запроса (валидация Pydantic).

## Примеры запросов (curl)

Создание объявления:

```
curl -X POST http://localhost:8000/advertisement \
  -H "Content-Type: application/json" \
  -d '{"title": "Велосипед", "description": "Почти новый", "price": 15000, "author": "Ivan"}'
```

Получение по id:

```
curl http://localhost:8000/advertisement/1
```

Поиск с фильтрами:

```
curl "http://localhost:8000/advertisement?title=Велосипед&price__gte=10000&price__lte=20000"
```

Обновление цены (остальные поля не изменятся):

```
curl -X PATCH http://localhost:8000/advertisement/1 \
  -H "Content-Type: application/json" \
  -d '{"price": 12000}'
```

Удаление:

```
curl -X DELETE http://localhost:8000/advertisement/1
```

> В PowerShell перед curl-командами с фигурными скобками и кавычками добавляйте `curl.exe`, чтобы shell не путал `curl` со своим встроенным псевдонимом. В Git Bash команды выполняются как есть.

## Технологии

- Python 3, FastAPI, Pydantic
- PostgreSQL
- SQLAlchemy
- Docker / Docker Compose
