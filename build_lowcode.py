"""Builds the spreadsheet (no-code) version: formulas only, no macros.  usage: build_lowcode.py out.xlsx [v1|v2]"""
import json, sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
ver = sys.argv[2] if len(sys.argv) > 2 else "v2"
data = json.load(open("cases.json", encoding="utf-8"))
wb = Workbook(); ev = wb.active; ev.title = "Events"
ev.append(["event_id", "title", "capacity", "", "allowed letters", "allowed name chars"])
for i, (k, v) in enumerate(data["events"].items(), start=2):
    ev.cell(i, 1, k); ev.cell(i, 2, v["title"]); ev.cell(i, 3, v["capacity"])
L = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
ev["E2"] = L; ev["F2"] = L + " '-"
ws = wb.create_sheet("Requests")
hdr = ["id","name","email","event","tickets","name_ok","email_ok","event_ok","tickets_ok","error","duplicate","seats_before","tickets_num","STATUS","CODE","SEATS_LEFT"]
ws.append(hdr)
for c in hdr[:5]: pass
for r, c in enumerate(data["cases"], start=2):
    ws.cell(r,1,c["id"]); ws.cell(r,2,c["name"] or None); ws.cell(r,3,c["email"]); ws.cell(r,4,c["event"])
    t = ws.cell(r,5,c["tickets"]); t.number_format = "@"
    B,C,D,E = f"B{r}",f"C{r}",f"D{r}",f"E{r}"
    ws[f"F{r}"] = f'=IFERROR(AND(LEN({B})>=2,LEN({B})<=40,ISNUMBER(FIND(LEFT({B},1),Events!$E$2)),SUMPRODUCT(--ISERROR(FIND(MID({B},ROW(INDIRECT("1:"&LEN({B}))),1),Events!$F$2)))=0),FALSE)'
    ws[f"G{r}"] = f'=IFERROR(AND(LEN({C})-LEN(SUBSTITUTE({C},"@",""))=1,ISERROR(FIND(" ",{C})),FIND("@",{C})>1,LEN({C})-FIND("@",{C})>=3,ISNUMBER(FIND(".",MID({C},FIND("@",{C})+2,LEN({C})-FIND("@",{C})-2)))),FALSE)'
    ws[f"H{r}"] = f'=ISNUMBER(MATCH({D},Events!$A$2:$A$3,0))'
    extra = f'ISERROR(FIND(".",{E})),ISERROR(FIND("e",LOWER({E}))),ISERROR(FIND(" ",{E})),ISERROR(FIND("+",{E})),ISERROR(FIND("-",{E})),' if ver == "v2" else ""
    ws[f"I{r}"] = f'=IFERROR(AND({extra}VALUE({E})=INT(VALUE({E})),VALUE({E})>=1,VALUE({E})<=3),FALSE)'
    ws[f"J{r}"] = f'=IF(NOT(F{r}),"ERR_NAME",IF(NOT(G{r}),"ERR_EMAIL",IF(NOT(H{r}),"ERR_EVENT",IF(NOT(I{r}),"ERR_TICKETS",""))))'
    ws[f"K{r}"] = f'=IF(J{r}<>"",FALSE,COUNTIFS(C$1:C{r-1},{C},D$1:D{r-1},{D},N$1:N{r-1},"<>REJECTED")>0)'
    ws[f"M{r}"] = f'=IFERROR(VALUE({E}),0)'
    ws[f"L{r}"] = f'=IF(J{r}<>"","",VLOOKUP({D},Events!$A$2:$C$3,3,FALSE)-SUMIFS(M$1:M{r-1},D$1:D{r-1},{D},N$1:N{r-1},"CONFIRMED"))'
    ws[f"N{r}"] = f'=IF(J{r}<>"","REJECTED",IF(K{r},"REJECTED",IF(M{r}<=L{r},"CONFIRMED","WAITLISTED")))'
    ws[f"O{r}"] = f'=IF(J{r}<>"",J{r},IF(K{r},"ERR_DUPLICATE",IF(M{r}<=L{r},"OK","FULL")))'
    ws[f"P{r}"] = f'=IF(J{r}<>"","-",IF(K{r},L{r},IF(M{r}<=L{r},L{r}-M{r},L{r})))'
for ws_ in (ev, ws):
    for c in ws_[1]: c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="1F3A5F"); c.alignment = Alignment(wrap_text=True)
for col,w in zip("ABCDEFGHIJKLMNOP",[6,16,20,7,8,9,9,9,10,14,10,11,10,12,15,10]): ws.column_dimensions[col].width = w
for col in "FGHIJKLMNOP": 
    for r in range(2, len(data["cases"])+2): ws[f"{col}{r}"].alignment = Alignment(horizontal="center")
ws.freeze_panes = "B2"
wb.save(sys.argv[1])
