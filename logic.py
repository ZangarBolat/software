"""Layer 2 - core business rules (no I/O)."""


class Registry:
    def __init__(self, events):
        self.events = events
        self.confirmed = {e: 0 for e in events}
        self.entries = set()  # (email, event) already CONFIRMED or WAITLISTED

    def remaining(self, event):
        return self.events[event]["capacity"] - self.confirmed[event]

    def register(self, clean):
        key = (clean["email"], clean["event"])
        left = self.remaining(clean["event"])
        if key in self.entries:
            return {"status": "REJECTED", "code": "ERR_DUPLICATE", "remaining": left}
        self.entries.add(key)
        if clean["tickets"] <= left:
            self.confirmed[clean["event"]] += clean["tickets"]
            return {"status": "CONFIRMED", "code": "OK", "remaining": left - clean["tickets"]}
        return {"status": "WAITLISTED", "code": "FULL", "remaining": left}
