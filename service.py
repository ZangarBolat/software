"""Glue: validate -> decide -> normalised result row."""
from .validate import validate
from .logic import Registry


def make_service(events):
    reg = Registry(events)

    def handle(req):
        clean, err = validate(req, events)
        if err:
            return {"status": "REJECTED", "code": err, "remaining": "-"}
        return reg.register(clean)

    return handle
