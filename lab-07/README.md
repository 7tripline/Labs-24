# Лабораторная работа №7. Вариант 24: Сервис коротких ссылок

**Студент:** Пышко Д. А., ИСиТ-241

## Постановка задачи
API сокращения URL + Redis. Compose: api и хранилище. Создание ссылки, редирект/получение оригинала, счётчик переходов. .env.example с базовым URL.

## Архитектура
FastAPI слушает порт 8000, Redis хранит link:<code> и clicks:<code>. Атомарный SET NX предотвращает перезапись кода, INCR увеличивает счётчик. Redis доступен только во внутренней сети shortnet. Именованный том redis-data и AOF сохраняют данные после обычного down. Healthcheck Redis проверяет PING, API проверяет хранилище; depends_on ждёт готовности Redis. Dockerfile собирает собственный образ API с непривилегированным пользователем.

## Запуск (Docker Compose v2)
~~~bash
docker compose up --build -d
docker compose ps
~~~
Открыть http://localhost:8000/docs и http://localhost:8000/health. POST /links с телом {"url":"https://example.com"}, скопировать code. GET /links/{code} показывает оригинал и clicks=0. GET /r/{code} возвращает 302 и увеличивает счётчик. Неизвестный код — 404, URL без HTTP(S) — 400. Проверить сохранность после docker compose down и повторного up -d. down -v удаляет данные.

## Тесты
~~~bash
python -m pip install -r requirements-dev.txt
python -m pytest -q
~~~
3 API-теста с имитацией Redis прошли локально. Docker/Redis в среде подготовки недоступны. Интеграционный тест tests/smoke_compose.py проверяет API с настоящим Redis и сохранение данных после перезапуска.
