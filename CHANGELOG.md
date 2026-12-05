# Release notes

## 0.2.16 — 5 December 2026

All changes since 0.2.13. Includes the work from 0.2.14–0.2.16.

[Русский](docs/CHANGES_0.2.16.ru.md) · [Download and bilingual release notes](https://github.com/Reptilnotes/Reptile-Notes/releases/tag/v0.2.16)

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

## 0.2.13 — 5 December 2026

Android preview. Free to use, with no ads or subscriptions.

- Added an offline privacy section in all 11 supported languages.
- Explained optional account sync, local photos and documents, backups, account deletion and external services.
- Added a Telegram community button in Settings and About.
- Added email deletion requests and links to the providers’ privacy policies.
- Includes the recent pet-card date fixes, selected-day highlighting in Routine and shorter introduction.

Photos and attachments are not part of cloud sync. Full backup archives include them and can be used for transfer to another device.
