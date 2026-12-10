"""Builds vm-numeracy/chapter-1.html, the 2027 Chapter 1 deck.

2027 brief (Dec 2026):
- Skills slides are Worked example / Your turn / Continue with (don't label them
  I do, we do, you do). The worked example shows the working only, one operation per line, revealed a step at a time. No problem-solving
  cycle on skills slides.
- "Your turn" has a Show answers button: final answers only, no working. Separate
  the answers with |. The A key does the same, and also works on task slides.
- 2027 uses the coursebook, and students fill it in. Worked examples and Your turn
  questions ARE coursebook questions, keep the book's letters, and show where to
  write. "Continue with" is the rest of that section. All three on a slide must come
  from the same activity on the same page. Between them, every question in
  1D to 1N is used once. Never list the leftover questions: this site is public and
  the book is copyright. Worksheets are parked for 2028, so nothing links to them.
- Fractions are taught as division too: each fraction slide shows the fraction method,
  then the same question typed in brackets, e.g. (3 ÷ 2) × (4 ÷ 2) (the calc argument).
- Fermi, research and problem slides don't list the four-stage cycle. They say "Use
  the problem-solving cycle" (students have it as a printed double page) and list
  every condition and number under "What you need to know".
- Every Fermi, research question and problem has an extension.

Run from tools/:  python3 build_ch1.py
The viewer (navigation script) is kept from the existing chapter-1.html.
Markup: {3/8} = stacked fraction; ("+", [..], "total") = stacked column sum.
"""
import json, math, re, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
DECK = ROOT / "vm-numeracy" / "chapter-1.html"
FR = r'<span class="fr"><span>\1</span><span>\2</span></span>'


def fx(t):
    return re.sub(r"\{([^{}/]+)/([^{}/]+)\}", FR, t)


def col(op, nums, res):
    rows = "".join(f'<tr><td class="op">{op if i == len(nums) - 1 else ""}</td><td>{n}</td></tr>'
                   for i, n in enumerate(nums))
    return f'<table class="col">{rows}<tr class="res"><td class="op"></td><td>{res}</td></tr></table>'


S = []  # slides


def add(sid, html, toc, sec=None, li=False, dark=False):
    S.append(dict(id=sid, html=html.strip(), toc=toc, sec=sec, li=li, dark=dark))


def li_slide(sid, sec, eyebrow, title, intention, criteria):
    add(sid, f'''<p class="eyebrow">{eyebrow}</p>
<h1>{title}</h1>
<div class="row" style="margin-top:56px;">
<div class="box rise"><h3>Learning intention</h3><p>{intention}</p></div>
<div class="box rise d1"><h3>Success criteria</h3><ul>{"".join(f"<li>{fx(c)}</li>" for c in criteria)}</ul></div>
</div>
<p class="backlink"><a href="#1">← Chapter 1 contents</a></p>''', title, sec=sec, li=True, dark=True)


def we(sid, eyebrow, title, n, ref, q, steps, ans, yref, nyt, answers, rest="", fs=38, svg="", calc=(), rule=""):
    """ref / yref: where students write it in the coursebook. rest: what is left of that section ("" = no bar).
    calc: the same question typed as divisions in brackets, for calculators with no fraction option.
    rule: the one method to remember, shown above the question on both sides' shared heading."""
    rl = f'<p class="rule">{fx(rule)}</p>\n' if rule else ""
    bar = f'<p class="youdo"><b>Continue with</b> {rest}</p>\n' if rest else ""
    qs = "".join(f'<p class="q">{fx(x)}</p>\n' for x in q)
    st = "".join(f'<div class="step">{col(*x)}</div>\n' if isinstance(x, tuple) else f'<p class="step">{fx(x)}</p>\n' for x in steps)
    ys = "".join(f'<p class="q">{fx(x)}</p>\n' for x in nyt)
    if calc:
        st += ('<div class="nofr"><p class="step nh">If your calculator doesn’t have a fraction option</p>\n'
               + "".join(f'<p class="step">{fx(x)}</p>\n' for x in calc) + "</div>\n")
    al = "".join(f"<span>{fx(x.strip())}</span>" for x in answers.split("|"))
    many = "s" if "|" in answers else ""
    add(sid, f'''<p class="eyebrow">{eyebrow}</p>
<h2>{title}</h2>
{rl}<div class="pair">
<div class="we wk" style="--wfs:{fs}px">
<p class="tag">Worked example {n}<span class="bk">Fill in {ref.replace("p. ", "p.&nbsp;")}</span></p>
{qs}{svg}{st}<p class="cue">Click or press → for the next step</p>
<p class="ans">{fx(ans)}</p>
</div>
<div class="yt">
<p class="tag">Your turn {n}<span class="bk">Fill in {yref.replace("p. ", "p.&nbsp;")}</span></p>
{ys}<div class="av"><button type="button" class="abtn" aria-expanded="false">Show answer{many}</button><p class="yt-ans">{al}</p></div>
{bar}</div>
</div>''', title)




# Google Drive files. /copy makes Google ask "Make a copy?", so each student works in their own file.
BBQ_COPY = "https://docs.google.com/spreadsheets/d/1VUnpUdRXWQ0S95s_GBr507wObgXANXjN7uisGiYY7Ew/copy"
AT1_DOC = "https://docs.google.com/document/d/1OPHjTy639-ADEdSDriSvuEtW4mMeE7WrzHPgaDKYOPc/edit"


def task(sid, lesson, kind, title, q, facts, ext, answers, table=None, link=None):
    """A Fermi, research or problem slide. facts: every condition and number students need, so nobody has to
    hunt for it. The cycle is never listed here: students use the printed double page."""
    qs = "".join(f'<p class="q">{fx(x)}</p>' for x in q)
    tb = ""
    if table:
        h, *rows = table
        tb = ('<table class="ft"><tr>' + "".join(f"<th>{x}</th>" for x in h) + "</tr>"
              + "".join("<tr>" + "".join(f"<td>{fx(x)}</td>" for x in row) + "</tr>" for row in rows) + "</table>")
    fl = "<ul>" + "".join(f"<li>{fx(x)}</li>" for x in facts) + "</ul>"
    lk = f'<a class="gfile" href="{link[2]}" target="_blank" rel="noopener"><b>{link[0]}</b><span>{link[1]} ↗</span></a>\n' if link else ""
    add(sid, f'''<p class="eyebrow">{lesson} · {kind}</p>
<h2>{title}</h2>
<div class="task">
<div class="tq">{qs}<div class="ext"><h3>Extension</h3>{"".join(f"<p>{fx(x)}</p>" for x in ext)}</div></div>
<div class="tf"><div class="facts"><h3>What you need to know</h3>{tb}{fl}</div>
{lk}<div class="psc"><b>Use the problem-solving cycle</b><span>Work on your double-page printout</span></div></div>
</div>
<p class="yt-ans">{fx(answers)}</p>''', f"{lesson.split(' ')[0]} {kind}: {title}")


