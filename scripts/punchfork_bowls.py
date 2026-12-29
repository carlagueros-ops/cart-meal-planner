# Bowl recipes found on Punchfork (punchfork.com/recipes/bowl and its paleo, keto and
# gluten-free lists), each matched to the original blog recipe: the same ingredients in the
# same proportions, scaled to the app's servings. Steps are written in our own words, and
# every dish links back to the original. Imported by build_recipes.py.
#
# Amounts are written the way the original lists them ("1.25 lb", "1/2 cup", "2 cloves")
# and converted here to the app's "servings of a package" numbers. Salt, pepper, cooking
# oil, water and dried spices are pantry items, as in the rest of the app; the steps give
# the original's spice amounts per batch.
from fractions import Fraction
import re

# ---------- New ingredients: [name, package price, servings per package, flags, pantry words, [amount, unit]] ----------
ING_ADD = {
  # meats
  "groundpork":["Ground pork (1 lb)",4.00,4,"m","pork,ground pork",[1,"lb"]],
  "porkshoulder":["Pork shoulder (1 lb)",3.00,3,"m","pork shoulder,pork butt",[1,"lb"]],
  "porksirloin":["Pork sirloin roast (1 lb)",3.50,3,"m","pork sirloin,pork roast",[1,"lb"]],
  "bacon":["Bacon (12 oz)",5.50,6,"m","bacon",[12,"slices"]],
  "groundchicken":["Ground chicken (1 lb)",4.50,4,"mc","ground chicken",[1,"lb"]],
  "flank":["Flank or skirt steak (1 lb)",9.50,4,"m","flank steak,skirt steak,flap steak",[1,"lb"]],
  "ribeye":["Ribeye steak (1 lb)",12.00,4,"m","ribeye,rib eye,strip steak",[1,"lb"]],
  "brisket":["Beef brisket (1 lb)",6.50,2,"m","brisket",[1,"lb"]],
  # produce
  "cherrytom":["Cherry tomatoes (pint)",3.00,4,"","cherry tomato,grape tomato",[10,"oz"]],
  "poblano":["Poblano peppers (2)",1.50,4,"","poblano",[2,"poblanos"]],
  "ginger":["Fresh ginger",1.00,12,"","ginger root,fresh ginger",[4,"tbsp grated"]],
  "parsley":["Parsley",1.00,8,"","parsley",[1,"bunch"]],
  "dill":["Fresh dill",2.00,8,"","dill",[1,"bunch"]],
  "mint":["Fresh mint",2.00,8,"","mint",[1,"bunch"]],
  "basil":["Fresh basil",2.50,8,"","basil",[1,"bunch"]],
  "kale":["Kale",2.00,4,"","kale",[1,"bunch"]],
  "greens":["Salad greens or arugula (5 oz)",3.50,3,"","mixed greens,spring mix,arugula,salad greens",[5,"oz"]],
  "radishes":["Radishes",1.50,8,"","radish",[10,"radishes"]],
  "beets":["Beets (3)",2.50,12,"","beet,beetroot",[3,"beets"]],
  "shallots":["Shallots (3)",2.50,6,"","shallot",[3,"shallots"]],
  "spaghettisquash":["Spaghetti squash",3.50,2,"","spaghetti squash",[1,"squash"]],
  "plantain":["Sweet plantains (2)",1.50,4,"","plantain",[2,"plantains"]],
  "pineapplefresh":["Pineapple (whole)",3.00,6,"","fresh pineapple",[1,"pineapple"]],
  "bokchoy":["Baby bok choy (1 lb)",3.00,4,"","bok choy",[6,"baby bok choy"]],
  "broccolislaw":["Broccoli slaw (12 oz)",2.50,4,"","broccoli slaw",[12,"oz"]],
  "brussels":["Brussels sprouts (1 lb)",3.00,4,"","brussels sprout",[1,"lb"]],
  "freshberries":["Fresh berries (1 lb)",4.00,4,"","strawberries,blueberries,raspberries",[3,"cups"]],
  "cornears":["Corn on the cob (4 ears)",2.50,4,"","corn on the cob,ears of corn",[4,"ears"]],
  "caulihead":["Cauliflower (head)",3.00,4,"","cauliflower,head of cauliflower",[1,"head"]],
  "serrano":["Serrano peppers (3)",0.75,6,"","serrano",[3,"serranos"]],
  # jars, sauces and dry goods
  "kimchi":["Kimchi (16 oz jar)",5.50,8,"s","kimchi",[2,"cups"]],
  "fishsauce":["Fish sauce (7 oz)",3.50,14,"","fish sauce",[14,"tbsp"]],
  "oystersauce":["Oyster sauce (9 oz)",3.00,16,"sg","oyster sauce",[16,"tbsp"]],
  "darksoy":["Dark soy sauce (16 oz)",3.50,32,"g","dark soy",[32,"tbsp"]],
  "mirin":["Mirin or rice wine (10 oz)",3.50,20,"","mirin,rice wine,shaoxing,sake,cooking wine",[20,"tbsp"]],
  "ricevinegar":["Rice vinegar (12 oz)",2.50,24,"","rice vinegar,rice wine vinegar",[24,"tbsp"]],
  "redwinevinegar":["Red wine vinegar (16 oz)",2.50,32,"","red wine vinegar",[32,"tbsp"]],
  "whitevinegar":["White vinegar (32 oz)",1.50,64,"","white vinegar,distilled vinegar",[64,"tbsp"]],
  "tahini":["Tahini (16 oz)",6.00,16,"","tahini",[32,"tbsp"]],
  "miso":["White miso (14 oz)",5.00,24,"","miso",[24,"tbsp"]],
  "pickledginger":["Pickled ginger (6 oz)",3.00,12,"","pickled ginger,sushi ginger",[12,"tbsp"]],
  "maple":["Maple syrup (12 oz)",6.00,24,"","maple syrup",[24,"tbsp"]],
  "aminos":["Coconut aminos (8 oz)",5.00,16,"","coconut aminos",[16,"tbsp"]],
  "coconutsugar":["Coconut sugar (16 oz)",5.00,36,"","coconut sugar",[2.25,"cups"]],
  "chilicrisp":["Chili crisp (7 oz)",5.00,14,"","chili crisp,chili oil",[14,"tbsp"]],
  "hotsauce":["Hot sauce (12 oz)",3.00,24,"","hot sauce,frank's,franks,tabasco",[1.5,"cups"]],
  "mustard":["Yellow mustard (14 oz)",1.50,28,"","mustard,yellow mustard",[28,"tbsp"]],
  "tomatosauce":["Tomato sauce (15 oz can)",1.00,4,"","tomato sauce",[1.75,"cups"]],
  "hummus":["Hummus (10 oz)",3.50,5,"","hummus",[1.25,"cups"]],
  "tzatziki":["Tzatziki (12 oz)",4.50,6,"d","tzatziki",[1.5,"cups"]],
  "nutyeast":["Nutritional yeast (4.5 oz)",5.00,30,"","nutritional yeast",[20,"tbsp"]],
  "cornstarch":["Cornstarch (16 oz)",1.75,48,"","cornstarch,corn starch,potato starch,tapioca starch",[48,"tbsp"]],
  "fivespice":["Chinese five spice",3.50,48,"","five spice,5 spice",[16,"tsp"]],
  "greekseasoning":["Greek seasoning",3.00,24,"","greek seasoning",[8,"tbsp"]],
  "pecans":["Pecans (6 oz)",5.00,6,"","pecan",[1.5,"cups"]],
  "cranberries":["Dried cranberries (6 oz)",3.00,6,"","craisins,dried cranberries",[1.25,"cups"]],
  "bluecheese":["Blue cheese crumbles (4 oz)",3.00,6,"d","blue cheese,bleu cheese",[1,"cup"]],
  "pineapplejuice":["Pineapple juice (six 6-oz cans)",3.00,12,"","pineapple juice",[4.5,"cups"]],
  "olives":["Olives (6 oz jar)",3.50,6,"","olive,kalamata",[1,"cup"]],
  "roastedpepper":["Roasted red peppers (12 oz jar)",3.00,6,"","roasted red pepper",[3,"peppers"]],
  "pickles":["Dill pickles (24 oz jar)",3.50,12,"","pickle,relish",[3,"cups"]],
  "artichokes":["Artichoke hearts (14 oz jar)",3.00,4,"","artichoke",[1,"jar"]],
  "pitachips":["Pita chips (7 oz)",3.50,4,"g","pita chips",[4,"cups"]],
  "wontons":["Wonton wrappers (48)",3.00,6,"ge","wonton wrapper",[48,"wrappers"]],
  "lowcarbtort":["Low-carb tortillas (8)",4.00,8,"g","low carb tortilla,keto tortilla",[8,"tortillas"]],
  "instantrice":["Instant rice (28 oz)",4.50,18,"","instant rice,minute rice",[9,"cups dry"]],
}
# Nutrition for the whole package: [calories, protein g, carbs g, fat g] (typical label/USDA values)
MACROS_ADD = {
  "groundpork":[1194,77,0,96], "porkshoulder":[1130,79,0,81], "porksirloin":[762,93,0,41], "bacon":[630,42,0,49],
  "groundchicken":[649,79,0,37], "flank":[703,95,0,34], "ribeye":[1243,80,0,100], "brisket":[1000,85,0,72],
  "cherrytom":[51,2,11,1], "poblano":[48,2,11,0], "ginger":[19,0,4,0], "parsley":[22,2,4,0], "dill":[10,1,2,0],
  "mint":[20,1,4,0], "basil":[10,1,1,0], "kale":[88,7,11,4], "greens":[28,3,4,0], "radishes":[16,1,3,0],
  "beets":[172,6,38,1], "shallots":[86,3,20,0], "spaghettisquash":[280,6,62,5], "plantain":[440,5,115,1],
  "pineapplefresh":[450,5,118,1], "bokchoy":[59,7,10,1], "broccolislaw":[102,10,20,1], "brussels":[195,15,40,1],
  "freshberries":[145,3,35,1], "caulihead":[150,12,30,2], "cornears":[310,12,68,5], "serrano":[10,1,2,0],
  "kimchi":[68,5,11,2], "fishsauce":[70,10,7,0], "oystersauce":[130,3,28,0], "darksoy":[320,24,56,0],
  "mirin":[700,0,140,0], "ricevinegar":[0,0,0,0], "redwinevinegar":[90,0,1,0], "whitevinegar":[180,0,0,0],
  "tahini":[2700,77,96,244], "miso":[786,46,104,24], "pickledginger":[85,0,20,0], "maple":[1248,0,322,0],
  "aminos":[240,0,48,0], "coconutsugar":[1700,0,454,0], "chilicrisp":[1300,10,20,130], "hotsauce":[0,0,0,0],
  "mustard":[252,14,14,14], "tomatosauce":[102,5,22,1], "hummus":[470,22,40,27], "tzatziki":[340,17,14,24],
  "nutyeast":[512,68,43,4], "cornstarch":[1730,1,413,0], "fivespice":[100,3,20,4], "greekseasoning":[100,3,20,2],
  "pecans":[1175,16,24,122], "cranberries":[524,0,141,2], "bluecheese":[400,24,3,32], "pineapplejuice":[565,4,137,1],
  "olives":[300,2,8,30], "roastedpepper":[63,2,12,1], "pickles":[60,3,12,1], "artichokes":[96,6,20,1],
  "pitachips":[910,21,132,35], "wontons":[990,33,197,5], "lowcarbtort":[560,40,152,20], "instantrice":[2980,60,660,4],
}
EXTRA_ADD = {"kimchi":"f", "fishsauce":"f", "oystersauce":"y", "darksoy":"y", "tahini":"z", "miso":"y",
             "aminos":"k", "chilicrisp":"y", "hummus":"z", "pecans":"t"}

# ---------- Turning "1/2 cup" into servings of a package ----------
WEIGHT = {"lb":16, "oz":1, "g":1/28.35}                      # in ounces
VOLUME = {"cup":48, "tbsp":3, "tsp":1}                        # in teaspoons
UNIT_ALIAS = {"cups":"cup", "c":"cup", "T":"tbsp", "tablespoon":"tbsp", "tablespoons":"tbsp",
              "teaspoon":"tsp", "teaspoons":"tsp", "pound":"lb", "pounds":"lb", "lbs":"lb", "ounce":"oz", "ounces":"oz"}
# How much of the package unit one recipe unit is, for units that aren't simple weights or volumes
EQ = {
  ("cilantro","cup"):0.8, ("parsley","cup"):0.8, ("dill","cup"):1.0, ("mint","cup"):1.0, ("basil","cup"):0.67,
  ("greenonion","each"):1/7, ("greenonion","cup"):1.0,
  ("onion","cup"):1.0, ("onion","oz"):1/7,
  ("garlic","tsp"):1, ("garlic","tbsp"):3, ("garlic","oz"):5.5,
  ("ginger","tsp"):1/3, ("ginger","tbsp"):1, ("ginger","oz"):2.2, ("ginger","knob"):1,
  ("lime","tbsp"):0.5, ("lime","tsp"):1/6, ("lime","cup"):8,
  ("lemon","tbsp"):1/3, ("lemon","tsp"):1/9, ("lemon","cup"):16/3,
  ("avocado","oz"):0.2,
  ("pepper","cup"):0.75,
  ("tomato","cup"):1.0,
  ("cherrytom","cup"):5, ("cherrytom","pint"):10,
  ("cucumber","cup"):0.67, ("cucumber","persian"):0.5, ("cucumber","english"):1.5, ("cucumber","oz"):0.1,
  ("carrots","each"):0.15, ("carrots","large"):0.2, ("carrots","cup"):0.25,
  ("cabbage","cup"):1/7, ("cabbage","oz"):1/14, ("cabbage","bag"):1.0,
  ("lettuce","cup"):0.25, ("lettuce","head"):2.0,
  ("broccoli","cup"):3, ("broccoli","head"):12,
  ("corn","cup"):5,
  ("cauli","cup"):4, ("cauli","head"):20,
  ("spinach","cup"):5,
  ("mushrooms","cup"):2.5,
  ("zucchini","cup"):0.5,
  ("sweetpot","lb"):2, ("sweetpot","cup"):0.35,
  ("potatoes","each"):0.75,
  ("rice","cup cooked"):1/3, ("brownrice","cup cooked"):1/3, ("quinoa","cup cooked"):1/3, ("orzo","cup cooked"):0.4,
  ("blackbeans","cup"):0.67, ("blackbeans","oz"):1/15,
  ("greenchiles","oz"):0.25,
  ("salsa","oz"):1/8, ("salsaverde","oz"):1/8,
  ("feta","oz"):0.25,
  ("quesofresco","cup"):4.5,
  ("olives","each"):1/36,
  ("tomatopaste","oz"):10/6,
  ("coconut","cup"):0.57,
  ("pineapplefresh","cup"):0.25,
  ("edamame","cup"):5,
  ("kale","cup"):1/6,
  ("greens","cup"):1,
  ("broccolislaw","cup"):2.7, ("broccolislaw","bag"):12,
  ("brussels","cup"):0.2,
  ("kimchi","g"):1/220,
  ("porkshoulder","cup"):0.22,
  ("beets","tbsp"):1/16,
  ("chipotle","tbsp"):1,
  ("taco","tbsp"):1/3, ("taco","tsp"):1/9, ("taco","oz"):1,
  ("rotisserie","oz"):0.05, ("rotisserie","cup"):0.29,
  ("chickenbreast","each"):0.5, ("chicken","each"):0.25,
  ("eggs","white"):1,
  ("pickles","each"):1/48,
  ("jalapeno","tbsp"):1/3,
}
COUNT_UNITS = {"each", None, ""}

