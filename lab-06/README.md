# Лабораторная работа №6. Вариант 24: Мини-логгер с уровнями (DEBUG/INFO/ERROR)

**Студент:** Пышко Д. А., ИСиТ-241

## Постановка задачи
Модуль фильтрации сообщений по уровню. Тесты. CI; CD — выкладка примера логов как артефакта после успешного теста.

## Запуск
~~~bash
python -m pip install -r requirements.txt
python -m pytest -q
python main.py
~~~
Порог DEBUG пропускает все сообщения, INFO — INFO и ERROR, ERROR — только ERROR. Неизвестный уровень вызывает ValueError. Демонстрация создаёт logs/example.log без DEBUG.

## CI/CD
Workflow в корневом .github/workflows/ci.yml запускается на push и pull_request. Job test проверяет фильтрацию, ошибки и запись файла. Job publish зависит от test и работает на push в main: создаёт пример логов и выгружает его артефактом example-logs. Успех — обе стадии зелёные и архив содержит лог с INFO/ERROR без DEBUG. Локально 5 тестов прошли.
