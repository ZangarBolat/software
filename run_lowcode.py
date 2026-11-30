"""Recalculates the workbook with LibreOffice (headless) and compares with expected results."""
import json, subprocess, sys, os, shutil
from openpyxl import load_workbook
src, tag = sys.argv[1], sys.argv[2]
os.makedirs("recalc", exist_ok=True)
subprocess.run(["soffice","--headless","--convert-to","xlsx","--outdir","recalc",src],check=True,capture_output=True)
ws = load_workbook(os.path.join("recalc", os.path.basename(src)), data_only=True)["Requests"]
data = json.load(open("cases.json", encoding="utf-8")); rows=[]; passed=0
for r, c in enumerate(data["cases"], start=2):
    obs = [str(ws[f"N{r}"].value), str(ws[f"O{r}"].value), str(ws[f"P{r}"].value)]
    ok = obs == c["exp"]; passed += ok
    rows.append({"id": c["id"], "exp": c["exp"], "obs": obs, "ok": ok}); print(c["id"], "PASS" if ok else "FAIL", c["exp"], obs)
print(f"LOW-CODE {tag}: {passed}/{len(rows)} passed")
json.dump(rows, open(f"lowcode_results_{tag}.json","w"))
