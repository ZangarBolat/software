"""Run:  python -m regapp.cli            (interactive)
        python -m regapp.cli --demo     (replays cases.json)"""
import json, sys
from .service import make_service
from .render import render


def main():
    data = json.load(open("cases.json", encoding="utf-8"))
    handle = make_service(data["events"])
    if "--demo" in sys.argv:
        for c in data["cases"]:
            print(c["id"], render(handle(c)))
        return
    print("Events:", ", ".join(f"{k}={v['title']}" for k, v in data["events"].items()))
    while True:
        try:
            req = {k: input(f"{k}: ") for k in ("name", "email", "event", "tickets")}
        except EOFError:
            break
        print(render(handle(req)))


if __name__ == "__main__":
    main()
