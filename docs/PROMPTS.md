# Build prompts

Use these with Codex, Antigravity or another coding assistant. Do one step at a time, in order. Start the next step only when the current one is tested and you can explain it.

Discovery, requirements, technology, architecture and documentation are already drafted in this folder. Do not ask the assistant to create them again.

## How to use

1. Open the `ScamShield` folder in your coding tool.
2. Paste the **Main prompt** and change only the step number.
3. Read the plan. Ask about anything unclear, then reply `go`.
4. When it finishes, paste the **Check prompt**.
5. When you understand the code, paste the **Finish prompt**, then commit it yourself.

If your tool cannot open folders, attach AGENTS.md, AI_CONTEXT.md, docs/REQUIREMENTS.md, this file and your current code.

## Main prompt

```text
You are helping me build ScamShield, one small step at a time.

Read AGENTS.md, AI_CONTEXT.md, docs/REQUIREMENTS.md, docs/ARCHITECTURE.md,
docs/TECH_STACK.md, docs/BEST_PRACTICES.md, docs/PROGRESS.md and
docs/PROMPTS.md. Then inspect the existing code.

Today's task: STEP 01 in docs/PROMPTS.md. Do only this step.

First, do not change any file. Tell me:
1. What this step does, in simple English.
2. Which files you will create or change, and why.
3. Which dependencies and commands you need, and why.
4. How you will test it.
5. Any conflict, missing information or earlier step that is not finished.

Then stop and wait until I reply "go".

After I reply "go":
- Make the smallest change that completes this step.
- Follow the shared code contract in docs/PROMPTS.md.
- Add the listed tests and run all tests. Never weaken a test to make it pass.
- Do not start another step, add extra features or change the technology.
- Never open a link from a message, upload message text or write it to logs.
- Do not commit or push.

At the end, show the files changed, the real test results and anything
untested. Explain each new function in simple English, because I am learning
and must be able to explain my own code.
```

## Check prompt

```text
Do not change any files. Help me check that I understand this step.
Ask me 3 questions about the code, one at a time. Wait for each answer.
Correct me in simple English. Then show me one message this code gets wrong.
```

## Finish prompt

```text
Run all tests again and show the real results.
Update docs/PROGRESS.md with only what was completed and tested.
Update the current task in AI_CONTEXT.md to the next step.
If we made a decision, propose an entry for docs/DECISIONS.md.
Do not start the next step. Do not commit or push.
Give me the git commands to review and save this work myself.
```

## Fix prompt

```text
Investigate this error. Do not change any files yet.

What I did: [write it here]
What I expected: [write it here]
Error: [paste it here, without personal details]

Explain what the error means, the likely cause and your evidence, other
possible causes, the smallest fix, and how we will verify it and stop it
happening again. Then wait until I reply "go".
```

## New assistant prompt

```text
You are joining the ScamShield project. You cannot see earlier chats.
Read README.md, AI_CONTEXT.md, AGENTS.md and every file in docs.
Inspect the code. Do not change anything.
Explain the problem, the users, the design, what is really implemented, what
remains, and any conflict between the documents and the code.
Tell me which step in docs/PROMPTS.md is next. Ask about missing information.
```

## Shared code contract

Every step follows this, so that code from different sessions fits together.

```text
ScamShield/
  detector/     Python checks and scoring
  rules/        rules.json: all words, points and limits
  tests/        automatic tests
  data/         messages.csv, never committed
  app/          Flutter app, created in Step 13
```

- Each scored check returns nothing, or one result with `factor`, `points` and `reason`.
- One factor adds its points only once, even if several words match.
- An always-High check returns `factor`, `reason` and `always_high`.
- `check_message(text, sender)` returns `level`, `points` and `reasons`. `sender` may be missing.
- Ignore capital letters. Links may appear without `http`.
- Words, points and limits come from `rules/rules.json`, not from the code.

# Part A: Detection in Python

## STEP 01: Project setup
- Build: the folders except `app`, a virtual environment, `pytest`, `ruff`, `.gitignore` and an empty valid `rules.json`.
- Do not build: any scam rule, server, database, login or Flutter app.
- Test: one test loads `rules.json`. The test and lint commands run.
- Done when: the verified commands are in README.md and AGENTS.md, and Git ignores `data/messages.csv`.

## STEP 02: Asks for money (FR-11, 25 points)
- Match: "Pay ₹999 registration fee today"
- Do not match: "₹500 credited to your account", "There is no fee for this event"

## STEP 03: Creates hurry (FR-11, 15 points)
- Match: "Pay today", "Your account will be blocked"
- Do not match: "Class is at 10 am tomorrow"

## STEP 04: Threat (FR-11, 30 points)
- Match: "A police case will be filed against you", "You are under digital arrest"
- Do not match: "The police station is near the college gate"

## STEP 05: Offer too good to be true (FR-11, 20 points)
- Match: "You won a prize of ₹50,000", "Easy work from home, earn ₹5,000 daily"
- Do not match: "Prize distribution is at 4 pm"

## STEP 06: Find links and check the ending (FR-11, 10 points)
- Build: find links as text only, then check for short links and unusual endings.
- Match: "bit.ly/abc", "amaz0n-careers.xyz"
- Do not match: "nptel.ac.in", "The meeting is at 10.30"
- Extra test: the code makes no network request.