# ------------------------------------------------------------------ cover
add("ch1-cover", "@@COVER@@", "Doing the Numbers", li=True, dark=True)

# ------------------------------------------------------------------ section 1 (L7)
E = "L7 · Solving problems"
li_slide("s1-li", "sec-1", "L7 · Book pp. 6–9 · Activities 1C, 1D", "Solving problems",
         "We are learning to use BODMAS with all four operations, and to solve a real problem in four stages.",
         ["I can do one operation at a time, in the right order", "I can write a shopping order as one sum",
          "I can use all four stages of the problem-solving cycle", "I can estimate first, then check my answer makes sense"])
we("s1-we1", E, "BODMAS: × and ÷ before + and −", 1, "1D Q1 b, p. 9", ["b) 3 + 7 + 3 × 7"],
   ["= 3 + 7 + 21", "= 10 + 21", "= 31"], "= 31",
   "1D Q1 e, f, p. 9", ["e) 46 × 72 + 12.5", "f) 2,000 ÷ 40 ÷ 5"],
   "e) 3,324.5 | f) 10", "", 44)
we("s1-we2", E, "BODMAS with money", 2, "1D Q1 g, p. 9", ["g) Change from $100 for 7 items at $12.50"],
   ["100 − 7 × 12.50", "= 100 − 87.50", "= 12.50"], "$12.50 change",
   "1D Q1 m, p. 9", ["m) 70 litres of petrol cost $126. What is the price per litre?"],
   "$1.80 per litre", "", 44)
we("s1-we3", E, "Pay with overtime", 3, "1D Q1 l, p. 9", ["l) 16 hours at $18, plus 4 hours at time and a half"],
   ["16 × 18 + 4 × 18 × 1.5", "= 288 + 4 × 18 × 1.5", "= 288 + 72 × 1.5", "= 288 + 108", "= 396"], "$396",
   "1D Q1 k, p. 9", ["k) 24 hours at $15"],
   "$360", "The rest of 1D: Q1 a, c, d, h, i, j, n–r and Q2", 42)

CYC = [("1. Identify the maths", "#1f7a6e", "Find, identify and interpret the numerical information. Look for:",
        "numbers · words · images · quantities · symbols · measures · dimensions · shapes · sizes · directions · angles · times · patterns · sequences · ratios · questions · problems · data · proportions · formulae"),
       ("2. Act on and use maths", "#f6c21a", "Do the estimates or calculations or actions, and apply suitable technologies. Such as:",
        "estimating · measuring · calculating · comparing · analysing · solving · making · sketching &amp; drawing · designing · rendering · constructing · building"),
       ("4. Communicate &amp; report", "#a84b16", "Communicate the results and findings using a range of methods and media. Consider:",
        "selecting · explaining · describing · summarising · graphing · evaluating · words · numbers · format · method · media · technologies"),
       ("3. Evaluate and reflect", "#1f2326", "Check that the right information is being used and the right maths has been done.",
        "Did I perform the appropriate steps? · Does my answer seem correct? · Is the result close to my estimate? · How can I double-check? · Did I apply the correct tools? · What did I do well? · What do I need to improve?")]
add("s1-cycle", '''<p class="eyebrow">For Fermi, research and problem-solving tasks</p>
<h2 style="font-size:64px;margin-bottom:28px;">The 4-stage problem-solving cycle</h2>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:24px;flex:1;">''' + "".join(
    f'<div class="box" style="background:#fffdf8;border-top:10px solid {c};padding:26px 32px;"><h3 style="color:#1f2326;font-size:36px;margin:0 0 8px;">{h}</h3><p style="font-size:25px;margin:0 0 6px;color:#3d4448;">{a}</p><p style="font-size:24px;margin:0;color:#1f2326;">{b}</p></div>'
    for h, c, a, b in CYC) + "</div>", "The 4-stage problem-solving cycle")

add("l7-model", '''<p class="eyebrow">L7 · Research question · 1C problem a (p. 7) · Solved together</p>
<h2>What would a fish and chips dinner cost?</h2>
<div class="we wk model" style="--wfs:31px">
<div class="stages2">
<div class="stp"><p class="step"><b>1 Identify the maths</b></p>
<p class="step">• Find: the total cost for a family of 4</p>
<p class="step">• 4 fish, 2 large chips, 4 drinks</p>
<p class="step">• We need: real prices from a menu</p></div>
<div class="stp"><p class="step"><b>2 Act on and use maths</b></p>
<p class="step">Estimate: 4 × $15 = $60</p>
<p class="step">4 × 9.50 + 2 × 8 + 4 × 3</p>
<p class="step">= 38 + 2 × 8 + 4 × 3</p>
<p class="step">= 38 + 16 + 4 × 3</p>
<p class="step">= 38 + 16 + 12</p>
<p class="step">= 54 + 12</p>
<p class="step">= 66</p></div>
<div class="stp"><p class="step"><b>3 Evaluate and reflect</b></p>
<p class="step">• $66 is close to my $60 estimate</p>
<p class="step">• Everyone has fish and a drink</p></div>
<div class="stp"><p class="step"><b>4 Communicate &amp; report</b></p>
<p class="step">A fish and chips dinner for our family of 4 costs about $66.</p></div>
</div>
<p class="cue">Click or press → for the next step</p>
</div>
<p class="nt" style="margin-top:18px">These prices are made up. You will use real ones.</p>''', "L7 Research question, solved together: fish and chips dinner")
task("l7-task", "L7 · 1C problem a (p. 7)", "Research question", "Your turn: your family’s order",
     ["What would a fish and chips dinner cost for your family?", "Write the whole order as one BODMAS sum."],
     ["Everyone in your family gets a meal", "Include every item: fish, chips, drinks and any extras", "Estimate first, then look up the prices",
      "Use a real menu from a shop near you, and name the shop"],
     ["Is a family pack cheaper? Write both orders as single BODMAS sums and find the saving per person."],
     "Check: estimate first, real prices with the shop named, one operation per line, a full-sentence answer.")

# ------------------------------------------------------------------ section 2 (Step Up)
E = "Step Up revision · Addition and subtraction"
li_slide("s2-li", "sec-2", "Step Up revision · Book pp. 10–11 · Activity 1E", "Addition and subtraction",
         "We are learning to add and subtract whole numbers, decimals and negative numbers.",
         ["I can line up the decimal points", "I can set out a sum that adds and subtracts", "I can add and subtract with negative numbers"])
we("s2-we1", E, "Adding: line up the decimal points", 1, "1E first example, p. 11", ["55 + 667.5 + 2,000 + 25"],
   [("+", ["55.0", "667.5", "2,000.0", "25.0"], "2,747.5")], "= 2,747.5",
   "1E Q1, p. 11", ["Q1) 53 + 556 + 3,500 + 11.55"],
   "4,120.55", "", 44)
