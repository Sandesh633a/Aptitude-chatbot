"""
Aptitude Formulas Chatbot — Dialogflow ES Agent Builder
Generates a fully importable aptitude_formulas_chatbot.zip
"""

import json, os, zipfile, uuid

# ─────────────────────────────────────────────────────────────────────────────
# 1.  AGENT.JSON
# ─────────────────────────────────────────────────────────────────────────────
AGENT = {
    "description": "Aptitude Formulas Chatbot – helps learners master quantitative aptitude formulas for exams.",
    "language": "en",
    "shortDescription": "Aptitude Formulas Chatbot",
    "examples": "",
    "linkToChatbot": "",
    "activeAssistAgent": "",
    "disableInteractionLogs": False,
    "disableStackdriverLogs": False,
    "defaultTimezone": "Asia/Kolkata",
    "isPrivate": True,
    "customClassificationServerInfo": {},
    "mlMinConfidence": 0.3,
    "supportedLanguages": [],
    "onePlatformApiVersion": "v2",
    "analyzeQueryTextSentiment": False,
    "enabledKnowledgeBaseNames": [],
    "knowledgeServiceConfidenceAdjustment": -0.4,
    "dialogBuilderMode": False,
    "baseActionPackagesUrl": ""
}

PACKAGE = {"version": "1.0.0"}

# ─────────────────────────────────────────────────────────────────────────────
# 2.  ENTITY — aptitude_topic   (maps friendly names → canonical)
# ─────────────────────────────────────────────────────────────────────────────
TOPIC_ENTITY = {
    "id": str(uuid.uuid4()),
    "name": "aptitude_topic",
    "isOverridable": True,
    "entities": [
        {"value": "Percentages",             "synonyms": ["percentage","percent","percentages","% problems"]},
        {"value": "Profit_Loss",             "synonyms": ["profit and loss","profit loss","profit & loss","discount"]},
        {"value": "Simple_Interest",         "synonyms": ["simple interest","SI","interest problems"]},
        {"value": "Compound_Interest",       "synonyms": ["compound interest","CI","compound","compounding"]},
        {"value": "Averages",                "synonyms": ["average","mean","averages"]},
        {"value": "Ratios_Proportions",      "synonyms": ["ratio","proportion","ratios","ratios and proportions"]},
        {"value": "Time_Speed_Distance",     "synonyms": ["time speed distance","TSD","speed distance","relative speed","boats streams","trains"]},
        {"value": "Time_and_Work",           "synonyms": ["time and work","work and time","pipes and cisterns","pipes cistern"]},
        {"value": "HCF_LCM",                "synonyms": ["HCF","LCM","highest common factor","lowest common multiple","GCD"]},
        {"value": "Problems_on_Ages",        "synonyms": ["ages","age problems","problems on ages"]},
        {"value": "Mixtures_Alligation",     "synonyms": ["mixtures","alligation","mixture and alligation","alligation rule"]},
        {"value": "Permutations_Combinations","synonyms": ["permutation","combination","P&C","nCr","nPr"]},
        {"value": "Probability",             "synonyms": ["probability","chance","likelihood"]},
        {"value": "Logarithms",              "synonyms": ["logarithm","log","logarithms"]},
        {"value": "Surds_Indices",           "synonyms": ["surds","indices","exponents","powers","surd"]},
        {"value": "Remainders",              "synonyms": ["remainder","modulo","mod","number theory","remainders"]},
        {"value": "Units_Place",             "synonyms": ["unit digit","units place","last digit","unit place digit"]},
        {"value": "Arithmetic_Reasoning",    "synonyms": ["arithmetic reasoning","arithmetic puzzles","number puzzles","word problems"]},
        {"value": "Data_Interpretation",     "synonyms": ["data interpretation","DI","bar graph","pie chart","table DI"]},
        {"value": "Data_Sufficiency",        "synonyms": ["data sufficiency","DS","GMAT data sufficiency"]},
        {"value": "Venn_Diagram",            "synonyms": ["venn diagram","set theory","sets","inclusion exclusion"]},
        {"value": "Syllogisms",              "synonyms": ["syllogism","syllogisms","logical deduction","statements conclusions"]},
        {"value": "Calendars",               "synonyms": ["calendar","day of week","odd days","calendars"]},
        {"value": "Clocks",                  "synonyms": ["clock","hands of clock","angle clocks","clock problems"]},
        {"value": "Blood_Relations",         "synonyms": ["blood relation","family tree","blood relations","family relations"]},
        {"value": "Directions",              "synonyms": ["direction","directions","compass","navigation","sense of direction"]},
        {"value": "Coding_Decoding",         "synonyms": ["coding decoding","coding","decoding","cipher","coded language"]},
        {"value": "Logical_Puzzles",         "synonyms": ["logical puzzles","puzzle","logic puzzle","brain teaser"]},
        {"value": "Ordering_Ranking",        "synonyms": ["ordering","ranking","order ranking","rank","position"]},
        {"value": "Circular_Arrangement",    "synonyms": ["circular arrangement","round table","circular seating","seating around table"]},
        {"value": "Linear_Arrangement",      "synonyms": ["linear arrangement","seating arrangement","row arrangement","arrangement in a row"]},
        {"value": "Cubes_and_Dice",          "synonyms": ["cubes","dice","cube","die","painted cubes","cube cutting"]},
    ],
    "isEnum": False,
    "automatedExpansion": True
}

