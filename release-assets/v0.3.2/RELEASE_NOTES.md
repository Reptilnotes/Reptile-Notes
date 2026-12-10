# Reptile Notes 0.3.2 — Android preview

This release includes all changes since the previous GitHub release, 0.2.16. Versions 0.3.0 and 0.3.1 are not being published separately.

## English
- Care planning: switch between week and month, remember your preferred view, browse periods and return to Today. Scheduled days have colored task indicators.
- A more compact calendar: 4, 5 or 6 rows to fit each month, smaller spacing and controls, without horizontal scrolling at the tested mobile widths.
- Date entry in one dialog: use the calendar or type day, month and year. Time is in the same dialog; changing the day keeps the time. Cancel/Back leaves the original form and date intact. Invalid dates cannot be saved.
- Selecting a day in the planner carries that date into a new planned task.
- Browser app for iPhone, Android and desktop: https://reptile-notes.vercel.app/ — no ChatGPT account required. Guest records stay in that browser; registered users can sync records. Pet photos remain on the device.
- Anonymous usage statistics are enabled by default and can be disabled in Privacy settings. They count installations and activity, not exact unique people; diary contents, photos and contacts are not collected. The owner dashboard requires the verified owner email.
- In-app update checking: a daily automatic check and a manual check in About. Published GitHub releases with an APK are the update source. Downloading an APK still requires Android installation confirmation.
- Labels for the new controls are translated into all 11 supported languages.

## Русский
- Расписание на неделю или месяц с сохранением выбранного вида, перелистыванием, кнопкой «Сегодня» и цветными отметками запланированных дел.
- Компактный календарь: 4–6 рядов по длине месяца, уменьшенные отступы и кнопки.
- Календарь, ручной ввод дня/месяца/года и время находятся в одном окне. Смена дня сохраняет время; отмена и «Назад» сохраняют исходную дату и основную форму.
- Выбранный в расписании день подставляется при создании задачи.
- Браузерная версия для iPhone, Android и компьютера без входа через ChatGPT. Гостевые данные хранятся в браузере, записи аккаунта синхронизируются; фото остаются на устройстве.
- Статистика использования включена по умолчанию, отключается в настройках конфиденциальности; панель владельца защищена подтверждением почты.
- Автоматическая и ручная проверка обновлений из опубликованных релизов GitHub.

## Install / Установка
Android 8.0+. Back up your records, then install the APK over the existing preview without uninstalling. / Сохрани резервную копию и установи APK поверх прежней preview-версии без удаления приложения.

Version 0.3.2, versionCode 21. Signed with the existing preview certificate.
130 automated JavaScript/DOM checks passed for this build; the compact layout was checked in Chrome at 320, 360 and 390 px widths. Physical Android/iPhone testing is still pending.

SHA-256: `cbbc4a0ca3ff3e0499f24a6f0ac8f80d33c9f877b4809e9feb599f8c8fb798f9`