we("s2-we2", E, "Adding and subtracting together", 2, "1E second example, p. 11", ["145 − 56 + 258 − 210"],
   [("+", ["145", "258"], "403"), ("+", ["56", "210"], "266"), ("−", ["403", "266"], "137")], "= 137",
   "1E Q2, p. 11", ["Q2) 1,000 − 520 + 48.5 − 125 − 90"],
   "313.5", "", 34)

# ------------------------------------------------------------------ section 3 (Step Up)
E = "Step Up revision · Multiplication and division"
li_slide("s3-li", "sec-3", "Step Up revision · Book pp. 12–15 · Activities 1F, 1G", "Multiplying and dividing",
         "We are learning to multiply and divide whole numbers, decimals and negative numbers.",
         ["I can use a written method to multiply", "I can carry a remainder when I divide", "I can tell if the answer is positive or negative"])
we("s3-we1", E, "Multiplying larger numbers", 1, "1F g, p. 13", ["g) 13 × 11"],
   ["13 × 10 = 130", "13 × 1 = 13", ("+", ["130", "13"], "143")], "= 143",
   "1F h, o, p. 13", ["h) 24 × 6", "o) seven times forty-six"],
   "h) 144 | o) 322", "", 44)
we("s3-we2", E, "Multiplying negatives and decimals", 2, "1F i, p. 13", ["i) 35 × −15"],
   ["35 × 10 = 350", "35 × 5 = 175", "350 + 175 = 525", "Different signs, so the answer is negative", "−525"], "= −525",
   "1F j, k, p. 13", ["j) 0.50 × 20", "k) −20 × −12"],
   "j) 10 | k) 240", "The rest of 1F: a–f, l, m, n, p", 42)
we("s3-we3", E, "Dividing with a carry", 3, "1G c, p. 15", ["c) 75 ÷ 5"],
   ["7 ÷ 5 = 1 remainder 2", "Carry the 2 to make 25", "25 ÷ 5 = 5", "75 ÷ 5 = 15"], "= 15",
   "1G e, h, p. 15", ["e) 45 ÷ 3", "h) 144 ÷ 12"],
   "e) 15 | h) 12", "", 44)
we("s3-we4", E, "Dividing negatives and decimals", 4, "1G k, p. 15", ["k) −75 ÷ 37.5"],
   ["37.5 × 2 = 75", "75 ÷ 37.5 = 2", "Different signs, so the answer is negative", "−2"], "= −2",
   "1G l, n, p. 15", ["l) 7.5 ÷ 5", "n) −110 ÷ −11"],
   "l) 1.5 | n) 10", "The rest of 1G: a, b, d, f, g, i, j, m, o–t", 42)

# ------------------------------------------------------------------ section 4 (L8-L10)
E = "L8 · Fractions and decimals"
li_slide("s4-li", "sec-4", "L8 to L10 · Book pp. 16–19 · Activities 1H, 1I, 1J", "Fractions and ratios",
         "We are learning to calculate with fractions, with or without a fraction button, and to use ratios and rates in real situations.",
         ["I can change fractions to decimals and back", "I can multiply, divide and add fractions", "I can type a fraction as a division in brackets",
          "I can write a ratio as a percentage", "I can work out a rate with its units"])
we("s4-we1", E, "A fraction is a division: top ÷ bottom", 1, "1H columns 2 and 3, p. 16", ["{11/3} as a decimal, and 2.50 as a fraction"],
   ["{11/3} = 11 ÷ 3", "= 3.67", "2.50 = 2 {50/100}", "= 2 {1/2}", "= {5/2}", "Check: 5 ÷ 2 = 2.5"], "3.67 and {5/2}",
   "1H columns 4 and 5, p. 16", ["{9/10} as a decimal", "0.50 as a fraction"],
   "{9/10} = 0.9 | 0.50 = {1/2}", "The rest of the 1H table", 35)
we("s4-we2", E, "Multiplying fractions", 2, "1I b, p. 17", ["b) {3/7} × {9/7}"],
   ["= {27/49}"], "= {27/49} or 0.55",
   "1I c, d, p. 17", ["c) 0.25 × {3/2}", "d) {1/4} × 0.75"],
   "c) {3/8} or 0.375 | d) {3/16} or 0.1875", "", 44,
   calc=["(3 ÷ 7) × (9 ÷ 7)", "= 0.55", "Check: 27 ÷ 49 = 0.55"])
we("s4-we3", E, "Dividing fractions", 3, "1I e, p. 17", ["e) {4/5} ÷ {5/4}"],
   ["= {4/5} × {4/5}", "= {16/25}"], "= {16/25} or 0.64",
   "1I h, p. 17", ["h) 0.5 ÷ 1.5 × {5/2}"],
   "{5/6} or 0.83", "", 40,
   calc=["(4 ÷ 5) ÷ (5 ÷ 4)", "= 0.8 ÷ 1.25", "= 0.64", "No brackets gives 0.04, which is wrong"])
we("s4-we4", E, "Fractions, decimals and percentages together", 4, "1I a, p. 17", ["a) {1/2} + 0.5 + 50%"],
   ["= {1/2} + {1/2} + {1/2}", "= {3/2}", "= 1 {1/2}"], "= 1 {1/2} or 1.5",
   "1I g, p. 17", ["g) 46.5 × {7/4} − {20/2}"],
   "71.375", "The rest of 1I: f", 33,
   calc=["(1 ÷ 2) + 0.5 + (50 ÷ 100)", "= 0.5 + 0.5 + 0.5", "= 1.5"])
task("l8-task", "L8 · 1C problem b (p. 7)", "Research question", "Dinner for 4 with $10",
     ["What would you buy to cook a dinner for you and 3 friends?", "Find the total cost and the cost per person."],
     ["4 people, and everyone gets a full serve", "The most you can spend is $10", "Estimate first, then use real supermarket prices",
      "If you use part of a packet, only count that fraction of its price", "{1/4} of a $6 packet is (1 ÷ 4) × 6 = $1.50"],
     ["Scale your meal to feed 10. Which packets won’t split evenly, and what does it really cost at the checkout?"],
     "Check: fractions of packets costed correctly, total $10 or less, and at the checkout you pay for whole packets.")
E = "L9 · Ratios and rates"
we("s4-we5", E, "Big amounts of money", 1, "1J Q1 b, p. 19", ["b) $250,000 in words and as a fraction of a million"],
   ["Two hundred and fifty thousand dollars", "250,000 ÷ 1,000,000 = 0.25", "{1/4} = 1 ÷ 4 = 0.25"], "A quarter of a million dollars",
   "1J Q1 a, c, p. 19", ["a) $7 {1/2} million", "c) $125,000"],
   "a) Seven and a half million dollars | c) One eighth of a million dollars", "The rest of 1J Q1: d, e, f", 40)
we("s4-we6", E, "Ratios and percentages", 2, "1J Q2 c, p. 19", ["c) $7 out of every $20"],
   ["Ratio: 7 : 20", "7 ÷ 20 = 0.35", "0.35 × 100 = 35"], "7 : 20 and 35%",
   "1J Q2 a, b, p. 19", ["a) A 10th of every dollar", "b) One in four dollars"],
   "a) 1 : 10 and 10% | b) 1 : 4 and 25%", "The rest of 1J Q2: d, e, f", 44)
