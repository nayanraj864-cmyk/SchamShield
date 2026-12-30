# ScamShield

ScamShield is a mobile app that warns you about fraud messages before you click, pay or share an OTP.

Fake messages arrive by SMS, WhatsApp, Telegram, email and other apps. They look real, so people lose money. Today each person must judge every message alone. ScamShield checks the message, shows the risk and explains the reason.

The project was earlier called CampusShield. "ScamShield" is also the name of an existing app, so read [D07](docs/DECISIONS.md) before publishing.

## Start here

1. [Requirements](docs/REQUIREMENTS.md): what the app must do, and how well
2. [Roadmap](docs/ROADMAP.md): 3 months for version 1, then 3 years of improvement
3. [Technologies](docs/TECH_STACK.md) and [architecture](docs/ARCHITECTURE.md): how it will be built
4. [Coding practices](docs/BEST_PRACTICES.md): rules for safe work
5. [Decisions](docs/DECISIONS.md) and [progress](docs/PROGRESS.md): why we chose something, and what is done
6. [AI context](AI_CONTEXT.md) and [agent instructions](AGENTS.md): read these before using an AI assistant
7. [Build prompts](docs/PROMPTS.md): build the app one step at a time

## Save the documents in Git

Check every file for private information. Open a terminal in this `ScamShield` folder and run the commands one at a time. Stop before committing if the staged list is not what you expected.

```sh
git init
git add README.md AI_CONTEXT.md AGENTS.md docs/*.md
git status
git commit -m "Document project scope and AI instructions"
git log -1 --oneline
```

## Project status

The documents and the empty Python project are ready. There is no app or detection code yet.

## Languages

| Language | Used for | Status |
|---|---|---|
| Python | Testing the scam rules | In use. Only the setup and one test exist so far |
| Dart (Flutter) | The mobile app | Planned, from Step 13 |
| Kotlin | Reading Android notifications | Planned, after the Flutter setup |

## Set up and check the code

These commands were tested on a Mac with Python 3.13. Run them in this `ScamShield` folder.

Set up once:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
```

Run the tests, then look for code mistakes:

```sh
.venv/bin/python -m pytest
.venv/bin/python -m ruff check .
```