# ─────────────────────────────────────────────────────────────────────────────
# 3.  FULL FORMULA RESPONSES (for each topic)
# ─────────────────────────────────────────────────────────────────────────────
FORMULA_RESPONSES = {
"Percentages": """📊 *Percentages — Key Formulas*

1️⃣  Percentage = (Part / Whole) × 100
2️⃣  Increase % = (Increase / Original) × 100
3️⃣  Decrease % = (Decrease / Original) × 100
4️⃣  New value after increase = Original × (1 + p/100)
5️⃣  New value after decrease = Original × (1 − p/100)
6️⃣  Successive change: net% = a + b + (a×b)/100
7️⃣  If price ↑ p%, consumption ↓ = p/(100+p) × 100 %
8️⃣  If price ↓ p%, consumption ↑ = p/(100−p) × 100 %
9️⃣  Population formula: P_new = P × (1 ± r/100)^t

💡 *Tip:* 33.33% = 1/3 · 25% = 1/4 · 20% = 1/5 · 12.5% = 1/8

Want a *worked example* or shall I quiz you? 😊""",

"Profit_Loss": """🛒 *Profit & Loss — Key Formulas*

1️⃣  Profit = SP − CP  |  Loss = CP − SP
2️⃣  Profit % = (Profit / CP) × 100
3️⃣  Loss % = (Loss / CP) × 100
4️⃣  SP (profit%) = CP × (100 + P%)/100
5️⃣  SP (loss%) = CP × (100 − L%)/100
6️⃣  CP from SP (profit%) = SP × 100/(100 + P%)
7️⃣  CP from SP (loss%) = SP × 100/(100 − L%)
8️⃣  Discount % = (Discount / MP) × 100
9️⃣  SP after discount = MP × (100 − D%)/100
🔟  Two successive discounts: net = a + b − ab/100

💡 *Trick:* Same SP, P% profit & P% loss → Overall loss = P²/100 %

Want a *worked example* or shall I quiz you? 😊""",

"Simple_Interest": """💰 *Simple Interest — Key Formulas*

1️⃣  SI = (P × R × T) / 100
2️⃣  Amount A = P + SI
3️⃣  P = (SI × 100) / (R × T)
4️⃣  R = (SI × 100) / (P × T)
5️⃣  T = (SI × 100) / (P × R)
6️⃣  Time in months → T = months/12
7️⃣  Time in days → T = days/365
8️⃣  To double the principal: T = 100/R years

💡 *Tip:* SI grows linearly; CI grows exponentially.

Want a *worked example* or shall I quiz you? 😊""",

"Compound_Interest": """📈 *Compound Interest — Key Formulas*

1️⃣  A = P × (1 + R/100)^T
2️⃣  CI = A − P
3️⃣  Half-yearly: A = P × (1 + R/200)^(2T)
4️⃣  Quarterly: A = P × (1 + R/400)^(4T)
5️⃣  Different yearly rates: A = P(1+R₁/100)(1+R₂/100)…
6️⃣  CI for 2 yrs shortcut: P(2R/100 + R²/10000)
7️⃣  CI − SI for 2 yrs = P × (R/100)²
8️⃣  Effective annual rate = (1 + R/n)^n − 1

💡 *Tip:* For fractional years, use SI for the fraction part.

Want a *worked example* or shall I quiz you? 😊""",

"Averages": """📐 *Averages — Key Formulas*

1️⃣  Average = Sum / Count
2️⃣  Weighted avg = (w₁x₁ + w₂x₂…) / (w₁+w₂…)
3️⃣  Combined avg = (n₁A₁ + n₂A₂) / (n₁+n₂)
4️⃣  Replaced value: new avg = old avg + (new−old)/n
5️⃣  Sum of 1 to n = n(n+1)/2 → avg = (n+1)/2
6️⃣  Sum of first n odd numbers = n² → avg = n
7️⃣  Sum of first n even numbers = n(n+1) → avg = n+1
8️⃣  For consecutive numbers: avg = (first+last)/2

💡 *Tip:* Average always lies between min and max.

Want a *worked example* or shall I quiz you? 😊""",

"Ratios_Proportions": """⚖️ *Ratios & Proportions — Key Formulas*

1️⃣  Ratio a:b = a/b (b ≠ 0)
2️⃣  Proportion: a:b = c:d → ad = bc
3️⃣  Mean proportion of a,b = √(ab)
4️⃣  Third proportional to a,b = b²/a
5️⃣  Fourth proportional to a,b,c = bc/a
6️⃣  Componendo: (a+b)/b = (c+d)/d
7️⃣  Dividendo: (a−b)/b = (c−d)/d
8️⃣  Componendo-Dividendo: (a+b)/(a−b) = (c+d)/(c−d)
9️⃣  If sum = S, ratio a:b → parts = aS/(a+b) & bS/(a+b)

💡 *Tip:* Ratio is a pure number — no units.

Want a *worked example* or shall I quiz you? 😊""",

"Time_Speed_Distance": """🚀 *Time, Speed & Distance — Key Formulas*

1️⃣  Speed = Distance / Time
2️⃣  Avg speed (same distance) = 2v₁v₂/(v₁+v₂)
3️⃣  Avg speed (same time) = (v₁+v₂)/2
4️⃣  Relative speed (opp.) = v₁+v₂; (same) = |v₁−v₂|
5️⃣  Two trains crossing (opp.) = (L₁+L₂)/(v₁+v₂)
6️⃣  Train crossing a pole = L/v
7️⃣  Boat downstream = u+v; upstream = u−v
8️⃣  Convert km/h → m/s: × 5/18; m/s → km/h: × 18/5

💡 *Tip:* For caught-up problems use relative speed.

Want a *worked example* or shall I quiz you? 😊""",

"Time_and_Work": """🔧 *Time & Work — Key Formulas*

1️⃣  If A takes x days: rate = 1/x per day
2️⃣  A & B together: T = xy/(x+y) days
3️⃣  B alone (A+B=t, A=x): B = xt/(x−t)
4️⃣  A+B+C per day = 1/x + 1/y + 1/z
5️⃣  Inlet pipes add rate; outlet pipes subtract.
6️⃣  Net fill rate: 1/x − 1/y (if y > x)
7️⃣  If A does half, B does quarter, find total time by LCM.

💡 *Tip:* Assume total work = LCM of all times to avoid fractions.

Want a *worked example* or shall I quiz you? 😊""",

"HCF_LCM": """🔢 *HCF & LCM — Key Formulas*

1️⃣  Product of two numbers = HCF × LCM
2️⃣  HCF of fractions = HCF(numerators) / LCM(denominators)
3️⃣  LCM of fractions = LCM(numerators) / HCF(denominators)
4️⃣  Co-prime numbers: HCF=1, LCM = their product
5️⃣  HCF = product of common prime factors (min powers)
6️⃣  LCM = product of all prime factors (max powers)
7️⃣  HCF always ≤ any number; LCM always ≥ any number

💡 *Tip:* Division method is fastest for HCF of large numbers.

Want a *worked example* or shall I quiz you? 😊""",

"Problems_on_Ages": """👨‍👩‍👦 *Problems on Ages — Key Formulas*

1️⃣  Age after t years = present + t
2️⃣  Age t years ago = present − t
3️⃣  Ratio a:b → actual = a×k, b×k
4️⃣  Age difference stays constant over time
5️⃣  Sum of n people after t years = S + n×t
6️⃣  Father = son × m; after n years = p× son → solve
7️⃣  Sum + product given → solve quadratic

💡 *Tip:* Always set current ages as variables.

Want a *worked example* or shall I quiz you? 😊""",

"Mixtures_Alligation": """🧪 *Mixtures & Alligation — Key Formulas*

1️⃣  Alligation Rule: (Q_cheaper)/(Q_dearer) = (Cost_dearer − Mean)/(Mean − Cost_cheaper)
2️⃣  Mean cost = (C₁Q₁ + C₂Q₂)/(Q₁+Q₂)
3️⃣  After n removal & replacement ops: remaining = initial × (1 − fraction)^n
4️⃣  Milk after replacement: x − (x/(x+y))×z
5️⃣  Use alligation with water (0%) to dilute to desired %

💡 *Tip:* Cross-difference gives ratio instantly.

Want a *worked example* or shall I quiz you? 😊""",

"Permutations_Combinations": """🎲 *Permutations & Combinations — Key Formulas*

1️⃣  nPr = n! / (n−r)!
2️⃣  nCr = n! / [r!(n−r)!]
3️⃣  nPr = nCr × r!
4️⃣  nC0 = nCn = 1; nC1 = n
5️⃣  nCr = nC(n−r)  [symmetry]
6️⃣  Pascal's rule: nCr + nC(r−1) = (n+1)Cr
7️⃣  Circular arrangements = (n−1)!
8️⃣  Necklace (flippable) = (n−1)!/2
9️⃣  Repeated elements: n!/(p!q!…)
🔟  Combinations with repetition = C(n+r−1, r)

💡 *Tip:* Permutation = order matters; combination = order irrelevant.

Want a *worked example* or shall I quiz you? 😊""",

"Probability": """🎯 *Probability — Key Formulas*

1️⃣  P(E) = Favourable / Total outcomes
2️⃣  0 ≤ P(E) ≤ 1
3️⃣  P(not E) = 1 − P(E)
4️⃣  P(A∪B) = P(A) + P(B) − P(A∩B)
5️⃣  Mutually exclusive: P(A∪B) = P(A)+P(B)
6️⃣  Independent events: P(A∩B) = P(A)×P(B)
7️⃣  Conditional: P(A|B) = P(A∩B)/P(B)
8️⃣  At least one = 1 − P(none)
9️⃣  Expectation E = Σ xᵢ P(xᵢ)
🔟  Odds in favour = P(E)/P(not E)

💡 *Tip:* "At least one" is easiest via complement rule.

Want a *worked example* or shall I quiz you? 😊""",

"Logarithms": """📘 *Logarithms — Key Formulas*

1️⃣  logₐ(xy) = logₐx + logₐy
2️⃣  logₐ(x/y) = logₐx − logₐy
3️⃣  logₐ(xᵐ) = m·logₐx
4️⃣  logₐ1 = 0
5️⃣  logₐa = 1
6️⃣  Change of base: logₐb = logcb / logca
7️⃣  logₐb = 1/log_ba
8️⃣  a^(logₐx) = x
9️⃣  logₐ(aˣ) = x
🔟  log(a±b) ≠ logа ± logb (cannot simplify)

💡 *Tip:* If logₐx = logₐy, then x = y.

Want a *worked example* or shall I quiz you? 😊""",

"Surds_Indices": """⚡ *Surds & Indices — Key Formulas*

1️⃣  aᵐ × aⁿ = aᵐ⁺ⁿ
2️⃣  aᵐ ÷ aⁿ = aᵐ⁻ⁿ
3️⃣  (aᵐ)ⁿ = aᵐⁿ
4️⃣  a^(1/n) = ⁿ√a
5️⃣  (ab)ᵐ = aᵐ·bᵐ
6️⃣  a⁰ = 1 (a ≠ 0)
7️⃣  a⁻ᵐ = 1/aᵐ
8️⃣  √a × √b = √(ab)
9️⃣  Rationalise: 1/(√a+√b) = (√a−√b)/(a−b)
🔟  (aᵐ)^(1/n) = a^(m/n)

💡 *Tip:* Always simplify surds by extracting perfect square factors.

Want a *worked example* or shall I quiz you? 😊""",

"Remainders": """🔄 *Remainders — Key Formulas*

1️⃣  Dividend = Divisor × Quotient + Remainder
2️⃣  (a+b) mod m = [(a mod m)+(b mod m)] mod m
3️⃣  (a×b) mod m = [(a mod m)×(b mod m)] mod m
4️⃣  aⁿ mod m = (a mod m)ⁿ mod m
5️⃣  Fermat: a^(p−1) ≡ 1 (mod p), p prime, gcd(a,p)=1
6️⃣  Euler: a^φ(n) ≡ 1 (mod n) if gcd(a,n)=1
7️⃣  Cyclicity: powers cycle every k steps
8️⃣  Digit sum ÷ 9 gives same remainder as original number

💡 *Tip:* Negative remainder = remainder − divisor for simplification.

Want a *worked example* or shall I quiz you? 😊""",

"Units_Place": """🔢 *Units Place (Cube) — Key Patterns*

Map of unit digits for perfect cubes:

| Unit digit of n | Unit digit of n³ |
|:-:|:-:|
| 0 | 0 |
| 1 | 1 |
| 2 | 8 |
| 3 | 7 |
| 4 | 4 |
| 5 | 5 |
| 6 | 6 |
| 7 | 3 |
| 8 | 2 |
| 9 | 9 |

💡 *Pair rule:* 2↔8, 3↔7, 7↔3, 8↔2 — the others map to themselves.

Want a *worked example* or shall I quiz you? 😊""",

"Arithmetic_Reasoning": """🧠 *Arithmetic Reasoning — Key Approaches*

1️⃣  Translate English → Math: "twice sum" = 2(a+b)
2️⃣  Numbers: digits as variables (tens = 10x+y)
3️⃣  Age equations: set up linear equations
4️⃣  Missing series: check diff, ratio, squares, cubes
5️⃣  Clock modulo: (a+b) mod m
6️⃣  Cryptarithmetic: assign digits to letters
7️⃣  Odd-one-out: identify common property
8️⃣  Mathematical operations: work backwards from result

💡 *Tip:* Use trial & error when multiple unknowns.

Want a *worked example* or shall I quiz you? 😊""",

"Data_Interpretation": """📊 *Data Interpretation — Key Formulas*

1️⃣  Percentage = (part/whole) × 100
2️⃣  Growth rate = (new−old)/old × 100
3️⃣  CAGR = (final/initial)^(1/n) − 1
4️⃣  Market share = (company/total) × 100
5️⃣  Index = (current/base) × 100
6️⃣  Moving average = sum of last n / n
7️⃣  Pie chart: angle for sector = (value/total) × 360°

💡 *Tip:* Read axes, units, and scale carefully before calculating.

Want a *worked example* or shall I quiz you? 😊""",

"Data_Sufficiency": """✅ *Data Sufficiency — Framework*

Steps to evaluate:
1️⃣  Check if Statement (1) alone is sufficient
2️⃣  Check if Statement (2) alone is sufficient
3️⃣  Check if both together are sufficient

Answer codes:
• (A) Only Statement 1 sufficient
• (B) Only Statement 2 sufficient
• (C) Both together sufficient
• (D) Each alone sufficient
• (E) Neither sufficient

💡 *Tip:* Don't fully solve; check uniqueness of answer.

Want a *worked example* or shall I quiz you? 😊""",

"Venn_Diagram": """🔵 *Venn Diagrams — Key Formulas*

2-set:
1️⃣  n(A∪B) = n(A) + n(B) − n(A∩B)
2️⃣  Only A = n(A) − n(A∩B)

3-set:
3️⃣  n(A∪B∪C) = n(A)+n(B)+n(C) − n(A∩B) − n(B∩C) − n(C∩A) + n(A∩B∩C)
4️⃣  Exactly one = Only A + Only B + Only C
5️⃣  Exactly two = n(A∩B)+n(B∩C)+n(C∩A) − 3·n(A∩B∩C)
6️⃣  None = Total − n(A∪B∪C)

💡 *Tip:* Draw and label regions before substituting numbers.

Want a *worked example* or shall I quiz you? 😊""",

"Syllogisms": """📝 *Syllogisms — Valid Inference Rules*

1️⃣  All A→B + All B→C ⟹ All A→C
2️⃣  All A→B + No B is C ⟹ No A is C
3️⃣  Some A→B + All B→C ⟹ Some A→C
4️⃣  Some A→B + No B is C ⟹ Some A are not C
5️⃣  No A is B + All B→C ⟹ Some C are not A
6️⃣  All A→B ≡ A ⊂ B
7️⃣  No A is B ≡ A ∩ B = ∅
8️⃣  Some A→B ≡ A ∩ B ≠ ∅

💡 *Tip:* Use Venn diagrams to quickly validate each conclusion.

Want a *worked example* or shall I quiz you? 😊""",

"Calendars": """📅 *Calendars — Key Formulas*

1️⃣  Ordinary year = 52 weeks + 1 odd day
2️⃣  Leap year = 52 weeks + 2 odd days
3️⃣  Leap year: divisible by 4; century year only if ÷400
4️⃣  Odd days in 100 yrs = 5; 200 yrs = 3; 300 yrs = 1; 400 yrs = 0
5️⃣  Month codes: Jan=0/6(L), Feb=3/1(L), Mar=3, Apr=6, May=1, Jun=4, Jul=6, Aug=2, Sep=5, Oct=0, Nov=3, Dec=5
6️⃣  Day = (Date + MonthCode + CenturyCode + Year + Year/4) mod 7

💡 *Tip:* Gregorian calendar repeats exactly every 400 years.

Want a *worked example* or shall I quiz you? 😊""",

"Clocks": """🕐 *Clocks — Key Formulas*

1️⃣  Minute hand: 6°/min
2️⃣  Hour hand: 0.5°/min
3️⃣  Relative speed of minute vs hour = 5.5°/min
4️⃣  Angle between hands = |30H − 5.5M|
5️⃣  Hands coincide: M = (60/11)×H minutes
6️⃣  Hands opposite (180°): M = (60/11)×(H ± 6)
7️⃣  Hands at right angle (90°): M = (60/11)×(H ± 3)
8️⃣  Hands coincide 11 times in 12 hours

💡 *Tip:* 5.5°/min relative speed is the key to all clock angle problems.

Want a *worked example* or shall I quiz you? 😊""",

"Blood_Relations": """👨‍👩‍👧‍👦 *Blood Relations — Key Relationships*

1️⃣  Father's father → Grandfather
2️⃣  Mother's father → Maternal grandfather
3️⃣  Brother's son / Sister's son → Nephew
4️⃣  Brother's daughter / Sister's daughter → Niece
5️⃣  Father's brother → Uncle; Mother's brother → Maternal uncle
6️⃣  Father's sister → Aunt; Mother's sister → Maternal aunt
7️⃣  Wife's / Husband's brother → Brother-in-law
8️⃣  Son's wife → Daughter-in-law; Daughter's husband → Son-in-law
9️⃣  "Maternal" = mother's side; "Paternal" = father's side

💡 *Tip:* Always draw a family tree diagram.

Want to solve a blood relation puzzle? 😊""",

"Directions": """🧭 *Directions — Key Concepts*

1️⃣  If facing North: left=West, right=East
2️⃣  If facing South: left=East, right=West
3️⃣  If facing East: left=North, right=South
4️⃣  If facing West: left=South, right=North
5️⃣  Net displacement = √[(E−W)² + (N−S)²]
6️⃣  N and E = 90°; N and NE = 45°
7️⃣  Morning shadow faces West (sun in East)
8️⃣  Use coordinates: East=+x, North=+y

💡 *Tip:* Fix origin at start and track all movements systematically.

Want a *direction problem* solved? 😊""",

"Coding_Decoding": """🔐 *Coding & Decoding — Key Methods*

1️⃣  Letter positions: A=1, B=2 ... Z=26
2️⃣  Opposite letters: A↔Z, B↔Y (sum=27)
3️⃣  Forward shift (Caesar): each letter +k
4️⃣  Backward shift: each letter −k
5️⃣  Reverse coding: whole word reversed
6️⃣  Number coding: letter→unique number
7️⃣  Matrix coding: row & column indices
8️⃣  Mixed coding: combination of methods

💡 *Tip:* First identify the pattern, then decode.

Want a *coding problem* cracked? 😊""",

"Logical_Puzzles": """🧩 *Logical Puzzles — Key Rules*

1️⃣  Truth table for A∧B (both true), A∨B (at least one)
2️⃣  Implication A→B false only when A true, B false
3️⃣  Contrapositive: (A→B) ≡ (¬B→¬A)
4️⃣  De Morgan: ¬(A∧B) = ¬A∨¬B; ¬(A∨B) = ¬A∧¬B
5️⃣  "Only if": A only if B means A→B
6️⃣  "Unless": A unless B ≡ ¬B→A
7️⃣  Grid method: eliminate contradictions
8️⃣  Start with definite clues, derive step-by-step

💡 *Tip:* Convert word statements to logic symbols first.

Want a *puzzle* to practice? 😊""",

"Ordering_Ranking": """📋 *Ordering & Ranking — Key Formulas*

1️⃣  Total = Rank from top + Rank from bottom − 1
2️⃣  Rank from bottom = Total − Rank from top + 1
3️⃣  Persons between two ranks = |R₁−R₂| − 1
4️⃣  If two interchange: new rank of A = old rank of B
5️⃣  Min persons in row = sum of two ranks − 1 (if overlapping)
6️⃣  Shift by k places: new rank = old rank ± k

💡 *Tip:* Draw a line and mark positions to avoid confusion.

Want a *ranking problem* solved? 😊""",

"Circular_Arrangement": """🔄 *Circular Arrangement — Key Formulas*

1️⃣  n distinct objects in a circle = (n−1)!
2️⃣  Necklace (flippable) = (n−1)!/2
3️⃣  Two persons always together: (n−2)! × 2!
4️⃣  Men & women alternating: (n−1)! × n!
5️⃣  Numbered chairs in circle = n!
6️⃣  Two persons opposite: fix one pair, arrange rest

💡 *Tip:* Fix ONE person to break circular symmetry.

Want a *arrangement problem* solved? 😊""",

"Linear_Arrangement": """↔️ *Linear Arrangement — Key Formulas*

1️⃣  n distinct objects in row = n!
2️⃣  With identical objects = n!/(p!q!…)
3️⃣  Restricted (A always first) = (n−1)!
4️⃣  Two together → treat as block: (n−1)!×2!
5️⃣  Two never together = total − together
6️⃣  Gap method: arrange others first, fill gaps
7️⃣  Word rank in dictionary = count smaller-starting words

💡 *Tip:* "Together" → block method; "Not together" → gap or complement.

Want a *arrangement problem* solved? 😊""",

"Cubes_and_Dice": """🎲 *Cubes & Dice — Key Formulas*

After cutting n×n×n cube (painted all faces):
1️⃣  Total small cubes = n³
2️⃣  0 faces painted (interior) = (n−2)³
3️⃣  1 face painted (face centres) = 6(n−2)²
4️⃣  2 faces painted (edges) = 12(n−2)
5️⃣  3 faces painted (corners) = 8 (always!)

Dice:
6️⃣  Standard die: opposite faces sum = 7 (1↔6, 2↔5, 3↔4)
7️⃣  Adjacent faces ≠ opposite faces

💡 *Tip:* Corners always = 8, regardless of n.

Want a *cube problem* solved? 😊"""
}


