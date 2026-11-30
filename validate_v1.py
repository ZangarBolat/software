"""Layer 1 - input validation. Returns (clean_request, None) or (None, error_code)."""
import re

NAME_RE = re.compile(r"^[A-Za-z][A-Za-z '\-]{1,39}$")
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
MAX_TICKETS = 3


def validate(req, events):
    name = req.get("name", "")
    if not NAME_RE.match(name):
        return None, "ERR_NAME"
    email = req.get("email", "")
    if not EMAIL_RE.match(email):
        return None, "ERR_EMAIL"
    event = req.get("event", "")
    if event not in events:
        return None, "ERR_EVENT"
    try:
        tickets = int(req.get("tickets", ""))
    except (TypeError, ValueError):
        return None, "ERR_TICKETS"
    if not 1 <= tickets <= MAX_TICKETS:
        return None, "ERR_TICKETS"
    return {"name": name, "email": email, "event": event, "tickets": tickets}, None
