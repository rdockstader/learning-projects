import random
import smtplib
import ssl
import sys
from email.message import EmailMessage
from pathlib import Path

# Make the repo root importable so we can use the shared utils package.
sys.path.append(str(Path(__file__).resolve().parent.parent))
from utils.env import get_api_key

QUOTES_FILE = Path(__file__).resolve().parent / "quotes.txt"


def get_random_quote() -> str:
    """Return a random, non-empty quote from quotes.txt."""
    with open(QUOTES_FILE, encoding="utf-8") as file:
        quotes = [line.strip() for line in file if line.strip()]
    return random.choice(quotes)


def send_email(subject: str, body: str, to_address: str) -> None:
    host = get_api_key("SMTP_URL")
    port = int(get_api_key("SMTP_PORT"))
    username = get_api_key("SMTP_USERNAME")
    password = get_api_key("SMTP_PASSWORD")

    message = EmailMessage()
    message["Subject"] = subject
    message["From"] = username
    message["To"] = to_address
    message.set_content(body)

    context = ssl.create_default_context()
    if port == 465:
        # Implicit TLS
        with smtplib.SMTP_SSL(host, port, context=context) as server:
            server.login(username, password)
            server.send_message(message)
    else:
        # STARTTLS (e.g. port 587)
        with smtplib.SMTP(host, port) as server:
            server.starttls(context=context)
            server.login(username, password)
            server.send_message(message)


def main() -> None:
    quote = get_random_quote()
    print(f"Sending quote:\n{quote}\n")
    # Send to yourself by default; change the recipient as needed.
    recipient = get_api_key("SMTP_USERNAME")
    send_email(subject="Your quote for today", body=quote, to_address=recipient)
    print(f"Email sent to {recipient}.")


if __name__ == "__main__":
    main()