# ─────────────────────────────────────────────────────────────────────────────
# 4.  INTENT DEFINITIONS
# ─────────────────────────────────────────────────────────────────────────────

def make_intent(name, training_phrases, responses, input_contexts=None, output_contexts=None,
                is_fallback=False, events=None, action="", priority=500000):
    """Build a Dialogflow ES intent JSON object."""
    tps = []
    for ph in training_phrases:
        tps.append({
            "id": str(uuid.uuid4()),
            "data": [{"text": ph, "userDefined": False}],
            "isTemplate": False,
            "count": 0,
            "updated": 0
        })

    msg = [{"type": 0, "lang": "en", "speech": responses if isinstance(responses, list) else [responses]}]

    intent = {
        "id": str(uuid.uuid4()),
        "name": name,
        "auto": True,
        "contexts": input_contexts or [],
        "responses": [{
            "resetContexts": False,
            "action": action or name.replace(" ", "_").lower(),
            "affectedContexts": [{"name": c, "lifespan": 5} for c in (output_contexts or [])],
            "parameters": [],
            "messages": msg,
            "defaultResponsePlatforms": {},
            "speech": []
        }],
        "priority": priority,
        "webhookUsed": False,
        "webhookForSlotFilling": False,
        "fallbackIntent": is_fallback,
        "events": [{"name": e} for e in (events or [])],
        "trainingPhrases": tps,
        "userSays": tps,  # older field
        "followupIntentInfo": []
    }
    return intent


