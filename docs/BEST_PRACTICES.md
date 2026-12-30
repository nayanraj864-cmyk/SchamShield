# Engineering practices

- Naming and modules: use names that say what the code does. Example: `asks_for_money()` checks only one factor and returns its points.
- Keep all scam words and points in one rules file, not in screens.
- V1 has no server, so validate input on the phone. When a server is added, validate input and permissions there too.
- Keep passwords and keys outside Git.
- The interface must handle checking, empty text, errors and Try again. An error must never look like "No warning signs found".
- For each requirement, test success, invalid input and denied access where relevant.
- Review staged changes and explain any AI-generated code in your own words before committing.

## Safe handling of scam messages

- Never open a scam link. Copy it only as text.
- Ask permission before saving another person's message.
- Replace names, phone numbers, account numbers and real OTPs with made-up ones.
- Keep `messages.csv` out of a public repository until every row has been checked.

## Testing the rules

- Include normal messages that look like scams, such as real OTPs, bills and bank alerts.
- Count two mistakes separately: scams missed, and normal messages wrongly marked High.
- Keep some messages aside and do not use them while writing rules. This gives an honest result.

## Verification

Run the tests and the lint check after every code change:

```sh
.venv/bin/python -m pytest
.venv/bin/python -m ruff check .
```

No build command exists yet. Add it here after it works. Also check document links, scope and consistency.
