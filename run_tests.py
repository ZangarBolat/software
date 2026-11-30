"""Executes the shared 15-case suite against the code-based implementation."""
import json, sys
from regapp.service import make_service

data = json.load(open("cases.json", encoding="utf-8"))
handle = make_service(data["events"])
passed = 0
rows = []
for c in data["cases"]:
    r = handle(c)
    obs = [r["status"], r["code"], str(r["remaining"])]
    ok = obs == c["exp"]
    passed += ok
    rows.append({"id": c["id"], "exp": c["exp"], "obs": obs, "ok": ok})
    print(c["id"], "PASS" if ok else "FAIL", "exp", c["exp"], "obs", obs)
print(f"CODE-BASED: {passed}/{len(rows)} passed")
json.dump(rows, open(sys.argv[1] if len(sys.argv) > 1 else "code_results.json", "w"))