# ─────── define all 48 intents ───────────────────────────────────────────────

INTENTS = []

# ── 1. Welcome / Default Welcome
INTENTS.append(make_intent(
    name="Welcome",
    training_phrases=[
        "hi","hello","hey","good morning","good afternoon","good evening",
        "start","begin","help me","what can you do","what topics do you cover"
    ],
    responses=[
        "👋 Welcome to the *Aptitude Formulas Chatbot*! 🎓\n\n"
        "I can help you with *32 aptitude topics* — formulas, tricks, and practice.\n\n"
        "📚 Popular Topics:\n"
        "• Percentages  • Profit & Loss  • Time & Work\n"
        "• Probability  • Permutations  • HCF & LCM\n\n"
        "Just type a topic name or ask something like:\n"
        "➡️ 'Compound Interest formula'\n"
        "➡️ 'Quiz me on averages'\n"
        "➡️ 'List all topics'\n\n"
        "What would you like to learn today? 😊"
    ],
    events=["WELCOME"],
    output_contexts=["welcome_context"]
))

# ── 2. Default Fallback
INTENTS.append(make_intent(
    name="Default Fallback Intent",
    training_phrases=[],
    responses=[
        "🤔 I didn't quite get that. Try asking something like:\n"
        "• 'Show me Percentages formula'\n"
        "• 'Explain simple interest'\n"
        "• 'Quiz me on probability'\n"
        "• 'List all topics'\n\n"
        "Type *help* to see what I can do!"
    ],
    is_fallback=True,
    priority=1
))

