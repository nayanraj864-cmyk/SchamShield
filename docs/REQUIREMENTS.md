# Requirements

## Problem

People receive fraud messages in many apps and must judge each one alone. Some lose money or share an OTP.

**Reported by Nayan (small sample):**
- He and other students received a fake internship message, and some students lost money.
- One student paid because the message said payment would get him the internship.
- 7 of 10 people asked said they would allow notification access.

**Assumptions still to test:**
- A warning with a reason would have stopped the student from paying.
- People who say yes will really turn on notification access and keep it on.
- Gmail, Truecaller or an AI chatbot does not already solve this well enough.

## Functional requirements

V1 means the first 3 months. Later means after version 1.

### User

| ID | Requirement | When |
|---|---|---|
| FR-01 | Allow or turn off notification access | V1 |
| FR-02 | Choose which apps ScamShield can check | V1 |
| FR-03 | Paste or share a message to check it | V1 |
| FR-04 | View the risk level and the reasons | V1 |
| FR-05 | View and delete past warnings | V1 |
| FR-06 | Mark a warning as wrong | V1 |
| FR-07 | Report a scam message | Later |
| FR-08 | View scam alerts | Later |
| FR-09 | Connect Gmail for full email checking | Later |

### Detection System

| ID | Requirement | When |
|---|---|---|
| FR-10 | Read new notifications from the chosen apps | V1 |
| FR-11 | Check text and links for warning signs, without opening links | V1 |
| FR-12 | Add up the points and set the risk level | V1 |
| FR-13 | Show a red pop-up for High risk, and mark Medium quietly inside the app | V1 |
| FR-14 | Ask the user to share the full message if the text looks cut | V1 |
| FR-15 | Compare the message with known scams using an AI model | Later |
| FR-16 | Remove personal details and group similar reports | Later |

### Admin

| ID | Requirement | When |
|---|---|---|
| FR-17 | Log in securely | Later |
| FR-18 | View pending reports | Later |
| FR-19 | Approve or reject a report | Later |
| FR-20 | Send or remove an alert | Later |

## Acceptance checks for the main V1 journeys

**FR-01: notification access**
- As a user, I want to control notification access so that I decide what the app can read.
- Given access is off, when I turn it on in Android settings and return, then the app shows "On".
- Failure case: if I refuse, paste-and-check still works.

**FR-03 and FR-04: check a message**
- As a user, I want to check a message so that I can decide before I pay.
- Given a pasted message, when I press Check, then I see the risk level and every reason.
- Failure case: an empty message shows "Paste a message first" and no result.

**FR-05 and FR-06: past warnings**
- As a user, I want to review warnings so that I can delete them or mark mistakes.
- Given a saved warning, when I mark it wrong, then it stays marked after I restart the app.
- Failure case: if saving fails, the app shows an error and does not show it as marked.

**FR-10 to FR-13: automatic check**
- As a user, I want automatic checks so that I am warned even when I do not suspect a scam.
- Given access is on and WhatsApp is chosen, when a High risk message arrives, then a red pop-up shows the reason.
- Failure case: if the app is not chosen in FR-02, its notifications are ignored.

**FR-14: cut message**
- As a user, I want to know when text is incomplete so that I can share the full message.
- Given text that looks cut, when it is checked, then the app asks me to share the full message.
- Failure case: if I ignore this, the app does not say the message has no warning signs.

## Detection rules

These points are starting values. Change them only after testing.

| Factor | Example | Points |
|---|---|---|
| Lookalike link | amaz0n, paytrn | 35 |
| Threat | "Police case", "digital arrest" | 30 |
| Asks for money | "Pay ₹999 fee" | 25 |
| Offer too good to be true | Prize, easy job, surprise refund | 20 |
| Creates hurry | "Today only", "account blocked" | 15 |
| Short link or unusual ending | bit.ly, .xyz | 10 |
| Unknown sender | The sender appears as a number, not a saved name | 10 |
| Similar to known scams (AI, later) | Fake job wording | up to 20 |

**Always High risk:**
- Asks the user to share an OTP, PIN, CVV or password
- Asks for a UPI PIN to receive money
- Asks the user to install an APK or a screen-sharing app
- Offers a job or internship and asks for money

| Total | Result shown |
|---|---|
| 0–29 | No warning signs found |
| 30–59 | Medium risk |
| 60 or more | High risk |

Points stay inside the app. They are not a percentage chance of fraud.

**Worked examples:**
- "Pay ₹999 registration fee today: amaz0n-careers.xyz" → 25 + 15 + 35 + 10 = 85, High
- "Your electricity bill is due today. Pay in the app." → 25 + 15 = 40, Medium
- "Your OTP is 482910. Do not share it." → 0, No warning signs found

## Quality and access

| ID | Target | How to measure | When |
|---|---|---|---|
| NFR-01 Users | Works for 10 test users. The later server supports about 2,000 | 10 people use it for 7 days | V1 / Later |
| NFR-02 Speed | Result within 1 second for 95% of messages | Time 100 messages on a normal Android phone | V1 |
| NFR-03 Privacy | Messages are checked on the phone and never uploaded in V1. Later, only when the user presses Report | Paste-and-check works in airplane mode, and no message text is sent when online | V1 |
| NFR-04 Devices | Works on small and large Android phones. iPhone comes later | Test on 3 phones | V1 / Later |
| NFR-05 Cost | No server cost in V1 | List the monthly costs | V1 |
| NFR-06 Easy to change | A new scam word needs a change in one rules file only | Add a word and check the changed files | V1 |
| NFR-07 Safe errors | A failed check shows an error and keeps the pasted text | Force an error | V1 |
| NFR-08 Accuracy | At least 90% of scams marked Medium or High. High shown on no more than 2% of normal messages | 200 scam and 200 normal messages | V1 |
| NFR-09 Battery | About 3% or less of the battery per day | Android battery settings after one day | V1 |

Access: In V1, warnings stay on the user's phone and there is no login. Later, an admin can see only reported messages. Test this by trying to open the admin pages without logging in.

## Scope

- Required for V1: FR-01 to FR-06 and FR-10 to FR-14, on Android.
- Build first: FR-03, FR-04, FR-11 and FR-12. They make a working paste-and-check app.
- Deferred: FR-07 to FR-09, FR-15 to FR-20 and the iPhone app. They need a server, more data or outside approval.

## Known limits

- The app cannot catch every scam.
- WhatsApp does not let other apps read personal chats. ScamShield reads only the notification.
- Muted chats, hidden previews, images, PDFs and voice notes may be missed.
- An iPhone app cannot read other apps' notifications. The user must paste or share the message.