we("s4-we7", E, "Rates", 3, "1J Q3 b, e, p. 19", ["b) 60 km at 90 km/h. How long?", "e) 712 hot dogs in 16 hours. How many per hour?"],
   ["b) 60 ÷ 90 = {2/3} hour", "{2/3} × 60 = (2 ÷ 3) × 60", "= 40 minutes", "e) 712 ÷ 16 = 44.5", "44.5 per hour"], "b) 40 minutes &nbsp;&nbsp; e) 44.5 per hour",
   "1J Q3 a, f, p. 19", ["a) 100 km at 50 km/h. How long?", "f) 54 coffees in 150 minutes. How many per hour?"],
   "a) 2 hours | f) 21.6 per hour", "The rest of 1J Q3: c, d, g, h, i", 40)
task("l9-task", "L9 · 1C problem e (p. 7)", "Fermi problem", "How long would it take you to walk 10 km?",
     ["a) How long would it take you?", "b) When would you ever need to walk that far?"],
     ["10 km = 10,000 m", "Time yourself walking 20 m at your normal speed", "Assume you keep that speed the whole way, with no breaks",
      "No searching until you have an answer. Then check with a map app"],
     ["A marathon is 42.195 km. What average speed finishes it in 5 hours, in km/h and in m/s?"],
     "Answers: 10,000 ÷ 20 = 500 lots. At 18 seconds per 20 m: 500 × 18 = 9000 s = 2.5 hours, which is 4 km/h. Extension: 42.195 ÷ 5 = 8.4 km/h, or 2.3 m/s.")
task("l10-task", "L10 · Example 3 (p. 18)", "Problem-solving task", "Sami’s pies: mini or maxi?",
     ["a) For each pie, find the ratio of meat and gravy weight to total weight.", "b) For each pie, find the ratio of meat and gravy cost to selling price.",
      "c) Which pie is better for Sami to sell? What else would you need to know?", "d) How many of each pie would he need to sell to make $220 profit?"],
     ["Meat and gravy costs Sami 40c for every 50 g", "Profit = selling price − meat and gravy cost", "Ignore all other costs for now"],
     ["Sami has 10 kg of meat and gravy, sells every pie, and must make at least 10 of each. What mix makes the most profit?"],
     "Answers: a) Mini 150 : 200 = 3 : 4, Maxi 350 : 500 = 7 : 10. b) Mini $1.20 : $2 = 3 : 5, Maxi $2.80 : $5 = 14 : 25. c) Maxi: $2.20 profit, not 80c. d) 275 minis or 100 maxis. Extension: 13 minis and 23 maxis, $61.",
     table=[["", "Mini", "Maxi"], ["Selling price", "$2", "$5"], ["Total weight", "200 g", "500 g"], ["Meat and gravy", "150 g", "350 g"]])

def pie_svg(cx, cy, r, deg, big, small, name):
    """Two-part pie chart. deg = angle of the first part, clockwise from 12 o'clock."""
    def pt(a, k=1.0):
        a = math.radians(a - 90)
        return cx + k * r * math.cos(a), cy + k * r * math.sin(a)
    x, y = pt(deg)
    (bx, by), (sx, sy) = pt(deg / 2, .62), pt(deg + (360 - deg) / 2, .6)
    txt = lambda X, Y, rows, c: "".join(
        f'<text x="{X:.0f}" y="{Y + (i - (len(rows) - 1) / 2) * 27 + 8:.0f}" text-anchor="middle" font-size="23" font-weight="700" fill="{c}">{t}</text>' for i, t in enumerate(rows))
    return (f'<path d="M{cx} {cy}L{cx} {cy - r}A{r} {r} 0 {int(deg > 180)} 1 {x:.1f} {y:.1f}Z" fill="#1f7a6e" stroke="#fffdf8" stroke-width="4"/>'
            f'<path d="M{cx} {cy}L{x:.1f} {y:.1f}A{r} {r} 0 {int(deg <= 180)} 1 {cx} {cy - r}Z" fill="#f6c21a" stroke="#fffdf8" stroke-width="4"/>'
            + txt(bx, by, big, "#fffdf8") + txt(sx, sy, small, "#1f2326")
            + f'<text x="{cx}" y="{cy + r + 36}" text-anchor="middle" font-size="28" font-weight="800" fill="#1f2326">{name}</text>')


def pies_answer():
    """Finished charts for L10 Part 2, shown with the A key."""
    g, base, top = [], 590, 340
    px = (base - top) / 5  # pixels per dollar
    for d in range(6):
        y = base - d * px
        g.append(f'<line x1="90" x2="640" y1="{y:.0f}" y2="{y:.0f}" stroke="{"#1f2326" if d == 0 else "#d9c98a"}" stroke-width="{3 if d == 0 else 2}"/>'
                 f'<text x="78" y="{y + 8:.0f}" text-anchor="end" font-size="23" fill="#1f2326">${d}</text>')
    for x, name, cost, profit in ((170, "Mini", 1.2, .8), (410, "Maxi", 2.8, 2.2)):
        for lo, hi, c, t, lab in ((0, cost, "#1f7a6e", "#fffdf8", f"Cost ${cost:.2f}"), (cost, cost + profit, "#f6c21a", "#1f2326", f"Profit ${profit:.2f}")):
            g.append(f'<rect x="{x}" y="{base - hi * px:.1f}" width="170" height="{(hi - lo) * px:.1f}" fill="{c}" stroke="#fffdf8" stroke-width="3"/>'
                     f'<text x="{x + 85}" y="{base - (hi + lo) / 2 * px + 8:.0f}" text-anchor="middle" font-size="22" font-weight="700" fill="{t}">{lab}</text>')
        g.append(f'<text x="{x + 85}" y="{base + 34}" text-anchor="middle" font-size="28" font-weight="800" fill="#1f2326">{name}</text>')
    return ('<svg role="img" aria-label="Pie charts. Mini: meat and gravy 270 degrees, pastry 90 degrees. Maxi: meat and gravy 252 degrees, pastry 108 degrees. '
            'Bar chart. Mini: cost $1.20, profit $0.80. Maxi: cost $2.80, profit $2.20." viewBox="0 0 800 640" width="800" height="640" '
            'font-family="Nunito Sans, Arial, sans-serif" style="display:block;margin:0 auto">'
            + pie_svg(200, 135, 125, 270, ["Meat and", "gravy", "75%", "270°"], ["Pastry", "25%", "90°"], "Mini")
            + pie_svg(590, 135, 125, 252, ["Meat and", "gravy", "70%", "252°"], ["Pastry", "30%", "108°"], "Maxi")
            + "".join(g) + "</svg>")


