# Roadmap

Version 1 takes at least 3 months. Improvements continue for about 3 years. If exams come, version 1 may take 4 months.

## Foundation

- [ ] Review and agree on users, requirements and release boundaries.
- [ ] Review data design and technology trade-offs.
- [ ] Commit all Markdown files and verify the commit.

## First 7 days

- [ ] Wed 30 Dec: Create `messages.csv` with `message`, `label` and `source`. Add 5 scam messages.
- [ ] Thu 31 Dec: Add 15 more scam messages.
- [ ] Fri 1 Jan: Add 10 normal messages.
- [ ] Sat 2 Jan: Add 10 more normal messages. Check labels and hide personal details.
- [ ] Sun 3 Jan: Install Python and VS Code. Run a hello program.
- [ ] Mon 4 Jan: Learn variables, `if`, lists and functions.
- [ ] Tue 5 Jan: Write the first rule: does the message ask for money?

## First release

| Month | Work | Requirements | Proof |
|---|---|---|---|
| January 2027 | Write the rules in Python and start testing | FR-11, FR-12 | Rules give the right level for the worked examples |
| February 2027 | Finish the 200 + 200 message test. Build the Flutter paste-and-check app | FR-03, FR-04 | A pasted message shows its risk on a phone |
| March 2027 | Add access, app choice, automatic checks and past warnings. Test with 10 people | FR-01, FR-02, FR-05, FR-06, FR-10, FR-13, FR-14 | A test WhatsApp message triggers a red warning |

March is the busiest month. If time runs short, keep FR-01, FR-02, FR-10 and FR-13, and move the rest to April.

Demonstration: A friend sends "Pay ₹999 registration fee today: amaz0n-careers.xyz". The phone shows High risk with reasons, and no link is opened.

## Later versions

| Year | Feature | User benefit | Evidence needed first |
|---|---|---|---|
| Year 1 (Apr 2027 – Mar 2028) | Full Gmail checking (FR-09) | Finds payment requests deep in an email | Test users agree to connect Gmail |
| Year 1 | AI model (FR-15) | Catches new wording | Rules miss scams that a model catches |
| Year 1 | Reports, admin and alerts (FR-07, FR-08, FR-16 to FR-20) | One report warns others | Test users want to report scams |
| Year 1 | Hindi and Hinglish | Works for more people | Collected messages use these languages |
| Year 2 (Apr 2028 – Mar 2029) | Play Store release and iPhone version | Reaches more people | V1 meets NFR-08. Name issue in D07 is solved |
| Year 2 | Screenshot checking and more languages | Checks messages that cannot be copied | Users ask for it |
| Year 3 (Apr 2029 – Mar 2030) | Use in several colleges, outside security review | Builds trust | Steady active users |

Years 2 and 3 are a direction, not a promise.

## Every month

1. Add 20 new scam and 20 new normal messages.
2. Test before changing any rule.
3. Count missed scams and wrong warnings.
4. Fix the biggest mistake, then test every message again.
