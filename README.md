![Telegram-помощник](docs/cover.svg)

# Telegram-помощник

Задачи и напоминания на русском языке, поиск по заметкам и краткие выжимки из текстов.

[Исходный код](app/main.py) · [Скачать ZIP](https://github.com/nikita8334750/telegram-task-assistant/archive/refs/heads/main.zip) · [Каталог проектов](https://github.com/nikita8334750/project-lab)

[![CI](https://github.com/nikita8334750/telegram-task-assistant/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/nikita8334750/telegram-task-assistant/actions/workflows/ci.yml) · [MIT](LICENSE) · [Релизы](https://github.com/nikita8334750/telegram-task-assistant/releases)

## Как это работает

```mermaid
flowchart LR
    A["Сообщение"] --> B["распознавание даты"] --> C["очередь Redis"] --> D["уведомление"]
```

Отправьте «напомни завтра в 10 позвонить маме», затем запросите список задач командой `/list`.

## Пример диалога

> Напомни завтра в 10 позвонить маме

Бот разбирает фразу локально, извлекает время и текст задачи. Команда `/list` показывает задачи, а `/plan` — план на день. Для обработки текста используются правила и TextRank. Ключ языковой модели не требуется.

## Подготовка окружения

1. Создайте бота через [BotFather](https://t.me/BotFather) и скопируйте [.env.example](.env.example) в локальный файл `.env`.
2. Укажите `BOT_TOKEN`, `WEBHOOK_URL` и `WEBHOOK_SECRET`. Для вебхука нужен доступный Telegram адрес HTTPS. Проверьте параметры PostgreSQL и Redis в [Compose](docker-compose.yml).
3. В каталоге проекта запустите сервисы и примените миграции.

```bash
docker compose up -d postgres redis
docker compose run --rm -v "./alembic:/app/alembic:ro" -v "./alembic.ini:/app/alembic.ini:ro" app alembic upgrade head
docker compose up --build
```

Файлы миграций подключаются к контейнеру отдельно. Укажите базовый HTTPS-адрес без пути. Бот регистрирует `/webhook` и проверяет секрет в заголовке Telegram. Для `WEBHOOK_SECRET` используйте случайную строку из букв латиницы, цифр, дефисов и подчёркиваний.

После запуска отправьте боту `/start`. Настройки Compose предназначены для разработки. Для внешнего размещения замените демонстрационные пароли и закройте доступ извне к портам баз данных.

## Устройство проекта

| Модуль | Назначение |
| --- | --- |
| [Обработчики](app/bot/handlers.py) | Команды и сообщения Telegram |
| [Разбор текста](app/services/nlu) | Определение намерения и параметров задачи |
| [Планировщик](app/services/scheduler) | Очередь напоминаний и отправка сообщений |
| [Тесты](app/tests) | Проверка разбора пользовательских запросов |

Внешние интеграции с почтой и календарём пока представлены заглушками.