task("l10-charts", "L10 · Example 3 (p. 18)", "Part 2: make the charts", "Show Sami the numbers",
     ["e) Copy the table and fill in the gaps.", "f) Draw a pie chart for each pie, showing meat and gravy, and pastry.",
      "g) Draw a bar chart with one bar for each pie. Split each bar into cost and profit.",
      "h) Which pie has the bigger share of filling? Which makes more profit? Which chart would you show Sami, and why?"],
     ["Pastry is everything that isn’t meat and gravy", "Pie chart angle = part ÷ total × 360°", "Bar chart: start at $0 and go up in $1 steps",
      "Use a compass, protractor and grid paper, or a spreadsheet"],
     ["Draw a line graph of profit for 0 to 300 of each pie. Where does each line reach $220?"],
     pies_answer() + '<span style="display:block;font-size:27px;line-height:1.35">e) Pastry is 50 g and 150 g. Costs and profits are on the bar chart. h) Mini has the bigger share of filling. Maxi makes more profit. Extension: mini at 275 pies, maxi at 100.</span>',
     table=[["", "Mini", "Maxi"], ["Total weight", "200 g", "500 g"], ["Meat and gravy", "150 g", "350 g"], ["Pastry", "?", "?"],
            ["Selling price", "$2", "$5"], ["Meat and gravy cost", "?", "?"], ["Profit", "?", "?"]])

# ------------------------------------------------------------------ section 5 (L11-L13)
E = "L11 · Percentages of amounts"
li_slide("s5-li", "sec-5", "L11 to L13 · Book pp. 20–23 · Activities 1K, 1L", "Percentages",
         "We are learning to calculate percentages of amounts and percentage change.",
         ["I can match a percentage to its fraction and decimal", "I can turn a percentage into a decimal, then multiply",
          "I can use percentages with BODMAS", "I can use difference ÷ start to find a percentage change"])
PIE = '''<svg aria-label="A circle cut into 8 equal parts with 1 part coloured" width="290" height="290" viewBox="-105 -105 210 210" style="position:absolute;right:50px;bottom:170px"><circle r="100" fill="#fffdf8" stroke="#1f2326" stroke-width="3"/><path d="M0 0 L0 -100 A100 100 0 0 1 70.7 -70.7 Z" fill="#1f7a6e"/><path d="M0 -100V100M-100 0H100M-70.7 -70.7L70.7 70.7M-70.7 70.7L70.7 -70.7" stroke="#1f2326" stroke-width="3"/></svg>'''
we("s5-we1", E, "Percentages as parts of a shape", 1, "1K Q1 d, p. 21", ["d) Colour 12.5% of the circle"],
   ["12.5 ÷ 100 = 0.125", "{1/8} = 1 ÷ 8 = 0.125", "Cut it into 8 equal parts", "Colour 1 part" + PIE], "12.5% = 1 part out of 8",
   "1K Q1 a, e, p. 21", ["a) Colour 25% of the square", "e) Colour 40% of the rectangle"],
   "a) 1 part out of 4 | e) 2 parts out of 5", "The rest of 1K Q1: b, c, f", 40)
OF = "<b>“Of” means ×.</b> Turn the percentage into a decimal, then multiply."
we("s5-we2", E, "Percentage of an amount", 2, "1K Q2, the 250 row, p. 21", ["10% of 250", "7.5% of 250"],
   ["10 ÷ 100 = 0.1", "0.1 × 250 = 25", "7.5 ÷ 100 = 0.075", "0.075 × 250 = 18.75"], "25 and 18.75",
   "1K Q2, the 500 row, p. 21", ["10%, 5%, 7.5% and 40% of 500"],
   "10%: 50 | 5%: 25 | 7.5%: 37.5 | 40%: 200", "The rest of the 1K Q2 table", 42, rule=OF)
task("l11-task", "L11 · Keep this for AT1", "Fermi problem", "Who is coming to your party?",
     ["a) How many people will actually come?", "b) How many of them will be vegetarian?"],
     ["You invite 50 people", "Not everyone will come. Choose a percentage and say why", "Assume about 1 in 8 people is vegetarian", "“Of” means ×. 60% of 50 is 0.6 × 50",
      "Round to whole people", "No searching"],
     ["Anywhere from 60% to 90% of people might come. At $25 a head, what is the smallest and largest amount the party could cost?"],
     "One good answer: 0.8 × 50 = 40 guests, and 40 ÷ 8 = 5 vegetarians. Extension: 0.6 × 50 = 30 and 30 × $25 = $750. 0.9 × 50 = 45 and 45 × $25 = $1,125.")
E = "L12 · Percentage change"
we("s5-we3", E, "Percentage off and percentage on", 1, "1L Q1 c, p. 23", ["c) $40,000 − 25%"],
   ["25 ÷ 100 = 0.25", "0.25 × 40,000 = 10,000", "40,000 − 10,000", "= 30,000"], "= $30,000",
   "1L Q1 a, k, p. 23", ["a) 75% of $500", "k) $100 + 100%"],
   "a) $375 | k) $200", "1L Q1 b, j, l, m", 44, rule=OF)
we("s5-we4", E, "Percentages with BODMAS", 2, "1L Q1 e, p. 23", ["e) $6,000 ÷ 50 + 22.5% of $1,000"],
   ["22.5 ÷ 100 = 0.225", "6,000 ÷ 50 + 0.225 × 1,000", "= 120 + 0.225 × 1,000", "= 120 + 225", "= 345"], "= $345",
   "1L Q1 d, g, p. 23", ["d) 10 × $50 + 20% of $150", "g) $75 × 15% × 25"],
   "d) $530 | g) $281.25", "The rest of 1L Q1: f, h, i", 42, rule=OF)
we("s5-we5", E, "Percentage change", 3, "1L Q2 b, p. 23", ["b) A wage was $12 an hour in 2023 and $18 in 2024"],
   ["Difference = 18 − 12 = 6", "Start = 12", "6 ÷ 12 × 100", "= 0.5 × 100", "= 50"], "It went up: 50% increase",
   "1L Q2 c, e, p. 23", ["c) Height goes from 140 cm to 200 cm", "e) House value goes from $770,000 to $700,000"],
   "c) 42.9% increase | e) 9.1% decrease", "The rest of 1L Q2: a, d, f", 40,
   rule="<b>Percentage change = difference ÷ start × 100.</b> Difference = highest − lowest. Start = the first amount.")
task("l12-task", "L12 · 1C problems c and d (p. 7)", "Research question", "How long to save for a car?",
     ["a) How many weeks would it take you to save for the car?", "b) What changes would you need to make?", "c) Which days and times would you work, and why?"],
     ["You work three 4-hour shifts a week", "Find a real hourly rate for a job you could get now", "Find the real price of a car you would buy",
      "Choose what percentage of your pay you will save. “Of” means ×", "Ignore tax, and assume your pay and the price stay the same"],
     ["The price drops 10%, then rises 10%. Is it back where it started? Prove it with your car."],
     "Check: 12 hours × the hourly rate, a sensible savings percentage, and weeks = price ÷ weekly savings. Extension: no. A $10,000 car drops 0.1 × 10,000 = 1,000 to $9,000, then rises 0.1 × 9,000 = 900 to $9,900. That is 100 ÷ 10,000 × 100 = 1% less than the start.")