def num(s):
    s = s.strip()
    if " " in s:                                   # "1 1/4"
        a, b = s.split(None, 1)
        return float(Fraction(a)) + float(Fraction(b))
    return float(Fraction(s))

def to_pkg(ING, iid, amt, unit):
    """Amount in the package's own unit."""
    pkg_amt, pkg_unit = ING[iid][5]
    unit = UNIT_ALIAS.get(unit, unit) or "each"
    pu = pkg_unit.replace("cups dry", "cup").replace("cups", "cup")
    if (iid, unit) in EQ:
        return amt * EQ[(iid, unit)]
    # "2 tbsp cilantro" when only a per-cup figure is known, "8 oz" when only per-lb is known
    for base, table in (("cup", VOLUME), ("tbsp", VOLUME), ("oz", WEIGHT), ("lb", WEIGHT)):
        if unit in table and (iid, base) in EQ:
            return amt * table[unit] / table[base] * EQ[(iid, base)]
    if unit in COUNT_UNITS or unit == pkg_unit or unit + "s" == pkg_unit or unit == pu:
        return amt
    if unit in WEIGHT and pu in WEIGHT:
        return amt * WEIGHT[unit] / WEIGHT[pu]
    if unit in VOLUME and pu in VOLUME:
        return amt * VOLUME[unit] / VOLUME[pu]
    raise ValueError(f"No conversion for {iid}: {amt} {unit} (package unit {pkg_unit})")

def parse(ING, spec, serves):
    """'chickenbreast 1.25 lb; onion 1; cilantro 1/4 cup' -> app ingredient string, per serving"""
    out = []
    for part in [p.strip() for p in spec.split(";") if p.strip()]:
        m = re.match(r"^([a-z0-9]+)\s+([\d./ ]+?)(?:\s+([a-zA-Z][a-zA-Z ]*))?$", part)
        if not m:
            raise ValueError("Can't read " + part)
        iid, amt, unit = m.group(1), num(m.group(2)), (m.group(3) or "").strip()
        if iid not in ING:
            raise KeyError(iid)
        per, pkg_amt = ING[iid][2], ING[iid][5][0]
        q = to_pkg(ING, iid, amt, unit) / serves * per / pkg_amt
        out.append((iid, q))
    q = {}
    for iid, n in out:
        q[iid] = q.get(iid, 0) + n
    return " ".join(i if abs(n - 1) < 1e-6 else f"{i}:{round(n, 4):g}" for i, n in q.items())

RAW = []
def bowl(code, name, serves, minutes, tags, ings, steps, keeps=4, freezes=True, source=None, url=None):
    RAW.append(dict(code=code, name=name, serves=serves, minutes=minutes, tags=tags, ings=ings,
                    steps=steps, keeps=keeps, freezes=freezes, source=source, url=url))

def rows(ING):
    """Rows in build_recipes.py's format, once every ingredient is known."""
    out = []
    for r in RAW:
        rid = "pf-" + re.sub(r"[^a-z0-9]+", "-", r["name"].lower()).strip("-")
        out.append([rid, r["name"], "bowl", r["minutes"], r["tags"], parse(ING, r["ings"], r["serves"]),
                    r["steps"], r["keeps"], r["freezes"], {"name": r["source"], "url": r["url"]}])
    return out

# =====================================================================
# Chicken
# =====================================================================
bowl("C1", "Crock Pot chicken and rice burrito bowls", 6, 290, "Mexican sc",
  "chickenbreast 2 lb; onion 1; salsa 2.5 cup; chickenbroth 3 cup; taco 1; instantrice 2.75 cup; blackbeans 1 can; cheese 1.5 cup",
  ["Put the chicken breasts in the slow cooker with the diced onion, salsa, chicken broth, taco seasoning and cumin (1 tsp per 6 servings, if you like it). Cover and cook on low about 4 hours, until the chicken reaches 165°F.",
   "Lift out the chicken, shred it with two forks and stir it back into the pot.",
   "Turn the cooker to high, stir in the instant rice and the drained black beans, cover and cook about 40 minutes, until the rice is tender and most of the liquid is absorbed.",
   "Scatter the shredded Colby jack over the top, cover a few minutes until it melts, then spoon into bowls with your favorite toppings."],
  4, True, "The Country Cook", "https://www.thecountrycook.net/crock-pot-chicken-and-rice-burrito-bowl/")

bowl("C2", "Instant Pot chipotle chicken bowls with cilantro lime quinoa", 4, 35, "Mexican ip",
  "chicken 1 lb; chipotle 1 tbsp; salsa 1 cup; cornears 2; quinoa 3/4 cup; lime 2; cilantro 4 tbsp; cherrytom 1 cup; avocado 4 oz",
  ["Stir together the chipotle paste, mild salsa, ½ tsp each salt and cumin (per 4 servings) and some pepper. Put the chicken thighs in the Instant Pot and pour the sauce over.",
   "Cook on High pressure 20 minutes and release the pressure. Set the corn cobs on top and cook on High 2 minutes more, then release again; the chicken should be at 165°F.",
   "Meanwhile bring the quinoa to a boil in water (1½ cups per cup of quinoa) with a pinch of salt, cover and simmer on low 18 to 22 minutes. Fluff it and stir in the juice of 1 lime (per 4 servings), a little olive oil and half the chopped cilantro.",
   "Shred the chicken and toss it with some of the sauce from the pot (about ½ cup per 4 servings). Cut the corn off the cobs.",
   "Fill the bowls with quinoa, chipotle chicken, corn, halved cherry tomatoes and sliced avocado, and finish with the rest of the cilantro and lime wedges."],
  4, False, "Skinnytaste", "https://www.skinnytaste.com/instant-pot-chipotle-chicken-bowls-with-cilantro-lime-quinoa/")

bowl("C3", "Chicken taco poblano rice bowls", 4, 25, "Mexican",
  "chickenbreast 1.25 lb; onion 1; cilantro 1/4 cup; poblano 1; tomato 1; lime 1; corn 1 cup; brownrice 3 cup cooked; cheese 1/4 cup; sourcream 1/4 cup",
  ["Cut the chicken into ½-inch cubes. For the taco seasoning, mix (per 4 servings) 1 tsp each garlic powder, cumin and salt with ½ tsp each chili powder, paprika and oregano.",
   "For the pico de gallo, stir 3 tbsp of the diced red onion with the diced tomato, chopped cilantro, the lime juice and a pinch of salt.",
   "Brown the chicken in a little oil in a large skillet over medium-high heat, 2 to 3 minutes.",
   "Add the rest of the onion, the diced poblano and the taco seasoning and cook until soft and the chicken reaches 165°F. Stir in a splash of water and the corn, cook 1 to 2 minutes, then take it off the heat.",
   "Spoon brown rice into bowls and top with the chicken, cheddar-jack, pico de gallo and a spoon of sour cream or Greek yogurt."],
  4, True, "Skinnytaste", "https://www.skinnytaste.com/chicken-taco-poblano-rice-bowls/")

bowl("C4", "Street corn chicken rice bowls", 5, 105, "Mexican",
  "chicken 1.75 lb; lime 4 tbsp; garlic 2; cornears 4; mayo 1/4 cup; yogurt 1/4 cup; cilantro 4 tbsp; quesofresco 1/2 cup; rice 3 cup cooked; avocado 1; onion 1/3; vinegar 3 tbsp",
  ["Whisk 3 tbsp olive oil, 3 tbsp of the lime juice, the garlic, 1 tsp each chipotle chili powder, cumin and salt (per 5 servings) and some pepper. Coat the chicken thighs and refrigerate 1 to 12 hours.",
   "Quick-pickle the red onion: slice it thin and cover with the vinegar, a pinch of sugar and salt for at least 20 minutes.",
   "Grill the corn over medium-high heat until charred all over, then grill the chicken 6 to 7 minutes per side, until 165°F. Rest both under foil.",
   "Stir together the mayo, Greek yogurt, the last 1 tbsp lime juice, half the cilantro, 1 tsp chili powder and half the cotija. Season with salt.",
   "Cut the corn off the cobs and toss it in the dressing. Slice the chicken.",
   "Fill the bowls with rice, chicken, street corn, sliced avocado and pickled onions, and finish with the rest of the cotija and cilantro and a sprinkle of chili powder."],
  3, False, "Cooking Classy", "https://www.cookingclassy.com/street-corn-chicken-rice-bowls/")

bowl("C5", "Green chile chicken burrito bowls", 6, 28, "Mexican ip",
  "chickenbreast 4; salsaverde 1 cup; greenchiles 1 can; avocado 2; cherrytom 1.5 cup; greenonion 2; lime 3 tbsp; cauli 6 cup; onion 1; poblano 1",
  ["Set the frozen cauliflower rice on the counter to thaw while you cook. Cut the chicken breasts into strips.",
   "Put the chicken in the Instant Pot with the green chile salsa and the diced green chiles. Pressure cook on High (strips take about 8 minutes), let the pressure release naturally, check that the chicken is at 165°F, and shred it.",
   "Set the pot to Sauté and simmer the sauce until it thickens, then stir the chicken back in.",
   "For the salsa, toss diced avocado with 1 tbsp of the lime juice, then add halved cherry tomatoes, sliced green onions, 1 tbsp olive oil (per 6 servings), the rest of the lime juice and salt.",
   "Sauté the chopped onion and diced poblano in oil until soft, add 1 tsp cumin, then cook the cauliflower rice until hot and dry. Season with salt and pepper.",
   "Spoon the cauliflower rice into bowls and top with the green chile chicken and the avocado salsa."],
  3, False, "Kalyn's Kitchen", "https://kalynskitchen.com/instant-pot-low-carb-green-chile-chicken-burrito-bowl/")

bowl("C6", "Blackened chicken avocado power bowls", 4, 30, "American oven",
  "chickenbreast 2 lb; broccoli 2 cup; pepper 2; chickpeas 1 can; cabbage 1 cup; avocado 1",
  ["Mix the blackening spice (per 4 servings: 1 tbsp chili powder, 2 tsp paprika, 1 tsp each onion powder, cumin, Italian seasoning and salt, ½ tsp garlic powder, ¼ tsp pepper) and rub it over both sides of the thin-sliced chicken.",
   "Heat the oven to 425°F. Toss the broccoli, sliced red and yellow peppers and drained chickpeas with oil, salt and pepper and roast about 15 minutes.",
   "Meanwhile sear the chicken in olive oil in a skillet over medium-high heat, 2 to 3 minutes per side, until 165°F.",
   "Divide the chicken, roasted vegetables, chopped red cabbage and avocado among the bowls."],
  3, False, "The Recipe Critic", "https://therecipecritic.com/blackened-chicken-avocado-power-bowls/")

bowl("C7", "Instant Pot chicken teriyaki bowls", 5, 25, "Asian ip",
  "chickenbreast 1 lb; teriyaki 2 cup; rice 1.5 cup; chickenbroth 1.5 cup; sesameoil 2 tsp; pepper 2; broccoli 1 head; sesameseeds 1 tbsp; greenonion 2",
  ["Rinse the jasmine rice until the water runs clear, spread it in the Instant Pot and pour the broth over it.",
   "Season the chicken with salt, pepper, ½ tsp garlic powder and ¼ tsp ground ginger (per 5 servings), lay it on the rice and spoon ¼ cup of the teriyaki sauce over. Cook on High pressure 4 minutes (6 to 8 for thick breasts), let the pressure release naturally 10 minutes, then release the rest. The chicken should be at 165°F.",
   "While it cooks, stir-fry the chopped peppers and broccoli in the sesame oil until crisp-tender, then toss with a little teriyaki.",
   "Rest and slice the chicken, fluff the rice, and return everything to the pot with more teriyaki sauce.",
   "Serve in bowls with sesame seeds, green onion and sriracha or red pepper flakes if you like."],
  4, True, "Tastes Better from Scratch", "https://tastesbetterfromscratch.com/instant-pot-chicken-teriyaki-bowls/")

bowl("C8", "Chicken teriyaki poke bowls", 2, 17, "Asian",
  "chickenbreast 2; soy 1/2 cup; honey 4 tbsp; ricevinegar 2 tbsp; sesameoil 2 tsp; garlic 2; cornstarch 2 tsp; rice 2 cup; cucumber 1 cup; carrots 1 cup; onion 1",
  ["Whisk the soy sauce, honey (or brown sugar), rice vinegar, sesame oil and minced garlic. Pour half over the diced chicken and marinate 30 minutes to 8 hours.",
   "Cook the rice as the package says.",
   "Sear the chicken in a hot skillet 3 to 4 minutes, then add the rest of the sauce stirred with the cornstarch and simmer until thick and the chicken reaches 165°F.",
   "Spoon rice into bowls and top with the chicken, thin-sliced cucumber, shredded carrots and sliced red onion. Add extra sauce, sesame seeds, hot sauce or spicy mayo if you like."],
  4, False, "Baking Beauty", "https://www.bakingbeauty.net/chicken-teriyaki-poke-bowls/")

