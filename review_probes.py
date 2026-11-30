"""Evidence script for the agentic-review findings (F1..F8)."""
from regapp.service import make_service
EV = {"E1": {"title": "x", "capacity": 5}}
def run(req, pre=None):
    h = make_service(EV)
    for p in (pre or []): h(p)
    try:
        r = h(req); return f"{r['status']}/{r['code']}"
    except Exception as e:
        return f"CRASH {type(e).__name__}"
b = {"name": "Aida Sarsen", "email": "a@kbtu.kz", "event": "E1", "tickets": "1"}
P = {
 "F1 name with trailing newline":      run({**b, "name": "Jon\n"}),
 "F1b e-mail with trailing newline":   run({**b, "email": "a@kbtu.kz\n"}),
 "F2 e-mail case-insensitive duplicate": run({**b, "email": "A@KBTU.KZ"}, [b]),
 "F3 Arabic-Indic digit tickets":      run({**b, "tickets": "\u0662"}),
 "F3b tickets ' 2 ' with spaces":      run({**b, "tickets": " 2 "}),
 "F3c tickets '+2'":                   run({**b, "tickets": "+2"}),
 "F4 JSON null name":                  run({**b, "name": None}),
 "F4b JSON float tickets 2.5":         run({**b, "tickets": 2.5}),
 "F4c JSON bool tickets true":         run({**b, "tickets": True}),
 "F5 text tickets '2.5' crashes?":     run({**b, "tickets": "2.5"}),
 "F6 SQL-injection style name":        run({**b, "name": "Robert'); DROP TABLE x;--"}),
}
for k, v in P.items(): print(f"{k:<40} -> {v}")
