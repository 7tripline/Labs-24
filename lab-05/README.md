# Лабораторная работа №5. Вариант 24: Список зависимостей учебного CLI-инструмента

**Студент:** Пышко Д. А., ИСиТ-241

## Постановка задачи
requirements.txt — манифест зависимостей. Ветка upgrade-libs поднимает версии; ветка add-devtools добавляет пакеты и попутно меняет те же строки. Разрешить конфликт.

## Мини-проект
CLI приветствует пользователя: python cli.py Danik. Зависимости: click (аргументы CLI), rich (вывод), pytest и ruff (разработка).
Установка из lab-05: python -m pip install -r requirements.txt.

## Ход работы
1. Создать локальный репозиторий: git init -b main, git add ., git commit -m "Создать CLI и базовые зависимости".
2. git switch -c upgrade-libs; обновить click и rich; git add requirements.txt; git commit -m "Обновить версии библиотек".
3. git switch main; git switch -c add-devtools; изменить click и добавить pytest/ruff; git add requirements.txt; git commit -m "Добавить инструменты разработки".
4. git switch main; git merge --no-ff upgrade-libs; git merge --no-ff add-devtools. При локальном прогоне возник реальный конфликт в requirements.txt (см. [вывод и маркеры](evidence/conflict.txt)).
5. Выбраны версии click 8.1.8 и rich 13.9.4 из upgrade-libs; добавлены pytest 8.3.5 и ruff 0.9.10 из add-devtools. Маркеры удалены; git add requirements.txt; git commit -m "Разрешить конфликт зависимостей".
6. Локальная синхронизация проверена через временный bare-репозиторий: git push --all origin, git pull --ff-only origin main. При публикации в общем репозитории сценарий воспроизведён через GitHub Git API: созданы ветки и merge-коммиты с двумя родителями; SHA отличаются от локальных.

## Удалённый репозиторий
https://github.com/7tripline/Labs-24

Ветки upgrade-libs и add-devtools доступны в GitHub; результат слияния в main. Чтобы получить копию и проверить граф:
~~~bash
git clone https://github.com/7tripline/Labs-24.git
cd Labs-24
git branch -a
git log --graph --all --oneline
git pull --ff-only origin main
~~~
Публичная публикация выполняется через Git API, не через локальный git push; локальные push/pull проверялись отдельно.
