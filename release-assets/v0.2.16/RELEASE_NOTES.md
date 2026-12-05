# Reptile Notes 0.2.16 — Android preview

**All changes since the previous public release, 0.2.13.** This release includes the improvements developed in 0.2.14, 0.2.15 and 0.2.16.

A free diary for reptile keepers. No ads, subscriptions or paid feature tiers. Account optional. **Android 8.0 or newer.**

**Download:** choose `Reptile-Notes-0.2.16-preview.apk` under Assets. Export a full backup before updating, then install over your existing preview without uninstalling it.

## English

### Activity charts

- Added a separate **Statistics → Activity** tab alongside Growth and Feeding. Fixed the missing tab that kept the new charts hidden in an intermediate preview.
- Two charts show changes over actual dates and times: **general condition** (active, usual, sluggish) and **movement** (moved, moved little, did not move).
- Unknown values and days without observations are not treated as inactivity. A single observation appears as one point, without an invented trend.
- Tap a point to open its diary record, or expand the data table to read dates, times and observations.
- Pet and period filters apply; archived pets are excluded. Select one pet when tracking several animals. A sole active pet is selected automatically. Changing filters keeps the Activity tab open.
- The observation count and activity calendar remain available. These are owner-recorded observations, not medical scores.

### Undo completed and skipped tasks

- Completed tasks now have a persistent **Undo completion** action in their diary record, also available after closing the app, syncing or restoring a backup. The immediate Undo shortcut is retained.
- Undo restores the original scheduled occurrence and removes its completion record. For linked lamp/substrate replacements it also restores the affected installation dates and schedule changes.
- Added **Undo skip** for skipped feeding and other routine tasks. It restores the original date, repeat settings and pending status; this also works for one-time tasks.
- Skipping creates a skip note, not a feeding or equipment-replacement record. Lamp and substrate installation dates remain unchanged.
- Undo protects later changes: if the affected schedule or equipment has been changed again, undo that later action first.
- Older completion records need a reviewed restoration date because the original schedule snapshot was not saved. Older skip notes also offer a plan/date review form because their task link was missing. Ambiguous plans require an explicit selection.
- The ordinary **Delete** action only removes the diary record; use the Undo action to return a task to the schedule.

### Automatic misting schedules

- Added an **Automatic misting** card in a terrarium, with a setup shortcut from a misting-plan form.
- Set **one to eight daily times**, enable or pause the schedule, and view it separately in Routine without manual completion checkboxes.
- The schedule keeps its time zone and accounts for daylight-saving changes.
- Optional **Log scheduled system events** is off by default. When enabled, the app creates clearly labelled schedule-derived diary entries, including missed entries on the next app opening. No internet connection is required for this catch-up.
- Future events are not recorded as past events, repeated openings do not create duplicates, and resuming or editing a schedule does not backfill its inactive period.
- Schedule-derived records are counted separately from manually confirmed care events.
- **The app does not control or monitor the misting device and cannot confirm that it actually sprayed.** Automatic records describe the configured schedule.

### Today and the dark theme

- Fixed **Today → Upcoming tasks**: overdue tasks and the next seven calendar days are shown consistently for new and recurring plans. A feeding in three days is visible; a lamp replacement a year away no longer fills this list. All plans remain in **Routine → All upcoming**.
- Completing an occurrence early removes that occurrence immediately; the next recurrence remains in Routine. A previous completion no longer hides the next feeding until its due date.
- Increased dark-theme separation between the page, cards and fields; strengthened borders, dividers, empty checkboxes, selected states, button/text contrast and dialog shadows.
- Matched Android system-bar colours to the darker background and replaced the pale terrarium-icon tile with a dark green background in dark mode. The light palette is retained.
- Added the new interface text in all **11 supported languages**.

### Verification and upgrade

- **116 automated JavaScript/DOM checks passed**, including visible Activity-tab navigation in all 11 languages, filter changes, opening chart records, undo after a JSON round trip, old skip restoration and protection of later changes.
- APK versionCode **18**, minimum Android API **26**, target API **36**. The v2/v3 signing certificate matches previous previews; the published APK is the already-built, signed installer.
- Physical Android-device testing was not performed. Automated DOM and colour checks do not replace an on-device visual review.
- Cloud sync remains optional. **Photos, PDFs and other attachments stay on the phone and are not uploaded to Supabase.** Transfer them using a full backup archive.

## Русский

### Графики активности

- Добавлена отдельная вкладка **Статистика → Активность**, рядом с «Ростом» и «Кормлениями». Исправлена отсутствовавшая вкладка, из-за которой графики были скрыты в промежуточной сборке.
- Два графика показывают наблюдения по реальным датам и времени: **общее состояние** — активный/активная, обычное, вялый/вялая; **движение** — двигался/двигалась, мало двигался/двигалась, не двигался/не двигалась.
- Неизвестные значения и дни без записей не считаются отсутствием активности. Для единственной записи показывается одна точка, без искусственной линии.
- Нажатие на точку открывает запись в журнале. Под графиком можно раскрыть таблицу с датами, временем и результатами.
- Работают фильтры питомца и периода; архивные животные исключены. Для нескольких животных нужно выбрать одного, единственный активный питомец выбирается автоматически. При смене фильтров вкладка активности остаётся открытой.
- Сохранены число наблюдений и календарь. Графики отображают внесённые наблюдения, без медицинских оценок.