task("l13-task", "L13 · Practice for AT1", "Problem-solving task", "BBQ for 100",
     ["a) How many meat and how many vegetarian meals do you need?", "b) Scale both recipes up to feed everyone.",
      "c) Write a shopping list with prices.", "d) Find the total cost and the cost per head."],
     ["You are feeding 100 people, one meal each", "10% of them are vegetarian. “Of” means ×", "Choose one meat recipe and one vegetarian recipe",
      "Each recipe has at least five ingredients", "Use real prices from a local store, and buy whole packets", "For sauces and pickles, estimate how many bottles you need"],
     ["The number of vegetarians goes from 10% to 15%. What is the percentage change in the total cost? Use difference ÷ start × 100."],
     "Check: 0.1 × 100 = 10 vegetarian and 100 − 10 = 90 meat serves, whole packets on the shopping list, cost per head = total ÷ 100.",
     link=("We’re making this in Google Sheets", "Get your own copy of the costing sheet", BBQ_COPY))

# ------------------------------------------------------------------ section 6 (L14-L16)
E = "L14 · Rounding"
li_slide("s6-li", "sec-6", "L14 to L16 · Book pp. 24–27 · Activities 1M, 1N", "Rounding and powers",
         "We are learning to round sensibly, including cash rounding, and to use powers, square roots and Pythagoras’ theorem.",
         ["I can round to whole numbers and decimal places", "I can round cash to the nearest 5 cents",
          "I can calculate with powers and square roots", "I can use Pythagoras to find a length"])
we("s6-we1", E, "Rounding to decimal places", 1, "1M Q1 b, Q2 c, Q3 d, p. 25", ["Q1 b) 24.9 to a whole number", "Q2 c) 19.82 to 1 decimal place", "Q3 d) 11.117 to 2 decimal places"],
   ["Q1 b) next digit 9, round up: 25", "Q2 c) next digit 2, round down: 19.8", "Q3 d) next digit 7, round up: 11.12"], "25, 19.8 and 11.12",
   "1M Q1 d, Q2 d, Q3 c, p. 25", ["Q1 d) 57.3 to a whole number", "Q2 d) 17.58 to 1 decimal place", "Q3 c) 15.246 to 2 decimal places"],
   "Q1 d) 57 | Q2 d) 17.6 | Q3 c) 15.25", "The rest of 1M Q1, Q2 and Q3", 38)
we("s6-we2", E, "Cash rounding to 5 cents", 2, "1M Q4 a, f, p. 25", ["a) $7.96 in cash", "f) 3 items at $7.98 in cash"],
   ["a) ends in 6, round down: $7.95", "f) 7.98 × 3 = 23.94", "ends in 4, round up: $23.95"], "a) $7.95 &nbsp;&nbsp; f) $23.95",
   "1M Q4 c, e, h, p. 25", ["c) $11.52", "e) $0.83", "h) 6 items at $11.52"],
   "c) $11.50 | e) $0.85 | h) $69.10", "The rest of 1M: Q4 b, d, g, i, j and Q5", 40)
task("l14-task", "L14 · Applied (p. 25)", "Fermi problem", "Uncle Elmer’s free petrol",
     ["a) Elmer says the extra 2 cents of petrol is free. Is he right all, some or none of the time?", "b) How much could he save in a year?"],
     ["Elmer always adds 2 cents past an even amount, such as $40.02", "Cash totals are rounded to the nearest 5 cents", "Card payments are charged the exact amount",
      "Assume he fills up once a week", "1 year = 52 weeks"],
     ["Which cents amounts would save him the most?", "If 100 cash customers a day did this, how much would one servo lose in a year?"],
     "Answers: a) Some of the time: only when he pays cash. $40.02 rounds down to $40.00, but a card is charged $40.02. b) One fill a week: 52 × 2c = $1.04. Extension: totals ending in 2 or 7 save 2c. 100 × 2c × 365 = $730.")
E = "L15 · Powers, roots and Pythagoras"
we("s6-we3", E, "Powers", 1, "1N Q1, p. 27", ["4² × 4³ &nbsp;&nbsp; and &nbsp;&nbsp; 2² + 3³"],
   ["4² × 4³ = 4⁵", "= 1,024", "2² + 3³ = 4 + 3³", "= 4 + 27", "= 31"], "1,024 and 31",
   "1N Q1, p. 27", ["50²", "6⁴ ÷ 6²", "3³ − 2²"],
   "50² = 2,500 | 6⁴ ÷ 6² = 36 | 3³ − 2² = 23", "The rest of 1N Q1", 42)
we("s6-we4", E, "Square roots", 2, "1N Q2, p. 27", ["√400 &nbsp;&nbsp; and &nbsp;&nbsp; √10"],
   ["20 × 20 = 400", "√400 = 20", "3 × 3 = 9, so √10 is a bit over 3", "Calculator: √10 = 3.162…", "= 3.16"], "20 and 3.16",
   "1N Q2, p. 27", ["√100", "√4,000", "√4.8"],
   "√100 = 10 | √4,000 = 63.25 | √4.8 = 2.19", "The rest of 1N Q2", 42)
SVG = '''<svg aria-label="A right-angled triangle with short sides of 30 millimetres and 40 millimetres. The longest side is c" width="400" height="290" viewBox="0 0 280 200" style="position:absolute;right:24px;bottom:165px"><path d="M30 160H190V40Z" fill="none" stroke="#1f2326" stroke-width="4"/><path d="M30 160L190 40" stroke="#1f7a6e" stroke-width="6"/><path d="M174 160V144H190" fill="none" stroke="#1f2326" stroke-width="3"/><text x="80" y="188" font-family="Nunito Sans, Arial, sans-serif" font-size="22" fill="#3d4448">40 mm</text><text x="200" y="108" font-family="Nunito Sans, Arial, sans-serif" font-size="22" fill="#3d4448">30 mm</text><text x="86" y="90" font-family="Nunito Sans, Arial, sans-serif" font-size="26" font-weight="700" fill="#1f7a6e">c</text></svg>
'''
we("s6-we5", E, "Pythagoras’ theorem", 3, "1N Q3 i, p. 27", ["i) Short sides of 30 mm and 40 mm. Draw it, then find the longest side"],
   ["c² = a² + b²", "c² = 30² + 40²", "c² = 900 + 1,600", "c² = 2,500", "c = √2,500", "c = 50"], "c = 50 mm",
   "1N Q3 ii, iii, p. 27", ["ii) 12 cm and 15 cm", "iii) 20 cm and 10 cm"],
   "ii) 19.2 cm | iii) 22.4 cm", "The rest of 1N Q3: iv", 40, SVG)
