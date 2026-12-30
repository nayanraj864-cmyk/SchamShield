# Architecture and data

This is a design. No part of it has been built yet.

## User journeys

**Automatic:** Message arrives → ScamShield reads the notification → it checks the rules → the user sees a warning if the risk is High.

**Manual:** User pastes or shares a message → presses Check → sees the risk and reasons → decides what to do.

## Automatic path (Android, V1)

1. WhatsApp, SMS, email or another app shows a notification.
2. The Kotlin listener receives it. It ignores ScamShield's own notifications, apps the user did not choose, and repeated copies.
3. The rules check the text and links and add up the points. No link is opened.
4. High risk shows a red pop-up. Medium is marked quietly. No warning signs stays silent.
5. Only the result is saved. The message text is discarded.

Newer Android versions ask the user for permission before an app can show pop-ups. If the user refuses, show warnings inside the app and explain this.

## Manual path (V1)

1. Screen: a text box and a Check button. An empty box shows an error.
2. Check: the same rules run on the phone. There is no server call.
3. Success: show the level and reasons.
4. Failure: show an error, keep the text and offer Try again.

## Server path (later)

Reports go to `POST /reports` only when the user presses Report. Personal details are removed first. An admin must log in and approve a report before an alert is sent.

## Data model

V1, stored on the phone:

| Entity | Primary key | Foreign keys | Constraints |
|---|---|---|---|
| Warning | id | none | source app, level, reasons and time are required. No message text |
| Feedback | id | warning_id | one per warning, marked wrong yes or no |
| AppChoice | package_name | none | allowed yes or no |

Later, stored on the server:

| Entity | Primary key | Foreign keys | Constraints |
|---|---|---|---|
| Admin | id | none | unique email, hashed password |
| ScamGroup | id | none | status: pending, approved or rejected |
| Report | id | group_id | cleaned text and time are required |
| Alert | id | group_id, admin_id | one active alert per group |

One scam group has many reports. One warning has at most one feedback. Deleting a warning also deletes its feedback. When a group is approved, save its status and its alert together. If two admins act at once, accept the first action and show the second admin the new status.

## Open design question

When the app is closed, Flutter may not be running, so the Dart rules cannot be assumed to work. Test this early. See [D06](DECISIONS.md).
