# Secure integration setup

Add these values at GitHub → repository → Settings → Secrets and variables → Actions → New repository secret. Never put actual values in source files, issues, or chat.

## Gmail notifications
Required secrets:
- GMAIL_ADDRESS — the Gmail address used to send notifications.
- GMAIL_APP_PASSWORD — a Google App Password for SMTP. Google requires 2-Step Verification to be enabled before App Passwords are available.
- NOTIFY_EMAIL — the address that should receive completion/failure notices.

Use an App Password, not your normal Google password. If Google does not offer App Passwords for this account, leave these unset and tell us; we will use a supported alternative. This sends only workflow health-check notices, not videos or account data.

## Monday.com progress updates
Required secret:
- MONDAY_API_TOKEN — create/copy an API token from the Monday.com developer/admin area for the account that owns the Gaming Shorts Automation HQ board.

The workflow posts a progress comment to the existing item:
https://ayeshawebstudios-team.monday.com/boards/5032809427/pulses/2930405081

## Optional platform credentials — NOT needed yet
Do not create or add platform OAuth credentials until we implement and test each platform connector. Never enable publishing in the current scaffold.

## Important
- Do not add any real credential to .env.example.
- Keep PUBLISHING_ENABLED false.
- A configured secret is not proof that an API permission or publishing account is eligible.
- The current health-check only validates project configuration and sends status notifications; it does not process or publish videos.