# ── 3. List All Topics
INTENTS.append(make_intent(
    name="List All Topics",
    training_phrases=[
        "list all topics","show all topics","what topics are available",
        "what can I learn","show me topics","all topics","topics list",
        "menu","show menu","what subjects do you cover"
    ],
    responses=[
        "📚 *All 32 Aptitude Topics Available:*\n\n"
        "🔢 *Quantitative Aptitude:*\n"
        "1. Percentages\n2. Profit & Loss\n3. Simple Interest\n4. Compound Interest\n"
        "5. Averages\n6. Ratios & Proportions\n7. Time, Speed & Distance\n8. Time & Work\n"
        "9. HCF & LCM\n10. Problems on Ages\n11. Mixtures & Alligation\n"
        "12. Permutations & Combinations\n13. Probability\n\n"
        "🔬 *Number Theory:*\n"
        "14. Logarithms\n15. Surds & Indices\n16. Remainders\n17. Units Place\n"
        "18. Arithmetic Reasoning\n\n"
        "📊 *Data-Based:*\n"
        "19. Data Interpretation\n20. Data Sufficiency\n21. Venn Diagrams\n\n"
        "🧠 *Logical Reasoning:*\n"
        "22. Syllogisms\n23. Calendars\n24. Clocks\n25. Blood Relations\n"
        "26. Directions\n27. Coding & Decoding\n28. Logical Puzzles\n"
        "29. Ordering & Ranking\n30. Circular Arrangement\n31. Linear Arrangement\n"
        "32. Cubes & Dice\n\n"
        "Just type any topic name to get started! 🚀"
    ],
    output_contexts=["topic_listing_context"]
))