task("l15-task", "L15 · 1C problem h (p. 7)", "Research question", "The roof timber",
     ["Sketch it first.", "a) What shape does the timber make with the upright?", "b) How long does the timber need to be?", "c) What length would you buy, and what would it cost?"],
     ["The upright is 1.5 m tall and totally straight", "The edge of the roof is 2 m away from the upright", "One straight piece of timber joins the upright to the edge of the roof",
      "You can cut a piece shorter, but you can’t join two pieces", "Use real lengths and prices from a hardware store"],
     ["The longest timber you can get is 2.4 m. The upright is still 1.5 m. How far out can the roof go now?"],
     "Answers: a) a right-angled triangle. b) √(1.5² + 2²) = √6.25 = 2.5 m. c) Buy the next length up and say what is left over. Extension: √(2.4² − 1.5²) = √3.51 = 1.87 m.")
task("l16-task", "L16 · Applied (p. 27)", "Problem-solving task", "Jum’s kitchen doors",
     ["Jum is an apprentice cabinet maker. He has to cut four doors.", "a) Sketch each door and find its dimensions.", "b) Fit all four doors onto one sheet. Draw your layout.", "c) What percentage of the sheet is wasted?"],
     ["The sheet is 1,200 mm × 900 mm", "1 cm = 10 mm", "Ignore the width of the saw cuts"],
     ["Jum’s boss adds a fifth door: a square with a 60 cm diagonal. How long is each side?"],
     "Answers: a) squares with sides 50 cm, 40 cm and 34.6 cm; triangle 50 cm by 35 cm with a long side of 61.0 cm. b) 50 + 34.6 + 35 = 119.6 cm across, with the 40 cm door underneath. c) 6175 ÷ 10,800 = 57% used, 43% wasted. Extension: 60 ÷ √2 = 42.4 cm.",
     table=[["Door", "Shape", "Size"], ["1", "Square", "Area 2,500 cm²"], ["2", "Square", "Area 1,600 cm²"], ["3", "Square", "Area 1,200 cm²"], ["4", "Right-angled triangle", "50 cm high, 35 cm wide"]])

# ------------------------------------------------------------------ AT1
add("at1", '''<p class="eyebrow">L17 to L19 · Assessment task 1 · Book pp. 28–31 · Work in pairs</p>
<h1>Party by the Numbers</h1>
<div class="row" style="margin-top:24px;">
<div class="box"><h3>What you will do</h3><ul>
<li><b>Part A:</b> predict your guests, then estimate</li>
<li><b>Part B:</b> work out the food, drinks and total cost</li>
<li><b>Part C:</b> plan four party activities</li>
<li><b>Part D:</b> get three quotes and compare them with doing it yourself</li></ul>
<p class="opentask"><a class="gfile" href="''' + AT1_DOC + '''" target="_blank" rel="noopener"><b>Open the AT1 task sheet ↗</b><span>Everything to do, hand in and how you are marked</span></a></p></div>
<div class="box"><h3>Hand in</h3><ul>
<li>Your costing spreadsheet</li><li>A point-form summary with all working</li><li>The four stages of the problem-solving cycle</li><li>The Problem-Solving &amp; Toolkit page (p. 32)</li></ul>
<h3 style="margin-top:26px">Before L17</h3><ul><li>Have your L11 guest numbers ready</li><li>Ask for emailed quotes by L16. Say it is a school project and don’t book anything</li></ul></div>
</div>
<p class="backlink"><a href="#1">← Chapter 1 contents</a> &nbsp;&nbsp; <a href="index.html">← All chapters</a></p>''', "Party by the Numbers", sec="at1", li=True, dark=True)

# ------------------------------------------------------------------ output
SECS = {s["sec"]: i for i, s in enumerate(S, 1) if s["sec"]}


def item(sec, name, sub):
    return f'<div class="item"><p><a href="#{SECS[sec]}">{name}</a></p><p class="pg">{sub}</p></div>'


S[0]["html"] = f'''<p class="eyebrow">Chapter 1 · Unit 3 · Area of Study 1: Number · Book pp. 1–32</p>
<h1>Doing the Numbers</h1>
<div class="toc">
{item("sec-1", "L7 · Solving problems", "pp. 6–9 · 1C, 1D · Fish and chips dinner")}
{item("sec-5", "L11–L13 · Percentages", "pp. 20–23 · 1K, 1L · BBQ for 100")}
{item("sec-4", "L8–L10 · Fractions, decimals and ratios", "pp. 16–19 · 1H, 1I, 1J · Sami’s pies")}
{item("sec-6", "L14–L16 · Rounding, powers and roots", "pp. 24–27 · 1M, 1N · Jum’s kitchen doors")}
{item("sec-2", "Step Up revision · Addition and subtraction", "pp. 10–11 · 1E")}
{item("sec-3", "Step Up revision · Multiplication and division", "pp. 12–15 · 1F, 1G")}
</div>
<p class="backlink"><a href="#{SECS["at1"]}">L17–L19 · AT1 Party by the Numbers →</a> &nbsp;&nbsp; <a href="start-here.html#1">How this course works</a> &nbsp;&nbsp; <a href="index.html">← All chapters</a></p>'''

