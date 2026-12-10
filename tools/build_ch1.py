"""Builds vm-numeracy/chapter-1.html, the 2027 Chapter 1 deck.

2027 brief (Dec 2026):
- Skills slides are Worked example / Your turn / Continue with (don't label them
  I do, we do, you do). The worked example shows the working only, one operation per line, revealed a step at a time. No problem-solving
  cycle on skills slides.
- "Your turn" has a Show answers button: final answers only, no working. Separate
  the answers with |. The A key does the same, and also works on task slides.
- "Continue with" is the coursebook (2027 uses the coursebook; worksheets are parked
  for 2028, so nothing here links to them).
- The four-stage cycle is used only on Fermi, research and problem slides.
  Support fades: L7-L10 modelled prompts, L11-L13 sentence starters, L14-L16 blank.
- Every Fermi, research question and problem has an extension.

Run from tools/:  python3 build_ch1.py
The viewer (navigation script) is kept from the existing chapter-1.html.
Markup: {3/8} = stacked fraction; ("+", [..], "total") = stacked column sum.
"""
import json, re, pathlib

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


def we(sid, eyebrow, title, n, q, steps, ans, nyt, answers, youdo, fs=38, svg=""):
    qs = "".join(f'<p class="q">{fx(x)}</p>\n' for x in q)
    st = "".join(f'<div class="step">{col(*x)}</div>\n' if isinstance(x, tuple) else f'<p class="step">{fx(x)}</p>\n' for x in steps)
    ys = "".join(f'<p class="q">{fx(x)}</p>\n' for x in nyt)
    al = "".join(f"<span>{fx(x.strip())}</span>" for x in answers.split("|"))
    many = "s" if "|" in answers else ""
    add(sid, f'''<p class="eyebrow">{eyebrow}</p>
<h2>{title}</h2>
<div class="pair">
<div class="we wk" style="--wfs:{fs}px">
<p class="tag">Worked example {n}</p>
{qs}{svg}{st}<p class="cue">Click or press → for the next step</p>
<p class="ans">{fx(ans)}</p>
</div>
<div class="yt">
<p class="tag">Your turn {n}</p>
{ys}<div class="av"><button type="button" class="abtn" aria-expanded="false">Show answer{many}</button><p class="yt-ans">{al}</p></div>
<p class="youdo"><b>Continue with</b> {youdo.replace("(p. ", "(p.&nbsp;")}</p>
</div>
</div>''', title)


STAGES = ["1 Identify the maths", "2 Act on and use maths", "3 Evaluate and reflect", "4 Communicate &amp; report"]