bowl("C9", "Huli huli-inspired chicken bowls", 6, 258, "American",
  "brownsugar 1/3 cup; garlic 4; ginger 1 tsp; ketchup 1/4 cup; sriracha 2 tbsp; pineapplejuice 1/2 cup; soy 1/2 cup; sesameoil 1 tbsp; chicken 2 lb; rice 1 cup; chickenbroth 1/2 cup; coconut 1 cup; lime 1; pineapplefresh 1; greenonion 4; sesameseeds 1 tbsp",
  ["Whisk the brown sugar, minced garlic, grated ginger, ketchup, sriracha, pineapple juice, soy sauce and sesame oil. Set ½ cup aside (per 6 servings) for basting, then coat the chicken thighs with the rest, add 1 tsp salt and ½ tsp pepper, and refrigerate 4 to 12 hours.",
   "Cook the rinsed rice in the chicken broth and coconut milk with the zest of half the lime, covered, until tender. Fluff it and stir in the lime juice.",
   "Grill the chicken over medium-high heat, basting with the saved marinade each time you flip it, until it reaches 165°F.",
   "Grill the pineapple rounds until charred, then fill the bowls with coconut rice, chicken and pineapple, and top with sliced green onions and toasted sesame seeds."],
  4, True, "The Defined Dish", "https://thedefineddish.com/grilled-huli-huli-inspired-chicken/")

bowl("C10", "Chicken spring roll bowls", 4, 35, "Asian",
  "sesameoil 1 tbsp; garlic 4; ginger 1 tbsp; groundchicken 1 lb; mushrooms 5 oz; beansprouts 5 oz; carrots 2; cabbage 2 cup; chickenbroth 1 cup; noodles 7 oz; soy 2 tbsp; darksoy 1 tbsp; hoisin 1 tbsp; greenonion 4; sesameseeds 1 tbsp",
  ["Cook the rice vermicelli as the package says and drain.",
   "Warm the sesame oil in a wok or large deep pan and cook the chopped garlic and ginger for a few seconds, until fragrant.",
   "Add the ground chicken and break it up until cooked through (165°F), then stir in the chopped mushrooms until soft.",
   "Add the bean sprouts, carrot matchsticks and shredded cabbage and stir-fry about 3 minutes, so they keep some crunch.",
   "Pour in the stock, light soy, dark soy and hoisin and toss. Add most of the green onions and the noodles and toss 1 to 2 minutes, until the noodles soak up the sauce. Top with the rest of the green onions and sesame seeds."],
  3, False, "Skinny Spatula", "https://skinnyspatula.com/chicken-spring-roll-bowl/")

bowl("C11", "Spicy peanut chicken bowls", 6, 60, "Asian",
  "pb 3/4 cup; soy 3 tbsp; chilicrisp 3 tbsp; ricevinegar 5 tbsp; sesameoil 2.67 tbsp; cucumber 5 persian; carrots 1.5 cup; cilantro 3/4 cup; chicken 2 lb; rice 5 cup cooked; edamame 1.5 cup; peanuts 1 cup; lime 1",
  ["Whisk the peanut butter, soy sauce, chili crisp, 3 tbsp of the rice vinegar and 1 tbsp sesame oil, then add hot water a little at a time (up to ¾ cup per 6 servings) until it's as thick as pancake batter.",
   "For the salad, toss the thin-sliced mini cucumbers, shredded carrots and chopped cilantro with 1 tbsp rice vinegar, 1 tbsp sesame oil and 1 tsp salt. Chill.",
   "Season the chicken thighs with 1 tbsp smoked paprika and 1 tsp each garlic powder, onion powder and salt, and grill over medium-high about 5 minutes per side, to 165°F. Slice.",
   "Toss the cooked rice (or farro) with the last of the rice vinegar and sesame oil and a few pinches of salt.",
   "Fill the bowls with rice, chicken, cucumber salad and edamame, drizzle with peanut sauce, and finish with chopped peanuts, lime wedges, more cilantro and chili crisp."],
  4, False, "Cookies and Cups", "https://cookiesandcups.com/spicy-peanut-chicken-bowls-high-protein/")

bowl("C12", "Harvest chicken bowls with maple Dijon dressing", 4, 30, "American oven",
  "sweetpot 1; chicken 1.5 lb; vinegar 2 tbsp; dijon 2 tbsp; maple 1.5 tbsp; garlic 1; kale 5 cup; apples 1; cranberries 1/3 cup; pecans 1/3 cup",
  ["Heat the oven to 450°F. Toss the sweet potato cubes with oil, ½ tsp each garlic powder, smoked paprika and salt (per 4 servings) and pepper, and roast on a lined pan until browned and tender.",
   "Season the chicken thighs with 1 tsp each garlic powder, smoked paprika and thyme, ½ tsp onion powder, ¾ tsp salt and ¼ tsp pepper, and sear in a hot oiled skillet until golden and 165°F. Rest, then slice.",
   "Whisk the dressing: 3 tbsp olive oil with the apple cider vinegar, Dijon, maple syrup, the grated garlic, ¼ tsp salt and pepper.",
   "Massage the chopped kale with about 1 tbsp of the dressing for under a minute.",
   "Fill the bowls with kale, sweet potatoes, chicken, sliced apple, dried cranberries and pecans, and drizzle with the rest of the dressing."],
  3, False, "Paleo Running Momma", "https://www.paleorunningmomma.com/harvest-chicken-bowls/")

bowl("C13", "Chicken marinara meal prep bowls with cauliflower rice", 4, 15, "Italian",
  "rotisserie 12 oz; cauli 2 cup; broccoli 2 cup; spinach 1 cup; pepper 1 cup; marinara 1 cup; parmesan 1/4 cup; mozz 1 cup",
  ["Spoon ¼ cup marinara into a corner of each freezer-safe container.",
   "Divide the frozen cauliflower rice, broccoli, spinach and bell pepper among the containers, then add the diced cooked chicken and Parmesan.",
   "Seal, label with the name and date, and freeze.",
   "To eat, microwave from frozen with the lid vented 2 minutes, stir, then 2 minutes more or until steaming hot (165°F). Stir in the mozzarella and serve."],
  4, True, "Dinner Mom", "https://www.dinner-mom.com/chicken-marinara-meal-prep-bowls/")

bowl("C14", "Chicken tzatziki bowls", 4, 85, "Greek",
  "chicken 1 lb; yogurt 1/4 cup; redwinevinegar 1.5 tbsp; garlic 2; cucumber 3 persian; cherrytom 1 cup; onion 1/4; quinoa 2 cup cooked; tzatziki 1 cup; feta 1/4 cup; olives 12",
  ["Cut the chicken thighs into 1-inch pieces and mix with the Greek yogurt, 1 tsp olive oil, ½ tbsp of the red wine vinegar, the garlic, ½ tsp each oregano and turmeric, ¾ tsp salt (per 4 servings), a pinch of red pepper flakes and pepper. Refrigerate at least 1 hour.",
   "Heat a grill or grill pan to medium-low. Thread the chicken onto skewers, season, and grill about 15 minutes, turning now and then, until 165°F.",
   "Whisk 1 tbsp olive oil with the rest of the vinegar, salt and pepper and toss with the sliced cucumbers, halved tomatoes and red onion.",
   "Divide the quinoa among the bowls and top with the salad, tzatziki, feta, smashed olives and a chicken skewer."],
  3, False, "Skinnytaste", "https://www.skinnytaste.com/chicken-tzatziki-bowls/")

bowl("C15", "Greek lemon chicken bowls with sizzled mint goddess sauce", 6, 40, "Greek",
  "chickenbreast 2 lb; balsamic 2 tbsp; shallots 1; garlic 2; lemon 2; orzo 2.5 cup cooked; roastedpepper 1; feta 8 oz; avocado 1; cucumber 2 persian; olives 1/2 cup; basil 1/2 cup; mint 1 tbsp; yogurt 1 cup; jalapeno 1",
  ["Toss the chicken chunks with 3 tbsp olive oil, the balsamic, 2 tsp smoked paprika, 1 tbsp dried oregano (per 6 servings), the chopped shallot, garlic, the zest and juice of 1 lemon, a pinch of red pepper flakes, salt and pepper. Let sit 15 minutes or up to overnight.",
   "Warm ¼ cup olive oil until it shimmers, take it off the heat and stir in the chopped mint so it sizzles.",
   "Blend the Greek yogurt, most of the basil, the juice of the second lemon, the seeded jalapeño, 1 tsp cumin and a pinch of salt into a smooth sauce.",
   "Thread the chicken onto skewers and grill over medium-high, turning often, 10 to 12 minutes (or roast at 400°F for 20 to 30 minutes) until 165°F.",
   "Spread the sauce in the bowls, drizzle with the mint oil, then add orzo, sliced roasted pepper, feta, avocado, cucumbers, olives, the chicken and the rest of the basil."],
  3, False, "Half Baked Harvest", "https://www.halfbakedharvest.com/greek-lemon-chicken-bowls/")

bowl("C16", "Mediterranean bowls with black lentils and chicken", 4, 30, "Mediterranean",
  "lentils 1/2 cup; cucumber 5 oz; cucumber 1 cup; yogurt 1 cup; dill 1 tbsp; lemon 4 tsp; garlic 2; redwinevinegar 6 tbsp; honey 1 tbsp; greens 8 cup; rotisserie 12 oz; cherrytom 1 cup; onion 1/2 cup",
  ["Rinse the black lentils and simmer them in plenty of water about 15 minutes, until tender. Drain and toss with 1 tbsp olive oil and ½ tsp seasoned salt (per 4 servings).",
   "For the tzatziki, grate the 5 oz cucumber, squeeze it dry, and stir it into the Greek yogurt with the dill, 1 tsp lemon juice, 1 garlic clove and ½ tsp salt.",
   "Shake up the vinaigrette: ¼ cup olive oil, 3 tbsp red wine vinegar, 1 tbsp lemon juice, the honey, the second garlic clove, ½ tsp oregano and ¼ tsp salt. Chill. Slice the red onion thin and cover it with the rest of the vinegar and a pinch of salt and sugar to pickle.",
   "Fill the bowls with greens, lentils, diced chicken, tomatoes, sliced cucumber, tzatziki and pickled onions, and drizzle with vinaigrette. For meal prep, keep the parts separate until you eat."],
  4, False, "Dinner Mom", "https://www.dinner-mom.com/mediterranean-bowls-black-lentils/")

bowl("C17", "Cilantro lime chicken and lentil rice bowls", 8, 45, "Mexican ip",
  "lentils 2 cup; chickenbreast 1 lb; salsaverde 3 cup; chickenbroth 3 cup; onion 0.5; greenonion 3; cilantro 1/2 cup; garlic 3; jalapeno 2; lime 1.5; rice 4 cup cooked",
  ["Put the lentils, chicken, salsa verde, broth, chopped onion and green onions, cilantro, garlic, diced jalapeños (ribs and seeds out) and ½ tsp salt (per 8 servings) in the Instant Pot.",
   "Cook on the Soup setting 30 minutes, then quick-release. Shred the chicken in the pot and stir; it should be at 165°F. Add more salsa verde if you like.",
   "Serve over rice with a good squeeze of lime."],
  4, True, "Pinch of Yum", "https://pinchofyum.com/15-minute-meal-prep-cilantro-lime-chicken-and-lentils")

bowl("C18", "BBQ chicken bowls with sweet potatoes, coleslaw and pickles", 4, 75, "American ip oven",
  "chickenbreast 1.25 lb; bbq 3/4 cup; italian 2 tbsp; sweetpot 2; pickles 1/4 cup; mayo 10 tbsp; vinegar 1.5 tbsp; aminos 3 tbsp; cabbage 1 bag; parsley 2 tbsp",
  ["Heat the oven to 425°F. Toss the cubed sweet potatoes with 1 tbsp oil, 2 tsp chili powder (per 4 servings) and a dash of cinnamon. Roast 20 minutes, stir, then 10 to 15 minutes more, until the edges brown.",
   "Put the chicken, BBQ sauce and Italian dressing in the Instant Pot. Cook on High pressure 10 minutes, quick-release, shred the chicken (165°F), then simmer on Sauté about 5 minutes so it's coated.",
   "Whisk the mayo, apple cider vinegar, coconut aminos and ¼ tsp salt, and toss with the coleslaw mix.",
   "Fill the bowls with sweet potatoes, BBQ chicken and slaw, and top with dill pickle slices and parsley. (The original quick-pickles cucumber with dill; sliced dill pickles are its suggested shortcut.)"],
  4, False, "40 Aprons", "https://40aprons.com/bbq-chicken-bowls-with-sweet-potatoes-and-coleslaw-whole30/")

bowl("C19", "Buffalo chicken and broccoli bowls", 4, 30, "American",
  "caulihead 1; chicken 1 lb; broccoli 1 lb; hotsauce 1/4 cup; butter 2 tbsp",
  ["Pulse the cauliflower florets in a food processor in batches until they look like rice, then sauté in olive oil with salt and pepper until tender.",
   "Brown the chicken thigh pieces in a lidded skillet over medium-high heat until cooked through, 165°F.",
   "Add the broccoli florets, cover and steam until just tender and still bright green.",
   "Melt the butter into the hot sauce, whisk, and toss with the chicken and broccoli. Serve over the cauliflower rice (or regular rice)."],
  4, True, "Fox and Briar", "https://www.foxandbriar.com/buffalo-chicken-and-broccoli-bowls/")

