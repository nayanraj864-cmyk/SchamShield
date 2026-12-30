# Instructions for coding assistants

Read README.md, AI_CONTEXT.md, docs/PROGRESS.md and the relevant design documents. Inspect existing files. If instructions conflict, explain the conflict and ask for clarification.

- Plan substantial changes before editing. Work on one requirement at a time and name its ID, such as FR-03.
- Preserve existing conventions and unrelated work. Ask before changing the stack or adding dependencies.
- Explain code in simple English. The project owner is learning.
- Never include secrets or personal data in examples or commits. Use made-up names, numbers and OTPs.
- Do not force-push or perform destructive operations.
- Run relevant checks. Report changed files, results and anything untested.
- Propose updates to decisions and progress when the work changes them.

## ScamShield safety rules

- Never open, fetch or preview a link found in a message.
- Never write message text to logs, analytics or a server.
- Never show "No warning signs found" when a check has failed.
- Never add Accessibility permission, SMS permission or a WhatsApp or Telegram login without an accepted decision.
- When a rule changes, run it on all saved messages and report missed scams and wrong warnings.

Project-specific checks (add commands here only after they have been run successfully):

```sh
.venv/bin/python -m pytest
.venv/bin/python -m ruff check .
```