def task(sid, lesson, kind, title, q, stages, ext, answers, build=False, note=""):
    """A Fermi, research or problem slide. stages = four lists (empty list = blank stage)."""
    b = []
    for name, items in zip(STAGES, stages):
        inner = "<ul>" + "".join(f"<li>{fx(x)}</li>" for x in items) + "</ul>" if items else '<span class="blank"></span>'
        b.append(f'<div class="st"><h3>{name}</h3>{inner}</div>')
    qs = "".join(f'<p class="q">{fx(x)}</p>' for x in q)
    nt = f'<p class="nt">{note}</p>' if note else ""
    add(sid, f'''<p class="eyebrow">{lesson} · {kind}</p>
<h2>{title}</h2>
<div class="task">
<div class="tq">{qs}{nt}<div class="ext"><h3>Extension</h3>{"".join(f"<p>{fx(x)}</p>" for x in ext)}</div></div>
<div class="sts">{"".join(b)}</div>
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
we("s1-we1", E, "BODMAS: × and ÷ before + and −", 1, ["18 + 6 × 4 − 10 ÷ 2"],
   ["= 18 + 24 − 10 ÷ 2", "= 18 + 24 − 5", "= 42 − 5", "= 37"], "= 37",
   ["a) 25 − 3 × 5 + 12 ÷ 4", "b) 40 ÷ 8 + 7 × 3", "c) 600 ÷ 20 ÷ 3"],
   "a) 13 | b) 26 | c) 10", "1D Q1 b, e, f (p. 9)", 44)
we("s1-we2", E, "BODMAS: brackets first", 2, ["(15 − 7) × 4 + 6"],
   ["= 8 × 4 + 6", "= 32 + 6", "= 38"], "= 38",
   ["a) 5 × (9 + 3) − 20 ÷ 4", "b) (24 + 16) ÷ (3 + 5)"],
   "a) 55 | b) 5",
   "1D Q1 b, e, f, then p (p. 9)", 44)
we("s1-we3", E, "BODMAS with money", 3, ["3 pies at $5.50 and 2 drinks at $4. You pay with $50. How much change?"],
   ["50 − (3 × 5.50 + 2 × 4)", "= 50 − (16.50 + 2 × 4)", "= 50 − (16.50 + 8)", "= 50 − 24.50", "= 25.50"], "$25.50 change",
   ["5 sandwiches at $8.50 and 3 drinks at $4. You pay with $100. How much change?"],
   "$45.50", "1D Q1 g (p. 9)", 42)
we("s1-we4", E, "Pay with overtime", 4, ["38 hours at $24.50 an hour, plus 4 hours at time and a half. What is the pay?"],
   ["38 × 24.50 + 4 × 24.50 × 1.5", "= 931 + 4 × 24.50 × 1.5", "= 931 + 98 × 1.5", "= 931 + 147", "= 1078"], "$1078",
   ["35 hours at $22.80 an hour, plus 3 hours at time and a half. What is the pay?"],
   "$900.60", "1D Q1 k, l (p. 9). Q2 is homework", 42)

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
     ["Find a real menu near you. What would a fish and chips dinner cost for your family?", "Write the whole order as one BODMAS sum."],
     [["How many people? What does each person want?", "Which prices do you need?"],
      ["Estimate with easy numbers first", "Write one sum, then do one operation per line"],
      ["Is it close to your estimate?", "Does everyone have a meal?"],
      ["One sentence: the total, and the shop you used"]],
     ["Is a family pack cheaper? Write both orders as single BODMAS sums and find the saving per person."],
     "Check: estimate first, real prices with the shop named, one operation per line, a full-sentence answer.")

# ------------------------------------------------------------------ section 2 (Step Up)
E = "Step Up revision · Addition and subtraction"
li_slide("s2-li", "sec-2", "Step Up revision · Book pp. 10–11 · Activity 1E", "Addition and subtraction",
         "We are learning to add and subtract whole numbers, decimals, money, fractions and negative numbers.",
         ["I can line up the decimal points", "I can add fractions with the same denominator", "I can use negative numbers in real situations"])
we("s2-we1", E, "Adding and subtracting decimals", 1, ["12.5 + 3.75 + 108.2"],
   [("+", ["12.50", "3.75", "108.20"], "124.45")], "= 124.45",
   ["a) 7.4 + 26.85 + 0.9", "b) 50.3 − 18.75"],
   "a) 35.15 | b) 31.55", "1E Q1 (p. 11)", 46)
we("s2-we2", E, "Money and change", 2, ["$14.95 + $6.40 + $23.50, paid with $50. How much change?"],
   [("+", ["14.95", "6.40", "23.50"], "44.85"), ("−", ["50.00", "44.85"], "5.15")], "$5.15 change",
   ["$8.75 + $12.60 + $3.99, paid with $40. How much change?"],
   "$14.66", "1E Q2 (p. 11)", 38)
we("s2-we3", E, "Adding fractions: same denominator", 3, ["a) {3/8} + {7/8} &nbsp;&nbsp; b) 2 {1/4} + 1 {3/4}"],
   ["a) = {10/8}", "= 1 {2/8}", "= 1 {1/4}", "b) = 3 + {1/4} + {3/4}", "= 3 + {4/4}", "= 4"], "a) 1 {1/4} &nbsp;&nbsp; b) 4",
   ["a) {5/6} + {4/6}", "b) 3 {2/5} + 1 {4/5}", "c) {7/10} − {3/10}"],
   "a) 1 {1/2} | b) 5 {1/5} | c) {2/5}", "Examples on p. 11", 34)
we("s2-we4", E, "Negative numbers", 4, ["Your balance is −$35. You deposit $120, then spend $64. What is your balance?"],
   ["−35 + 120 − 64", "= 85 − 64", "= 21"], "$21",
   ["a) At 9 pm it is 3 °C. Overnight it falls 9 degrees. What is the temperature?", "b) Your balance is −$18. You deposit $75, then spend $40. What is your balance?"],
   "a) −6 °C | b) $17", "1E Q1 and Q2 (p. 11)", 44)

# ------------------------------------------------------------------ section 3 (Step Up)
E = "Step Up revision · Multiplication and division"
li_slide("s3-li", "sec-3", "Step Up revision · Book pp. 12–15 · Activities 1F, 1G", "Multiplying and dividing",
         "We are learning to multiply and divide whole numbers, decimals, money and negative numbers.",
         ["I can use a written method to multiply", "I can multiply and divide money", "I can decide whether to round a remainder up or down"])
we("s3-we1", E, "Multiplying larger numbers", 1, ["38 × 24"],
   ["38 × 20 = 760", "38 × 4 = 152", ("+", ["760", "152"], "912")], "= 912",
   ["a) 53 × 8", "b) 47 × 26", "c) How many minutes are in 15 hours?"],
   "a) 424 | b) 1222 | c) 900 minutes", "1F a–h, m–p (p. 13) and 1D Q1 q (p. 9)", 42)
we("s3-we2", E, "Multiplying money", 2, ["a) 6 coffees at $4.80 each", "b) 2.5 kg of chicken at $12.40 per kg"],
   ["a) 6 × 4 = 24", "6 × 0.80 = 4.80", "24 + 4.80 = 28.80", "b) 2 × 12.40 = 24.80", "0.5 × 12.40 = 6.20", "24.80 + 6.20 = 31"], "a) $28.80 &nbsp;&nbsp; b) $31.00",
   ["a) 8 pies at $5.60 each", "b) 1.5 kg of steak at $18.90 per kg"],
   "a) $44.80 | b) $28.35", "1F j, l (p. 13)", 36)
we("s3-we3", E, "Division with a remainder", 3, ["158 people. Each row has 6 seats. How many rows?"],
   ["158 ÷ 6 = 26 remainder 2", "26 × 6 = 156 people have seats", "2 people still need a row", "26 + 1 = 27"], "27 rows",
   ["a) Minibuses seat 8. How many minibuses do 213 people need?", "b) How many full packs of 8 can you make from 213 bottles?"],
   "a) 27 minibuses | b) 26 full packs", "1G a–j, l, m and o–t (p. 15)", 38)
we("s3-we4", E, "Multiplying and dividing negatives", 4, ["a) −6 × 4 &nbsp;&nbsp; b) −30 ÷ −5 &nbsp;&nbsp; c) 9 × −3"],
   ["a) different signs: negative", "−6 × 4 = −24", "b) same signs: positive", "−30 ÷ −5 = 6", "c) different signs: negative", "9 × −3 = −27"], "a) −24 &nbsp;&nbsp; b) 6 &nbsp;&nbsp; c) −27",
   ["a) −7 × 3", "b) −48 ÷ −6", "c) 54 ÷ −9", "d) −5 × −8"],
   "a) −21 | b) 8 | c) −6 | d) 40", "1F i, k (p. 13) and 1G k, n (p. 15)", 38)

# ------------------------------------------------------------------ section 4 (L8-L10)
E = "L8 · Fractions and decimals"
li_slide("s4-li", "sec-4", "L8 to L10 · Book pp. 16–19 · Activities 1H, 1I, 1J", "Fractions and ratios",
         "We are learning to calculate with fractions and decimals, and to use ratios and rates in real situations.",
         ["I can change fractions to decimals and back", "I can add, multiply and divide fractions",
          "I can write a ratio as a percentage", "I can work out a rate with its units"])
we("s4-we1", E, "Fractions to decimals and back", 1, ["a) {7/5} as a decimal &nbsp;&nbsp; b) 0.35 as a fraction"],
   ["a) 7 ÷ 5 = 1.4", "b) 0.35 = {35/100}", "= {7/20}"], "a) 1.4 &nbsp;&nbsp; b) {7/20}",
   ["As decimals: a) {5/8} &nbsp;&nbsp; b) {9/4}", "As fractions: c) 0.8 &nbsp;&nbsp; d) 0.45"],
   "a) 0.625 | b) 2.25 | c) {4/5} | d) {9/20}", "1H (p. 16) and 1D Q1 a (p. 9)", 44)
we("s4-we2", E, "Adding fractions: different denominators", 2, ["{1/2} + {3/8} + {1/4}"],
   ["= {4/8} + {3/8} + {2/8}", "= {9/8}", "= 1 {1/8}"], "= 1 {1/8}",
   ["a) {1/3} + {1/6}", "b) {3/4} + {1/2} − {3/8}"],
   "a) {1/2} | b) {7/8}", "1I a (p. 17) and 1D Q1 j (p. 9)", 44)
we("s4-we3", E, "Multiplying fractions", 3, ["a) {3/4} × {2/5} &nbsp;&nbsp; b) {2/3} of $360"],
   ["a) = {6/20}", "= {3/10}", "b) 360 ÷ 3 = 120", "120 × 2 = 240"], "a) {3/10} &nbsp;&nbsp; b) $240",
   ["a) {2/3} × {3/8}", "b) {3/5} of $450"],
   "a) {1/4} | b) $270", "1I b, c, d, f (p. 17) and 1D Q1 i (p. 9)", 42)
we("s4-we4", E, "Dividing fractions", 4, ["{3/4} ÷ {2/3}"],
   ["= {3/4} × {3/2}", "= {9/8}", "= 1 {1/8}"], "= 1 {1/8}",
   ["a) {1/2} ÷ {3/4}", "b) {5/6} ÷ {1/3}"],
   "a) {2/3} | b) 2 {1/2}", "1I e, g, h (p. 17)", 44)
task("l8-task", "L8 · 1C problem b (p. 7)", "Research question", "Dinner for 4 with $10",
     ["What would you cook for you and 3 friends with only $10?", "Use real supermarket prices. If you only use part of a packet, cost that fraction of it."],
     [["What is the meal? List every ingredient", "What fraction of each packet will you use?", "We have: $10 for 4 people"],
      ["Estimate: about $2.50 each", "Cost of each ingredient = fraction × packet price", "Add them up, then ÷ 4 for the cost per serve"],
      ["Is the total under $10?", "Is it enough food for 4 people?"],
      ["One sentence: the meal, the total and the cost per serve"]],
     ["Scale your meal to feed 10. Which packets won’t split evenly, and what does it really cost at the checkout?"],
     "Check: fractions of packets costed correctly, total $10 or less, and at the checkout you pay for whole packets.")
E = "L9 · Ratios and rates"
we("s4-we5", E, "Ratios and percentages", 1, ["$3 out of every $8 goes on food. Write this as a ratio, a fraction and a percentage."],
   ["Ratio: 3 : 8", "Fraction: {3/8}", "3 ÷ 8 = 0.375", "0.375 × 100 = 37.5"], "3 : 8 = {3/8} = 37.5%",
   ["Write each as a ratio and a percentage:", "a) one in five customers", "b) $9 out of every $12"],
   "a) 1 : 5 and 20% | b) 3 : 4 and 75%", "1J Q1 and Q2 (p. 19)", 42)
we("s4-we6", E, "Sharing in a ratio", 2, ["Concrete is 1 cement : 2 sand : 3 gravel. How much of each is in a 60 kg mix?"],
   ["1 + 2 + 3 = 6 parts", "60 ÷ 6 = 10 kg in one part", "Cement: 1 × 10 = 10 kg", "Sand: 2 × 10 = 20 kg", "Gravel: 3 × 10 = 30 kg"], "10 kg, 20 kg, 30 kg",
   ["a) Mortar is 1 cement : 4 sand. How much of each is in a 75 kg mix?", "b) Will a 4 : 1 drawing be bigger or smaller than the real object?"],
   "a) 15 kg cement and 60 kg sand | b) Bigger", "Example 3 (p. 18) and 1D Q1 r (p. 9)", 38)
we("s4-we7", E, "Rates", 3, ["a) 270 km in 3 hours. What speed?", "b) 150 km at 60 km/h. How long?"],
   ["a) 270 ÷ 3 = 90", "90 km/h", "b) 150 ÷ 60 = 2.5", "2.5 hours"], "a) 90 km/h &nbsp;&nbsp; b) 2.5 hours",
   ["a) You earn $243.60 for 8.4 hours. What is the hourly rate?", "b) A car uses 45 L to travel 600 km. How many litres per 100 km?"],
   "a) $29.00 an hour | b) 7.5 L per 100 km", "1J Q3 (p. 19) and 1D Q1 m, n, o (p. 9)", 42)
task("l9-task", "L9 · 1C problem e (p. 7)", "Fermi problem", "How long would it take you to walk 10 km?",
     ["No searching yet. Time yourself walking 20 m, then scale it up.", "When would you ever need to walk that far?"],
     [["Find: the time to walk 10 km", "10 km = 10,000 m", "We need: your time for 20 m"],
      ["Estimate first: 1 hour? 2 hours? 5 hours?", "How many lots of 20 m are in 10,000 m?", "Change seconds to minutes, then to hours"],
      ["Is it close to your estimate?", "Would you slow down? Check a real 10 km route on a map app"],
      ["One sentence: your time in hours and minutes, and your speed in km/h"]],
     ["A marathon is 42.195 km. What average speed finishes it in 5 hours, in km/h and in m/s?"],
     "Answers: 10,000 ÷ 20 = 500 lots. At 18 seconds per 20 m: 500 × 18 = 9000 s = 2.5 hours, which is 4 km/h. Extension: 42.195 ÷ 5 = 8.4 km/h, or 2.3 m/s.")
task("l10-task", "L10 · Example 3 (p. 18)", "Problem-solving task", "Sami’s pies: mini or maxi?",
     ["Use the pie facts in Example 3 on page 18.", "a) For each pie, find the ratio of meat and gravy to total weight.", "b) For each pie, find the ratio of meat and gravy cost to selling price.",
      "c) Which pie should Sami push?", "d) How many of each would he need to sell to make $220?"],
     [["What does each question ask for?", "List the weight, filling, price and cost for each pie"],
      ["Estimate: which pie looks better value?", "Simplify each ratio", "Profit on one pie = price − filling cost"],
      ["Do your ratios agree with your estimate?", "What other costs does Sami have?"],
      ["Recommend one pie to Sami, using your numbers"]],
     ["Sami has 10 kg of filling and must make at least 10 of each pie. What mix makes the most profit?"],
     "Answers: a) Mini 150 : 200 = 3 : 4, Maxi 350 : 500 = 7 : 10. b) Mini $1.20 : $2 = 3 : 5, Maxi $2.80 : $5 = 14 : 25. c) Maxi: $2.20 profit, not 80c. d) 275 minis or 100 maxis. Extension: 13 minis and 23 maxis, $61.")

# ------------------------------------------------------------------ section 5 (L11-L13)
E = "L11 · Percentages of amounts"
li_slide("s5-li", "sec-5", "L11 to L13 · Book pp. 20–23 · Activities 1K, 1L", "Percentages",
         "We are learning to calculate percentages of amounts and percentage change.",
         ["I can match a percentage to its fraction and decimal", "I can use the 10% rule to work out other percentages",
          "I can use percentages with BODMAS", "I can calculate a percentage increase or decrease"])
we("s5-we1", E, "Percentages, fractions and decimals", 1, ["a) 35% as a fraction and a decimal", "b) {3/4} as a percentage"],
   ["a) 35% = {35/100}", "= {7/20}", "35 ÷ 100 = 0.35", "b) 3 ÷ 4 = 0.75", "0.75 × 100 = 75"], "a) {7/20} and 0.35 &nbsp;&nbsp; b) 75%",
   ["As a fraction and a decimal:", "a) 60% &nbsp;&nbsp; b) 5%", "As a percentage:", "c) {1/8} &nbsp;&nbsp; d) 0.4"],
   "a) {3/5} and 0.6 | b) {1/20} and 0.05 | c) 12.5% | d) 40%", "1K Q1 (p. 21)", 40)
we("s5-we2", E, "The 10% rule", 2, ["35% of $240, without a calculator"],
   ["10%: 240 ÷ 10 = 24", "30%: 24 × 3 = 72", "5%: 24 ÷ 2 = 12", "35%: 72 + 12 = 84"], "= $84",
   ["No calculator:", "a) 15% of $180", "b) 40% of $65", "c) 2.5% of $80"],
   "a) $27 | b) $26 | c) $2", "1K Q2 (p. 21) and 1D Q1 c (p. 9)", 44)
task("l11-task", "L11 · Keep this for AT1", "Fermi problem", "Who is coming to your party?",
     ["You invite 50 people to a party. No searching.", "How many will actually come? How many of them will be vegetarian?"],
     [["I need to find …", "I know …", "I need to guess …"],
      ["My estimate is … because …", "I think … % will come. … % of 50 = …", "About 1 in 8 people is vegetarian, so …"],
      ["My answer is close to / not close to my estimate because …", "You can’t invite part of a person, so I rounded …"],
      ["At my party there will be about … guests, and … of them are vegetarian."]],
     ["Anywhere from 60% to 90% of people might come. At $25 a head, what is the smallest and largest amount the party could cost?"],
     "One good answer: 80% of 50 = 40 guests, and 40 ÷ 8 = 5 vegetarians. Extension: 30 × $25 = $750, and 45 × $25 = $1,125.")
E = "L12 · Percentage change"
we("s5-we3", E, "Percentage off and percentage on", 1, ["a) $120 − 35% &nbsp;&nbsp; b) $480 + 6%"],
   ["a) 35% of 120 = 42", "120 − 42 = 78", "b) 6% of 480 = 28.80", "480 + 28.80 = 508.80"], "a) $78 &nbsp;&nbsp; b) $508.80",
   ["a) Shoes cost $160. They are 25% off. What is the sale price?", "b) Pay of $26 an hour goes up by 5%. What is the new rate?"],
   "a) $120 | b) $27.30", "1L Q1 a–c and j–m (p. 23), 1D Q1 d, h (p. 9)", 42)
we("s5-we4", E, "Percentages with BODMAS", 2, ["8 × $40 + 25% of $60"],
   ["= 320 + 25% of 60", "= 320 + 15", "= 335"], "= $335",
   ["a) 6 × $20 + 10% of $350", "b) $900 ÷ 3 − 20% of $50"],
   "a) $155 | b) $290", "1L Q1 d–i (p. 23)", 44)
we("s5-we5", E, "Percentage change", 3, ["Shifts go from 20 to 25 hours a week. What is the percentage change?"],
   ["(end − start) ÷ start × 100", "= (25 − 20) ÷ 20 × 100", "= 5 ÷ 20 × 100", "= 0.25 × 100", "= 25"], "25% increase",
   ["a) A price drops from $80 to $68.", "b) A squat goes from 40 kg to 90 kg."],
   "a) 15% decrease | b) 125% increase", "1L Q2 (p. 23)", 42)
task("l12-task", "L12 · 1C problems c and d (p. 7)", "Research question", "How long to save for a car?",
     ["Find a car you would buy and its price. Find the hourly rate for a job you could get now.", "You work three 4-hour shifts a week. How long until you can buy it?"],
     [["I need to find …", "The car costs … and the pay is … an hour", "I will save … % of my pay"],
      ["My estimate is … weeks because …", "Pay each week = 12 × …", "Savings each week = … % of …", "Weeks = price ÷ savings each week"],
      ["My answer is close to / not close to my estimate because …", "Things I forgot to include are …"],
      ["It would take me … weeks to save for a …", "The days I would work are … because …"]],
     ["The price drops 10%, then rises 10%. Is it back where it started? Prove it with your car."],
     "Check: 12 hours × the hourly rate, a sensible savings percentage, and weeks = price ÷ weekly savings. Extension: no, it is 90% × 110% = 99% of the first price.")
task("l13-task", "L13 · Practice for AT1", "Problem-solving task", "BBQ for 100",
     ["You are feeding 100 people. 10% of them are vegetarian.", "a) Choose one meat recipe and one vegetarian recipe, each with at least five ingredients.", "b) Scale both recipes up.",
      "c) Write a shopping list with real prices.", "d) Find the total cost and the cost per head."],
     [["I need to find …", "I know …", "My two recipes are …"],
      ["My estimate is $ … a head, so $ … in total", "10% of 100 = …, so … people eat meat", "I scale the recipe by …"],
      ["My answer is close to / not close to my estimate because …", "I can’t buy part of a packet, so …"],
      ["The BBQ costs $ … in total, or $ … a head."]],
     ["The number of vegetarians goes from 10% to 15%. What is the percentage change in the total cost?"],
     "Check: 10 vegetarian and 90 meat serves, whole packets on the shopping list, cost per head = total ÷ 100.")

# ------------------------------------------------------------------ section 6 (L14-L16)
E = "L14 · Rounding"
li_slide("s6-li", "sec-6", "L14 to L16 · Book pp. 24–27 · Activities 1M, 1N", "Rounding and powers",
         "We are learning to round sensibly, including cash rounding, and to use powers, square roots and Pythagoras’ theorem.",
         ["I can round to whole numbers and decimal places", "I can round cash to the nearest 5 cents",
          "I can calculate with powers and square roots", "I can use Pythagoras to find a length"])
we("s6-we1", E, "Rounding to decimal places", 1, ["Round 47.386 to 1 decimal place, 2 decimal places and the nearest whole number"],
   ["1 decimal place: next digit 8, up: 47.4", "2 decimal places: next digit 6, up: 47.39", "Whole number: next digit 3, stays: 47"], "47.4, 47.39 and 47",
   ["Round 128.649 to:", "a) 1 decimal place", "b) 2 decimal places", "c) the nearest whole number"],
   "a) 128.6 | b) 128.65 | c) 129", "1M Q1, Q2 and Q3 (p. 25)", 36)
we("s6-we2", E, "Cash rounding to 5 cents", 2, ["You pay cash. Round $12.62, $12.63, $12.67 and $12.68"],
   ["$12.62 ends in 2, down: $12.60", "$12.63 ends in 3, up: $12.65", "$12.67 ends in 7, down: $12.65", "$12.68 ends in 8, up: $12.70"], "Only the last digit matters",
   ["You pay cash. Round:", "a) $8.41 &nbsp;&nbsp; b) $8.44", "c) $23.96 &nbsp;&nbsp; d) 3 items at $4.99"],
   "a) $8.40 | b) $8.45 | c) $23.95 | d) $14.95", "1M Q4 and Q5 (p. 25)", 38)
BL = [[], [], [], []]
task("l14-task", "L14 · Applied (p. 25)", "Fermi problem", "Uncle Elmer’s free petrol",
     ["Read the Applied question on page 25.", "a) Is Uncle Elmer right all, some or none of the time?", "b) How much could he save in a year?"],
     BL, ["Which cents amounts would save him the most?", "If every cash customer did this, how much would one servo lose in a year?"],
     "Answers: a) Some of the time: only when he pays cash. $40.02 rounds down to $40.00, but a card is charged $40.02. b) One fill a week: 52 × 2c = $1.04. Extension: totals ending in 2 or 7 save 2c.")
E = "L15 · Powers, roots and Pythagoras"
we("s6-we3", E, "Powers", 1, ["a) 4² + 2³ &nbsp;&nbsp; b) 5⁴ ÷ 5²"],
   ["a) = 16 + 2³", "= 16 + 8", "= 24", "b) = 5²", "= 25"], "a) 24 &nbsp;&nbsp; b) 25",
   ["a) 9² &nbsp;&nbsp; b) 1.5²", "c) 2³ × 2²", "d) 4³ − 3²"],
   "a) 81 | b) 2.25 | c) 32 | d) 55", "1N Q1 (p. 27)", 42)
we("s6-we4", E, "Square roots", 2, ["a) √81 &nbsp;&nbsp; b) √50 to 2 decimal places"],
   ["a) 9 × 9 = 81", "√81 = 9", "b) 7 × 7 = 49, so a bit over 7", "Calculator: √50 = 7.071…", "= 7.07"], "a) 9 &nbsp;&nbsp; b) 7.07",
   ["a) √144", "b) √30 to 2 decimal places", "c) A square room has an area of 20.25 m². How long is each wall?"],
   "a) 12 | b) 5.48 | c) 4.5 m", "1N Q2 (p. 27)", 42)
SVG = '''<svg aria-label="A rectangular frame 1.2 metres wide and 0.9 metres high, with a diagonal brace labelled c" width="380" height="190" viewBox="0 0 300 150" style="position:absolute;right:30px;bottom:190px"><rect x="20" y="6" width="147" height="110" fill="none" stroke="#1f2326" stroke-width="4"/><line x1="20" y1="116" x2="167" y2="6" stroke="#1f7a6e" stroke-width="6"/><text x="70" y="146" font-family="Nunito Sans, Arial, sans-serif" font-size="24" fill="#3d4448">1.2 m</text><text x="178" y="70" font-family="Nunito Sans, Arial, sans-serif" font-size="24" fill="#3d4448">0.9 m</text><text x="74" y="56" font-family="Nunito Sans, Arial, sans-serif" font-size="26" font-weight="700" fill="#1f7a6e">c</text></svg>
'''
we("s6-we5", E, "Pythagoras’ theorem", 3, ["A frame is 1.2 m wide and 0.9 m high. How long is the diagonal brace?"],
   ["c² = a² + b²", "c² = 1.2² + 0.9²", "c² = 1.44 + 0.81", "c² = 2.25", "c = √2.25", "c = 1.5"], "c = 1.5 m",
   ["a) A gate is 1.6 m wide and 1.2 m high. How long is its diagonal brace?", "b) A ramp rises 0.5 m over a 4 m run. How long is it, to 2 decimal places?"],
   "a) 2 m | b) 4.03 m", "1N Q3 (p. 27)", 40, SVG)
task("l15-task", "L15 · 1C problem h (p. 7)", "Research question", "The roof timber",
     ["Read problem h on page 7. Sketch it first.", "a) What shape does it make, and how long is the timber?", "b) What lengths does a hardware store sell, and what would it cost?"],
     BL, ["The longest timber you can get is 2.4 m. The upright is still 1.5 m. How far out can the roof go now?"],
     "Answers: a) a right-angled triangle; √(1.5² + 2²) = √6.25 = 2.5 m. b) Buy the next length up and say what is left over. Extension: √(2.4² − 1.5²) = √3.51 = 1.87 m.")
task("l16-task", "L16 · Applied (p. 27)", "Problem-solving task", "Jum’s kitchen doors",
     ["Read Jum’s job on page 27.", "a) Sketch each door and find its dimensions.", "b) Fit all four doors onto one 1200 mm × 900 mm sheet. Draw your layout.", "c) What percentage of the sheet is wasted? Ignore the saw cuts."],
     BL, ["Jum’s boss adds a fifth door: a square with a 60 cm diagonal. How long is each side?"],
     "Answers: a) squares with sides 50 cm, 40 cm and 34.6 cm; triangle 50 cm by 35 cm with a long side of 61.0 cm. b) 50 + 34.6 + 35 = 119.6 cm across, with the 40 cm door underneath. c) 6175 ÷ 10,800 = 57% used, 43% wasted. Extension: 60 ÷ √2 = 42.4 cm.")

# ------------------------------------------------------------------ AT1
add("at1", '''<p class="eyebrow">L17 to L19 · Assessment task 1 · Book pp. 28–31 · Work in pairs</p>
<h1>Party by the Numbers</h1>
<div class="row" style="margin-top:48px;">
<div class="box"><h3>What you will do</h3><ul>
<li><b>Part A:</b> predict your guests and their dietary needs, then estimate</li>
<li><b>Part B:</b> calculate food, drinks and other items, per person and in total</li>
<li><b>Part C:</b> plan cupcakes, pass the parcel, the dance-off and one activity of your own</li>
<li><b>Part D:</b> get three quotes (catering, drinks, entertainment) and compare them with doing it yourself</li></ul></div>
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
body.answers .slide:has(.task) .sts,.slide.sa:has(.task) .sts{visibility:hidden}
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
.sts{flex:1.1;display:grid;grid-template-rows:repeat(4,auto);gap:16px;align-content:stretch}
.st{background:var(--card);border-left:12px solid var(--teal);border-radius:14px;padding:16px 28px}
.st:nth-child(2){border-color:var(--orange)}.st:nth-child(3){border-color:var(--ink)}.st:nth-child(4){border-color:var(--rust)}
.st h3{font-size:34px;margin:0 0 6px}
.st ul{padding-left:32px}.st li{font-size:29px;line-height:1.3;margin:0 0 4px}
.st .blank{display:block;height:100px}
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
    DECK.write_text(head + '<div id="stage">\n' + "\n".join(body) + "\n</div>\n" + tail)
    print(len(S), "slides", SECS)


if __name__ == "__main__":
    main()
