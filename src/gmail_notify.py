import os
import smtplib
from email.message import EmailMessage


def main() -> int:
    sender = os.getenv("GMAIL_ADDRESS")
    password = os.getenv("GMAIL_APP_PASSWORD")
    recipient = os.getenv("NOTIFY_EMAIL")
    status = os.getenv("WORKFLOW_STATUS", "unknown")
    run_url = os.getenv("WORKFLOW_RUN_URL", "")
    event = os.getenv("WORKFLOW_EVENT", "workflow")
    if not all((sender, password, recipient)):
        print("Gmail notification not configured. Add GMAIL_ADDRESS, GMAIL_APP_PASSWORD, NOTIFY_EMAIL in GitHub Actions secrets.")
        return 0

    message = EmailMessage()
    message["From"] = sender
    message["To"] = recipient
    message["Subject"] = f"Gaming Shorts Automation: {status.upper()}"
    message.set_content(
        f"Workflow: {event}\nStatus: {status}\n\n"
        "This is an automation health-check notification. "
        "No gameplay media was processed or published by this scaffold.\n"
        f"Run details: {run_url}"
    )
    with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=20) as smtp:
        smtp.login(sender, password)
        smtp.send_message(message)
    print("Gmail notification sent.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
