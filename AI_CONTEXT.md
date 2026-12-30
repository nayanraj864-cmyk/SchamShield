# Project context

- Users and problem: People receive fraud messages that look real and lose money. The first test group is college students looking for internships (proposed in [D01](docs/DECISIONS.md)).
- First release: On Android, a message is pasted, shared or read from a notification. The app shows the risk level with reasons.
- Proposed technologies: Python for testing rules, Flutter (Dart) for the app, Kotlin for Android notifications. See [technologies](docs/TECH_STACK.md).
- Current task: Step 02 (asks for money) in [build prompts](docs/PROMPTS.md). Do one step at a time. Nayan is also collecting 20 scam and 20 normal messages in `data/messages.csv`, needed by Step 12.
- Out of scope for version 1: AI model, reports, admin page, alerts, Gmail connection, iPhone app and user login.
- Open question: Should the rules run in Dart or Kotlin when the app is closed? See [D06](docs/DECISIONS.md).

## Rules that must not change without a decision

- Never say "genuine", "safe" or "100% safe". Say "No warning signs found".
- Never open a link from a message. Read it only as text.
- Never upload a message in version 1.
- Never use Accessibility permission or unofficial WhatsApp tools.

Read [progress](docs/PROGRESS.md) and [requirements](docs/REQUIREMENTS.md). Before editing, restate the task and flag missing information. Refresh this brief when priorities change.
