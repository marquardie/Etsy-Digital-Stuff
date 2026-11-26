#!/usr/bin/env python3
"""Generates the 'Calm Cash Monthly Budget Planner' pages as HTML (Letter + A4)."""
import sys, pathlib

OUT = pathlib.Path(sys.argv[1])
SIZES = {"letter": ("8.5in", "11in"), "a4": ("210mm", "297mm")}

CSS = """
@page { size: %(w)s %(h)s; margin: 0 }
*{box-sizing:border-box;margin:0;padding:0}
:root{--sage:#6f8f7a;--sage-d:#4a6655;--sage-l:#e4ede7;--cream:#faf6ef;--sand:#e9dfcf;--ink:#2e3a33;--line:#c9d3cc}
body{font-family:'Inter',sans-serif;color:var(--ink);background:#fff}
.page{width:%(w)s;height:%(h)s;padding:12mm 13mm;page-break-after:always;position:relative;background:var(--cream);overflow:hidden}
h1{font-family:'DejaVu Serif',serif;font-size:26pt;color:var(--sage-d);letter-spacing:.3px}
h2{font-size:9pt;letter-spacing:2.5px;text-transform:uppercase;color:var(--sage-d);margin:0 0 2mm}
.sub{font-size:9.5pt;color:#66746b;margin:1mm 0 5mm}
.head{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:1.5px solid var(--sage);padding-bottom:3mm;margin-bottom:5mm}
.meta{font-size:8.5pt;color:#66746b;text-align:right}
.meta span{display:inline-block;border-bottom:1px solid var(--line);width:34mm;margin-left:2mm}
table{width:100%%;border-collapse:collapse;font-size:8.5pt}
th{background:var(--sage);color:#fff;text-align:left;font-weight:600;padding:2mm 2.2mm;font-size:8pt;letter-spacing:.5px}
td{border-bottom:1px solid var(--line);padding:0 2.2mm;height:%(rh)s}
tr:nth-child(even) td{background:rgba(228,237,231,.45)}
.box{border:1.5px solid var(--sage);border-radius:3mm;padding:3.5mm;background:#fff}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:4mm}
.grid3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:4mm}
.lines div{border-bottom:1px solid var(--line);height:7.5mm}
.cb{display:inline-block;width:3.2mm;height:3.2mm;border:1.2px solid var(--sage-d);border-radius:.8mm;margin-right:2mm;vertical-align:-.5mm}
.foot{position:absolute;bottom:7mm;left:0;right:0;text-align:center;font-size:7pt;color:#8a978f;letter-spacing:1px}
.cover{background:var(--sage-l);display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center}
.cover .card{background:var(--cream);border:2px solid var(--sage);border-radius:6mm;padding:20mm 16mm;width:82%%}
.cover h1{font-size:38pt;line-height:1.1}
.cover .tag{letter-spacing:5px;font-size:9pt;text-transform:uppercase;color:var(--sage-d);margin-bottom:6mm}
.cover p{font-size:10.5pt;color:#55645b;margin-top:7mm;line-height:1.6}
.pill{display:inline-block;background:var(--sage);color:#fff;font-size:8.5pt;padding:1.6mm 5mm;border-radius:10mm;margin:1.5mm}
ol{font-size:10pt;line-height:1.9;padding-left:6mm}
.big{font-size:18pt;font-family:'DejaVu Serif',serif;color:var(--sage-d)}
.rule{font-size:9pt;line-height:1.7}
.lbl{font-size:8pt;color:#66746b;margin-bottom:1mm}
.sq{display:grid;gap:1.4mm}
"""

def page(title, sub, body, n, mo=True):
    meta = '<div class="meta">Month<span></span> &nbsp; Year<span style="width:18mm"></span></div>' if mo else ''
    return f'''<section class="page"><div class="head"><div><h1>{title}</h1><div class="sub" style="margin:1mm 0 0">{sub}</div></div>{meta}</div>{body}<div class="foot">CALM CASH · MONTHLY BUDGET PLANNER · {n}</div></section>'''