bowl("C20", "Cheesy buffalo chicken spaghetti squash bowls", 4, 60, "American oven",
  "spaghettisquash 2; rotisserie 2 cup; cheese 1.5 cup; hotsauce 1/3 cup; butter 2 tbsp; yogurt 1/3 cup; jalapeno 1; greenonion 1/4 cup",
  ["Heat the oven to 400°F. Halve and seed the squash and roast cut-side down on foil until tender, 30 to 40 minutes.",
   "Mix the shredded cooked chicken with 1 cup of the cheese (per 4 servings), the hot sauce, melted butter, Greek yogurt, diced jalapeño, half the green onion, salt and pepper.",
   "Scrape the squash strands out with a fork and fold them into the chicken mixture.",
   "Pile it back into the shells, top with the rest of the cheese, cover loosely with foil and bake at 350°F about 20 minutes. Uncover and broil 2 to 3 minutes until golden, then add the rest of the green onion, and ranch or blue cheese dressing if you like."],
  4, False, "Peas and Crayons", "https://peasandcrayons.com/cheesy-buffalo-chicken-spaghetti-squash-recipe/")

bowl("C21", "Spicy chicken with sautéed cabbage and zucchini bowls", 4, 60, "American",
  "chicken 6; cabbage 1; butter 4 tbsp; garlic 1 tbsp; zucchini 2",
  ["Toss the chicken thighs with 1 tsp oregano, 1 tbsp paprika, 1 tsp garlic powder, ½ tsp each chili powder and cumin (per 4 servings), salt and pepper. Let sit 15 to 30 minutes, or overnight.",
   "Sear the chicken in oil over medium-high heat, then lower to medium and cook through to 165°F. Set aside.",
   "Slice the cabbage thin, rinse and drain. Melt 3 tbsp of the butter, sauté the garlic, then cook the cabbage with salt, pepper and a pinch of red pepper flakes 10 to 15 minutes, until tender.",
   "In the same pan, sauté the sliced zucchini in the last tablespoon of butter with salt and pepper until tender.",
   "Portion the chicken and vegetables into containers."],
  4, True, "Primavera Kitchen", "https://www.primaverakitchen.com/spicy-chicken-with-sauteed-cabbage-and-zucchini-bowls/")

bowl("C22", "Sheet pan chicken shawarma bowls", 4, 55, "Mediterranean oven",
  "chicken 1.5 lb; garlic 4; lemon 1; onion 0.5; pepper 2; cauli 4 cup; lettuce 4 cup; cherrytom 1 cup; cucumber 1; cilantro 1/3 cup; lime 1",
  ["Toss the chicken thighs with 3 minced garlic cloves, 1 tsp coriander, 1½ tsp paprika, 2 tsp cumin, ½ tsp turmeric, 1 tsp salt, ¼ tsp pepper (per 4 servings), 2 tbsp oil and the juice of half the lemon. Marinate at least 30 minutes, up to 48 hours.",
   "Heat the oven to 375°F and line a rimmed baking sheet. Bake the chicken at one end of the pan for 15 minutes.",
   "Add the sliced peppers and red onion to the middle and the cauliflower rice, tossed with the last tablespoon of oil and a pinch of salt, to the other end. Bake 15 to 20 minutes more, until the chicken reaches 165°F and the vegetables are tender.",
   "For the cilantro-lime dressing, whisk olive oil with the lime juice, most of the cilantro, the last garlic clove and salt (or use a bottled one, as the original does).",
   "Serve the chicken and vegetables over the cauliflower rice with chopped romaine, tomatoes, cucumber, the dressing, the rest of the cilantro and lemon wedges."],
  4, False, "The Real Food Dietitians", "https://therealfooddietitians.com/sheet-pan-chicken-shawarma-bowls/")

bowl("C23", "Honey sriracha chicken and broccoli meal prep bowls", 4, 30, "Asian oven",
  "chickenbreast 24 oz; eggs 1 white; cornstarch 2 tbsp; broccoli 1 head; sesameoil 3 tsp; brownrice 2 cup cooked; honey 2 tbsp; sriracha 2 tbsp; ricevinegar 1 tsp; greenonion 2; sesameseeds 1 tsp",
  ["Heat the oven to 425°F and grease a sheet pan. Coat the chicken pieces in the beaten egg white, then the cornstarch, season with salt and bake 10 minutes.",
   "Flip the chicken, add the broccoli florets to the other side of the pan, drizzle them with 2 tsp sesame oil (per 4 servings) and season, and bake about 10 minutes more, until the chicken reaches 165°F.",
   "Whisk the honey, sriracha, seasoned rice vinegar and the last teaspoon of sesame oil, and toss the chicken in the sauce.",
   "Divide the brown rice, chicken and broccoli among the containers and top with green onions and sesame seeds."],
  4, True, "Skinnytaste", "https://www.skinnytaste.com/honey-sriracha-chicken-and-broccoli-meal-prep-bowls/")

bowl("N2", "Buffalo chicken and black bean rice bowls", 4, 30, "American",
  "chickenbreast 24 oz; onion 1/2 cup; blackbeans 1 cup; buffalo 1/2 cup; brownrice 3 cup cooked; cheese 1/2 cup; greenonion 1/4 cup",
  ["Cook the diced red onion in a little oil over medium-low heat until slightly caramelized. Add the black beans, ½ tsp each paprika and cumin and ¼ tsp salt (per 4 servings) and heat through.",
   "Sear the chicken cubes in a very hot, lightly oiled skillet until cooked through (165°F), then toss with the buffalo sauce.",
   "Divide the brown rice among the bowls and top with the beans, chicken and cheddar.",
   "Eating now? Microwave briefly to melt the cheese and add the scallions. For meal prep, refrigerate up to 4 days and reheat about 3 minutes."],
  4, True, "Skinnytaste", "https://www.skinnytaste.com/buffalo-chicken-rice-bowls/")

bowl("N5", "Instant Pot chicken taco bowls", 6, 25, "Mexican ip",
  "chickenbroth 1.5 cup; chickenbreast 1 lb; taco 1; blackbeans 1 can; corn 1 cup; salsa 1.5 cup; rice 1.25 cup",
  ["Grease the Instant Pot and pour in half the broth. Lay the chicken in it and sprinkle with the taco seasoning.",
   "Add the beans, corn, salsa and rinsed rice, pour the rest of the broth over, and press the rice down under the liquid.",
   "Seal and cook on High pressure 8 minutes, let the pressure release naturally 12 minutes, then quick-release.",
   "Fluff the rice gently and rest it under the lid 5 minutes, then shred the chicken (165°F). Serve with your favorite taco toppings."],
  4, True, "Tastes Better from Scratch", "https://tastesbetterfromscratch.com/instant-pot-chicken-taco-bowls/")

bowl("N7", "Fajita chicken burrito bowls", 4, 30, "Mexican",
  "lime 6.5 tbsp; garlic 3; cilantro 4.5 tbsp; chicken 1 lb; pepper 2; rice 1/2 cup; chickenbroth 1 cup; lettuce 5 cup; blackbeans 7 oz; corn 7 oz; onion 0.5; avocado 1; brownsugar 1/2 tsp",
  ["Mix 2 tbsp of the lime juice (per 4 servings) with 1 tbsp oil, a garlic clove, ½ to 1 tsp ground chili, 1 tsp cumin, 1 tsp salt and 1 tbsp cilantro, and marinate the chicken thighs, ideally 30 minutes.",
   "Sear the chicken in a very hot pan until charred and cooked through (165°F) and rest it under foil. Cook the pepper strips in the same pan until soft.",
   "Simmer the rice in the stock with another garlic clove until tender, then fluff it and stir in 1 to 2 tbsp lime juice and 2 to 3 tbsp chopped cilantro.",
   "Whisk the dressing: 2 tbsp olive oil, 3 tbsp lime juice, 1 tbsp cilantro, the last garlic clove, the brown sugar, ¼ tsp cumin, ½ tsp salt and chili flakes if you like.",
   "Divide the lettuce, beans, corn, red onion and peppers among the bowls, add the rice, sliced chicken and avocado, and drizzle with the dressing."],
  3, False, "Cafe Delites", "https://cafedelites.com/chicken-burrito-bowl/")

bowl("N9", "Grilled Hawaiian chicken teriyaki bowls", 6, 60, "American",
  "chickenbreast 3; zucchini 2; pepper 2; pineapplefresh 0.5; onion 1; rice 2 cup; coconut 1.5 cup; brownsugar 5 tbsp; brownsugar 2 tsp; soy 1/2 cup; ricevinegar 2 tbsp; sesameoil 1 tbsp; honey 1 tbsp; garlic 1; cornstarch 2 tsp",
  ["For the coconut rice, bring the coconut milk, 2 cups water, 2 tsp brown sugar and 1 tsp salt (per 6 servings) to a simmer, stir in the rinsed jasmine rice, cover and simmer 15 minutes, then let it stand off the heat 10 minutes and fluff.",
   "Simmer the soy sauce, rice vinegar, sesame oil, the rest of the brown sugar, honey, ¾ tsp ground ginger, garlic and ¼ tsp red pepper flakes, then stir in the cornstarch mixed with an equal amount of water and cook about a minute, until it coats a spoon. Pour ¼ cup over the chicken to marinate.",
   "Brush the sliced zucchini, peppers and red onion with oil and grill until tender, then grill the pineapple spears about 2 minutes per side.",
   "Grill the chicken until cooked through (165°F) and rest it before slicing.",
   "Spoon coconut rice into bowls, top with the vegetables, pineapple and chicken, and finish with the rest of the sauce."],
  4, True, "Tastes Better from Scratch", "https://tastesbetterfromscratch.com/grilled-hawaiian-chicken-teriyaki-bowls/")

bowl("N12", "Greek chicken bowls with tomato and cucumber salad", 4, 30, "Greek",
  "chicken 1.5 lb; greekseasoning 3 tbsp; lemon 2; cherrytom 2 cup; garlic 2; cucumber 2 persian; lettuce 2 heart; pitachips 2 cup; dill 2 tbsp",
  ["Season the chicken thighs with 2 tbsp of the Greek seasoning (per 4 servings), the juice of 1 lemon, 2 tbsp olive oil and salt, and let sit about 10 minutes.",
   "Sear in a hot skillet over medium-high heat until golden and 165°F, then rest and slice.",
   "Toss the halved tomatoes with 2 tbsp olive oil, the garlic and salt.",
   "Marinate the very thin-sliced cucumbers with the rest of the Greek seasoning, the second lemon's juice and 2 tbsp olive oil for 10 minutes, then toss in the sliced baby romaine.",
   "Divide everything among the bowls and top with roughly crushed pita chips and fresh dill."],
  3, False, "What's Gaby Cooking", "https://whatsgabycooking.com/greek-chicken-bowls/")

bowl("N13", "Greek yogurt chicken bowls with artichokes", 4, 139, "Greek af",
  "chicken 1.5 lb; yogurt 2 cup; lemon 1; garlic 6.5; parsley 1 tbsp; cucumber 1.5; cucumber 1 cup; redwinevinegar 2 tsp; dill 3 tbsp; rice 4 cup cooked; artichokes 1; tomato 1 cup; onion 0.25; feta 3/4 cup; olives 1/3 cup",
  ["Make the tzatziki: grate the English cucumber, toss with a pinch of salt, drain 10 minutes and squeeze out the water. Whisk 1 cup of the Greek yogurt with the red wine vinegar, 2 tbsp olive oil, 2 to 3 garlic cloves, ¼ tsp salt and the dill, stir in the cucumber, and chill at least 30 minutes.",
   "Whisk the chicken marinade (per 4 servings): the other cup of yogurt, ¼ cup olive oil, the lemon zest and 3 tbsp juice, 4 garlic cloves, 1 tbsp oregano, the parsley, 1 tsp each cumin, smoked paprika and salt, ½ tsp each onion powder and pepper, and ¼ tsp turmeric. Coat the chicken and refrigerate 2 to 4 hours, no more than 8.",
   "Take the chicken out 30 minutes before cooking and shake off the extra marinade. Grill, air fry, bake or pan-sear it to 160°F, then rest it 5 to 7 minutes under foil (it climbs to 165°F) and slice.",
   "Layer rice, chicken, artichoke hearts, diced cucumber, tomato and thin-sliced red onion in the bowls, and top with feta, sliced olives and tzatziki."],
  4, False, "The Fresh Cooky", "https://www.thefreshcooky.com/greek-chicken-bowl/")

bowl("N14", "Greek chicken rice bowls with feta and tzatziki", 8, 60, "Greek",
  "chickenbreast 2 lb; lemon 2 tbsp; greekseasoning 1 tbsp; rice 4 cup cooked; cherrytom 2 cup; cucumber 2 cup; olives 2 cup; onion 1; feta 2 cup; tzatziki 2 cup",
  ["Marinate the chicken cubes in the lemon juice, ¾ cup olive oil, the Greek seasoning and ½ tsp each garlic powder, salt and pepper (per 8 servings) at least 30 minutes while you prep the rest.",
   "Cook the rice as the package says.",
   "Dice the tomatoes, cucumber, olives and red onion.",
   "Sear the chicken in a sprayed hot skillet, stirring often, 9 to 10 minutes, until 165°F inside.",
   "Build the bowls: rice, chicken, the chopped vegetables and olives, feta and tzatziki, plus parsley if you like."],
  4, False, "On My Kids Plate", "https://onmykidsplate.com/greek-chicken-bowl/")

bowl("N15", "Greek lemon herb chicken bowls with tzatziki", 4, 93, "Greek oven",
  "lemon 2; garlic 9; chicken 2 lb; cherrytom 2 cup; cucumber 2 cup; cucumber 0.5 english; onion 0.5; olives 3/4 cup; redwinevinegar 2 tbsp; dijon 1 tsp; yogurt 1 cup; dill 2 tbsp; rice 4 cup cooked; feta 3/4 cup; parsley 2 tbsp",
  ["Whisk ⅓ cup olive oil, ¼ cup lemon juice, the zest of 1 lemon, 6 garlic cloves, 2 tsp each dried rosemary, thyme and oregano, 1 tsp salt and ½ tsp pepper (per 4 servings), plus red pepper flakes if you like. Coat the chicken and refrigerate at least 30 minutes.",
   "Heat the oven to 425°F and grease a baking dish. Bake the chicken until the thickest thighs reach 175°F (165°F for breasts). Rest it, slice it and save the pan juices.",
   "Toss the halved tomatoes, diced cucumber, thin-sliced red onion and olives with 2 tbsp olive oil, the red wine vinegar, the Dijon, ½ tsp oregano, salt and pepper.",
   "Mix the tzatziki: Greek yogurt, the grated and squeezed half English cucumber, 3 garlic cloves, the dill, 1½ tbsp lemon juice, 1 tbsp olive oil, salt and pepper. Chill.",
   "Divide the rice among the bowls, drizzle with the pan juices, and top with chicken, salad, feta, tzatziki and parsley or dill."],
  4, False, "Savor the Best", "https://savorthebest.com/greek-chicken-bowls/")

