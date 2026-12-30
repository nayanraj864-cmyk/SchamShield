# Decision log

Copy a section for each significant decision. Keep previous entries when a decision changes.

## D01 — Who version 1 is for
- Date and owner: 30 Dec 2026, Nayan
- Status: proposed
- Context: Nayan wants ScamShield to be for everyone. Different people face different scams.
- Alternatives: build for everyone at once, or test with one group first
- Choice and reason: Keep everyone as the goal. Test first with college students, because they are easy to reach and have reported internship scams.
- Consequences: Faster testing, but parents and shopkeepers wait.
- Revisit when: 10 test users have used version 1.

## D02 — How messages are read
- Date and owner: 30 Dec 2026, Nayan
- Status: proposed
- Context: Nayan wants full messages for better accuracy. WhatsApp does not let other apps read personal chats.
- Alternatives: Accessibility permission, unofficial WhatsApp tools, Telegram login, notification access
- Choice and reason: Use notification access, with paste or share for the full text. The other methods break rules or ask for too much trust.
- Consequences: Works across many apps, but some long or hidden messages are missed.
- Revisit when: Tests show that too much text is cut.

## D03 — Catch more scams
- Date and owner: 30 Dec 2026, Nayan
- Status: accepted
- Context: A missed scam can cost money. Too many wrong warnings make people uninstall the app.
- Alternatives: fewer but surer warnings, or more warnings with some mistakes
- Choice and reason: Catch more scams. To keep trust, only High risk shows a pop-up.
- Consequences: Medium may be wrong sometimes, and Medium scams do not interrupt the user.
- Revisit when: High appears on more than 2% of normal messages.

## D04 — Technology
- Date and owner: 30 Dec 2026, Nayan
- Status: proposed
- Context: The app needs Android now, iPhone later, and notification reading.
- Alternatives: React Native, or separate native apps
- Choice and reason: Python for testing, Flutter for the app, Kotlin for notifications. Most app code can be shared.
- Consequences: Several languages to learn, one at a time.
- Revisit when: The first Flutter screen is built.

## D05 — Privacy
- Date and owner: 30 Dec 2026, Nayan
- Status: proposed
- Context: Notifications can contain bank messages and private chats.
- Alternatives: check on a server, or check on the phone
- Choice and reason: Check on the phone, upload nothing in V1, and save results without message text.
- Consequences: Strong privacy, but users cannot re-read the message in past warnings.
- Revisit when: Reporting is added.

## D06 — Where rules run when the app is closed
- Date and owner: 30 Dec 2026, Nayan
- Status: proposed, needs a test
- Context: Scams arrive when the app is closed, and Flutter may not be running then.
- Alternatives: start Dart in the background from Kotlin, or run the rules in Kotlin and use them from both paths
- Choice and reason: Not chosen. Try both with one rule on a real phone.
- Consequences: Dart shares code with iPhone. Kotlin may be more reliable but must be rewritten for iPhone.
- Revisit when: The first notification test is done, before building FR-10.

## D07 — Project name
- Date and owner: 30 Dec 2026, Nayan
- Status: accepted for the student project, open for public release
- Context: The name changed from CampusShield to ScamShield. Singapore already has an official government app called [ScamShield](https://www.tech.gov.sg/products-and-services/for-citizens/scam-prevention/scamshield/) that does a similar job.
- Alternatives: keep ScamShield, or choose a unique name
- Choice and reason: Use ScamShield now, as Nayan chose. Choose a unique name before any public release.
- Consequences: People may confuse the two apps, and an app store may reject the name.
- Revisit when: Before sharing the app publicly or making a logo.
