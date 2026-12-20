# Индивидуальный отчёт по ПЗ 1–9

**Дисциплина:** Программная инженерия
**Проект:** Веб-приложение для планирования агродосуга «MeetMe»
**Студентка:** Хакус Юлия Алексеевна (группа Д-Э 25-24)
**Роль в проекте:** Fullstack-разработчик

---

## 1. Введение и назначение роли

Моя роль в проекте была в проектировании и описании алгоритмической логики бэкенда: механизмов сопоставления предпочтений участников и реализации функции случайного выбора («рулетка»).

## 2. Детальное описание выполненных работ

### 2.1. Проектирование логики сопоставления (Matching Logic)

Мной были специфицированы критические сценарии:

1. **UC-05 «Определение совпадения и результат»:** сканирование матриц оценок всех участников, поиск мест с 100% одобрением и вывод итогового результата (диаграмма: `UC-05_definition_of_a_match_Yulia.puml` / `UC-05_definition_of_a_match_Yulia.PNG`).
2. **UC-06 «Функция «рулетка»»:** алгоритм случайного выбора из подмножества наиболее подходящих мест при отсутствии единогласного совпадения.

### 2.2. Разработка UML-диаграмм

Для документации создана диаграмма последовательности, отражающая логику проверки совпадений на сервере.

## 3. Итог ПЗ 1–4

Разработанная алгоритмическая спецификация решает ключевую задачу проекта — автоматическое разрешение коллизий мнений в группе.

Основной объём подготовки интеграции, исходного набора тестов и CI/CD выполнен Юлией. Авторство исходных модулей ПЗ 5 сохранено. Личные действия на заключительном этапе подтверждены коммитами, отчётами и review; согласование упрощённого порядка ПЗ 6 с преподавателем отдельно не подтверждено.

## ПЗ 5–6. Совпадение и рулетка
Модуль modules/matching/matching.py, ветка feature/matching, исходный коммит [bdf903b](https://github.com/aminminmina/MeetMe/commit/bdf903b). UC-05, ФТ-09: find_match проверяет участников и оценки bool. Подготовительная ветка feature/yulia-pz6-matching, общий контроллер формирует матрицу голосов. choose_roulette реализует UC-06. Итог и статус комнаты сохраняются в памяти.
Юлия подготовила интеграцию трёх модулей, обработчики и разрешение конфликта TITLE ([717c6c4](https://github.com/aminminmina/MeetMe/commit/717c6c4)); PR [#2](https://github.com/aminminmina/MeetMe/pull/2). Запуски --demo и --demo-roulette дали match_found / completed и roulette / completed.

## ПЗ 7. Перекрёстное тестирование
Объект — комнаты Арины. TC-R01–07: создание, пустое имя, код, неизвестная комната, граница 6/7, ссылка, дубликат. Все Passed после исправления BUG-01; TC-R06 первоначально Failed. Общий прогон после исправления: 21 Passed, включая TC-E01. [Фактический журнал](../../tests/manual/results/yulia-final-check.txt).

## ПЗ 8. Автотесты и CI
Юлия подготовила test_rooms.py (TC-R01–07, unittest, pytest, параметризация, вместимость, регрессия), а также общий исходный набор и test_tc_e01_cross_module. PR [#6](https://github.com/aminminmina/MeetMe/pull/6), слияние [872376f](https://github.com/aminminmina/MeetMe/commit/872376f). Первоначальный локальный прогон на ПК Юлии — 27 passed in 0.24s. Демонстрационный отказ [3ffed59](https://github.com/aminminmina/MeetMe/commit/3ffed59), восстановление [08b464d](https://github.com/aminminmina/MeetMe/commit/08b464d). Уточнение результата повторной проверки Амины — [535905d](https://github.com/aminminmina/MeetMe/commit/535905d). Финальный локальный прогон 20.12.2026 на main [9ce425cdc1a099e3592a59c412db34e1dd63f9e8](https://github.com/aminminmina/MeetMe/commit/9ce425cdc1a099e3592a59c412db34e1dd63f9e8): 33 passed in 0.20s. [Smoke main](https://github.com/aminminmina/MeetMe/actions/runs/50660531530). Взаимные review поздних PR выполнили Арина и Амина.

## ПЗ 9. Контейнеризация
Юлия подготовила Dockerfile, Dockerfile.test, .dockerignore и workflow docker-delivery.yml; PR [#7](https://github.com/aminminmina/MeetMe/pull/7). Docker Desktop, Windows, Engine 29.10.2, Compose 5.8.1. Рабочий образ meetme:local: match_found / completed, exit 0; тестовый meetme-tests:local: 27 passed in 0.03s. Отказ --unknown: exit 2, диагностика через logs/inspect; повторный корректный запуск успешен.
Публикация GHCR после повторной попытки успешна. Тег sha-c2891b6b9a6a221f12e22fefe49277218fd3be31; digest sha256:f9c9569194a8894436b095e5b4203cb341902fe8d8a4e1ecddbd6c92d6b48472. Юлия скачала и запустила образ по digest, Амина повторила на своём ПК. PR [#8](https://github.com/aminminmina/MeetMe/pull/8): отказ [3c6c8e3](https://github.com/aminminmina/MeetMe/commit/3c6c8e3), восстановление [f25860d](https://github.com/aminminmina/MeetMe/commit/f25860d), закрыт без слияния. [Последняя доставка main](https://github.com/aminminmina/MeetMe/actions/runs/50660531474) успешна. Digest ранее проверенного образа не относится к более поздней версии.

Личные подтверждения, ссылки и результаты командных проверок: [docs/evidence.md](../evidence.md).