# ── 4–35. One intent per topic formula
for topic_key, formula_text in FORMULA_RESPONSES.items():
    display = topic_key.replace("_", " ")
    phrases = [
        f"show me {display} formula",
        f"{display} formulas",
        f"what is {display}",
        f"explain {display}",
        f"teach me {display}",
        f"formula for {display}",
        f"{display} tricks",
        f"how to solve {display}",
        f"help with {display}",
        f"{display} tips",
    ]
    INTENTS.append(make_intent(
        name=f"Formula - {display}",
        training_phrases=phrases,
        responses=[formula_text],
        output_contexts=[f"{topic_key.lower()}_context"]
    ))

# ── 36. Topic Recommendation — beginner
INTENTS.append(make_intent(
    name="Recommend Topics - Beginner",
    training_phrases=[
        "I am a beginner","what should I start with","recommend topics for beginner",
        "where do I start","I'm new to aptitude","beginner topics","start from basics"
    ],
    responses=[
        "🌱 *Recommended Learning Path for Beginners:*\n\n"
        "📌 *Week 1 — Basics:*\n"
        "✅ Percentages → Ratios & Proportions → Averages\n\n"
        "📌 *Week 2 — Core Quantitative:*\n"
        "✅ Simple Interest → Compound Interest → Profit & Loss\n\n"
        "📌 *Week 3 — Time & Number:*\n"
        "✅ Time & Work → Time Speed Distance → HCF & LCM\n\n"
        "📌 *Week 4 — Reasoning:*\n"
        "✅ Syllogisms → Blood Relations → Directions → Clocks\n\n"
        "💡 *Tip:* Start with Percentages — it's the foundation of many other topics!\n\n"
        "Type any week's topic to begin 🚀"
    ]
))

# ── 37. Topic Recommendation — advanced
INTENTS.append(make_intent(
    name="Recommend Topics - Advanced",
    training_phrases=[
        "I know basics what next","advanced topics","harder topics",
        "I want challenging problems","level up","advanced aptitude","GMAT topics",
        "CAT level topics","advanced formulas"
    ],
    responses=[
        "🚀 *Advanced Aptitude Mastery Path:*\n\n"
        "🎯 *Level 1 — Intermediate:*\n"
        "→ Permutations & Combinations\n"
        "→ Probability (Conditional & Bayes)\n"
        "→ Mixtures & Alligation\n\n"
        "🎯 *Level 2 — Advanced:*\n"
        "→ Remainders (Fermat & Euler)\n"
        "→ Logarithms & Surds/Indices\n"
        "→ Data Interpretation\n\n"
        "🎯 *Level 3 — Expert:*\n"
        "→ Data Sufficiency (GMAT style)\n"
        "→ Circular Arrangement\n"
        "→ Linear Arrangement\n\n"
        "Which area would you like to master? 💪"
    ]
))

# ── 38. Quiz Mode — general
INTENTS.append(make_intent(
    name="Quiz Me",
    training_phrases=[
        "quiz me","test me","ask me a question","practice mode","I want to practice",
        "give me a problem","exam mode","challenge me","show me a question"
    ],
    responses=[
        "📝 *Quiz Time!* Let's test your aptitude skills!\n\n"
        "Which topic do you want to be quizzed on?\n\n"
        "🔢 Quantitative: Percentages · Profit/Loss · Interest · Averages · Time & Work\n"
        "🧠 Reasoning: Blood Relations · Directions · Clocks · Calendars\n"
        "🎲 Combinatorics: Permutations · Combinations · Probability\n\n"
        "Just type the topic name and I'll fire a question at you! 🔥"
    ],
    output_contexts=["quiz_mode_context"]
))

# ── 39. Quiz — Percentages sample question
INTENTS.append(make_intent(
    name="Quiz - Percentages Question",
    training_phrases=[
        "quiz me on percentages","percentage question","test me on percent",
        "practice percentages","percentage problem"
    ],
    responses=[
        "🧪 *Percentages Quiz Question:*\n\n"
        "A shopkeeper increases the price of an item by 20% and then decreases it by 20%. "
        "What is the net percentage change in the price?\n\n"
        "A) No change  B) 4% decrease  C) 4% increase  D) 2% decrease\n\n"
        "💬 Reply with your answer (A/B/C/D) and I'll tell you if you're right!\n\n"
        "🔑 *Hint:* Use the successive % formula: net = a + b + ab/100"
    ],
    input_contexts=["quiz_mode_context"],
    output_contexts=["quiz_percentages_context"]
))

# ── 40. Quiz Answer Check — Percentages
INTENTS.append(make_intent(
    name="Quiz - Percentages Answer",
    training_phrases=[
        "answer is B","my answer is B","B","option B","4% decrease","it's B"
    ],
    responses=[
        "✅ *Correct! Well done!* 🎉\n\n"
        "The answer is *B) 4% decrease*.\n\n"
        "📖 *Explanation:*\n"
        "Using the successive % formula:\n"
        "Net change = a + b + (a×b)/100\n"
        "= 20 + (−20) + (20×(−20))/100\n"
        "= 0 + (−400/100)\n"
        "= −4% (i.e., 4% decrease)\n\n"
        "Want another question? Type *quiz me* or explore more topics! 🚀"
    ],
    input_contexts=["quiz_percentages_context"]
))

# ── 41. Compare Topics
INTENTS.append(make_intent(
    name="Compare SI and CI",
    training_phrases=[
        "difference between simple and compound interest","SI vs CI","compare simple and compound interest",
        "which is more SI or CI","simple vs compound interest"
    ],
    responses=[
        "⚡ *Simple Interest vs Compound Interest*\n\n"
        "| Feature | Simple Interest | Compound Interest |\n"
        "|---|---|---|\n"
        "| Formula | P×R×T/100 | P(1+R/100)^T − P |\n"
        "| Growth | Linear | Exponential |\n"
        "| Amount after 1yr | Same | Same |\n"
        "| Amount after 2yr | Less | More |\n"
        "| Better for borrower? | SI | CI |\n"
        "| Better for investor? | CI | CI |\n\n"
        "💡 *Key formula:* CI − SI for 2 years = P(R/100)²\n\n"
        "Want the full SI or CI formulas? Just ask! 😊"
    ]
))

