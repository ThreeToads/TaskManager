# Task Manager API

Проект **Task Manager API** реализован на **FastAPI** и предоставляет CRUD операции для управления задачами. Каждая
задача имеет `uuid`, `title`, `description` и `status` (`created`, `in_progress`, `completed`).

## Функциональность

- Создание задачи
- Получение списка задач
- Обновление задачи
- Удаление задачи

## Технологии

- Python 3.11
- FastAPI
- SQLAlchemy
- PostgreSQL
- Docker и Docker Compose
- Pytest для тестирования

## Клонирование проекта

```bash
git clone https://github.com/ThreeToads/TaskManager/
```

## Создание .env

Создайте .env по примеру .env.example

## Запуск Docker контейнеров

```bash
docker-compose up --build
```

## Проверка работоспособности в SwaggerUI

```http://127.0.0.1:8000/docs/```

## Запуск тестов
```bash
docker-compose exec web pytest -v
```
