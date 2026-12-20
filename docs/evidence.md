# Подтверждения выполнения практических работ №1–9

Проект: MeetMe — приложение для совместного выбора досуга с учётом тематики АПК и агротуризма. Версия приложения, на которой Юлия запустила 33 теста: [9ce425cdc1a099e3592a59c412db34e1dd63f9e8](https://github.com/aminminmina/MeetMe/commit/9ce425cdc1a099e3592a59c412db34e1dd63f9e8), дата 20.12.2026. После PR [#12](https://github.com/aminminmina/MeetMe/pull/12) итоговая документация объединена с main ([8380946](https://github.com/aminminmina/MeetMe/commit/8380946)); Smoke main и Docker delivery прошли успешно.

## ПЗ 1–5

- Уточнена концепция проекта с учётом требований аграрного вуза. Основная механика MeetMe сохранена. Скорректированы требования, варианты использования, UML-диаграммы, общий и индивидуальные отчёты.
- Исправления внесены Юлией в ветке feature/yulia-audit, PR [#1](https://github.com/aminminmina/MeetMe/pull/1), коммит [6562b46](https://github.com/aminminmina/MeetMe/commit/6562b46).
- Исходные индивидуальные модули: Арина — [057774e](https://github.com/aminminmina/MeetMe/commit/057774e), Амина — [6a4385c](https://github.com/aminminmina/MeetMe/commit/6a4385c), Юлия — [bdf903b](https://github.com/aminminmina/MeetMe/commit/bdf903b). [История веток](https://github.com/aminminmina/MeetMe/branches).
- Методические задания в [source-material](../source-material/README.md), размещение разрешено по подтверждению команды. Отдельный протокол интервью в комплект не входит.

## ПЗ 6. Командная разработка и интеграция

Юлия объединила три модуля в общую программу. Интеграционная ветка integration/pz6, каркас [c39f948](https://github.com/aminminmina/MeetMe/commit/c39f948), комнаты [e304448](https://github.com/aminminmina/MeetMe/commit/e304448), предпочтения [0d23faf](https://github.com/aminminmina/MeetMe/commit/0d23faf), совпадения [9a4f5fa](https://github.com/aminminmina/MeetMe/commit/9a4f5fa), разрешение конфликта TITLE [717c6c4](https://github.com/aminminmina/MeetMe/commit/717c6c4), PR [#2](https://github.com/aminminmina/MeetMe/pull/2). Проверочные запуски --demo: match_found / completed; --demo-roulette: roulette / completed. 

## ПЗ 7. Ручное тестирование

**Итог: 21 из 21 проверок прошло.** [Таблицы результатов каждой участницы](../tests/manual/results/local-summary.md). Юлия TC-R01–07, Арина TC-P01–07, Амина TC-M01–06, командный TC-E01. Первоначальный BUG-01: ссылка-приглашение в TC-R06 не распознавалась. После исправления — 21 Passed (общий повторный прогон Юлии). [Журнал Юлии](../tests/manual/results/yulia-final-check.txt); первый журнал и описание ошибки — [tests/manual/results](../tests/manual/results/).

Арина: 7/7 Passed, [verification-arina.md](verification-arina.md), PR [#11](https://github.com/aminminmina/MeetMe/pull/11). Амина: 6/6 Passed, [verification-amina.md](verification-amina.md), PR [#10](https://github.com/aminminmina/MeetMe/pull/10); TC-M05 уточнён после повторного запуска, [535905d](https://github.com/aminminmina/MeetMe/commit/535905d).

## ПЗ 8. Автоматизированное тестирование и CI

Исходный полный локальный прогон Юлии (Windows, Python 3.14.0): 27 passed in 0.24s. Настроены Feature tests, PR quality, Smoke main. PR [#6](https://github.com/aminminmina/MeetMe/pull/6), коммит слияния [872376f](https://github.com/aminminmina/MeetMe/commit/872376f). Красный коммит в feature/ci-failure-demo — [3ffed59](https://github.com/aminminmina/MeetMe/commit/3ffed59), 1 failed, 25 passed, 1 deselected; восстановление [08b464d](https://github.com/aminminmina/MeetMe/commit/08b464d) успешно.

- Амина: [fcbd868](https://github.com/aminminmina/MeetMe/commit/fcbd868), [f0c08ea](https://github.com/aminminmina/MeetMe/commit/f0c08ea), PR [#10](https://github.com/aminminmina/MeetMe/pull/10); три автотеста для пустого каталога; [review Арины](https://github.com/aminminmina/MeetMe/pull/10).
- Арина: [c00e2de](https://github.com/aminminmina/MeetMe/commit/c00e2de), PR [#11](https://github.com/aminminmina/MeetMe/pull/11); три автотеста просмотра комнаты; [review Амины](https://github.com/aminminmina/MeetMe/pull/11).
- В обоих PR три успешные проверки, публикация пропущена. Merge #10 — [70c07c0](https://github.com/aminminmina/MeetMe/commit/70c07c0); #11 — [9ce425c](https://github.com/aminminmina/MeetMe/commit/9ce425c).
- Защита main: обязательно одобрение другого участника и успешные quality, verify-image. Блокировка без одобрения показана в PR #11 и #12.
- Результаты CI: [Feature tests Амины](https://github.com/aminminmina/MeetMe/actions/runs/50653350771), [PR quality Амины](https://github.com/aminminmina/MeetMe/actions/runs/50653354196), [Feature tests Арины](https://github.com/aminminmina/MeetMe/actions/runs/50656002889), [PR quality Арины](https://github.com/aminminmina/MeetMe/actions/runs/50656183511), [Smoke main](https://github.com/aminminmina/MeetMe/actions/runs/50660531530).
- Финальный локальный прогон: Юлия, 20.12.2026, main [9ce425cdc1a099e3592a59c412db34e1dd63f9e8](https://github.com/aminminmina/MeetMe/commit/9ce425cdc1a099e3592a59c412db34e1dd63f9e8), python -m pytest -q — 33 passed in 0.20s. Зафиксирован результат на компьютере Юлии (скриншот терминала сохранён у команды).

## ПЗ 9. Контейнеризация и CD

- Среда Юлии: Windows, Docker Desktop, Engine 29.10.2, Compose 5.8.1. Рабочий образ meetme:local: match_found / completed, exit 0. Тестовый образ meetme-tests:local: 27 passed in 0.03s.
- Контролируемый отказ с --unknown: лог ошибки, exit 2; повторный корректный запуск — match_found / completed.
- PR [#7](https://github.com/aminminmina/MeetMe/pull/7), merge [c2891b6](https://github.com/aminminmina/MeetMe/commit/c2891b6). Первая публикация GHCR получила denied; повторный запуск publish завершился успешно.
- Опубликованный и проверенный образ: ghcr.io/aminminmina/meetme; тег sha-c2891b6b9a6a221f12e22fefe49277218fd3be31; digest sha256:f9c9569194a8894436b095e5b4203cb341902fe8d8a4e1ecddbd6c92d6b48472.
- Юлия и Амина на разных ПК скачали и запустили именно этот образ. Docker Амины 29.10.2. Результат обеих — match_found / completed. Проверяемый digest относится к c2891b6.
- Демонстрация отказа: PR [#8](https://github.com/aminminmina/MeetMe/pull/8), ошибочный [3c6c8e3](https://github.com/aminminmina/MeetMe/commit/3c6c8e3), [неуспешный Docker delivery](https://github.com/aminminmina/MeetMe/actions/runs/50547458473); восстановление [f25860d](https://github.com/aminminmina/MeetMe/commit/f25860d), [успешный Docker delivery](https://github.com/aminminmina/MeetMe/actions/runs/50547658995). Демонстрационный PR закрыт без слияния.
- Проверка main после PR #11: [Docker delivery после PR #11](https://github.com/aminminmina/MeetMe/actions/runs/50660531474) — успешно. После PR #12 обе проверки main также успешны, коммит [8380946](https://github.com/aminminmina/MeetMe/commit/8380946). Указанный выше digest относится к образу c2891b6.
- Проверка verify-image обязательна для main. [Все Actions](https://github.com/aminminmina/MeetMe/actions).

## Кто что сделал

Юлия — основная подготовка исправлений, интеграция, исходные тесты, демонстрация CI/CD, общее оформление. Арина — исходный модуль комнат, заключительное изменение команды room, три автотеста, 7 перекрёстных ручных проверок, review Амины. Амина — исходный модуль предпочтений, заключительная подсказка при пустом каталоге, три автотеста, 6 перекрёстных ручных проверок, review Арины, pull/run GHCR.