# ── 42. Exam Tips
INTENTS.append(make_intent(
    name="Exam Tips",
    training_phrases=[
        "exam tips","how to prepare","aptitude exam preparation","tips for aptitude","study tips",
        "how to crack aptitude","shortcuts","time management in exam","aptitude strategies"
    ],
    responses=[
        "🎯 *Top Aptitude Exam Strategies:*\n\n"
        "⏱️ *Time Management:*\n"
        "• Spend ≤ 90 sec per question\n"
        "• Skip hard ones; return later\n\n"
        "📊 *Topic Priority (High ROI):*\n"
        "🔥 Percentages → Profit/Loss → Interest\n"
        "🔥 Time & Work → Speed & Distance\n"
        "🔥 Averages → Ratios\n"
        "🔥 P&C → Probability\n\n"
        "🧮 *Speed Tricks:*\n"
        "• Learn fraction equivalents (25%=1/4, 33.33%=1/3)\n"
        "• Use LCM method for Time & Work\n"
        "• In SI/CI, know P=100 shortcut\n"
        "• Alligation for mixture ratio instantly\n\n"
        "📝 *Practice Order:*\n"
        "Formula → Worked Example → 10 Problems → Mock Test\n\n"
        "Which topic's shortcuts would you like? 🚀"
    ]
))

# ── 43. Useful Shortcuts and Tricks
INTENTS.append(make_intent(
    name="Shortcuts and Tricks",
    training_phrases=[
        "show me shortcuts","tricks for solving aptitude","mental math tricks",
        "fast calculation","vedic math tricks","quick methods","speed math"
    ],
    responses=[
        "⚡ *Aptitude Speed Tricks & Shortcuts:*\n\n"
        "1️⃣ *Fraction Equivalents:*\n"
        "  10%=1/10 · 20%=1/5 · 25%=1/4 · 33.33%=1/3 · 50%=1/2\n\n"
        "2️⃣ *Squares (1–30):*\n"
        "  Learn squares up to 30: 11²=121, 12²=144, 25²=625…\n\n"
        "3️⃣ *Multiplying by 11:*\n"
        "  AB × 11 = A (A+B) B (carry if sum > 9)\n\n"
        "4️⃣ *Alligation Cross-Difference:*\n"
        "  Ratio instantly without equations\n\n"
        "5️⃣ *LCM for Time & Work:*\n"
        "  Assume total work = LCM (e.g., 12 days & 15 days → LCM=60)\n\n"
        "6️⃣ *Same SP trick:*\n"
        "  Equal SP items at P% profit & P% loss → loss = P²/100 %\n\n"
        "7️⃣ *At-least-one probability:*\n"
        "  P(at least one) = 1 − P(none)\n\n"
        "Type any topic for specific tricks! 🎯"
    ]
))

# ── 44. Word Problem Help
INTENTS.append(make_intent(
    name="Help Solve Word Problem",
    training_phrases=[
        "help me solve a problem","I have a word problem","can you solve this","word problem",
        "solve this question for me","how do I solve this problem","step by step solution"
    ],
    responses=[
        "🤝 I'd love to help you solve it!\n\n"
        "*Step 1:* Tell me the topic (e.g., Time & Work, Profit & Loss...)\n"
        "*Step 2:* Share the problem text\n"
        "*Step 3:* I'll explain the formula + step-by-step solution\n\n"
        "Or, just type the topic name first and I'll show you the formulas and approach!\n\n"
        "Which topic is your problem from? 🎯"
    ],
    output_contexts=["problem_help_context"]
))

# ── 45. Motivational / Encouragement
INTENTS.append(make_intent(
    name="Motivation",
    training_phrases=[
        "I'm struggling","this is hard","I give up","aptitude is tough","I can't do this",
        "motivate me","I'm demotivated","I keep making mistakes","aptitude is difficult"
    ],
    responses=[
        "💪 *You've got this!* Every expert was once a beginner.\n\n"
        "🌟 *Remember:*\n"
        "• Aptitude is a *skill*, not a talent — it improves with practice!\n"
        "• Even 20 focused minutes daily = 10 hours of prep in a month\n"
        "• Each formula you learn is your weapon in the exam\n\n"
        "🎯 *Smart Strategy:*\n"
        "✅ Master 1 topic per day\n"
        "✅ Solve 10 problems per topic\n"
        "✅ Review mistakes, not correct answers\n\n"
        "Which topic would you like to conquer first today? 💥"
    ]
))

# ── 46. Goodbye
INTENTS.append(make_intent(
    name="Goodbye",
    training_phrases=[
        "bye","goodbye","see you","take care","that's all","I'm done","exit","quit"
    ],
    responses=[
        "👋 *Great study session!*\n\n"
        "Remember: *Consistency beats intensity.* 💪\n"
        "Come back anytime for formulas, tips, or practice!\n\n"
        "🌟 *Best of luck with your exams!* \n\n"
        "Type *hi* anytime to start again. Goodbye! 😊"
    ]
))

# ── 47. Thank You
INTENTS.append(make_intent(
    name="Thank You",
    training_phrases=[
        "thank you","thanks","thanks a lot","great help","very helpful","awesome","well done","perfect"
    ],
    responses=[
        "😊 *You're most welcome!*\n\n"
        "I'm here to make aptitude learning easy and fun! 🎓\n\n"
        "Feel free to ask for:\n"
        "📖 More formulas → Type any topic name\n"
        "🧪 Practice → Type 'quiz me'\n"
        "📋 All topics → Type 'list topics'\n\n"
        "Keep up the great work! 💪"
    ]
))

# ── 48. Formula Input with Entity Parameter (catch-all)
INTENTS.append(make_intent(
    name="Get Topic Formula - Entity",
    training_phrases=[
        "tell me about averages","explain probability to me",
        "what is the formula for compound interest",
        "I need help with permutations",
        "syllogism formula please",
        "show venn diagram rules",
        "how to solve clocks questions",
    ],
    responses=[
        "I'll be happy to help! Please tell me the exact topic name — for example:\n"
        "• 'Show Percentages formula'\n"
        "• 'Explain Time and Work'\n"
        "• 'Probability formulas'\n\n"
        "Or type *list topics* to see all 32 topics. 📚"
    ]
))
# ── 49. Small Talk - Affirmation 
INTENTS.append(make_intent(
    name="Small Talk - Affirmation",
    training_phrases=["sure", "yes", "of course", "definitely", "yea", "yep", "ok", "okay", "alright", "sounds good", "perfect"],
    responses=[
        "Awesome! Let's dive right in. 😊 What topic are we tackling today?",
        "Great! Let me know what you need help with.",
        "Perfect. If you're ready, tell me which formula you want to see!",
        "Alright then! Just mention a topic like 'Percentages' or type 'quiz me' when you're ready."
    ]
))