bowl("N20", "Paleo chicken burrito bowls", 6, 35, "Mexican",
  "chicken 1.5 lb; lime 2; lime 3.5 tbsp; cauli 1 lb; jalapeno 2; onion 1.25; pepper 1; avocado 2; garlic 2; cilantro 2 tbsp",
  ["Steam the cauliflower rice in a covered skillet with a little oil, then uncover and fry it with one minced jalapeño, ¾ tsp salt, ¾ tsp each onion and garlic powder (per 6 servings), a dash of chipotle powder and 1 to 2 tbsp lime juice.",
   "Cut the chicken thighs into bite-size pieces and season with ¾ tsp salt, 1 tsp each onion powder, garlic powder and cumin, 1½ tsp chili powder and a big pinch of chipotle. Brown in a hot oiled skillet until cooked through (165°F) and finish with the juice of 2 limes.",
   "In the same skillet, cook the sliced onion and red pepper in oil with salt until soft and browning.",
   "Mash the avocados with ¼ cup minced onion, the garlic, the second jalapeño, 2 tbsp lime juice, the cilantro and salt.",
   "Layer the rice, chicken, peppers and onions in bowls and top with guacamole, plus salsa if you like."],
  3, False, "Paleo Running Momma", "https://www.paleorunningmomma.com/paleo-chicken-burrito-bowls-whole30-keto/")

bowl("N24", "Chicken fajita meal-prep bowls", 5, 45, "Mexican",
  "garlic 1 tsp; chickenbreast 1.5 lb; pepper 6; onion 1",
  ["Mix the fajita seasoning (per 5 servings): ½ tbsp chili powder, ½ tsp cayenne, and 1 tsp each paprika, cumin, black pepper and salt.",
   "Toss the chicken strips with half the seasoning and let rest about 15 minutes.",
   "Sizzle the garlic in 2 tbsp olive oil, then cook the chicken until done (165°F) and set it aside.",
   "In the same pan, stir-fry the sliced onion and the red, yellow and green peppers with the rest of the seasoning until tender.",
   "Portion the chicken and vegetables into containers (with mashed cauliflower if you like) and refrigerate up to 4 days."],
  4, True, "Primavera Kitchen", "https://www.primaverakitchen.com/chicken-fajita-meal-prep-bowls/")

bowl("N26", "Chicken meal prep bowls with cauliflower mash", 4, 40, "American",
  "chickenbreast 2; caulihead 1; garlic 0.25; butter 2 tbsp; parmesan 1/4 cup; zucchini 2 cup; pepper 2 cup; onion 2 cup",
  ["Slice the chicken breasts horizontally into thin cutlets and toss with 1 tbsp olive oil, 1 tsp each oregano, paprika and onion powder (per 4 servings), salt and pepper.",
   "Sear in a hot skillet about 5 minutes per side, to 165°F, then rest.",
   "Steam the cauliflower florets until very tender, then blend smooth with the garlic, 1½ tbsp of the butter and the Parmesan, and season.",
   "In the same skillet, sauté the chopped red onion, red pepper and zucchini in the last of the butter and 1 tbsp oil, seasoning with 1 tsp garlic powder, salt and pepper.",
   "Divide the chicken, cauliflower mash and vegetables into four containers and refrigerate."],
  4, True, "Primavera Kitchen", "https://www.primaverakitchen.com/chicken-meal-prep-bowls/")

bowl("N27", "Easy chicken egg roll in a bowl with broccoli slaw", 4, 30, "Asian",
  "aminos 1/2 cup; sesameoil 2 tbsp; ricevinegar 2 tbsp; garlic 5; ginger 1 tbsp; fivespice 1/2 tsp; greenonion 8; groundchicken 1 lb; broccolislaw 2 bag",
  ["Whisk the coconut aminos, sesame oil, rice vinegar, garlic, ginger and five-spice.",
   "Heat a little oil in a large skillet over medium heat and soften the white and light green parts of the green onions 2 to 3 minutes.",
   "Add the ground chicken (or turkey), break it apart and cook 5 to 6 minutes, until 165°F.",
   "Turn the heat to medium-high, add the slaw and the sauce, and cook 6 to 7 minutes, until crisp-tender.",
   "Stir in the dark green onion tops and serve, with black sesame seeds, sriracha, avocado or cilantro if you like."],
  3, True, "The Real Food Dietitians", "https://therealfooddietitians.com/easy-egg-roll-in-a-bowl/")

bowl("N28", "Chicken shawarma salad bowls", 6, 30, "Mediterranean",
  "chicken 8; onion 1.25; lemon 2; greens 8 oz; tomato 2.5; cucumber 1 english; garlic 1; hummus 1 cup",
  ["Mix the shawarma spices (per 6 servings): ¾ tbsp each cumin, turmeric, coriander, garlic powder and paprika, and ½ tsp each ground cloves and cayenne. Pat the chicken thighs dry, salt them and cut into small bite-size pieces.",
   "Toss the chicken with the spices, the sliced large onion, the juice of 1 lemon and ⅓ cup olive oil. Set aside, in the fridge if you have time.",
   "Combine the arugula, diced tomatoes, cucumber and thin-sliced red onion. Whisk the second lemon's juice with olive oil, the garlic, salt, pepper and ½ tsp sumac, and toss it in just before serving.",
   "Cook the chicken in a hot skillet over medium heat 10 to 12 minutes, until browned and 165°F.",
   "Divide the salad among the bowls, top with the chicken, and add hummus (or tzatziki or tahini) on the side."],
  3, False, "The Mediterranean Dish", "https://www.themediterraneandish.com/chicken-shawarma-salad-bowls")

bowl("N30", "Buffalo chicken cauliflower rice bowls", 6, 215, "American sc",
  "chickenbreast 2.5 lb; chickenbroth 1.25 cup; hotsauce 3/4 cup; hotsauce 2 tsp; worcestershire 2 tbsp; brownsugar 2 tbsp; caulihead 1; garlic 3.5; greenonion 1/2 cup; bluecheese 1/3 cup",
  ["Put the chicken breasts in the slow cooker with 1 cup of the stock and 1 tsp poultry seasoning, ½ tsp garlic powder and ½ tsp onion powder (per 6 servings). Cook on high about 3 hours, until it shreds easily and is at 165°F. Drain and shred.",
   "Whisk the Frank's hot sauce, 2 tbsp olive oil, the Worcestershire, the green hot sauce, the sweetener (the original uses golden monk fruit; brown sugar or any sweetener works) and the last ¼ cup of stock. Toss with the chicken and keep cooking on high while you make the rice.",
   "Chop the cauliflower very fine (or use frozen cauliflower rice).",
   "Sauté the sliced garlic in hot oil briefly, lift it out, then stir-fry the cauliflower until nearly tender. Season with salt and pepper and stir in the green onions.",
   "Plate the cauliflower rice with the buffalo chicken, extra sauce and crumbled blue cheese."],
  4, False, "Kalyn's Kitchen", "https://kalynskitchen.com/slow-cooker-buffalo-chicken-cauliflower-rice-bowl")

bowl("N31", "Greek chicken salad bowls", 4, 23, "Greek",
  "chickenbreast 1 lb; garlic 3.5; pepper 1; onion 1 cup; olives 1/2 cup; cucumber 1; feta 3 tbsp; lemon 1 tbsp; parsley 1 tbsp",
  ["Toss the chicken with 2 tbsp olive oil, 3 garlic cloves, 1 tbsp oregano, 1 tsp paprika (per 4 servings), salt and pepper, and marinate 15 minutes to an hour.",
   "Sear in hot oil over medium-high heat, 3 to 4 minutes per side, until 165°F.",
   "Let the chicken cool, then dice it.",
   "Combine the chopped red pepper and red onion, sliced black olives, diced cucumber and feta. Whisk 2 tbsp olive oil with the last bit of garlic, the lemon juice, salt and pepper, toss with the salad and top with parsley.",
   "Divide among four containers with the chicken, keeping any extra dressing separate."],
  4, False, "Primavera Kitchen", "https://www.primaverakitchen.com/greek-chicken-salad-bowls-meal-prep/")

bowl("N34", "Instant Pot buffalo chicken bowls with ranch", 4, 30, "American ip",
  "chickenbreast 2; buffalo 1/3 cup; rice 1 cup; cucumber 1; cherrytom 1 cup; greenonion 2; ranch 1/4 cup; celery 2; carrots 1/2 cup; bluecheese 1/4 cup",
  ["Cook the rice as the package says, then season with salt and a pinch of turmeric.",
   "Put the chicken, buffalo sauce and a pinch of salt in the Instant Pot (no water) and cook on High pressure 20 minutes.",
   "Quick-release, shred the chicken (165°F), and return it to the pot to simmer until the sauce soaks in.",
   "Divide the rice among four bowls and top with the chicken, sliced cucumber, halved tomatoes, green onions, celery and shredded carrots.",
   "Finish each bowl with crumbled blue cheese and a drizzle of ranch."],
  4, False, "40 Aprons", "https://40aprons.com/buffalo-chicken-ranch-whole30-meal-prep/")

bowl("N35", "Spring roll bowls with sweet garlic lime sauce", 4, 45, "Asian",
  "garlic 3; ricevinegar 2 tbsp; brownsugar 1/4 cup; fishsauce 1/4 cup; lime 1/3 cup; noodles 7.5 oz; basil 1/4 cup; mint 1/4 cup; cilantro 1/4 cup; serrano 1; peanuts 1/2 cup; avocado 2; carrots 2; pepper 1; cucumber 1; chickenbreast 1 lb",
  ["Blend the sauce: garlic, rice vinegar, brown sugar (or agave), fish sauce, lime juice and ⅓ cup vegetable oil (per 4 servings).",
   "Soak the rice noodles in cold water about 30 minutes, boil them briefly, and drain.",
   "Mince the basil, mint and cilantro, slice the serrano, and cut the carrots, red pepper and cucumber into thin strips or ribbons.",
   "Cook the chicken (the original lets you choose chicken, shrimp or tofu): season and sear or grill until 165°F, then slice.",
   "Toss the noodles, warm or cold, with the sauce, vegetables, herbs, chicken, sliced avocado and chopped peanuts."],
  2, False, "Pinch of Yum", "https://pinchofyum.com/spring-roll-bowls")

# =====================================================================
# Beef
# =====================================================================
bowl("B1", "Easy Korean bulgogi BBQ beef bowls", 6, 35, "Korean",
  "groundbeef 2 lb; garlic 4; soy 2/3 cup; gochujang 2.5 tbsp; pickledginger 3 tbsp; maple 1 tbsp; cabbage 2 cup; greenonion 1/2 cup; tahini 2 tbsp; miso 2 tbsp; sesameoil 2 tbsp; ginger 1 tbsp; ricevinegar 2 tbsp; lime 2 tbsp; cucumber 4 persian; kimchi 1 cup; rice 3 cup cooked; carrots 2 cup; avocado 1; eggs 4; sesameseeds 1 tbsp",
  ["Brown the ground beef in a large skillet over medium heat, then add the garlic for a minute.",
   "Stir in the tamari or soy sauce, gochujang, the chopped pickled ginger and 2 tbsp of its juice (per 6 servings), and a splash of water. Simmer until the sauce clings to the beef (160°F), then stir in the maple syrup.",
   "Blend the tahini, miso, sesame oil, grated ginger, rice vinegar, lemon or lime juice and a little hot water until smooth, and toss it with the shredded purple cabbage and green onions.",
   "Toss the chopped cucumbers with the kimchi and 2 tbsp of its brine. Cook the eggs the way you like them: fried, poached or soft-boiled.",
   "Fill the bowls with rice, beef, slaw, cucumber kimchi, shredded carrots, avocado and an egg. Finish with green onions and sesame seeds (and Thai basil and yum yum sauce if you have them)."],
  3, False, "Half Baked Harvest", "https://www.halfbakedharvest.com/korean-bulgogi-bbq-beef-bowls/")

bowl("B2", "Spicy sesame ground beef bowls", 4, 25, "Asian",
  "coconutsugar 1/4 cup; aminos 1/2 cup; sesameoil 2 tsp; butter 1 tsp; garlic 3; groundbeef 1 lb; greenonion 2; rice 4 cup cooked",
  ["Mince the garlic and thinly slice the green onions.",
   "Whisk the coconut sugar, coconut aminos, sesame oil, 1 tsp red pepper flakes and ½ tsp ground ginger (per 4 servings).",
   "Heat 1 tsp olive oil and the butter in a large skillet and soften the garlic about a minute.",
   "Add the beef, break it up and cook until browned with no pink left (160°F). Stir in the sauce and green onions and simmer 2 to 5 minutes.",
   "Serve over rice (the original also suggests pasta, potatoes or lettuce)."],
  4, True, "The Honour System", "https://thehonoursystem.com/spicy-sesame-beef-bowls-11/")

bowl("B3", "Asian beef bowls", 4, 12, "Asian",
  "hoisin 1 tbsp; oystersauce 2 tbsp; mirin 1 tbsp; darksoy 2.5 tbsp; sugar 2 tsp; sesameoil 1/2 tsp; garlic 2; onion 1; groundbeef 1 lb; greenonion 1/2 cup; sesameseeds 1 tbsp; rice 4 cup cooked",
  ["Mix the hoisin, oyster sauce, Chinese cooking wine (or mirin), dark soy, sugar, sesame oil and ¼ tsp white pepper (per 4 servings).",
   "Heat 1 tbsp oil in a large skillet over high heat and cook the garlic and finely chopped onion about a minute.",
   "Add the beef and break it up until it's no longer red.",
   "Pour in the sauce and cook about 2 minutes, until it reduces and the beef is cooked through (160°F).",
   "Stir in most of the sliced green onions and serve over rice, topped with the rest and sesame seeds."],
  4, True, "RecipeTin Eats", "https://www.recipetineats.com/asian-beef-bowls/")

