"""Layer 1 - input validation. Returns (clean_request, None) or (None, error_code)."""
import re

NAME_RE = re.compile(r"^[A-Za-z][A-Za-z '\-]{1,39}$")
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", re.ASCII)
MAX_TICKETS = 3


def _parse_tickets(value):
    """Accept only ASCII digit strings or real ints (no bool/float/None/spaces/signs)."""
    if isinstance(value, bool):
        return None
    if isinstance(value, int):
        return value
    if isinstance(value, str) and re.fullmatch(r"[0-9]{1,3}", value):
        return int(value)
    return None


def validate(req, events):
    name = req.get("name")
    if not isinstance(name, str) or not NAME_RE.fullmatch(name):
        return None, "ERR_NAME"
    email = req.get("email")
    if not isinstance(email, str) or not EMAIL_RE.fullmatch(email):
        return None, "ERR_EMAIL"
    event = req.get("event")
    if not isinstance(event, str) or event not in events:
        return None, "ERR_EVENT"
    tickets = _parse_tickets(req.get("tickets"))
    if tickets is None or not 1 <= tickets <= MAX_TICKETS:
        return None, "ERR_TICKETS"
    return {"name": name, "email": email.lower(), "event": event, "tickets": tickets}, None