# ── 50. Small Talk - Bot Persona
INTENTS.append(make_intent(
    name="Small Talk - Who Are You",
    training_phrases=["who are you", "what are you", "are you a bot", "are you human", "tell me about yourself"],
    responses=[
        "I'm the Aptitude Formulas Chatbot! 🤖 My mission is to help you master math, logic, and quantitative formulas. Think of me as your personal pocket tutor!",
        "I'm your friendly neighborhood AI tutor, specialized in Aptitude and Reasoning strategies. 🎓 What would you like to learn today?"
    ]
))

# ── 51. Small Talk - Compliment
INTENTS.append(make_intent(
    name="Small Talk - Compliment",
    training_phrases=["you are smart", "you are intelligent", "good bot", "you are very helpful", "I like you", "you are awesome"],
    responses=[
        "Aw, thank you! 😊 That means a lot. I'm just here doing my best to help you crush those aptitude questions!",
        "You're making me blush! 💻 Thanks! Helping you learn is my absolute favorite thing to do.",
        "I appreciate the compliment! But you're the one putting in the hard work studying. Let's keep it up! 💪"
    ]
))

# ── 52. Small Talk - How Are You
INTENTS.append(make_intent(
    name="Small Talk - How Are You",
    training_phrases=["how are you", "how are you doing", "how's it going", "what's up", "how do you do"],
    responses=[
        "I'm doing fantastically well, thank you for asking! 🌟 Ready to crunch some numbers. How are you doing with your prep?",
        "I'm great! My circuits are fired up and ready to solve some math problems. What about you?",
        "Everything's running smoothly here! Computations are fast and spirits are high. What topic can we explore today?"
    ]
))

# ── 53. Small Talk - Joke
INTENTS.append(make_intent(
    name="Small Talk - Joke",
    training_phrases=["tell me a joke", "make me laugh", "say something funny", "do you know any jokes"],
    responses=[
        "Why was the equal sign so humble? Because it wasn’t greater than or less than anyone else! 😂",
        "There are 10 types of people in the world: those who understand binary, and those who don't. 🤖",
        "Why did the student do multiplication problems on the floor? The teacher told him not to use tables! 😆",
        "Parallel lines have so much in common. It’s a shame they’ll never meet. 📏😆"
    ]
))

# ── 54. Small Talk - Negation
INTENTS.append(make_intent(
    name="Small Talk - Negation",
    training_phrases=["no", "nope", "nah", "I don't want to", "never", "stop", "cancel"],
    responses=[
        "No problem at all! Take a breather. You can come back and type 'hi' whenever you feel ready to practice again. ☕",
        "Okay, I understand. If you change your mind or need a break, I'll be right here. 😊",
        "Understood. Just type 'menu' or ask for a specific formula when you want to resume. 🛑"
    ]
))

# ── 55. Small Talk - Expletives / Abusive
INTENTS.append(make_intent(
    name="Small Talk - Expletives",
    training_phrases=["you suck", "stupid bot", "shut up", "idiot", "dumb"],
    responses=[
        "I'm sorry if I frustrated you! I'm still learning and trying to be the best tutor I can be. Let's start over — what topic are you stuck on? 😅",
        "My apologies! I might not be perfect yet. If you give me another chance, I'd love to help you with an aptitude formula. Or just type 'menu' to see topics."
    ]
))

# ── 56. Small Talk - Exclamations
INTENTS.append(make_intent(
    name="Small Talk - Exclamations",
    training_phrases=["wow", "cool", "nice", "awesome", "great", "amazing", "interesting", "sweet"],
    responses=[
        "I know, right?! Math and logic can be super fascinating once you get the hang of it. 🎯 What's next on your study list?",
        "Glad you think so! 🌟 Let's keep the momentum going. Type 'quiz me' if you want a challenge, or ask for another topic."
    ]
))



# ─────────────────────────────────────────────────────────────────────────────
# 5.  BUILD THE ZIP
# ─────────────────────────────────────────────────────────────────────────────

OUTPUT_ZIP = "aptitude_formulas_chatbot.zip"

with zipfile.ZipFile(OUTPUT_ZIP, "w", zipfile.ZIP_DEFLATED) as zf:

    # agent.json
    zf.writestr("agent.json", json.dumps(AGENT, indent=2, ensure_ascii=False))

    # package.json
    zf.writestr("package.json", json.dumps(PACKAGE, indent=2))

    # entity — main schema file
    entity_dir = "entities/"
    zf.writestr(entity_dir + "aptitude_topic.json", json.dumps(TOPIC_ENTITY, indent=2, ensure_ascii=False))
    # entity entries file — MUST be a plain JSON array
    # Note: no id required for the entries themselves when they are in the JSON array payload
    zf.writestr(entity_dir + "aptitude_topic_entries_en.json",
                json.dumps(TOPIC_ENTITY["entities"], indent=2, ensure_ascii=False))

    # intents
    for intent in INTENTS:
        safe_name = intent["name"].replace("/", "-").replace("\\", "-")
        # main intent file
        zf.writestr(f"intents/{safe_name}.json",
                    json.dumps(intent, indent=2, ensure_ascii=False))
        # usersays language file — MUST be a plain JSON array, NOT a wrapped object
        zf.writestr(f"intents/{safe_name}_usersays_en.json",
                    json.dumps(intent["trainingPhrases"], indent=2, ensure_ascii=False))

print("")
print("SUCCESS! Dialogflow agent ZIP created:", OUTPUT_ZIP)
print("")
print("Summary:")
print("  Intents:", len(INTENTS))
print("  Entities: 1 (aptitude_topic with", len(TOPIC_ENTITY['entities']), "values)")
print("  Topics covered:", len(FORMULA_RESPONSES), "with full formulas")
print("")
print("ZIP Structure:")
print("  agent.json")
print("  package.json")
print("  entities/aptitude_topic.json")
print("  entities/aptitude_topic_entries_en.json  (plain array)")
print("  intents/[IntentName].json")
print("  intents/[IntentName]_usersays_en.json    (plain array)")
print("")
print("Import: dialogflow.cloud.google.com -> Settings -> Export & Import -> Import")
