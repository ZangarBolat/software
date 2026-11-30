"""Layer 3 - user-facing output."""
MESSAGES = {
    "OK": "Registration confirmed.",
    "FULL": "Event is full or too few seats left - you are on the waitlist.",
    "ERR_NAME": "Name must be 2-40 letters (spaces, - and ' allowed).",
    "ERR_EMAIL": "E-mail address is not valid.",
    "ERR_EVENT": "Unknown event id.",
    "ERR_TICKETS": "Tickets must be a whole number from 1 to 3.",
    "ERR_DUPLICATE": "You are already registered for this event.",
}


def render(result):
    rem = "-" if result["remaining"] == "-" else str(result["remaining"])
    return f"{result['status']:<10} {result['code']:<14} seats left: {rem:<3} {MESSAGES[result['code']]}"
