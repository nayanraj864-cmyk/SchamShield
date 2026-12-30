# Technology choices

These are proposed choices. Nothing has been built or tested yet.

| Layer | Requirement | Options | Choice | Trade-off |
|---|---|---|---|---|
| Rule testing | Test rules quickly (FR-11, FR-12) | Python vs starting in the app | Python | Rules must be rewritten for the phone |
| Mobile app | Android now, iPhone later (FR-03, FR-04) | Flutter vs React Native vs two native apps | Flutter (Dart) | A new language to learn |
| Notification reading | Read notifications (FR-01, FR-10) | Own Kotlin code vs a Flutter plugin | Kotlin | Android only, and more code to write |
| Rules storage | Change rules in one place (NFR-06) | One JSON file vs words inside code | `rules.json` | The file must be checked for mistakes |
| Phone database | Save past warnings (FR-05) | SQLite vs a plain file | SQLite | A little more setup |
| Backend | Reports and alerts (FR-07, FR-20) | FastAPI vs no server | Defer. FastAPI is preferred later | No shared alerts in V1 |
| AI model | Catch new wording (FR-15) | scikit-learn vs rules only | Defer. Rules only in V1 | May miss new wording |
| iPhone SMS filter | Filter unknown senders | Swift vs paste only | Defer | Needs a Mac and separate code |

## Evidence

- Android offers [NotificationListenerService](https://developer.android.com/reference/android/service/notification/NotificationListenerService) for reading notifications with the user's permission.
- Not tested: whether WhatsApp notifications contain the full text of long messages. Send one short and one long message and compare.
- Not tested: speed and battery use on a real phone.

Reconsider Flutter if you already know React well, or if background checking does not work reliably. See [D04 and D06](DECISIONS.md).