CSS = """
/* ch1-2027 start */
.we.wk{flex:1.1;padding:36px 44px;position:relative}
.yt{flex:1}
.we.wk .q{font-size:38px}
.yt .q{font-size:36px}
.we.wk .step{font-size:var(--wfs,38px);line-height:1.3;margin:0 0 10px;color:var(--ink)}
.we.wk .ans{font-size:42px}
.we.wk .cue{margin:auto 0 0}
.we.wk .ans{margin-top:14px}
.we.wk .tag,.yt .tag{display:flex;flex-wrap:wrap;align-items:center;gap:8px 22px}
.bk{font:700 25px/1.25 'Nunito Sans',Arial,sans-serif;text-transform:none;letter-spacing:0;color:var(--ink);background:#ecebe4;border-radius:10px;padding:6px 16px}
.nofr{background:#e7f2ef;border-radius:14px;padding:16px 24px 10px;margin:8px 0 10px;align-self:stretch}
.nofr:has(.nh.hid){visibility:hidden}
.we.wk .nofr .step{font-size:34px;margin:0 0 6px}
.we.wk .nofr .nh{font-size:28px;font-weight:800;color:var(--teal)}
.youdo{margin:auto 0 0;background:var(--ink);color:var(--paper);border-radius:12px;padding:18px 24px;font-size:32px;line-height:1.3}
.youdo b{color:var(--orange);font-family:'Oswald',Arial,sans-serif;font-weight:600;text-transform:uppercase;letter-spacing:.04em;margin-right:12px}
.yt-ans{font-size:30px;line-height:1.4}
.slide.sa .yt-ans{display:block}
.av{display:flex;flex-direction:column;align-items:flex-start;margin:14px 0 18px}
.av .yt-ans{font-size:36px;margin:12px 0 0;padding:14px 22px;align-self:stretch;line-height:1.5}
.av .yt-ans>span{display:inline-block;margin-right:38px}
.abtn{font:700 26px 'Nunito Sans',Arial,sans-serif;color:var(--rust);background:none;border:3px solid var(--rust);border-radius:12px;padding:8px 22px;cursor:pointer}
.abtn:hover{background:#fff3c4}
.abtn:focus-visible{outline:5px solid var(--orange);outline-offset:3px}
body.answers .slide:has(.task) .facts,.slide.sa:has(.task) .facts{visibility:hidden}
.slide:has(.task)>.yt-ans{position:absolute;right:100px;top:236px;width:890px;margin:0;font-size:34px;padding:28px 34px}
.slide:has(.pair) h2,.slide:has(.task) h2,.slide:has(.model) h2{font-size:62px;margin:0 0 26px}
.slide:has(.pair),.slide:has(.task),.slide:has(.model){padding:84px 100px}
.col{margin:2px 0 8px .6em}
.task{display:flex;gap:40px;flex:1;min-height:0}
.tq{flex:1;display:flex;flex-direction:column}
.tq .q{font-size:36px;margin:0 0 18px}
.nt{font-size:28px;color:var(--soft)}
.ext{margin-top:auto;background:#fff3c4;border-left:12px solid var(--orange);border-radius:14px;padding:22px 30px}
.ext h3{font-size:34px;margin:0 0 8px;color:var(--rust);text-transform:uppercase;letter-spacing:.04em}
.ext p{font-size:31px;margin:0 0 8px}
.tf{flex:1.1;display:flex;flex-direction:column;gap:20px;min-height:0}
.facts{flex:1;background:var(--card);border-top:12px solid var(--teal);border-radius:18px;padding:26px 36px}
.facts h3{font-size:36px;margin:0 0 14px;color:var(--teal);text-transform:uppercase;letter-spacing:.04em}
.facts ul{padding-left:34px;margin:0}.facts li{font-size:32px;line-height:1.3;margin:0 0 11px}
.ft{border-collapse:collapse;width:100%;margin:0 0 18px;font-size:32px}
.ft th{font-weight:800;text-align:left;border-bottom:4px solid var(--ink);padding:6px 14px 8px 0}
.ft td{border-bottom:2px solid #d9d6cb;padding:8px 14px 8px 0}.ft td:first-child{font-weight:700}
#l10-charts .ft{font-size:28px;margin-bottom:12px}#l10-charts .ft th,#l10-charts .ft td{padding-top:4px;padding-bottom:4px}
#l10-charts .facts{padding-top:20px}#l10-charts .facts li{font-size:29px;margin-bottom:6px}#l10-charts .tq .q{font-size:34px}
#l10-charts>.yt-ans{top:190px;padding:16px 24px;z-index:2}
.slide.sa#l10-charts .psc,body.answers #l10-charts .psc{visibility:hidden}
.rule{background:var(--orange);color:var(--ink);border-radius:14px;padding:12px 28px;margin:0 0 18px;font-size:34px;align-self:flex-start}
.gfile{display:flex;flex-direction:column;gap:2px;background:#e7f2ef;border:4px solid var(--teal);border-radius:14px;padding:14px 28px;color:var(--ink);text-decoration:none}
.gfile b{font-size:32px;color:var(--teal)}.gfile span{font-size:28px;text-decoration:underline}
.gfile:hover{background:#d3e8e2}.gfile:focus-visible{outline:6px solid var(--orange);outline-offset:3px}
.opentask{margin:26px 0 0}.opentask .gfile{display:inline-flex}.opentask .gfile span{text-decoration:none}
.psc{background:var(--ink);color:var(--paper);border-radius:14px;padding:20px 32px;display:flex;flex-direction:column;gap:2px}
.psc b{font-family:'Oswald',Arial,sans-serif;font-weight:600;font-size:38px;color:var(--orange);text-transform:uppercase;letter-spacing:.03em}
.psc span{font-size:29px}
.we.model{flex:1}
.stages2{columns:2;column-gap:60px}
.stp{break-inside:avoid;margin:0 0 22px}
.stp b{font-family:'Oswald',Arial,sans-serif;font-weight:600;color:var(--teal);font-size:1.15em}
.toc .item p{font-size:32px}
/* ch1-2027 end */
"""


ANS_JS = """function ansFor(i,on){const s=S[i];if(!s.querySelector('.yt-ans'))return;on=s.classList.toggle('sa',on);const b=s.querySelector('.abtn');if(b){b.textContent=b.textContent.replace(/^(Show|Hide)/,on?'Hide':'Show');b.setAttribute('aria-expanded',on)}}
document.getElementById('stage').addEventListener('click',e=>{const b=e.target.closest('.abtn');if(b){ansFor(cur);if(e.detail)b.blur()}});
"""


def main():
    src = DECK.read_text()
    head = src.split('<div id="stage">')[0]
    tail = '<div class="bar l">' + src.split('<div class="bar l">', 1)[1]
    head = re.sub(r"\n/\* worked examples: 4-stage cycle.*?/\* end worked examples \*/\n?", "\n", head, flags=re.S)
    head = re.sub(r"\n/\* ch1-2027 start \*/.*?/\* ch1-2027 end \*/\n?", "\n", head, flags=re.S)
    head = re.sub(r"\n{4,}", "\n\n", head).replace("</style></head>", CSS + "</style></head>")
    body = [f'<section id="{s["id"]}" class="{"slide dark" if s["dark"] else "slide"}" data-n="{i}">\n{s["html"]}\n</section>'
            for i, s in enumerate(S, 1)]
    toc = [{"n": i, "t": re.sub(r"<[^>]+>", "", s["toc"]), "sec": s["sec"], "li": s["li"]} for i, s in enumerate(S, 1)]
    tail = re.sub(r"const SECS=\{.*?\},TOC=\[.*?\];",
                  lambda m: "const SECS=" + json.dumps(SECS) + ",TOC=" + json.dumps(toc) + ";", tail, flags=re.S)
    tail = tail.replace("document.body.classList.toggle('answers');", "ansFor(cur);")
    if "function ansFor(" not in tail:  # Show answers button and A key: this slide only, hidden again on leaving
        tail = tail.replace("function go(i,fromHash,back){", ANS_JS + "function go(i,fromHash,back){", 1)
        tail = tail.replace("S[cur].classList.remove('on');", "if(i!==cur)ansFor(cur,false);S[cur].classList.remove('on');", 1)
    assert "function ansFor(" in tail and "ansFor(cur,false)" in tail and "ansFor(cur);" in tail
    if "S.findIndex(x=>x.id===h)" not in tail:  # links like chapter-1.html#l10-task
        tail = tail.replace("go(cur,true)}", "const k=S.findIndex(x=>x.id===h);go(k<0?cur:k,true)}", 1)
    assert "S.findIndex(x=>x.id===h)" in tail
    DECK.write_text(head + '<div id="stage">\n' + "\n".join(body) + "\n</div>\n" + tail)
    print(len(S), "slides", SECS)


if __name__ == "__main__":
    main()