## STEP 07: Lookalike link (FR-11, 35 points)
- Needs: Step 06
- Match: "amaz0n-careers.xyz", "paytrn.com"
- Do not match: "amazon.in", "paytm.com"
- Ask me before coding: how should "amazon-careers.xyz" be treated? The name is spelled correctly, but the site is not official.

## STEP 08: Unknown sender (FR-11, 10 points)
- Match: sender "+91 00000 00000"
- Do not match: sender "Mom", sender "AD-MYBANK", or no sender

## STEP 09: Asks for a secret (FR-11, always High)
- Match: "Send me the OTP you received", "Enter your UPI PIN to receive ₹500"
- Do not match: "Your OTP is 482910. Do not share it.", "You never need a UPI PIN to receive money"

## STEP 10: Dangerous install and paid internship (FR-11, always High)
- Needs: Step 02
- Match: "Install this APK to update your KYC", "Install AnyDesk so we can help you", "You are selected for the internship. Pay ₹1,999 to confirm."
- Do not match: "Internship interview at 11 am. There is no fee."

## STEP 11: Add points and decide the level (FR-12)
- Needs: Steps 02 to 10
- Build: `check_message(text, sender)`. Use the limits in docs/REQUIREMENTS.md.
- Test: "Pay ₹999 registration fee today: amaz0n-careers.xyz" gives 85, High
- Test: "Your electricity bill is due today. Pay in the app." gives 40, Medium
- Test: "Your OTP is 482910. Do not share it." gives 0, No warning signs found
- Test: totals of 29, 30, 59 and 60 give the correct levels
- Test: empty text gives an error, never "No warning signs found"

## STEP 12: Test on my messages (NFR-08)
- Needs: my `data/messages.csv` with `message`, `label` and `source`
- Build: a command that counts scams missed and normal messages wrongly marked High.
- Report: both counts with totals. Show row numbers, not message text.
- Rule: keep some messages aside and do not use them while improving rules.
- Do not invent messages or results. If the file is missing, stop and tell me.

# Part B: Android app

Start only after Step 12 works. Repeat Step 12 when you have 200 scam and 200 normal messages.

## STEP 13: Flutter setup
- Build: an empty Flutter app in `app/`, with linting and one starting test.
- Do not build: screens, permissions, database or notification reading.
- Done when: the app opens on an Android phone or emulator.

## STEP 14: Background experiment (decision D06)
- Question: when the app is closed, should rules run in Dart or Kotlin?
- Build: a small temporary test with one rule, kept separate from the main app code. Use made-up notifications only.
- Test on a real phone: app open, app in background, app swiped away, phone restarted.
- Done when: the results are recorded and I have chosen an answer for D06. Do not choose for me.

## STEP 15: Move the rules to the phone (FR-11, FR-12)
- Needs: my D06 decision
- Build: the same checks in the chosen language, using the same `rules.json` content.
- Test: every example from Steps 02 to 11 gives the same result as Python.
- Explain before coding: how one rules file will be used by both Python and the app (NFR-06).

## STEP 16: Paste and check (FR-03, first half)
- Build: a text box and a Check button. Show only the level for now.
- Test: empty text shows "Paste a message first". It works in airplane mode.

## STEP 17: Show the reasons (FR-04)
- Build: the level, every reason and one safe next action. Do not show points or a percentage.
- Test: High, Medium, no warning signs, and a failed check. A failure keeps the text and offers Try again.

## STEP 18: Share a message to ScamShield (FR-03, second half)
- Build: receive shared text from another app and open the same check screen.
- Test: WhatsApp text, text with a link, and shared content with no text.

## STEP 19: Notification access (FR-01)
- Build: explain the access, show On or Off, and open Android settings.
- Do not build: reading any notification content.
- Test: allow, refuse, turn off later, and restart the app.

## STEP 20: Choose apps (FR-02)
- Build: a list where I turn checking on for each app. All apps start as off.
- Test: choices remain after a restart.

## STEP 21: Read notifications (FR-10)
- Needs: Steps 14, 15, 19 and 20
- Build: check new notifications from chosen apps. Show only the latest level inside the app.
- Ignore: ScamShield's own notifications, apps not chosen, and repeated copies.
- Test: chosen app, app not chosen, repeated notification, and no text. Message text is not saved or logged.

## STEP 22: Show warnings (FR-13)
- Build: a red warning with the reason for High. Mark Medium quietly inside the app.
- Test: High, Medium, no warning signs, and pop-up permission refused.

## STEP 23: Past warnings (FR-05)
- Build: save the app name, level, reasons and time. Let me view and delete them.
- Test: restart, delete, and a failed save. The message text is never saved.

## STEP 24: Mark a warning as wrong (FR-06)
- Needs: Step 23
- Test: the mark remains after a restart. Deleting the warning deletes the mark.

## STEP 25: Ask for the full message (FR-14)
- Needs: Steps 18 and 21
- Build: detect text that looks cut and ask me to share the full message.
- Test: cut text with no warning signs must not say "No warning signs found".

## STEP 26: Test version 1
- Build nothing new. Test every V1 requirement and NFR-01 to NFR-09.
- Report: passed, failed or not tested, with evidence for each.
- Phone, battery and 10-user tests must be done by me. Do not claim they were done.

AI model, reports, alerts, Gmail and iPhone are not in version 1. Write their steps after version 1 has been tested.