bowl("B4", "Korean beef rice bowls with gochujang", 4, 30, "Korean",
  "soy 1/4 cup; brownsugar 2 tsp; sesameoil 1 tsp; groundbeef 1 lb; onion 1/4 cup; garlic 2; ginger 1 tsp; brownrice 3 cup cooked; cucumber 1; gochujang 2 tbsp; sesameseeds 1/2 tbsp; greenonion 2",
  ["Mix the low-sodium soy sauce, 2 tbsp water, the brown sugar, sesame oil and ½ tsp red pepper flakes (per 4 servings).",
   "Brown the beef in a lightly oiled hot skillet, breaking it up, about 5 minutes.",
   "Add the chopped onion, crushed garlic and grated ginger and cook about a minute.",
   "Pour in the sauce, cover and simmer on low 10 minutes (beef at 160°F).",
   "Spoon brown rice into bowls and top with the beef, sliced cucumber, a spoon of gochujang, sesame seeds and green onions."],
  4, True, "Skinnytaste", "https://www.skinnytaste.com/korean-beef-rice-bowls/")

bowl("B5", "High protein Big Mac bowls", 4, 30, "American",
  "mayo 1/2 cup; pickles 1 cup; pickles 2 tbsp; ketchup 1 tbsp; mustard 2.5 tbsp; groundbeef 1.75 lb; worcestershire 1.5 tbsp; lettuce 8 cup; cherrytom 1/2 cup; onion 1/2 cup; cheese 1 cup; sesameseeds 1 tsp",
  ["Whisk the sauce: mayo, the chopped pickles, ketchup, 1 tbsp of the mustard, 1 tsp pickle juice and ½ tsp each smoked paprika, garlic powder and onion powder (per 4 servings). Chill.",
   "Brown the beef in a hot skillet, breaking it up, until no pink remains (160°F). Season with 1 tsp each salt, garlic powder and onion powder and ½ tsp each smoked paprika and pepper, then stir in the rest of the mustard and the Worcestershire (or coconut aminos).",
   "Sprinkle about ¾ of the cheddar over the hot beef so it softens and partly melts.",
   "Divide the chopped iceberg (or romaine) among the bowls, add the cheesy beef and arrange the tomatoes, sliced pickles and onion around it.",
   "Drizzle with the sauce and finish with the rest of the cheese and sesame seeds."],
  3, False, "Paleo Running Momma", "https://www.paleorunningmomma.com/high-protein-big-mac-bowls/")

bowl("B6", "Paleo burger bowls with fries", 5, 45, "American oven",
  "potatoes 2; mayo 1/3 cup; dijon 1 tbsp; ketchup 3 tbsp; pickles 1 tbsp; pickles 1/2 cup; bacon 6; groundbeef 1 lb; lettuce 4 cup; cherrytom 1 cup; onion 1; avocado 1",
  ["Heat the oven to 425°F and line two sheet pans. Soak the potato fries in water, pat dry, toss with 1 tbsp oil, ½ tsp salt, ¼ tsp pepper and ½ tsp garlic powder (per 5 servings; nutritional yeast is optional) and roast about 30 minutes.",
   "Bake the bacon on the second pan 16 to 20 minutes, or pan-fry until crisp.",
   "Whisk the special sauce: mayo, Dijon, ketchup, chopped pickles and ½ tsp each garlic and onion powder.",
   "Brown the beef in a hot skillet with a little oil, seasoning with salt, pepper and ½ tsp garlic powder, until 160°F.",
   "Fill the bowls with greens, tomatoes, sliced purple onion, pickles, beef, bacon and hot fries, and top with sliced avocado and the sauce."],
  3, False, "Paleo Running Momma", "https://www.paleorunningmomma.com/paleo-burger-bowls-with-fries-whole30/")

bowl("B7", "Fully loaded burger bowls with special sauce", 4, 35, "American",
  "groundbeef 1 lb; mayo 1/2 cup; ketchup 2 tbsp; maple 2 tsp; pickles 1 tbsp; pickles 1/2 cup; avocado 2; lemon 1/2 tbsp; onion 1 cup; lettuce 8.5 cup; cherrytom 1.5 cup; bacon 9",
  ["Mix the beef with 4 tsp garlic powder and ½ tsp salt (per 4 servings), then brown and crumble it in a warm skillet with a little oil until 160°F.",
   "Whisk the special sauce: mayo, ketchup, maple syrup (or coconut aminos), dill relish, 2 tsp dried minced onion and a pinch each of red pepper flakes and salt. Taste and adjust.",
   "Mash the avocados with the lemon juice and ½ tsp salt for a quick guacamole.",
   "Sear the red onion slices in the skillet until lightly charred on both sides.",
   "Fill the bowls with chopped romaine, beef, tomatoes, pickle chips, crumbled bacon, onions and guacamole, and drizzle generously with the sauce. Serve right away."],
  2, False, "40 Aprons", "https://40aprons.com/loaded-burger-bowls-whole30-paleo-low-carb/")

bowl("B8", "Healthy sloppy joe bowls", 4, 35, "American oven",
  "sweetpot 1.5 lb; groundbeef 1.5 lb; onion 1; pepper 2; garlic 3; tomatopaste 4 oz; tomatosauce 3/4 cup; maple 2 tbsp; vinegar 2 tbsp; aminos 1.5 tbsp; dijon 1 tbsp; lettuce 4 cup; pickles 1 cup; onion 1/2 cup",
  ["Heat the oven to 425°F. Toss the sweet potato cubes with 1 tbsp oil, 1 tsp salt, ¼ tsp pepper and ½ tsp smoked paprika (per 4 servings) and roast in a single layer 20 to 25 minutes.",
   "Whisk the sauce: tomato paste, tomato sauce, maple syrup, apple cider vinegar, coconut aminos, mustard, 1 tsp each smoked paprika, garlic powder and onion powder, and ½ tsp salt.",
   "Brown the beef in a skillet, then add the diced onion, red and green peppers and garlic and cook until soft (beef at 160°F).",
   "Stir in the sauce and simmer uncovered on low about 5 minutes, until thick.",
   "Fill the bowls with shredded lettuce, sweet potatoes and sloppy joe beef, and top with pickles and thin-sliced red onion. Avocado and a mayo, pickle juice and Dijon drizzle are optional extras."],
  4, True, "Paleo Running Momma", "https://www.paleorunningmomma.com/healthy-sloppy-joe-bowls/")

bowl("B9", "Philly cheesesteak bowls", 6, 25, "American",
  "cashews 3/4 cup; lemon 2 tbsp; nutyeast 1.5 tbsp; pepper 2; onion 2; mushrooms 8 oz; garlic 2; ribeye 1.5 lb; aminos 1 tbsp",
  ["Blend the cashew cheese: raw cashews, lemon juice, ⅓ cup warm water, 2 tbsp oil, 1 tsp garlic powder, ½ tsp salt and the nutritional yeast (per 6 servings), scraping down the sides until smooth.",
   "Cook the sliced green and red peppers, onions, mushrooms and garlic in oil over medium-high heat until lightly browned. Season and set aside.",
   "Season the thin-sliced ribeye with salt and pepper and sear it in the remaining oil for a few minutes, to at least 145°F, then add the coconut aminos.",
   "Return the vegetables to the pan, toss together, divide into bowls and spoon the cheese sauce over."],
  4, False, "Paleo Running Momma", "https://www.paleorunningmomma.com/paleo-philly-cheesesteak-bowls-whole30-keto/")

bowl("B10", "Salsa verde shredded beef bowls", 4, 50, "Mexican ip sc",
  "flank 2 lb; salsaverde 1.5 cup; cauli 2 cup; avocado 1; onion 0.25; cilantro 1/4 cup; lime 1",
  ["Cut the steak into four large pieces and season well with salt and pepper.",
   "Sear the beef in batches in oil (on Sauté in the Instant Pot) until deeply browned on both sides.",
   "Pour in 1 cup of the salsa verde (per 4 servings), cook on High pressure 45 minutes (or about 6 hours in a slow cooker), vent, and shred the beef in the sauce.",
   "Cook the cauliflower rice briefly in the last of the oil, until just tender.",
   "Build the bowls with cauliflower rice, shredded beef, sliced avocado and finely diced white onion, and add cilantro, lime wedges and more salsa verde."],
  4, True, "The Defined Dish", "https://thedefineddish.com/salsa-verde-shredded-beef-bowls/")

bowl("B11", "Instant Pot brisket taco bowls", 3, 77, "Mexican ip oven",
  "brisket 2 lb; beets 2 tbsp; vinegar 3 tbsp; beefbroth 3 cup; cauli 16 oz; lettuce 1 heart; cilantro 1/4 cup; avocado 1; greenonion 2",
  ["Rub the brisket with 2 tsp salt, 2 tbsp mustard seeds, 2 crumbled bay leaves, 1 tsp nutmeg, 1 tbsp cumin and 1 tbsp garlic powder (per 3 servings), add the grated beet and vinegar, and marinate in the fridge 30 minutes or overnight.",
   "Sear the brisket in the Instant Pot on Sauté, fat side first, then the other side.",
   "Add the bone broth and enough water to cover the meat, pour in the leftover marinade, and cook on High pressure 50 minutes. Release the pressure manually.",
   "Shred the brisket on one half of a sheet pan. Toss the cauliflower rice with 2 tbsp oil and 1 tsp each turmeric, garlic salt and oregano and spread it on the other half. Broil at 500°F 5 to 10 minutes, until crisp.",
   "Build the bowls with cauliflower rice, brisket, shredded romaine, avocado, cilantro and green onion, and finish with a drizzle of oil and salt."],
  4, True, "40 Aprons", "https://40aprons.com/instant-pot-brisket-taco-bowls-whole30/")

bowl("B12", "Street taco steak bowls", 2, 46, "Mexican",
  "cilantro 1 cup; onion 6 tbsp; lime 3; ribeye 0.75 lb; avocado 2; pineapplefresh 1 cup; radishes 3; jalapeno 0.25; whitevinegar 3 tbsp; cauli 1.5 cup",
  ["Season the steak with salt, black pepper and crushed red pepper, squeeze half a lime over it, and let it sit 30 minutes.",
   "Meanwhile soak the very thin radish and jalapeño slices in the white vinegar and 3 tbsp water (per 2 servings) with a pinch of salt.",
   "For the salsa, mix the diced pineapple (or mango) with lime juice and some of the cilantro and red onion.",
   "Warm the cauliflower rice and toss it with cilantro, lime juice and salt. Mash the avocados with lime juice, cilantro, red onion and salt for the guacamole.",
   "Sear the steak in very hot oil to at least 145°F, rest it, slice it, and serve over the rice with the salsa, guacamole and pickled radishes."],
  2, False, "40 Aprons", "https://40aprons.com/steak-taco-bowls-street-taco-whole30/")

bowl("B13", "Ground beef fajita bowls", 4, 35, "Mexican",
  "groundbeef 1 lb; garlic 2 tsp; lime 2 tbsp; rice 2 cup cooked; pepper 2; onion 1 cup; corn 1 cup; avocado 1; cilantro 1/4 cup",
  ["Heat 1 tbsp oil in a large skillet over medium-high. Spread the beef in an even layer, season with salt, pepper (and 1 tsp sugar, if you like), and sear until browned underneath. Break it up and cook with half the chili powder, cumin and garlic until cooked through, 160°F (3 tsp chili powder and 1½ tsp cumin per 4 servings in all).",
   "Toss the beef with 1 tbsp of the lime juice, cover and keep warm.",
   "Sauté the chopped red and orange peppers and red onion in another tablespoon of oil about 5 minutes.",
   "Add the rest of the chili powder, cumin and garlic, season with salt and pepper, and finish with the rest of the lime juice.",
   "Build the bowls with jasmine rice, beef, fajita vegetables, warm corn, avocado and cilantro, plus sour cream, salsa or hot sauce if you like."],
  4, True, "Cooking Classy", "https://www.cookingclassy.com/ground-beef-fajita-bowls/")

bowl("B14", "Green chile beef cabbage bowls", 6, 260, "Mexican sc",
  "chuck 3 lb; taco 1 tbsp; greenchiles 2 can; cabbage 1.5; greenonion 1/2 cup; mayo 6 tbsp; lime 7 tsp; hotsauce 2 tsp; avocado 2; poblano 1; cilantro 1/2 cup",
  ["Trim the fat from the chuck roast, cut it into strips, rub with the taco seasoning and brown in oil.",
   "Put the beef in the slow cooker with the green chiles and their juice and cook on high 3 to 4 hours, until it shreds easily.",
   "Shred the beef and return it to the cooker to soak up the juices; keep it warm.",
   "Thinly slice the green and red cabbage and the green onions. Whisk the mayo, 4 tsp lime juice (per 6 servings) and the green hot sauce and toss with the slaw.",
   "For the salsa, mix diced avocado, very finely diced poblano, the rest of the lime juice, 1 tbsp olive oil and the cilantro. Layer slaw, beef and salsa in the bowls."],
  3, False, "Kalyn's Kitchen", "https://kalynskitchen.com/slow-cooker-green-chile-shredded-beef-cabbage-bowl/")

bowl("B15", "Mediterranean steak bowls", 4, 45, "Mediterranean",
  "flank 1 lb; cherrytom 1 pint; onion 0.5; lettuce 11 cup; cucumber 1.25; olives 1/3 cup; hummus 1 cup; feta 1/2 cup; yogurt 1 cup; lemon 1; garlic 1; mint 2 tsp",
  ["Whisk the dressing: plain yogurt, 1 tbsp oil, the juice of half the lemon, the minced garlic, ½ tsp each dried oregano, dried dill and salt (per 4 servings), and the chopped mint. Chill.",
   "Pat the steak dry and season with salt and pepper.",
   "Thread the tomatoes and red onion pieces onto skewers, brush with oil and season.",
   "Grill the steak to your liking (at least 145°F) and the skewers until charred. Rest the steak, then slice it thin against the grain.",
   "Build the bowls with chopped romaine, the grilled vegetables, hummus, cucumber, olives and feta, then add the steak, the dressing and lemon wedges."],
  3, False, "The Real Food Dietitians", "https://therealfooddietitians.com/mediterranean-steak-bowl/")