### Отмена выполнения и пропуска

- В записи выполненного дела появилась постоянная кнопка **«Отменить выполнение»**. Она доступна после закрытия приложения, синхронизации и восстановления резервной копии. Быстрая кнопка отмены сразу после действия также сохранена.
- Отмена возвращает прежнее выполнение в расписание и убирает его отметку из журнала. Для связанных замен лампы и субстрата восстанавливаются также затронутые даты установки и изменения расписания.
- Добавлена **«Отменить пропуск»** для пропущенного кормления и других дел. Восстанавливаются прежняя дата, повтор и статус ожидания, в том числе у однократных дел.
- Пропуск создаёт заметку о пропуске и не считается кормлением или заменой оборудования. Даты установки лампы и субстрата не меняются.
- Отмена защищает более поздние изменения: если план или оборудование после этой отметки изменили снова, сначала нужно отменить более позднее действие.
- Для старых выполнений нужно проверить дату возврата: прежний снимок расписания не сохранялся. Для старых пропусков доступна форма проверки плана и даты, поскольку связь с планом отсутствовала. Если подходящих планов несколько, нужно явно выбрать нужный.
- Обычная кнопка **«Удалить»** только удаляет запись. Для возврата дела в расписание используй кнопку отмены.

### Автоматическое опрыскивание

- В террариуме появилась карточка **«Автоматическое опрыскивание»**. Настройка также доступна из формы плана с процедурой «Опрыскивание».
- Можно задать **от одного до восьми времён в сутки**, включить или приостановить расписание. В «Рутине» оно показывается отдельно, без ручных галочек выполнения.
- Сохраняется часовой пояс; учитываются переходы на летнее и зимнее время.
- По желанию можно включить **«Добавлять в журнал по расписанию»** — по умолчанию выключено. Записи явно помечаются как события по расписанию системы. Пропущенные во время закрытого приложения записи добавляются при следующем открытии; интернет для этого не нужен.
- Будущие события не записываются как прошедшие, повторное открытие не создаёт дубликатов, изменение или возобновление расписания не заполняет прошлый неактивный период.
- Такие записи учитываются отдельно от подтверждённых вручную событий ухода.
- **Приложение не управляет опрыскивателем, не следит за ним и не подтверждает фактическое срабатывание.** Автоматические записи отражают заданное расписание.

### Главная страница и тёмная тема

- Исправлен список **Сегодня → Ближайшие дела**: единообразно показываются просроченные дела и планы на сегодня плюс следующие шесть календарных дней. Кормление через три дня видно; лампа через год больше не занимает этот список. Все планы остаются в **Рутина → Все ближайшие**.
- При досрочном выполнении текущая задача исчезает сразу, а следующий повтор остаётся в «Рутине». Предыдущее выполнение больше не скрывает следующее кормление до наступления его даты.
- В тёмной теме лучше разделены фон, карточки и поля. Усилены границы, разделители, пустые галочки, выбранные элементы, контраст кнопок и текста, тени диалоговых окон.
- Цвет системных панелей Android согласован с тёмным фоном. Светлая подложка значка террариума заменена тёмно-зелёной в тёмном режиме. Светлая палитра сохранена.
- Новые подписи переведены на все **11 языков приложения**.

### Проверка и установка

- Пройдены **116 автоматических JavaScript/DOM-проверок**: видимость вкладки активности на 11 языках, фильтры, открытие записей из графика, отмена после сохранения/чтения JSON, восстановление старого пропуска и защита более поздних изменений.
- versionCode **18**, Android API **26–36**: минимум API 26, целевой API 36. Подпись APK v2/v3 совпадает с прежними preview-сборками; публикуется уже собранный подписанный установщик.
- Проверка на физическом Android-телефоне не выполнялась. DOM-проверки и расчёт цветов не заменяют визуальную проверку на устройстве.
- Перед обновлением сохрани полный архив через **Настройки → Управление данными**, затем установи APK поверх прежней preview-версии без удаления приложения.
- Синхронизация записей необязательна. **Фото, PDF и другие вложения остаются на телефоне и не загружаются в Supabase.** Для переноса нужен полный резервный архив.

---

Feedback / Обратная связь: https://github.com/Reptilnotes/Reptile-Notes/issues

SHA-256 (`Reptile-Notes-0.2.16-preview.apk`):
`3758a14bd87ee8113e7fa6eee26a415234a0890515e7f3d22762f9a1b6ce0e17`