def rows(n):
    return "".join("<tr>" + "<td></td>"*0 + "</tr>" for _ in range(n))

def table(cols, n):
    th = "".join(f"<th>{c}</th>" for c in cols)
    tr = "<tr>" + "<td></td>"*len(cols) + "</tr>"
    return f"<table><tr>{th}</tr>{tr*n}</table>"

def build(size):
    w, h = SIZES[size]
    rh = "9.6mm" if size == "letter" else "10.4mm"
    pages = []
    # 1 cover
    pages.append('''<section class="page cover"><div class="card">
<div class="tag">Printable · Digital Download</div><h1>Calm Cash</h1>
<div class="big" style="margin-top:3mm">Monthly Budget Planner</div>
<p>Give every dollar a job.<br>Plan, track and review your money in 10 simple pages.</p>
<div style="margin-top:8mm"><span class="pill">Letter</span><span class="pill">A4</span><span class="pill">Print or iPad</span><span class="pill">Instant PDF</span></div>
</div></section>''')
    # 2 how to use
    pages.append(page("How to Use", "Five minutes a week keeps your budget on track", '''
<div class="grid2"><div class="box"><h2>Monthly routine</h2><ol>
<li>Write down your <b>income</b> (page 3)</li><li>List <b>fixed bills</b> and due dates (page 4)</li>
<li>Set <b>spending limits</b> by category (page 3)</li><li>Track <b>weekly spending</b> (page 5)</li>
<li>Fund <b>savings goals</b> &amp; sinking funds (pages 6–7)</li><li>Do your <b>monthly review</b> (page 10)</li></ol></div>
<div class="box"><h2>Zero-based budget rule</h2><p class="rule">Income − Expenses − Savings = <b>0</b>.<br><br>Every dollar gets a job before the month starts. Left-over money? Assign it to savings or debt.<br><br><b>Tips</b><br>• Print on 100 gsm paper or use in GoodNotes / Notability.<br>• Use pencil for the first month.<br>• Print only the pages you need — reuse every month.</p></div></div>
<div class="box" style="margin-top:4mm"><h2>My money intention this month</h2><div class="lines"><div></div><div></div><div></div><div></div></div></div>
<div class="box" style="margin-top:4mm"><h2>My top 3 money goals</h2><div class="lines"><div></div><div></div><div></div><div></div></div></div>
<div class="box" style="margin-top:4mm"><h2>Reward for sticking to the plan</h2><div class="lines"><div></div><div></div></div></div>
''', 2, mo=False))
    # 3 overview
    pages.append(page("Monthly Overview", "Income, planned spending and what is left", f'''
<div class="grid2"><div><h2>Income</h2>{table(["Source","Planned","Actual"],5)}</div>
<div class="box"><h2>Snapshot</h2><div class="lbl">Total income</div><div class="lines"><div></div></div><div class="lbl" style="margin-top:2mm">Total expenses</div><div class="lines"><div></div></div><div class="lbl" style="margin-top:2mm">Savings &amp; debt payments</div><div class="lines"><div></div></div><div class="lbl" style="margin-top:2mm"><b>Left to assign (goal: 0)</b></div><div class="lines"><div></div></div></div></div>
<h2 style="margin-top:5mm">Spending plan</h2>{table(["Category","Planned","Actual","Difference"],14)}
''', 3))
    # 4 bills
    pages.append(page("Bill Tracker", "Never miss a due date again", f'''
{table(["Bill / Subscription","Due date","Amount","Auto-pay","Paid"],20)}
<div class="box" style="margin-top:5mm"><h2>Notes</h2><div class="lines"><div></div><div></div></div></div>
''', 4))
    # 5 weekly spending
    wk = "".join(f'<div><h2>Week {i}</h2>{table(["Date","Where / What","Amount"],7)}</div>' for i in range(1,5))
    pages.append(page("Weekly Spending", "Write every purchase — awareness changes habits", f'<div class="grid2" style="gap:5mm">{wk}</div><div class="box" style="margin-top:5mm"><h2>Weekly spending limit</h2><div class="lines"><div></div></div></div>', 5))
    # 6 savings goals
    goals = "".join('''<div class="box"><h2>Goal</h2><div class="lines"><div></div></div><div class="lbl" style="margin-top:2mm">Target / by when</div><div class="lines"><div></div></div><div class="lbl" style="margin-top:2mm">Progress</div><div style="display:flex;gap:1.2mm">'''+ '<div style="flex:1;height:5mm;border:1.2px solid var(--sage);border-radius:1mm"></div>'*10 + '</div></div>' for _ in range(6))
    pages.append(page("Savings Goals", "Colour in a block for every 10% saved", f'<div class="grid2" style="gap:5mm">{goals}</div>', 6))
    # 7 sinking funds
    pages.append(page("Sinking Funds", "Save a little each month for known big expenses", f'''
{table(["Fund (car, gifts, travel…)","Target","Monthly","Jan","Feb","Mar","Apr","May","Jun"],10)}
<div style="height:4mm"></div>
{table(["Fund","Target","Monthly","Jul","Aug","Sep","Oct","Nov","Dec"],10)}
''', 7, mo=False))
    # 8 debt
    pages.append(page("Debt Payoff", "Snowball or avalanche — pick one and stay with it", f'''
{table(["Debt","Balance","Rate %","Min. payment","Extra","Due"],9)}
<h2 style="margin-top:5mm">Payoff log</h2>{table(["Date","Debt","Paid","New balance","Date","Debt","Paid","New balance"],9)}
''', 8))
    # 9 no spend
    cells = "".join(f'<div style="border:1.2px solid var(--sage);border-radius:2mm;background:#fff;height:19mm;padding:1.5mm 2mm;font-size:8pt;color:#66746b">{d}</div>' for d in range(1,32))
    pages.append(page("No-Spend Days", "Colour a day when you spend nothing extra", f'<div style="display:grid;grid-template-columns:repeat(7,1fr);gap:2mm">{cells}</div><div class="box" style="margin-top:5mm"><h2>Total no-spend days</h2><div class="lines"><div></div></div></div>', 9))
    # 10 review
    pages.append(page("Monthly Review", "Look back, learn, and plan the next month", '''
<div class="grid2"><div class="box"><h2>Wins</h2><div class="lines"><div></div><div></div><div></div><div></div></div></div>
<div class="box"><h2>Challenges</h2><div class="lines"><div></div><div></div><div></div><div></div></div></div></div>
<div class="grid3" style="margin-top:4mm">
<div class="box"><div class="lbl">Total saved</div><div class="lines"><div></div></div></div>
<div class="box"><div class="lbl">Debt paid</div><div class="lines"><div></div></div></div>
<div class="box"><div class="lbl">Biggest expense</div><div class="lines"><div></div></div></div></div>
<div class="box" style="margin-top:4mm"><h2>What will I change next month?</h2><div class="lines"><div></div><div></div><div></div></div></div>
<div class="box" style="margin-top:4mm"><h2>Checklist</h2><p class="rule"><span class="cb"></span>All bills paid &nbsp; <span class="cb"></span>Savings transferred &nbsp; <span class="cb"></span>Receipts reviewed<br><span class="cb"></span>Next month income planned &nbsp; <span class="cb"></span>Goals updated</p></div>
''', 10))
    css = CSS % dict(w=w, h=h, rh=rh)
    html = f"<!doctype html><html><head><meta charset='utf-8'><style>{css}</style></head><body>{''.join(pages)}</body></html>"
    (OUT / f"planner_{size}.html").write_text(html)

OUT.mkdir(parents=True, exist_ok=True)
for s in SIZES:
    build(s)
print("ok")