bowl("B16", "Ground Middle Eastern beef bowls", 6, 25, "Mediterranean",
  "groundbeef 2 lb; onion 1; garlic 4; rice 6 cup cooked",
  ["Cook the beef with the diced onion, garlic, 1½ tsp salt and ½ tsp pepper (per 6 servings) in a large skillet over medium-high heat, breaking it apart, until browned (160°F).",
   "Stir the spices into ¼ cup water: 2 tbsp coriander, 2 tsp cumin, 1½ tsp cinnamon, 1 tsp allspice, ½ tsp cayenne, ½ tsp dried mint (optional) and ¼ tsp ground ginger.",
   "Pour off the extra fat from the pan.",
   "Add the spice mixture and stir until the liquid cooks off. Serve over rice."],
  4, True, "Dinner then Dessert", "https://dinnerthendessert.com/ground-middle-eastern-beef-bowl/")

bowl("B17", "Chipotle beef and avocado bowls", 4, 30, "Mexican",
  "poblano 1; garlic 3; salsa 3/4 cup; groundbeef 8 oz; mushrooms 8 oz; cauli 24 oz; lime 2; cilantro 0.8 cup; avocado 3; onion 1/2 cup",
  ["Char the poblano under the broiler or over a gas flame until blackened, let it cool, then peel, seed and stem it.",
   "Blend it with 1½ tsp chipotle powder, the garlic, tomato salsa, 2 tbsp oil and ½ tsp salt (per 4 servings) until very smooth.",
   "Brown the beef in a skillet, add the minced mushrooms and cook until their liquid evaporates, then stir in the sauce and simmer until thick (beef at 160°F).",
   "Steam the cauliflower rice and toss it with lime juice, cilantro and salt. Mash the avocados with lime juice, cilantro, minced red onion and salt.",
   "Layer the cauliflower rice, chipotle beef and guacamole in bowls and garnish with more onion and cilantro."],
  3, False, "40 Aprons", "https://40aprons.com/whole30-chipotle-beef-avocado-bowls-paleo/")

bowl("B18", "Keto taco bowls", 6, 35, "Mexican oven",
  "onion 0.5; taco 4 tbsp; groundbeef 500 g; olives 1/4 cup; lowcarbtort 6; avocado 1; sourcream 1/2 cup; cheese 1/2 cup; salsa 1/2 cup; jalapeno 1",
  ["Heat the oven to 350°F. Warm the tortillas so they bend, press them into fluted molds or the cups of a muffin tray, and bake about 15 minutes, until crisp. (The original bakes its own grain-free keto tortillas; store-bought low-carb tortillas work the same way.)",
   "Cook the very finely chopped onion in oil over medium heat until caramelized. Push it aside, add a little more oil and warm the taco seasoning in it for a few seconds.",
   "Add the beef and cook through (160°F), adding a splash of water if it seems dry. Stir in the sliced olives near the end.",
   "Spoon the beef into the tortilla bowls and top with avocado, crema or sour cream, cheese, salsa and jalapeños."],
  3, False, "Gnom-Gnom", "https://www.gnom-gnom.com/keto-taco-bowls/")

bowl("B19", "Low carb gyro bowls", 6, 30, "Greek",
  "cauli 12 oz; dill 5 tbsp; parsley 3 tbsp; coconut 1 can; garlic 6; cucumber 3; lemon 2; onion 2; groundbeef 1 lb; groundpork 0.5 lb; cherrytom 2 cup; olives 1/2 cup",
  ["Chill the coconut milk at least 6 hours so the cream separates. Squeeze the grated cucumber dry, then process it with the thick coconut cream, 3 garlic cloves, the zest of 1 lemon, 2 tbsp lemon juice, 3 tbsp dill, ½ tsp cumin, ¾ tsp salt (per 6 servings) and pepper for the tzatziki. Chill.",
   "Sauté the cauliflower rice in oil, season with salt and pepper, and stir in the remaining dill and 1 tbsp parsley. Keep warm.",
   "Cook a diced red onion and 3 garlic cloves in oil, then add the beef and pork with ½ tsp coriander, 1 tsp cumin, ¾ tsp oregano, ¾ tsp salt and ¼ tsp pepper and brown until cooked through (160°F). Finish with the zest and juice of the second lemon and the rest of the parsley.",
   "Layer the cauliflower rice, gyro meat, the second red onion (sliced), tomatoes, diced cucumbers and olives, and top with the tzatziki. The original uses ground lamb or pork with the beef; this uses pork."],
  4, False, "Paleo Running Momma", "https://www.paleorunningmomma.com/low-carb-gyro-bowls-paleo-whole30/")

bowl("N4", "Ground beef egg roll in a bowl", 4, 20, "Asian",
  "groundbeef 1 lb; onion 0.5; carrots 1; garlic 3; cabbage 3 cup; soy 1/4 cup; sesameoil 2 tsp; sugar 1/2 tsp; greenonion 1 tbsp; sesameseeds 1/4 tsp",
  ["Heat 1 tbsp oil in a large skillet over medium-high, add the beef, break it up and season with ½ tsp salt and ¼ tsp pepper (per 4 servings). Cook until browned (160°F).",
   "Add the diced onion and grated carrot and cook until the onion is tender, then stir in the garlic for 30 seconds.",
   "Add the sliced cabbage, 1 tsp ground ginger, the soy sauce, sesame oil and sugar, and cook until the cabbage softens.",
   "Garnish with green onion and sesame seeds."],
  4, False, "Natasha's Kitchen", "https://natashaskitchen.com/egg-roll-in-a-bowl-recipe/")

bowl("N6", "Korean ground beef and rice bowls", 4, 20, "Korean",
  "groundbeef 1 lb; garlic 3; brownsugar 1/4 cup; soy 1/4 cup; sesameoil 2 tsp; rice 2 cup cooked; greenonion 2; sesameseeds 1 tsp",
  ["Brown the beef with the garlic in a large skillet over medium heat, crumbling it, until no pink remains (160°F). Drain the fat.",
   "Whisk the brown sugar, soy sauce, sesame oil and ¼ tsp each ground ginger, red pepper flakes and pepper (per 4 servings), pour it over the beef, and simmer a minute or two.",
   "Spoon over hot rice and top with green onions and sesame seeds."],
  4, True, "The Recipe Critic", "https://therecipecritic.com/korean-ground-beef-rice-bowls/")

bowl("N10", "Sweet potato taco beef bowls", 4, 70, "Mexican oven",
  "sweetpot 4; groundbeef 1 lb; taco 1; mayo 1/2 cup; milk 2 tbsp; cilantro 2 tbsp; lime 1 tbsp; greenonion 1 tbsp",
  ["Heat the oven to 400°F. Toss the diced sweet potatoes with 1 tbsp oil, 1 tsp salt and ½ tsp pepper (per 4 servings) on a sheet pan and roast about 30 minutes, tossing every 10 minutes.",
   "Brown the beef in a skillet over medium heat until no pink remains (160°F), then drain the fat.",
   "Stir in the taco seasoning for a moment, add ¾ cup water and simmer until most of it is absorbed.",
   "Mix the mayo, milk, cilantro, lime juice and green onions for the sauce.",
   "Build the bowls with sweet potatoes, taco beef and sauce, plus Mexican cheese, diced red onion and tomato if you like."],
  4, True, "The Country Cook", "https://www.thecountrycook.net/sweet-potato-bowls/")

bowl("N16", "Burger bowls with cauliflower rice", 4, 25, "American",
  "groundbeef 1 lb; caulihead 1; butter 1 tbsp; carrots 1; cabbage 1 cup; cucumber 1; freshberries 1 cup; parsley 1 tbsp; italian 1/4 cup",
  ["Shape the ground chuck into four patties, season with salt and pepper, and sear in a hot skillet until 160°F inside. Rest them.",
   "Pulse the cauliflower florets in a food processor until rice-sized (a bag of cauliflower rice works too).",
   "Melt the butter in a skillet, add the cauliflower rice with a little salt, cover a few minutes, then uncover and cook until tender and dry.",
   "Divide the cauliflower rice among four bowls and arrange the grated carrot, shredded cabbage, diced cucumber and berries around it.",
   "Top with the burgers, sprinkle with parsley or cilantro, drizzle with your favorite salad dressing and season to taste."],
  3, False, "Cooking in The Keys", "https://cookinginthekeys.com/burger-bowls/")

bowl("N17", "Easy cheeseburger bowls with crispy sweet potatoes", 4, 35, "American af",
  "sweetpot 1; groundbeef 1 lb; onion 1; garlic 3.5; worcestershire 1 tsp; mustard 1 tsp; lettuce 1 heart; yogurt 1/2 cup; mayo 2 tbsp; ketchup 2 tbsp; dijon 1 tbsp; pickles 1/2 cup; cherrytom 1 cup",
  ["Toss the sweet potato cubes with 1 tbsp oil, 1 tsp paprika, ½ tsp each garlic powder and salt and ¼ tsp pepper (per 4 servings), and air fry at 400°F 18 to 20 minutes, shaking halfway, until crisp outside and tender inside.",
   "Brown the beef with half the red onion, finely diced, until no pink remains (160°F), then add 3 garlic cloves, the Worcestershire, yellow mustard, ½ tsp smoked paprika, ½ tsp salt and ¼ tsp pepper and cook a minute more.",
   "Whisk the dressing: Greek yogurt, mayo, ketchup, Dijon, 2 to 3 tbsp pickle brine, the last half clove of garlic, ½ tsp garlic powder and ¼ tsp pepper.",
   "Toss the chopped romaine with about two-thirds of the dressing and divide it among the bowls.",
   "Top with the beef, sweet potatoes, tomatoes, pickle slices and the rest of the onion, very thinly sliced, and drizzle with the rest of the dressing."],
  3, False, "Healthy Fitness Meals", "https://healthyfitnessmeals.com/cheeseburger-bowl/")

bowl("N19", "Loaded bacon burger bowls", 6, 30, "American",
  "mayo 2/3 cup; coconut 1 tbsp; lemon 2 tsp; nutyeast 2 tsp; bacon 8; onion 1.5; mushrooms 1 cup; groundbeef 1 lb; lettuce 6 cup; cherrytom 1 cup; pickles 1/2 cup",
  ["Whisk the cheesy ranch: mayo, coconut (or almond) milk, lemon juice, nutritional yeast, ½ tsp each garlic and onion powder, 2 tsp dried chives and a pinch of salt (per 6 servings). Chill.",
   "Cook the bacon in a large skillet until crisp, drain and cool. Keep 1 to 2 tbsp of the fat and turn the heat to medium.",
   "Cook the diced onion until translucent, add the mushrooms until soft, then push them aside and brown the beef with salt and ¼ tsp each chipotle powder and garlic powder until 160°F. Stir everything together.",
   "Layer butter lettuce or greens, the beef mixture, tomatoes, pickles, thin-sliced red onion and crumbled bacon in bowls, and top with the ranch."],
  3, False, "Paleo Running Momma", "https://www.paleorunningmomma.com/loaded-bacon-burger-bowls-paleo-whole30-keto/")

bowl("N21", "Paleo burrito bowls with cauliflower rice", 5, 25, "Mexican",
  "cauli 12 oz; lime 2.5 tbsp; jalapeno 2.5 tbsp; groundbeef 1 lb; tomatopaste 2 tbsp; onion 1; onion 2.5 tbsp; pepper 1; avocado 1; garlic 1; cilantro 2 tbsp",
  ["Steam the cauliflower rice in a covered skillet with a little fat 2 to 3 minutes, then season with 1 tbsp of the jalapeño, ½ tsp salt, ½ tsp each onion and garlic powder (per 5 servings), a dash of chipotle and 1 tbsp lime juice and cook briefly.",
   "Brown the beef seasoned with ½ tsp salt, ¾ tsp each onion and garlic powder, 1 tsp cumin, ¾ tsp chili powder and chipotle to taste until 160°F, then stir in the tomato paste and 4 tbsp water and cook until thick. Set aside.",
   "Cook the sliced onion and red pepper in fat with a pinch of salt until soft and lightly browned.",
   "Mash the avocado with the minced onion, garlic, the rest of the jalapeño, 1½ tbsp lime juice and the cilantro, and season to taste.",
   "Build the bowls with cauliflower rice, beef, peppers and onions, and guacamole, and garnish with more cilantro and lime."],
  3, False, "Paleo Running Momma", "https://www.paleorunningmomma.com/paleo-burrito-bowls-whole30/")

bowl("N23", "Beef, veggie and bacon bowls with plantains", 4, 25, "American",
  "bacon 4; groundbeef 1 lb; taco 1.5 tsp; brussels 2 cup; broccolislaw 2 cup; plantain 1",
  ["Crisp the bacon in a large skillet and drain it on paper towels.",
   "Brown the beef in the bacon fat with the taco seasoning, ½ tsp salt, 1 tsp each onion and garlic powder, ½ tsp smoked paprika and a dash of chipotle (per 4 servings) until 160°F. Add the shredded Brussels sprouts and broccoli slaw and 1 tbsp water and cover briefly to soften.",
   "Uncover, crumble in the bacon, and cook until the vegetables are done the way you like.",
   "Fry the plantain rounds in 2 tbsp ghee or oil over medium heat until golden on both sides, and salt them.",
   "Serve the beef mixture with the plantains, garnished with scallions or cilantro, and chipotle ranch if you like."],
  4, False, "Paleo Running Momma", "https://www.paleorunningmomma.com/beef-veggie-bacon-bowls-plantains-paleo-whole30/")

bowl("N25", "Stuffed burger bowls with bacon and mushrooms", 4, 45, "American oven",
  "groundbeef 2 lb; worcestershire 3 tsp; butter 4 tbsp; mushrooms 2 cup; cheese 2 cup; bacon 10; bbq 1/4 cup; ranch 1/4 cup",
  ["Mix the extra-lean beef with 2½ tsp seasoned salt, 1 tsp garlic powder, ½ tsp pepper (per 4 servings) and the Worcestershire.",
   "Divide it into four and shape each into a bowl on a foil-lined baking sheet.",
   "Sauté the sliced mushrooms in the butter, season, and divide into 4 portions.",
   "Fill each beef bowl with some cheese, the mushrooms and the diced cooked bacon (save a little for the top), then more cheese.",
   "Cover loosely with foil and bake at 350°F for 30 minutes, until the beef reaches 160°F. Top with chives, the rest of the bacon, BBQ sauce and ranch."],
  4, True, "Family Fresh Meals", "https://www.familyfreshmeals.com/fully-loaded-burger-bowls/")

bowl("N32", "Marinated steak fajita bowls with cauliflower rice", 6, 150, "Mexican",
  "flank 1.25 lb; lime 3.5; garlic 4; cilantro 1/2 cup; pepper 3; onion 1; cauli 12 oz; avocado 2; salsa 1/2 cup",
  ["Whisk the marinade: 3 tbsp olive oil, ⅓ cup lime juice, the garlic, 1 tsp chili powder, ½ tsp cumin, ¾ tsp salt, ¼ tsp smoked paprika (per 6 servings) and ¼ cup chopped cilantro. Marinate the flank or skirt steak at least 2 hours, or overnight.",
   "Sear the steak in a very hot cast-iron skillet with a little salt, about 4 minutes per side, to at least 145°F. Rest it under foil.",
   "In the same skillet, cook the sliced peppers and onion in 2 tbsp oil until soft.",
   "Sauté the cauliflower rice in oil, season with salt, and finish with lime juice.",
   "Slice the steak across the grain and build the bowls with cauliflower rice, peppers and onions, steak, avocado or guacamole, fresh salsa, more cilantro, and dairy-free sour cream if you like."],
  3, False, "Paleo Running Momma", "https://www.paleorunningmomma.com/steak-fajita-bowls-whole30-keto/")

# =====================================================================
# Pork and turkey
# =====================================================================
bowl("C25", "Quick Chinese BBQ pork bowls", 4, 15, "Asian",
  "onion 0.5; garlic 2; groundpork 1 lb; brownsugar 1 tbsp; hoisin 3 tbsp; darksoy 1 tbsp; fivespice 3/4 tsp; rice 4 cup cooked; cucumber 1; carrots 1; greenonion 2",
  ["Mix the brown sugar (or honey), hoisin, dark soy, five spice and a pinch of white pepper. Red food coloring is optional.",
   "Heat 1 tbsp oil in a large non-stick pan over high heat and cook the chopped onion and garlic until the onion edges turn golden.",
   "Add the pork and break it up until no pink remains (160°F).",
   "Pour in the sauce and keep cooking on high 2 to 3 minutes, until the liquid is gone and the pork caramelizes.",
   "Serve over rice with sliced cucumber and grated carrot (tomato or steamed broccoli are good too), and sprinkle with green onion or sesame seeds."],
  4, True, "RecipeTin Eats", "https://www.recipetineats.com/quick-chinese-bbq-pork-mince-bowls/")

bowl("T1", "Vietnamese caramelised pork bowls", 4, 20, "Asian",
  "onion 0.5; ginger 2 tsp; garlic 2; groundpork 1 lb; brownsugar 5 tbsp; fishsauce 2 tbsp; greenonion 1; rice 4 cup cooked",
  ["Heat 1½ tbsp oil in a large skillet over high heat.",
   "Cook the finely diced onion, ginger, garlic and a chopped Thai chili (if using) about 2 minutes.",
   "Add the pork and break it up until it turns white, about 2 minutes.",
   "Stir in the brown sugar and fish sauce, then leave it alone for stretches, stirring in between, until it caramelizes as dark as you like and is cooked through (160°F).",
   "Serve over jasmine rice, topped with sliced green onion (and sliced chili, tomato and cucumber if you like)."],
  4, True, "RecipeTin Eats", "https://www.recipetineats.com/vietnamese-caramelised-pork-bowls/")

bowl("T2", "Spicy pork Brussels bowls", 4, 30, "Mexican",
  "groundpork 1 lb; redwinevinegar 2 tbsp; garlic 3; brussels 6 cup; onion 1/4 cup; eggs 4",
  ["Brown the pork in a sprayed skillet over medium heat, breaking it into small bits.",
   "Mix the spices (per 4 servings): 2 tsp ancho chili powder, 1 tsp each smoked paprika and salt, and ¼ tsp each cayenne, black pepper, oregano and cumin.",
   "Add the garlic, spices and red wine vinegar and cook until browned with no pink left, 8 to 10 minutes (160°F). Set aside.",
   "Cook the shredded Brussels sprouts and chopped onion over high heat until tender-crisp and starting to brown, 6 to 7 minutes. Return the pork and stir together 1 to 2 minutes.",
   "Fry the eggs in a sprayed nonstick pan, covered, until the whites set and the yolks are still runny, and serve one on each bowl."],
  3, False, "Skinnytaste", "https://www.skinnytaste.com/spicy-pork-brussels-bowls/")

bowl("T3", "Egg roll noodle bowls", 4, 30, "Asian",
  "sesameoil 1 tbsp; groundpork 0.5 lb; soy 1 tbsp; cabbage 6 cup; carrots 2 cup; noodles 4 oz; greenonion 3",
  ["Heat the sesame oil in a large heavy skillet over medium-high heat and brown the crumbled pork 4 to 6 minutes (160°F).",
   "Stir in the soy sauce, 1 tsp ground ginger, ½ tsp salt, ¼ tsp turmeric and ¼ tsp pepper (per 4 servings), add the cabbage and shredded carrots, and cook until tender, 4 to 6 minutes.",
   "Cook the rice noodles as the package says, drain, and toss them into the pork mixture.",
   "Top with sliced green onions and serve with extra soy sauce."],
  4, False, "Taste of Home", "https://www.tasteofhome.com/recipes/egg-roll-noodle-bowl/")

bowl("T4", "15-minute egg roll in a bowl", 4, 15, "Asian",
  "garlic 3; ginger 1 knob; fivespice 1 tsp; soy 2 tbsp; groundpork 1 lb; cabbage 5.5 cup; carrots 3 large; rice 4 cup cooked; greenonion 2",
  ["Warm 1 tbsp olive oil in a large skillet and cook the garlic and grated ginger until fragrant.",
   "Stir in the five-spice, soy sauce, chili paste to taste and the pork, breaking it up until browned through (160°F).",
   "Add the shredded cabbage or coleslaw mix and the sliced carrots and cook until tender but still a little crisp.",
   "Spoon over rice and top with green onions, plus sriracha if you like."],
  4, True, "Pinch of Yum", "https://pinchofyum.com/15-minute-meal-prep-egg-roll-in-a-bowl")

bowl("T5", "Easy kimchi pork rice bowls", 1, 15, "Korean",
  "porkshoulder 100 g; kimchi 110 g; rice 1/2 cup cooked; greenonion 1; sesameoil 1/2 tsp; sesameseeds 1/2 tbsp; eggs 1",
  ["Brown the thin-sliced pork shoulder (frozen hot pot pork works too) in an oiled pot or skillet until no longer pink (145°F).",
   "Chop the kimchi, add it with salt and pepper, and cook until soft, adding a splash of water if it looks dry.",
   "Pack the rice into a bowl and flip it out onto the pork and kimchi (or simply spoon the pork and kimchi over the rice).",
   "Fry an egg so the yolk stays runny.",
   "Top with a drizzle of sesame oil, sesame seeds, sliced green onion, perilla leaves if you have them, and the egg. Serve hot."],
  2, False, "The Subversive Table", "https://thesubversivetable.com/easy-kimchi-pork-rice-bowl/")

bowl("N1", "Healthy egg roll in a bowl with coleslaw mix", 4, 35, "Asian",
  "sesameoil 2 tbsp; greenonion 6; garlic 5; groundpork 1 lb; ginger 1 tsp; sriracha 2.5 tbsp; cabbage 1 bag; aminos 3 tbsp; ricevinegar 1 tbsp; mayo 1/4 cup; sesameseeds 1 tbsp",
  ["Heat the sesame oil in a large skillet over medium heat until it shimmers.",
   "Cook the white parts of the green onions and the garlic (and ½ cup diced red onion per 4 servings, if you like) about 5 minutes, until softened.",
   "Add the pork, ginger and 1 tbsp of the sriracha (and chopped water chestnuts, if using) and cook 7 to 10 minutes, until browned and crumbled (160°F).",
   "Stir in the coleslaw mix, coconut aminos, rice vinegar, ⅛ to ¼ tsp white or black pepper and salt, and cook about 5 minutes, until the cabbage is tender.",
   "Mix the mayo with the rest of the sriracha and a big pinch of salt. Divide the egg roll mixture among bowls, drizzle with the sauce, and garnish with the green onion tops and black sesame seeds."],
  4, False, "40 Aprons", "https://40aprons.com/whole30-egg-roll-bowl-paleo/")

bowl("N3", "Hoisin egg roll in a bowl", 4, 20, "Asian",
  "groundpork 1 lb; onion 1; sesameoil 1 tbsp; ricevinegar 1 tbsp; soy 1/4 cup; hoisin 2 tbsp; garlic 2 tsp; cabbage 16 oz; carrots 1/2 cup; greenonion 2",
  ["Brown the ground meat (the original says pork, turkey, chicken or beef all work) in a large skillet over medium-high heat until cooked through (160°F, or 165°F for poultry), then drain the grease.",
   "Add the diced sweet onion, sesame oil and rice vinegar and cook until the onion softens.",
   "Stir in the soy sauce, hoisin, garlic, 1 tsp ground ginger (or 1½ tbsp fresh, per 4 servings), the coleslaw mix and carrots, and cook until the cabbage wilts.",
   "Take the pan off the heat, stir in the green onions, and season with salt and pepper. Top with sesame seeds, peanuts, cilantro or lime if you like."],
  4, False, "The Seasoned Mom", "https://www.theseasonedmom.com/egg-roll-in-a-bowl/")

bowl("N11", "Wonton wrapper noodle bowls", 4, 40, "Asian",
  "garlic 5; onion 3.3 oz; ginger 2 tsp; greenonion 3.5; darksoy 1.5 tbsp; oystersauce 1 tbsp; chickenbroth 3.5 tbsp; sesameoil 1/2 tbsp; coconutsugar 1/2 tbsp; cornstarch 1/2 tbsp; groundchicken 0.5 lb; groundpork 0.5 lb; mirin 1 tbsp; wontons 32; bokchoy 3",
  ["Mix the sauce: dark soy, oyster sauce, chicken stock, ⅛ tsp white pepper (per 4 servings), sesame oil and coconut brown sugar. Stir the starch into 2 tbsp water in a separate cup.",
   "Cook the sliced garlic, diced onion and minced ginger in 1 tbsp oil, then add the ground chicken and pork with ½ tsp salt and the Shaoxing wine (or sake) and cook through (165°F). Add the sauce, then the slurry, and stir until thick. Keep warm.",
   "Blanch the baby bok choy in boiling water with a little oil and set it aside.",
   "Boil the wonton wrappers a few at a time, about 1½ minutes each, rinse briefly in cold water, drain and toss with a little oil so they don't stick.",
   "Divide the meat sauce, bok choy and sliced green onions among the bowls, add the wrapper noodles, and serve right away."],
  2, False, "I Heart Umami", "https://iheartumami.com/wonton-wrapper-noodle-bowl/")

bowl("N18", "Unstuffed pepper bowls", 4, 20, "American",
  "onion 1 cup; pepper 2 cup; groundturkey 1 lb; garlic 2; cannedtom 1 can; parsley 3 tbsp; cauli 20 oz; cheese 1 cup",
  ["Sauté the diced onion and bell pepper in 1 tbsp olive oil, season with salt and pepper, and set aside.",
   "Brown the turkey in the other tablespoon of oil, breaking it up, until 165°F.",
   "Add the garlic, 1 tsp each chili powder and cumin (per 4 servings) and a few dashes of cayenne, return the peppers, and stir in the drained tomatoes and parsley until warm.",
   "Cook the cauliflower rice as the package says and season with salt. Layer it in bowls with the cheddar and the turkey mixture and serve warm."],
  4, True, "Cooking Classy", "https://cookingclassy.com/unstuffed-pepper-bowls-made-with-ground-turkey-and-cauliflower-rice")

bowl("N22", "Green chile pork taco bowls", 6, 85, "Mexican ip",
  "porksirloin 2 lb; salsaverde 16 oz; caulihead 1.5; poblano 1; lime 1",
  ["Trim the pork, cut it into thick slices across the grain, and rub with 2 tsp each cumin and garlic powder and 1 tsp each salt and pepper (per 6 servings).",
   "Brown the pork in 1 tbsp oil on both sides (on Sauté in the Instant Pot).",
   "Add the green chile tomatillo salsa and cook on High pressure 45 minutes, then release the pressure. (A slow cooker works too.)",
   "Shred the pork in the sauce and keep it warm while you make the cauliflower rice: chop the cauliflower fine and sauté it in olive oil until just tender.",
   "Layer cauliflower rice and pork in bowls and top with the finely chopped poblano, a squeeze of lime, and cheese, sour cream, avocado or salsa if you like."],
  4, True, "Kalyn's Kitchen", "https://kalynskitchen.com/instant-pot-low-carb-green-chile-pork-taco-bowl/")

bowl("N33", "Ginger turkey egg roll in a bowl", 6, 25, "Asian ip",
  "sesameoil 2 tbsp; onion 1 cup; chickenbroth 1/2 cup; garlic 2; groundturkey 2 lb; soy 1/4 cup; ginger 1 tbsp; cabbage 16 oz",
  ["Heat the sesame oil and cook the chopped onion until soft and clear, 3 to 5 minutes.",
   "Add the garlic and stir until fragrant, about 30 seconds.",
   "Add the turkey and break it apart as it browns, until 165°F.",
   "Stir in the broth, soy sauce, ginger, salt, pepper and the coleslaw mix and cook until the cabbage wilts: 2 minutes on High pressure in an Instant Pot, or 10 to 15 minutes simmering in a skillet."],
  4, True, "Art From My Table", "https://www.artfrommytable.com/egg-roll-in-a-bowl/")
