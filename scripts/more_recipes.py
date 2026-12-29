# More bowls, pasta and desserts for Bulk Mania. Imported by build_recipes.py.
# Dishes are built from families (stir-fry, Tex-Mex, Indian, Greek, comfort, Italian,
# noodles) with written steps. Proteins: chicken, ground turkey or beef only.

# ---------- New ingredients: [name, package price, servings per package, flags, pantry words, [amount, unit]] ----------
ING_ADD = {
  "sirloin":["Beef sirloin steak (1 lb)",9.00,4,"m","sirloin,steak",[1,"lb"]],
  "sesameoil":["Sesame oil (5 oz)",3.50,20,"","sesame oil",[10,"tbsp"]],
  "sesameseeds":["Sesame seeds",2.50,20,"","sesame seed",[10,"tbsp"]],
  "orangejuice":["Orange juice (52 oz)",3.50,26,"","orange juice",[6.5,"cups"]],
  "sweetchili":["Sweet chili sauce (12 oz)",2.50,12,"","sweet chili",[1.5,"cups"]],
  "sriracha":["Sriracha (17 oz)",3.50,32,"","sriracha,hot sauce",[32,"tbsp"]],
  "hoisin":["Hoisin sauce (8.5 oz)",2.50,12,"g","hoisin",[12,"tbsp"]],
  "ketchup":["Ketchup (20 oz)",2.50,36,"","",[36,"tbsp"]],
  "dijon":["Dijon mustard (12 oz)",2.50,24,"","mustard",[24,"tbsp"]],
  "pineapple":["Pineapple chunks (20 oz can)",2.00,5,"","pineapple",[1,"can"]],
  "salsaverde":["Salsa verde (16 oz)",2.75,8,"","salsa verde,green salsa",[2,"cups"]],
  "enchsauce":["Enchilada sauce (10 oz can)",1.75,4,"g","enchilada sauce",[1,"can"]],
  "italian":["Italian dressing (16 oz)",2.50,16,"","italian dressing",[2,"cups"]],
  "alfredo":["Alfredo sauce (15 oz jar)",3.00,4,"de","alfredo",[1,"jar"]],
  "creamcheese":["Cream cheese (8 oz)",2.25,8,"d","cream cheese",[1,"cup"]],
  "heavycream":["Heavy cream (16 oz)",3.50,16,"d","heavy cream,whipping cream",[2,"cups"]],
  "chickenbroth":["Chicken broth (32 oz)",2.25,6,"","chicken broth",[4,"cups"]],
  "creamchicken":["Cream of chicken soup (can)",1.25,2,"dg","cream of chicken",[1,"can"]],
  "rotel":["Diced tomatoes with green chiles (can)",1.25,3,"","rotel",[1,"can"]],
  "refried":["Refried beans (can)",1.50,3,"","refried",[1,"can"]],
  "tortchips":["Tortilla chips (13 oz)",3.00,6,"","tortilla chips",[1,"bag"]],
  "breadcrumbs":["Breadcrumbs (15 oz)",2.00,24,"g","breadcrumbs,panko",[4,"cups"]],
  "orzo":["Orzo (1 lb)",1.75,6,"g","orzo",[2.5,"cups dry"]],
  "ramen":["Ramen noodles (6 packs)",2.00,6,"g","ramen",[6,"packs"]],
  "cilantro":["Cilantro",0.75,8,"","",[1,"bunch"]],
  "jalapeno":["Jalapeños (3)",0.75,6,"","jalapeno",[3,"jalapeños"]],
  "cashews":["Cashews (8 oz)",4.50,8,"","cashew",[1.75,"cups"]],
  "peanuts":["Roasted peanuts (16 oz)",3.00,16,"n","peanut",[3,"cups"]],
  "chickpeas":["Chickpeas (can)",1.00,2,"","garbanzo",[1,"can"]],
  "ranchmix":["Ranch seasoning packet",1.50,8,"d","ranch seasoning",[1,"packet"]],
  "worcestershire":["Worcestershire sauce (10 oz)",2.50,20,"","worcestershire",[20,"tbsp"]],
  "balsamic":["Balsamic vinegar (16 oz)",3.50,32,"","balsamic",[32,"tbsp"]],
  "greencurry":["Thai green curry paste (4 oz)",3.00,8,"s","green curry paste",[8,"tbsp"]],
  "raisins":["Raisins (12 oz)",2.75,12,"","raisin",[2.25,"cups"]],
  "graham":["Graham crackers (14 oz)",3.00,14,"g","graham",[27,"sheets"]],
  "wafers":["Vanilla wafers (11 oz)",3.00,11,"ge","vanilla wafer,nilla",[80,"wafers"]],
  "cocoa":["Cocoa powder (8 oz)",3.50,40,"","cocoa",[2.5,"cups"]],
  "cherryfill":["Cherry pie filling (21 oz)",3.00,6,"","cherry pie filling",[1,"can"]],
  "applefill":["Apple pie filling (21 oz)",3.00,6,"","apple pie filling",[1,"can"]],
  "peaches":["Sliced peaches (15 oz can)",1.50,3,"","peach",[1,"can"]],
  "fruitcocktail":["Fruit cocktail (15 oz can)",1.50,3,"","fruit cocktail",[1,"can"]],
  "popcorn":["Popcorn kernels (2 lb)",3.00,40,"","popcorn",[4.5,"cups"]],
  "muffinmix":["Muffin mix (box)",2.50,12,"g","muffin mix",[1,"box"]],
  "cinnrolls":["Cinnamon rolls (8 count can)",3.50,8,"g","cinnamon roll",[8,"rolls"]],
  "biscuits":["Refrigerated biscuits (8 count can)",2.50,4,"g","biscuit",[8,"biscuits"]],
  "gnocchi":["Potato gnocchi (1 lb)",2.50,3,"g","gnocchi",[16,"oz"]],
  "ravioli":["Frozen cheese ravioli (25 oz)",4.50,5,"dge","ravioli",[1,"bag"]],
}
# Nutrition for the whole package: [calories, protein g, carbs g, fat g]
MACROS_ADD = {
  "sirloin":[726,95,0,36], "sesameoil":[1200,0,0,136], "sesameseeds":[400,12,16,35], "orangejuice":[728,11,169,3],
  "sweetchili":[782,1,187,2], "sriracha":[480,8,96,0], "hoisin":[420,6,84,6], "ketchup":[720,7,180,0], "dijon":[360,24,24,24],
  "pineapple":[275,2,70,0], "salsaverde":[160,3,32,1], "enchsauce":[120,3,18,5], "italian":[1280,0,48,112], "alfredo":[700,14,21,63],
  "creamcheese":[776,14,9,77], "heavycream":[1640,12,14,176], "chickenbroth":[60,8,4,2], "creamchicken":[300,6,24,20],
  "rotel":[70,3,14,0], "refried":[400,25,70,3], "tortchips":[1840,26,232,88], "breadcrumbs":[1679,55,306,21], "orzo":[1684,59,340,7],
  "ramen":[2280,48,312,84], "cilantro":[10,1,2,0], "jalapeno":[15,0,3,0], "cashews":[1255,41,68,100], "peanuts":[2574,117,73,223],
  "chickpeas":[420,21,67,7], "ranchmix":[100,2,18,2], "worcestershire":[260,0,60,0], "balsamic":[450,1,86,0], "greencurry":[110,3,15,4],
  "raisins":[1017,10,269,2], "graham":[1754,29,314,41], "wafers":[1466,16,218,59], "cocoa":[518,45,132,31],
  "cherryfill":[680,2,168,0], "applefill":[600,1,150,0], "peaches":[240,2,60,0], "fruitcocktail":[210,1,54,0], "popcorn":[3400,109,671,36],
  "muffinmix":[2040,25,370,50], "cinnrolls":[1160,16,184,40],
  "biscuits":[1440,32,184,64], "gnocchi":[800,20,170,3], "ravioli":[1770,78,234,57],
}
# Allergens beyond the main flags: t tree nut, f fish, y soy, z sesame, k coconut (typical of common US brands)
EXTRA_ADD = {"sesameoil":"z","sesameseeds":"z","hoisin":"yz","cashews":"t","worcestershire":"f","greencurry":"f","creamchicken":"y",
             "breadcrumbs":"y","ramen":"y","graham":"y","wafers":"y","muffinmix":"y","cinnrolls":"y","biscuits":"y"}

# ---------- Building blocks ----------
PROT = {  # id, servings per serving, label, cook step
  "chicken": ("chicken:0.75", "chicken", "Cut the chicken thighs into bites and cook them in oil over medium-high heat in batches until 165°F, 8 to 10 minutes."),
  "breast": ("chickenbreast:0.6", "chicken", "Cut the chicken breast into bites and cook them in oil over medium-high heat in batches until 165°F, about 6 minutes."),
  "turkey": ("groundturkey", "turkey", "Brown the turkey in a large pan, breaking it up, until 165°F, about 8 minutes."),
  "beef": ("groundbeef", "beef", "Brown the beef in a large pan, breaking it up, until 160°F, about 8 minutes. Drain the fat."),
  "steak": ("sirloin", "steak", "Slice the steak thin against the grain and sear it in oil over high heat in batches until 145°F, 2 to 3 minutes per batch."),
  "rotisserie": ("rotisserie:0.6", "chicken", "Pull the rotisserie chicken off the bone and chop it."),
}
BASE = {
  "rice": ("rice", "rice", "Cook the rice."),
  "cauli": ("cauli", "cauliflower rice", "Cook the cauliflower rice in a hot oiled pan until tender, 5 to 6 minutes, and season with salt."),
  "quinoa": ("quinoa", "quinoa", "Rinse the quinoa and cook it as the package says, about 15 minutes."),
  "potatoes": ("potatoes", "potatoes", "Dice the potatoes, toss with oil and salt, and roast at 425°F until golden, about 30 minutes, stirring once."),
  "mash": ("potatoes butter:0.5 milk:0.25", "mashed potatoes", "Boil the peeled, cubed potatoes until soft, about 15 minutes, then mash with the butter, milk and salt."),
}
VEG = {
  "broccoli": ("broccoli", "the broccoli"), "stirfry": ("stirfryveg", "the stir-fry vegetables"), "greenbeans": ("greenbeans", "the green beans"),
  "peppers": ("pepper:0.5 onion:0.25", "the sliced peppers and onion"), "mixed": ("mixedveg", "the mixed vegetables"),
  "zucchini": ("zucchini:0.5 pepper:0.5", "the sliced zucchini and peppers"), "cabbage": ("cabbage:0.5 carrots:0.25", "the shredded cabbage and carrots"),
  "spinach": ("spinach:0.5", "the spinach"), "peas": ("peas:0.5 carrots:0.25", "the peas and diced carrots"), "none": ("", ""),
}

def stir(name, prot, sauce_ings, sauce_step, veg="broccoli", base="rice", cuisine="Asian", extra="", minutes=25, freezes=True, keeps=4, tags=""):
    p_ing, p_label, p_step = PROT[prot]
    b_ing, b_label, b_step = BASE[base]
    v_ing, v_label = VEG[veg]
    steps = [b_step, p_step]
    if v_ing: steps.append(f"Add {v_label} and stir-fry until crisp-tender, 4 to 5 minutes.")
    steps.append(sauce_step + f" Spoon over the {b_label}.")
    ings = " ".join(x for x in [p_ing, v_ing, sauce_ings, b_ing, extra] if x)
    return [None, name, "bowl", minutes, f"{cuisine} {tags}".strip(), ings, steps, keeps, freezes]

SAUCE = {  # ingredients, step
  "honey garlic": ("honey:0.5 soy:0.75 garlic", "Stir in the honey, soy sauce and minced garlic and simmer 2 minutes until glossy."),
  "sesame": ("soy:0.75 honey:0.5 sesameoil:0.25 garlic sesameseeds:0.25", "Stir in the soy sauce, honey, sesame oil and garlic and simmer 2 minutes. Sprinkle with sesame seeds."),
  "orange": ("orangejuice:0.5 soy:0.5 honey:0.25 garlic", "Add the orange juice, soy sauce, honey and garlic and simmer until slightly thick, about 5 minutes."),
  "sweet chili": ("sweetchili:0.75 soy:0.25", "Stir in the sweet chili sauce and soy sauce and heat 1 minute."),
  "sriracha honey": ("sriracha:0.25 honey:0.5 soy:0.5", "Whisk the sriracha, honey and soy sauce, pour it in and simmer 2 minutes."),
  "hoisin": ("hoisin:1 garlic", "Stir in the hoisin sauce, garlic and a splash of water and simmer 2 minutes."),
  "mongolian": ("soy:0.75 brownsugar:0.75 garlic greenonion:0.25", "Add the soy sauce, brown sugar, garlic and a splash of water and simmer until glossy, about 3 minutes. Top with sliced green onion."),
  "black pepper": ("soy:0.75 brownsugar:0.25", "Add the soy sauce, brown sugar, a big pinch of black pepper and a splash of water and simmer 2 minutes."),
  "general tso": ("soy:0.5 hoisin:0.25 vinegar:0.5 sugar:0.5", "Simmer the soy sauce, hoisin, vinegar, sugar, a pinch of chili flakes and a splash of water for 2 minutes."),
  "lemon": ("lemon:0.5 honey:0.5 soy:0.25 garlic", "Add the lemon juice, honey, soy sauce and garlic and simmer 2 minutes until glossy."),
  "pineapple teriyaki": ("teriyaki:0.5 pineapple:0.5", "Add the teriyaki sauce and the drained pineapple and simmer 2 minutes."),
  "sweet and sour": ("pineapple:0.5 vinegar:0.5 ketchup:0.5 sugar:0.25", "Add the drained pineapple, vinegar, ketchup, sugar and a splash of the pineapple juice and simmer until glossy, about 3 minutes."),
  "bulgogi": ("soy:0.75 brownsugar:0.5 sesameoil:0.25 garlic greenonion:0.25", "Add the soy sauce, brown sugar, sesame oil and garlic and simmer 2 minutes. Top with sliced green onion."),
  "gochujang honey": ("gochujang:0.5 honey:0.5 soy:0.25", "Stir in the gochujang, honey and soy sauce and simmer 2 minutes."),
  "teriyaki": ("teriyaki:0.75", "Stir in the teriyaki sauce and simmer 2 minutes."),
  "kung pao": ("soy:0.5 vinegar:0.5 honey:0.25 peanuts:0.5 garlic", "Add the soy sauce, vinegar, honey, garlic and a pinch of chili flakes and simmer 2 minutes. Stir in the peanuts."),
  "cashew": ("soy:0.5 hoisin:0.25 cashews:0.3 garlic", "Add the soy sauce, hoisin and garlic and simmer 2 minutes. Stir in the cashews."),
  "thai basil": ("soy:0.75 sugar:0.15 garlic jalapeno:0.25", "Add the garlic, sliced jalapeño, soy sauce, sugar and a pinch of dried basil and cook 2 minutes."),
  "peanut": ("pb:0.5 soy:0.5 lime:0.25 garlic", "Whisk the peanut butter, soy sauce, lime juice, garlic and a little hot water into a sauce and stir it in."),
}

R = []
def add(row, rid=None):
    import re
    row[0] = rid or re.sub(r"[^a-z0-9]+", "-", row[1].lower()).strip("-")
    R.append(row)

# ---------- Asian stir-fry bowls ----------
for name, prot, sauce, veg, base, cuisine in [
  ("Honey garlic chicken bowls","chicken","honey garlic","broccoli","rice","Asian"),
  ("Honey garlic turkey bowls","turkey","honey garlic","greenbeans","rice","Asian"),
  ("Honey garlic beef bowls","beef","honey garlic","broccoli","rice","Asian"),
  ("Sesame chicken bowls","chicken","sesame","broccoli","rice","Asian"),
  ("Sesame turkey bowls","turkey","sesame","stirfry","rice","Asian"),
  ("Sesame beef bowls","beef","sesame","greenbeans","rice","Asian"),
  ("Orange chicken bowls","chicken","orange","broccoli","rice","Asian"),
  ("Orange turkey bowls","turkey","orange","peppers","rice","Asian"),
  ("Sweet chili chicken bowls","breast","sweet chili","peppers","rice","Thai"),
  ("Sweet chili turkey bowls","turkey","sweet chili","stirfry","rice","Thai"),
  ("Sweet chili beef bowls","beef","sweet chili","broccoli","rice","Thai"),
  ("Sriracha honey chicken bowls","chicken","sriracha honey","broccoli","rice","Asian"),
  ("Sriracha honey turkey bowls","turkey","sriracha honey","greenbeans","rice","Asian"),
  ("Hoisin chicken bowls","breast","hoisin","stirfry","rice","Asian"),
  ("Hoisin beef bowls","beef","hoisin","broccoli","rice","Asian"),
  ("Mongolian beef bowls","steak","mongolian","none","rice","Asian"),
  ("Black pepper beef bowls","steak","black pepper","peppers","rice","Asian"),
  ("Black pepper chicken bowls","chicken","black pepper","peppers","rice","Asian"),
  ("General Tso's chicken bowls","chicken","general tso","broccoli","rice","Asian"),
  ("General Tso's turkey bowls","turkey","general tso","broccoli","rice","Asian"),
  ("Lemon chicken bowls","breast","lemon","broccoli","rice","Asian"),
  ("Pineapple teriyaki chicken bowls","chicken","pineapple teriyaki","peppers","rice","Asian"),
  ("Pineapple teriyaki turkey bowls","turkey","pineapple teriyaki","broccoli","rice","Asian"),
  ("Sweet and sour chicken bowls","chicken","sweet and sour","peppers","rice","Asian"),
  ("Sweet and sour turkey bowls","turkey","sweet and sour","peppers","rice","Asian"),
  ("Bulgogi-style beef bowls","steak","bulgogi","none","rice","Korean"),
  ("Bulgogi-style ground beef bowls","beef","bulgogi","cabbage","rice","Korean"),
  ("Bulgogi-style chicken bowls","chicken","bulgogi","broccoli","rice","Korean"),
  ("Gochujang turkey bowls","turkey","gochujang honey","cabbage","rice","Korean"),
  ("Teriyaki beef bowls","beef","teriyaki","broccoli","rice","Japanese"),
  ("Teriyaki steak bowls","steak","teriyaki","stirfry","rice","Japanese"),
  ("Kung pao-style chicken bowls","chicken","kung pao","peppers","rice","Asian"),
  ("Kung pao-style turkey bowls","turkey","kung pao","peppers","rice","Asian"),
  ("Cashew chicken bowls","breast","cashew","stirfry","rice","Asian"),
  ("Thai basil chicken bowls","chicken","thai basil","greenbeans","rice","Thai"),
  ("Thai basil beef bowls","beef","thai basil","peppers","rice","Thai"),
  ("Thai basil turkey bowls","turkey","thai basil","greenbeans","rice","Thai"),
  ("Thai peanut turkey bowls","turkey","peanut","cabbage","rice","Thai"),
  ("Thai peanut beef bowls","beef","peanut","broccoli","rice","Thai"),
  # Low-carb versions over cauliflower rice
  ("Honey garlic chicken cauliflower rice bowls","breast","honey garlic","broccoli","cauli","Asian"),
  ("Sesame beef cauliflower rice bowls","beef","sesame","greenbeans","cauli","Asian"),
  ("Teriyaki turkey cauliflower rice bowls","turkey","teriyaki","broccoli","cauli","Japanese"),
  ("Mongolian beef cauliflower rice bowls","steak","mongolian","broccoli","cauli","Asian"),
  ("Thai basil turkey cauliflower rice bowls","turkey","thai basil","peppers","cauli","Thai"),
  ("Bulgogi-style beef cauliflower rice bowls","beef","bulgogi","cabbage","cauli","Korean"),
]:
    ings, step = SAUCE[sauce]
    add(stir(name, prot, ings, step, veg, base, cuisine, minutes=20 if prot in ("turkey","beef") else 25))

# ---------- Japanese and Korean extras ----------
add([None,"Chicken katsu-style bowls","bowl",45,"Japanese oven af","chickenbreast:0.6 breadcrumbs:1 eggs:0.125 rice cabbage:0.5 ketchup:0.5 worcestershire:0.5",[
 "Heat the oven to 425°F and set a rack on a lined sheet pan. Cook the rice.",
 "Pound the chicken breast thin, dip it in beaten egg, then press it into the breadcrumbs mixed with salt and a little oil.",
 "Bake on the rack until golden and 165°F inside, 18 to 22 minutes. Or air fry at 380°F in batches, 10 to 12 minutes.",
 "Mix the ketchup and Worcestershire for a quick katsu sauce. Slice the chicken over the rice with shredded cabbage."],4,True])
add([None,"Gyudon-style beef bowls","bowl",25,"Japanese","sirloin onion:0.5 soy:0.75 sugar:0.25 chickenbroth:0.5 rice greenonion:0.25",[
 "Cook the rice.",
 "Simmer the sliced onion in the broth, soy sauce and sugar for 5 minutes.",
 "Slice the steak very thin, add it and simmer until just cooked through (145°F), 2 to 3 minutes.",
 "Spoon the beef and sauce over the rice and top with green onion."],4,False])
add([None,"Korean ground turkey bowls","bowl",20,"Korean","groundturkey soy:0.75 brownsugar:0.5 sesameoil:0.25 garlic rice cucumber:0.5 greenonion:0.25",[
 "Cook the rice.",
 "Brown the turkey with the garlic until 165°F, about 8 minutes.",
 "Stir in the soy sauce, brown sugar and sesame oil and simmer 2 minutes.",
 "Spoon over the rice with green onion. Add sliced cucumber when you eat it."],4,True])

# ---------- Thai curries ----------
for name, prot, paste in [("Thai green curry chicken bowls","chicken","greencurry"),("Thai green curry turkey bowls","turkey","greencurry"),
                          ("Thai red curry beef bowls","beef","redcurry"),("Thai red curry turkey bowls","turkey","redcurry")]:
    p_ing, label, p_step = PROT[prot]
    add([None,name,"bowl",30,"Thai",f"{p_ing} coconut:0.75 {paste}:0.5 stirfryveg rice",[
     "Cook the rice. Many Thai curry pastes contain shrimp paste or fish sauce, so check the label if that matters to you.",
     p_step,
     "Stir in the curry paste for 1 minute, then add the coconut milk and frozen vegetables and simmer 6 to 8 minutes.",
     "Season with salt or soy sauce and spoon over the rice."],4,True])

# ---------- Tex-Mex bowls ----------
def tex(name, prot, style, base="rice", sides="blackbeans:0.5 corn:0.5", top="salsa:0.25", minutes=30, freezes=True, tags="", ip=None, sc=None):
    p_ing, label, p_step = PROT[prot]
    b_ing, b_label, b_step = BASE[base]
    s_ing, s_step = style
    steps = [b_step, p_step, s_step.replace("{p}", label)]
    if sides: steps.append("Warm the " + " and ".join({"blackbeans":"beans","pintos":"beans","corn":"corn","refried":"refried beans","peppers":"peppers"}[x.split(":")[0]] for x in sides.split()) + ".")
    parts = [f"the {label}"]
    if any(b in sides for b in ("blackbeans", "pintos", "refried")): parts.append("beans")
    if "corn" in sides: parts.append("corn")
    if "salsa" in top: parts.append("salsa")
    joined = parts[0] if len(parts) == 1 else ", ".join(parts[:-1]) + " and " + parts[-1]
    steps.append(f"Top the {b_label} with {joined}. Add sour cream or cheese when you eat it.")
    if sc: steps.append(sc)
    if ip: steps.append(ip)
    ings = " ".join(x for x in [p_ing, s_ing, b_ing, sides, top] if x)
    return [None, name, "bowl", minutes, ("Mexican " + tags).strip(), ings, steps, 4, freezes]

STYLE = {
  "taco": ("taco:1", "Add the taco seasoning and water as the packet says and simmer 5 minutes."),
  "chipotle": ("chipotle:0.25 lime:0.5 garlic", "Stir in the chopped chipotles, garlic, lime juice and a pinch of cumin and cook 2 minutes."),
  "salsa verde": ("salsaverde:1", "Stir in the salsa verde and simmer 5 minutes."),
  "enchilada": ("enchsauce:0.75 cheese:0.25", "Stir in the enchilada sauce and simmer 5 minutes, then top with the cheese and cover until melted."),
  "fajita": ("taco:1 pepper:0.75 onion:0.5", "Add the sliced peppers and onion and the taco seasoning with a splash of water and cook until soft, 6 to 8 minutes."),
  "cilantro lime": ("lime:0.5 cilantro:0.25 garlic", "Toss with the garlic, lime juice, chopped cilantro, a pinch of cumin and salt."),
  "tinga": ("chipotle:0.3 cannedtom:0.5 onion:0.25", "Add the diced onion, chopped chipotles and tomatoes and simmer until thick, about 10 minutes."),
  "ranchero": ("rotel:0.5 taco:0.5", "Stir in the tomatoes with green chiles and the taco seasoning and simmer 5 minutes."),
  "queso": ("cheese:1 milk:0.0625 rotel:0.3 taco:0.5", "Stir in the taco seasoning and tomatoes with green chiles, then the milk and cheese over low heat until creamy."),
}
for name, prot, style, base, sides, extra_tags, sc, ip in [
  ("Turkey taco rice bowls","turkey","taco","rice","blackbeans:0.5 corn:0.5","",None,None),
  ("Chipotle chicken bowls","chicken","chipotle","rice","blackbeans:0.5 corn:0.5","",None,None),
  ("Chipotle turkey bowls","turkey","chipotle","rice","pintos:0.5 corn:0.5","",None,None),
  ("Chipotle beef bowls","beef","chipotle","rice","blackbeans:0.5","",None,None),
  ("Salsa verde chicken bowls","chicken","salsa verde","rice","pintos:0.5","sc ip","Slow cooker: cook whole chicken thighs in the salsa verde on low 6 hours, then shred.","Instant Pot: cook whole chicken thighs in the salsa verde with 1/4 cup of water on High pressure for 10 minutes, natural release 10 minutes, check they're 165°F, and shred."),
  ("Salsa verde turkey bowls","turkey","salsa verde","rice","blackbeans:0.5 corn:0.5","",None,None),
  ("Enchilada chicken bowls","chicken","enchilada","rice","blackbeans:0.5","",None,None),
  ("Enchilada beef bowls","beef","enchilada","rice","pintos:0.5 corn:0.5","",None,None),
  ("Enchilada turkey bowls","turkey","enchilada","rice","blackbeans:0.5 corn:0.5","",None,None),
  ("Turkey fajita bowls","turkey","fajita","rice","blackbeans:0.5","",None,None),
  ("Steak fajita bowls","steak","fajita","rice","blackbeans:0.5","",None,None),
  ("Cilantro lime chicken bowls","breast","cilantro lime","rice","blackbeans:0.5 corn:0.5","",None,None),
  ("Cilantro lime turkey bowls","turkey","cilantro lime","rice","pintos:0.5 corn:0.5","",None,None),
  ("Chicken tinga bowls","chicken","tinga","rice","pintos:0.5","sc","Slow cooker: cook whole chicken thighs with the sauce ingredients on low 6 hours, then shred.",None),
  ("Beef tinga bowls","beef","tinga","rice","blackbeans:0.5","",None,None),
  ("Ranchero beef bowls","beef","ranchero","rice","pintos:0.5 corn:0.5","",None,None),
  ("Ranchero turkey bowls","turkey","ranchero","rice","blackbeans:0.5","",None,None),
  ("Queso beef bowls","beef","queso","rice","blackbeans:0.5","",None,None),
  ("Queso chicken bowls","chicken","queso","rice","blackbeans:0.5 corn:0.5","",None,None),
  ("Southwest chicken quinoa bowls","breast","taco","quinoa","blackbeans:0.5 corn:0.5","",None,None),
  ("Southwest turkey quinoa bowls","turkey","taco","quinoa","blackbeans:0.5 corn:0.5","",None,None),
  ("Chicken fajita cauliflower rice bowls","breast","fajita","cauli","","",None,None),
  ("Beef taco cauliflower rice bowls","beef","taco","cauli","","",None,None),
  ("Chipotle chicken cauliflower rice bowls","breast","chipotle","cauli","","",None,None),
  ("Salsa verde turkey cauliflower rice bowls","turkey","salsa verde","cauli","","",None,None),
  ("Taco beef and potato bowls","beef","taco","potatoes","corn:0.5","",None,None),
  ("Chipotle chicken sweet potato bowls","chicken","chipotle","rice","blackbeans:0.5","",None,None),
]:
    add(tex(name, prot, STYLE[style], base, sides, tags=extra_tags, sc=sc, ip=ip))
# Sweet potato instead of rice for the last one
R[-1][5] = R[-1][5].replace(" rice ", " sweetpot ").replace("rice ", "sweetpot ")
R[-1][6][0] = "Heat the oven to 425°F. Cube the sweet potatoes, toss with oil and chili powder, and roast until tender, about 25 minutes."
R[-1][6][-1] = R[-1][6][-1].replace("Top the rice", "Top the sweet potatoes")
R[-1][4] = "Mexican oven"

add([None,"Beef picadillo bowls","bowl",35,"Mexican","groundbeef potatoes:0.5 cannedtom:0.5 onion:0.25 pepper:0.25 peas:0.25 garlic rice",[
 "Cook the rice.",
 "Brown the beef with the diced onion and pepper until 160°F, about 8 minutes. Drain the fat and add the garlic and cumin.",
 "Add the small-diced potatoes, tomatoes and 1/2 cup of water. Cover and simmer until the potatoes are tender, about 15 minutes.",
 "Stir in the peas for 2 minutes and spoon over the rice."],4,True])
add([None,"Elote chicken bowls","bowl",30,"Mexican","chickenbreast:0.6 corn lime:0.5 parmesan:0.25 sourcream:0.25 rice",[
 "Cook the rice.",
 "Cook the diced chicken in oil in batches until 165°F, about 6 minutes, seasoning with chili powder and salt.",
 "Char the corn in a hot dry pan for 5 minutes, then toss with lime juice, parmesan and a pinch of chili powder.",
 "Top the rice with the chicken and corn. Add sour cream when you eat it."],4,False])
add([None,"Chicken tortilla chip bowls","bowl",25,"Mexican","rotisserie:0.6 rice blackbeans:0.5 salsa:0.5 tortchips:0.5 cheese:0.25",[
 "Cook the rice.",
 "Warm the chopped chicken and beans with the salsa until hot (165°F).",
 "Spoon over the rice with the cheese. Add crushed tortilla chips when you eat it so they stay crisp."],4,False])
add([None,"Refried bean and beef bowls","bowl",25,"Mexican","groundbeef taco:1 refried:0.75 rice cheese:0.25 salsa:0.25",[
 "Cook the rice.",
 "Brown the beef until 160°F, about 8 minutes. Drain the fat and add the taco seasoning and water as the packet says.",
 "Warm the refried beans with a splash of water until smooth.",
 "Layer the rice, beans and beef and top with cheese and salsa."],4,True])

# ---------- Indian bowls ----------
def indian(name, prot, sauce_ings, sauce_step, base="rice", minutes=35, extra="", freezes=True, tags="", ip=None):
    p_ing, label, p_step = PROT[prot]
    b_ing, b_label, b_step = BASE[base]
    steps = [b_step, "Cook the diced onion in oil for 5 minutes, then stir in the garlic and curry powder for 1 minute.",
             p_step.replace("in a large pan", "in the pot"), sauce_step, f"Spoon over the {b_label}."]
    if ip: steps.append(ip)
    ings = " ".join(x for x in [p_ing, "onion:0.25 garlic curry:0.5", sauce_ings, b_ing, extra] if x)
    return [None, name, "bowl", minutes, ("Indian " + tags).strip(), ings, steps, 4, freezes]
for name, prot, s_ing, s_step, ipline in [
  ("Chicken tikka masala bowls","chicken","cannedtom:0.75 heavycream:0.75","Add the tomatoes and simmer 10 minutes, then stir in the cream and simmer 2 minutes more.",
   "Instant Pot: after the Sauté steps, add the tomatoes, cook on High pressure for 6 minutes, quick release, then stir in the cream."),
  ("Turkey tikka masala bowls","turkey","cannedtom:0.75 heavycream:0.75","Add the tomatoes and simmer 10 minutes, then stir in the cream and simmer 2 minutes more.",None),
  ("Chicken korma-style bowls","chicken","yogurt:0.25 cashews:0.2","Take the pot off the heat and stir in the yogurt, then simmer gently 5 minutes without boiling. Top with chopped cashews.",None),
  ("Chicken saag bowls","chicken","spinach yogurt:0.25","Add the spinach and a splash of water and cook until wilted, 3 minutes. Off the heat, stir in the yogurt.",None),
  ("Turkey saag bowls","turkey","spinach yogurt:0.25","Add the spinach and a splash of water and cook until wilted, 3 minutes. Off the heat, stir in the yogurt.",None),
  ("Chicken vindaloo-style bowls","chicken","vinegar:0.5 potatoes:0.5 cannedtom:0.5","Add the diced potatoes, tomatoes, vinegar, a pinch of cayenne and 1/2 cup of water. Cover and simmer until the potatoes are tender, about 15 minutes.",
   "Instant Pot: after the Sauté steps, add the potatoes, tomatoes, vinegar and 1/2 cup of water, cook on High pressure for 5 minutes, then quick release."),
  ("Beef keema curry bowls","beef","peas:0.5 cannedtom:0.5","Add the tomatoes and peas and simmer 10 minutes.",None),
  ("Coconut turkey curry bowls","turkey","coconut:0.75 spinach:0.5","Add the coconut milk and simmer 5 minutes, then stir in the spinach until wilted.",None),
  ("Beef and potato curry bowls","beef","potatoes:0.5 cannedtom:0.5","Add the diced potatoes, tomatoes and 1/2 cup of water. Cover and simmer until tender, about 15 minutes.",None),
  ("Chicken and chickpea curry bowls","chicken","chickpeas:0.5 cannedtom:0.5 coconut:0.25","Add the chickpeas, tomatoes and coconut milk and simmer 10 minutes.",None),
  ("Chicken tikka masala cauliflower rice bowls","breast","cannedtom:0.75 heavycream:0.5","Add the tomatoes and simmer 10 minutes, then stir in the cream.",None),
]:
    base = "cauli" if "cauliflower" in name else "rice"
    add(indian(name, prot, s_ing, s_step, base, tags="ip" if ipline else "", ip=ipline))
add([None,"Chicken biryani-style rice","bowl",50,"Indian ip","chicken:0.75 rice onion:0.5 yogurt:0.25 curry:0.5 garlic peas:0.25 chickenbroth:0.75",[
 "Toss the chicken in bites with the yogurt, garlic, curry powder and salt.",
 "Cook the sliced onion in oil until golden, about 8 minutes. Add the chicken and cook 5 minutes.",
 "Stir in the rinsed rice and the broth plus enough water to make 2 cups of liquid for each cup of rice. Cover and simmer on low until the rice is tender and the chicken is 165°F, about 20 minutes.",
 "Stir in the peas and let stand 5 minutes.",
 "Instant Pot: do the first 2 steps on Sauté, add the rice with 1 1/4 cups of liquid for each cup, cook on High pressure for 6 minutes, then natural release 10 minutes."],4,True])
add([None,"Tandoori-style chicken bowls","bowl",45,"Indian oven af","chicken:0.75 yogurt:0.25 lemon:0.5 curry:0.5 garlic rice cucumber:0.5 onion:0.25",[
 "Mix the yogurt, lemon juice, garlic, curry powder, paprika and salt, and coat the chicken thighs. Let them sit 15 minutes or overnight in the fridge.",
 "Heat the oven to 425°F. Cook the rice.",
 "Roast the chicken on a lined sheet pan until 165°F and charred at the edges, 20 to 25 minutes. Or air fry at 380°F in batches, 18 to 22 minutes.",
 "Slice over the rice. Add cucumber and thin-sliced onion when you eat it."],4,True])

# ---------- Greek and Mediterranean bowls ----------
SAUCE_TZ = "Mix the yogurt with grated cucumber, garlic and salt for a sauce, and add it when you eat."
for name, prot, base, extra, mar, top in [
  ("Chicken gyro bowls","chicken","rice","tomato:0.5 onion:0.25","Season the chicken with oregano, garlic, lemon juice and salt before cooking.","tomato and red onion"),
  ("Beef gyro bowls","beef","rice","tomato:0.5 onion:0.25","Season the beef with oregano, garlic, lemon juice and salt as it browns.","tomato and red onion"),
  ("Chicken shawarma bowls","chicken","rice","tomato:0.5 onion:0.25","Season the chicken with cumin, paprika, a pinch of cinnamon, garlic, lemon juice and salt before cooking.","tomato and onion"),
  ("Turkey shawarma bowls","turkey","rice","tomato:0.5","Season the turkey with cumin, paprika, a pinch of cinnamon, garlic, lemon juice and salt as it browns.","tomato"),
  ("Greek chicken cauliflower rice bowls","breast","cauli","tomato:0.5 feta:0.25","Toss the chicken with olive oil, lemon juice, garlic and oregano before cooking.","tomato and feta"),
  ("Mediterranean turkey and chickpea bowls","turkey","rice","chickpeas:0.5 tomato:0.5","Season the turkey with cumin, oregano, garlic and lemon juice as it browns, and stir in the chickpeas to warm.","tomato"),
]:
    p_ing, label, p_step = PROT[prot]
    b_ing, b_label, b_step = BASE[base]
    add([None, name, "bowl", 35, "Greek" if "Greek" in name or "gyro" in name or "souvlaki" in name else "Mediterranean",
         " ".join([p_ing, "lemon:0.5 garlic", b_ing, "yogurt:0.25 cucumber:0.5", extra]),
         [b_step, mar, p_step, SAUCE_TZ, f"Top the {b_label} with the {label}. Add the {top} when you eat it."], 4, False])
for r in R:
    if "shawarma" in r[1]:
        r[5] = r[5].replace("cucumber:0.5", "lettuce:0.5")
        r[6] = ["Mix the yogurt with garlic, lemon juice and salt for a garlic sauce, and add it when you eat." if x == SAUCE_TZ else x for x in r[6]]
        r[6][-1] = r[6][-1].replace(". Add the ", ". Add chopped lettuce and the ")
for name, prot in [("Beef kofta bowls","beef"),("Turkey kofta bowls","turkey")]:
    m = "groundbeef" if prot == "beef" else "groundturkey"
    temp = "160°F" if prot == "beef" else "165°F"
    add([None,name,"bowl",40,"Mediterranean oven af",f"{m} onion:0.25 garlic rice yogurt:0.25 cucumber:0.5 tomato:0.5 lemon:0.25",[
     "Heat the oven to 425°F. Cook the rice.",
     f"Mix the {prot} with the grated onion, garlic, cumin, paprika, salt and pepper, and shape it into small logs.",
     f"Bake on a lined sheet pan until browned and {temp} inside, 15 to 18 minutes. Or air fry at 380°F in batches, 10 to 12 minutes.",
     SAUCE_TZ,
     "Serve the kofta over the rice. Add chopped tomato and a squeeze of lemon when you eat it."],4,True])

# ---------- American and Southern bowls ----------
add([None,"Honey mustard chicken bowls","bowl",30,"American","chicken:0.75 honey:0.5 dijon:0.5 rice greenbeans",[
 "Cook the rice.","Cut the chicken thighs into bites and cook in oil in batches until 165°F, 8 to 10 minutes.",
 "Whisk the honey and mustard, pour it over and simmer 2 minutes.","Steam the green beans and serve everything over the rice."],4,True])
add([None,"Honey mustard turkey bowls","bowl",25,"American","groundturkey honey:0.5 dijon:0.5 rice broccoli",[
 "Cook the rice.","Brown the turkey until 165°F, about 8 minutes.","Stir in the honey and mustard and simmer 2 minutes.","Steam the broccoli and serve everything over the rice."],4,True])
add([None,"Lemon pepper chicken bowls","bowl",30,"American","chickenbreast:0.6 lemon:0.5 butter:0.25 rice broccoli",[
 "Cook the rice.","Cut the chicken into bites and cook in oil with lots of black pepper in batches until 165°F, about 6 minutes.",
 "Add the butter and lemon juice and toss until glossy.","Steam the broccoli and serve everything over the rice."],4,True])
add([None,"Hot honey chicken bowls","bowl",30,"Southern","chicken:0.75 honey:0.5 sriracha:0.25 butter:0.25 rice corn:0.5",[
 "Cook the rice.","Cut the chicken thighs into bites and cook in oil in batches until 165°F, 8 to 10 minutes.",
 "Melt the butter with the honey, sriracha and a pinch of chili flakes and toss with the chicken.","Warm the corn and serve everything over the rice."],4,True])
add([None,"Nashville hot chicken bowls","bowl",35,"Southern oven af","chickenbreast:0.6 butter:0.5 honey:0.25 rice cabbage:0.5",[
 "Heat the oven to 425°F. Cook the rice.","Season the chicken with salt, pepper and garlic powder and bake until 165°F inside, 18 to 22 minutes. Or air fry at 380°F, 12 to 15 minutes.",
 "Melt the butter with plenty of cayenne, paprika, a pinch of brown sugar and the honey and brush it over the chicken.","Slice over the rice. Add coleslaw when you eat it."],4,True])
add([None,"Ranch chicken and potato bowls","bowl",40,"American oven","chicken:0.75 potatoes ranchmix:1 broccoli",[
 "Heat the oven to 425°F.","Toss the chicken thighs in bites and the diced potatoes with oil and the ranch seasoning on 2 sheet pans.",
 "Roast until the potatoes are golden and the chicken is 165°F, about 30 minutes, adding the broccoli for the last 10 minutes."],4,False])
add([None,"Ranch turkey rice bowls","bowl",25,"American","groundturkey ranchmix:1 rice broccoli corn:0.5",[
 "Cook the rice.","Brown the turkey until 165°F, about 8 minutes, and stir in the ranch seasoning with a splash of water.",
 "Steam the broccoli and warm the corn.","Serve everything over the rice."],4,True])
add([None,"Buffalo turkey bowls","bowl",25,"American","groundturkey buffalo:0.5 rice celery:0.25 ranch:0.25",[
 "Cook the rice.","Brown the turkey until 165°F, about 8 minutes, and stir in the buffalo sauce.",
 "Spoon over the rice with sliced celery. Add ranch when you eat it."],4,True])
add([None,"Buffalo chicken potato bowls","bowl",40,"American oven","chicken:0.75 potatoes buffalo:0.5 ranch:0.25 celery:0.25",[
 "Heat the oven to 425°F. Dice the potatoes, toss with oil and salt, and roast 15 minutes.",
 "Add the chicken thighs in bites to the pans and roast until 165°F and the potatoes are golden, about 20 minutes more.",
 "Toss the chicken with the buffalo sauce. Add celery and ranch when you eat it."],4,False])
add([None,"BBQ turkey bowls","bowl",25,"Southern","groundturkey bbq:0.5 rice corn:0.5 cabbage:0.25",[
 "Cook the rice.","Brown the turkey until 165°F, about 8 minutes, and stir in the BBQ sauce.",
 "Warm the corn and serve everything over the rice. Add coleslaw when you eat it."],4,True])
add([None,"BBQ beef and potato bowls","bowl",40,"Southern oven","groundbeef potatoes bbq:0.5 corn:0.5",[
 "Heat the oven to 425°F. Dice the potatoes, toss with oil and salt, and roast until golden, about 30 minutes.",
 "Brown the beef until 160°F, about 8 minutes. Drain the fat and stir in the BBQ sauce.",
 "Warm the corn and top the potatoes with the beef and corn."],4,True])
add([None,"Hawaiian BBQ chicken bowls","bowl",30,"American","chicken:0.75 bbq:0.5 pineapple:0.5 rice pepper:0.5",[
 "Cook the rice.","Cut the chicken thighs into bites and cook in oil in batches until 165°F, 8 to 10 minutes.",
 "Add the sliced pepper and drained pineapple for 4 minutes, then stir in the BBQ sauce.","Serve over the rice."],4,True])
add([None,"Cajun turkey and rice","bowl",35,"Southern","groundturkey rice pepper:0.5 onion:0.25 celery:0.25 rotel:0.5 chickenbroth:0.5",[
 "Brown the turkey with the diced onion, pepper and celery until 165°F, about 8 minutes, seasoning with Cajun seasoning or paprika.",
 "Stir in the rice, tomatoes with green chiles, broth and water to make 2 cups of liquid for each cup of rice.",
 "Cover and simmer on low until the rice is tender, about 20 minutes."],4,True])
add([None,"Dirty rice with ground beef","bowl",35,"Southern","groundbeef rice pepper:0.5 onion:0.25 celery:0.25 garlic chickenbroth:0.5",[
 "Brown the beef with the diced onion, pepper and celery until 160°F, about 8 minutes. Drain the fat and add the garlic and Cajun seasoning.",
 "Stir in the rice, broth and water to make 2 cups of liquid for each cup of rice.",
 "Cover and simmer on low until the rice is tender, about 20 minutes."],4,True])
add([None,"Cheeseburger bowls","bowl",35,"American oven","groundbeef potatoes cheese:0.5 ketchup:0.5 dijon:0.25 onion:0.25 tomato:0.25",[
 "Heat the oven to 425°F. Dice the potatoes, toss with oil and salt, and roast until golden, about 30 minutes.",
 "Brown the beef with the diced onion until 160°F, about 8 minutes. Drain the fat and season with salt and pepper.",
 "Top the potatoes with the beef and cheese. Mix the ketchup and mustard for a burger sauce and add it with chopped tomato when you eat it."],4,True])
add([None,"Turkey burger bowls","bowl",30,"American lc","groundturkey cheese:0.5 lettuce:0.5 tomato:0.5 ketchup:0.25 dijon:0.25 onion:0.25",[
 "Brown the turkey with the diced onion until 165°F, about 8 minutes, and season with salt, pepper and garlic powder.",
 "Stir in the cheese until melted.","Mix the ketchup and mustard for a burger sauce.",
 "Pack the turkey on its own and add chopped lettuce, tomato and the sauce when you eat it."],4,False])
add([None,"Sloppy joe rice bowls","bowl",30,"American","groundbeef ketchup:2.5 brownsugar:0.25 worcestershire:0.25 dijon:0.25 onion:0.25 pepper:0.25 rice",[
 "Cook the rice.","Brown the beef with the diced onion and pepper until 160°F, about 8 minutes. Drain the fat.",
 "Stir in the ketchup, brown sugar, Worcestershire, mustard and a splash of water and simmer 10 minutes.","Spoon over the rice."],4,True])
add([None,"Turkey sloppy joe bowls","bowl",30,"American","groundturkey ketchup:2.5 brownsugar:0.25 dijon:0.25 onion:0.25 pepper:0.25 rice",[
 "Cook the rice.","Brown the turkey with the diced onion and pepper until 165°F, about 8 minutes.",
 "Stir in the ketchup, brown sugar, mustard and a splash of water and simmer 10 minutes.","Spoon over the rice."],4,True])
add([None,"Salisbury steak bowls","bowl",45,"American","groundbeef breadcrumbs:0.5 eggs:0.125 onion:0.25 mushrooms:0.5 beefbroth:1 creamsoup:0.25 potatoes butter:0.5 milk:0.125",[
 "Boil the peeled, cubed potatoes until soft, about 15 minutes, and mash with the butter, milk and salt.",
 "Mix the beef with the breadcrumbs, egg, half the diced onion, salt and pepper and shape into oval patties.",
 "Brown the patties in a large pan, 3 minutes per side. Set aside and cook the mushrooms and the rest of the onion 5 minutes.",
 "Stir in the broth and soup, return the patties and simmer covered until 160°F inside, about 10 minutes.",
 "Serve the patties and gravy over the mashed potatoes."],4,True])
add([None,"Meatloaf and mashed potato bowls","bowl",70,"American oven","groundbeef breadcrumbs:0.5 eggs:0.125 onion:0.25 ketchup:1 potatoes butter:0.5 milk:0.125 greenbeans",[
 "Heat the oven to 375°F. Mix the beef with the breadcrumbs, egg, diced onion, half the ketchup, salt and pepper.",
 "Shape into a loaf on a lined sheet pan, spread the rest of the ketchup on top and bake until 160°F inside, 50 to 60 minutes.",
 "Meanwhile boil the peeled, cubed potatoes until soft and mash with the butter, milk and salt. Steam the green beans.",
 "Slice the meatloaf and pack it with the potatoes and green beans."],4,True])
add([None,"Turkey meatloaf bowls","bowl",65,"American oven","groundturkey breadcrumbs:0.5 eggs:0.125 onion:0.25 ketchup:1 sweetpot:0.75 broccoli",[
 "Heat the oven to 375°F. Mix the turkey with the breadcrumbs, egg, diced onion, half the ketchup, salt and pepper.",
 "Shape into a loaf on a lined sheet pan, spread the rest of the ketchup on top and bake until 165°F inside, 50 to 55 minutes.",
 "Roast the cubed sweet potatoes on another pan for the last 30 minutes. Steam the broccoli.",
 "Slice the meatloaf and pack it with the sweet potatoes and broccoli."],4,True])
add([None,"Shepherd's pie bowls","bowl",45,"American","groundbeef mixedveg beefbroth:0.5 worcestershire:0.25 potatoes butter:0.5 milk:0.125",[
 "Boil the peeled, cubed potatoes until soft, about 15 minutes, and mash with the butter, milk and salt.",
 "Brown the beef until 160°F, about 8 minutes, and drain the fat.",
 "Add the frozen vegetables, broth and Worcestershire and simmer until thick, about 8 minutes.",
 "Pack the beef mixture with the mashed potatoes on top."],4,True])
add([None,"Turkey shepherd's pie bowls","bowl",45,"American","groundturkey mixedveg chickenbroth:0.2 potatoes butter:0.5 milk:0.125",[
 "Boil the peeled, cubed potatoes until soft, about 15 minutes, and mash with the butter, milk and salt.",
 "Brown the turkey until 165°F, about 8 minutes.",
 "Add the frozen vegetables and broth and simmer until thick, about 8 minutes, seasoning with thyme, salt and pepper.",
 "Pack the turkey mixture with the mashed potatoes on top."],4,True])
add([None,"Smothered chicken and rice","bowl",40,"Southern","chicken:0.75 onion:0.5 creamchicken:0.5 chickenbroth:0.2 rice",[
 "Cook the rice.","Brown the chicken thighs in oil, 4 minutes per side. Set aside.",
 "Cook the sliced onions until soft and golden, about 10 minutes. Stir in the soup and broth.",
 "Return the chicken, cover and simmer until 165°F inside, about 12 minutes. Serve over the rice."],4,True])
add([None,"Chicken pot pie rice bowls","bowl",35,"American","rotisserie:0.6 creamchicken:0.5 mixedveg chickenbroth:0.2 rice",[
 "Cook the rice.","Simmer the frozen vegetables in the broth until tender, about 6 minutes.",
 "Stir in the soup and chopped chicken and heat until hot (165°F), seasoning with thyme and pepper.","Spoon over the rice."],4,True])
add([None,"Philly cheesesteak bowls","bowl",30,"American","sirloin pepper onion:0.5 mozz:0.5 rice",[
 "Cook the rice.","Cook the sliced peppers and onion in oil until soft, 8 minutes. Set aside.",
 "Slice the steak very thin and sear in batches over high heat until 145°F, 2 minutes per batch.",
 "Return the vegetables, top with the cheese and cover until melted. Spoon over the rice."],4,False])
add([None,"Ground beef Philly bowls","bowl",25,"American","groundbeef pepper onion:0.5 mozz:0.5 worcestershire:0.25 rice",[
 "Cook the rice.","Brown the beef with the sliced peppers and onion until 160°F, about 10 minutes. Drain the fat.",
 "Stir in the Worcestershire, top with the cheese and cover until melted.","Spoon over the rice."],4,True])
add([None,"Sheet pan chicken and veggie bowls","bowl",35,"American lc oven af","chickenbreast:0.6 zucchini pepper onion:0.25 italian:0.5",[
 "Heat the oven to 425°F.","Toss the chicken in bites with the sliced zucchini, peppers and onion and the Italian dressing on 2 sheet pans.",
 "Roast until the chicken is 165°F and the vegetables are tender, 20 to 25 minutes."],4,False])
add([None,"Turkey zucchini skillet bowls","bowl",25,"Italian lc","groundturkey zucchini cannedtom:0.5 mozz:0.25 garlic",[
 "Brown the turkey with the garlic until 165°F, about 8 minutes.","Add the diced zucchini and tomatoes and simmer 8 minutes, seasoning with Italian herbs.",
 "Top with the mozzarella and cover until melted."],4,False])
add([None,"Cabbage roll cauliflower rice bowls","bowl",30,"American lc","groundbeef cabbage:0.5 cannedtom:0.5 cauli onion:0.25 garlic",[
 "Brown the beef with the onion until 160°F, about 8 minutes. Drain the fat.","Add the sliced cabbage, garlic and tomatoes, cover and simmer until tender, about 12 minutes.",
 "Stir in the cauliflower rice and cook 5 minutes more."],4,True])

# ---------- Italian bowls ----------
add([None,"Creamy Tuscan chicken bowls","bowl",30,"Italian","chickenbreast:0.6 spinach:0.5 heavycream:1 parmesan:0.25 tomato:0.5 garlic rice",[
 "Cook the rice.","Cook the chicken in bites in oil in batches until 165°F, about 6 minutes. Set aside.",
 "Cook the garlic and chopped tomato 2 minutes, add the cream and parmesan and simmer 3 minutes, then stir in the spinach until wilted.",
 "Return the chicken and spoon over the rice."],3,False])
add([None,"Chicken cacciatore bowls","bowl",45,"Italian","chicken:0.75 cannedtom pepper:0.5 onion:0.25 mushrooms:0.5 garlic rice",[
 "Cook the rice.","Brown the chicken thighs in oil, 4 minutes per side. Set aside.",
 "Cook the sliced peppers, onion and mushrooms 6 minutes, add the garlic and tomatoes, and return the chicken.",
 "Cover and simmer until the chicken is 165°F, about 15 minutes. Serve over the rice."],4,True])
add([None,"Pizza chicken bowls","bowl",30,"Italian","chickenbreast:0.6 marinara:0.5 mozz:0.5 pepper:0.5 rice",[
 "Cook the rice.","Cook the chicken in bites in oil in batches until 165°F, about 6 minutes.",
 "Add the sliced peppers for 4 minutes, stir in the marinara, top with the mozzarella and cover until melted.","Spoon over the rice."],4,True])
add([None,"Pizza turkey bowls","bowl",25,"Italian","groundturkey marinara:0.5 mozz:0.5 pepper:0.5 mushrooms:0.25 rice",[
 "Cook the rice.","Brown the turkey with the sliced peppers and mushrooms until 165°F, about 8 minutes.",
 "Stir in the marinara, top with the mozzarella and cover until melted.","Spoon over the rice."],4,True])
add([None,"Bruschetta chicken bowls","bowl",30,"Italian","chickenbreast:0.6 tomato balsamic:0.5 mozz:0.25 garlic rice",[
 "Cook the rice.","Season the chicken with Italian herbs and cook in bites in oil in batches until 165°F, about 6 minutes.",
 "Mix the chopped tomato, garlic, balsamic vinegar and a little olive oil.",
 "Serve the chicken over the rice with the mozzarella. Add the tomato topping when you eat it."],4,False])
add([None,"Italian turkey and rice skillet","bowl",35,"Italian","groundturkey rice:0.75 cannedtom:0.5 zucchini:0.5 chickenbroth:0.5 parmesan:0.25",[
 "Brown the turkey until 165°F, about 8 minutes, with Italian herbs.","Stir in the rice, tomatoes, diced zucchini, broth and enough water to make 1 3/4 cups of liquid for each cup of rice, since the tomatoes add more.",
 "Cover and simmer on low until the rice is tender, about 20 minutes. Top with parmesan."],4,True])
add([None,"Pesto chicken rice bowls","bowl",25,"Italian","chicken:0.75 pesto:0.5 tomato:0.5 rice zucchini:0.5",[
 "Cook the rice.","Cut the chicken thighs into bites and cook in oil in batches until 165°F, 8 to 10 minutes.",
 "Add the diced zucchini for 4 minutes, then toss with the pesto.","Spoon over the rice. Add chopped tomato when you eat it."],4,False])
add([None,"Parmesan crusted chicken bowls","bowl",40,"Italian oven af","chickenbreast:0.6 breadcrumbs:0.75 parmesan:0.5 eggs:0.125 marinara:0.5 rice broccoli",[
 "Heat the oven to 425°F. Cook the rice.","Dip the chicken in beaten egg, then the breadcrumbs mixed with the parmesan.",
 "Bake on a lined sheet pan until golden and 165°F, 18 to 22 minutes. Or air fry at 380°F in batches, 10 to 12 minutes.",
 "Slice over the rice with steamed broccoli and warm marinara."],4,True])

# ---------- Pasta ----------
def pasta(name, ings, steps, cuisine="Italian", minutes=30, keeps=4, freezes=True, tags=""):
    add([None, name, "pasta", minutes, (cuisine + " " + tags).strip(), ings, steps, keeps, freezes])
pasta("Chicken alfredo","pasta chickenbreast:0.6 alfredo garlic parmesan:0.25",[
 "Cook the pasta.","Cook the chicken in bites in oil in batches until 165°F, about 6 minutes. Add the garlic for 1 minute.",
 "Stir in the alfredo sauce and a splash of pasta water and heat through.","Toss with the pasta and top with parmesan."],keeps=3,freezes=False)
pasta("Turkey alfredo with spinach","pasta groundturkey alfredo spinach:0.5 garlic",[
 "Cook the pasta.","Brown the turkey with the garlic until 165°F, about 8 minutes.",
 "Stir in the alfredo sauce and spinach until wilted, then toss with the pasta."],keeps=3,freezes=False)
pasta("Creamy Tuscan chicken pasta","pasta chickenbreast:0.6 spinach:0.5 heavycream:2 parmesan:0.5 tomato:0.5 garlic",[
 "Cook the pasta.","Cook the chicken in bites in oil in batches until 165°F, about 6 minutes. Set aside.",
 "Cook the garlic and chopped tomato 2 minutes, add the cream and parmesan and simmer 3 minutes, then stir in the spinach.",
 "Toss with the pasta and chicken."],keeps=3,freezes=False)
pasta("Chicken carbonara-style pasta","pasta chickenbreast:0.6 eggs:0.5 parmesan:1.5 peas:0.5 garlic",[
 "Cook the pasta, adding the peas for the last 2 minutes. Save 1 cup of the water.","Cook the chicken in bites in oil until 165°F, about 6 minutes, and add the garlic.",
 "Whisk the eggs with the parmesan and lots of black pepper.","Off the heat, toss the hot pasta with the chicken and the egg mixture, adding pasta water until creamy. The heat cooks the eggs."],keeps=3,freezes=False)
pasta("Creamy tomato chicken penne","pasta chickenbreast:0.6 marinara heavycream:0.5 parmesan:0.25 garlic",[
 "Cook the penne.","Cook the chicken in bites in oil in batches until 165°F, about 6 minutes, and add the garlic.",
 "Stir in the marinara and cream and simmer 5 minutes.","Toss with the pasta and top with parmesan."],keeps=3)
pasta("Classic beef bolognese","pasta groundbeef marinara onion:0.25 carrots:0.25 celery:0.25 garlic milk:0.125",[
 "Cook the diced onion, carrot and celery in oil for 6 minutes, then the garlic for 1 minute.","Add the beef and brown until 160°F, about 8 minutes. Drain the fat.",
 "Stir in the marinara and milk and simmer 15 minutes.","Cook the pasta and toss with the sauce."])
pasta("Slow cooker beef ragu","pasta:0.75 chuck:0.5 cannedtom onion:0.25 carrots:0.25 garlic beefbroth:0.5",[
 "Put the chuck roast, tomatoes, diced onion and carrot, garlic, broth, Italian herbs and salt in the slow cooker.",
 "Cook on low 8 hours or high 4 to 5, until the beef shreds easily. Shred it in the sauce.",
 "Cook the pasta and toss with the ragu.","Instant Pot: cook everything but the pasta on High pressure for 60 minutes, then natural release 15 minutes."],tags="sc ip",minutes=480)
pasta("American goulash","pasta:0.75 groundbeef cannedtom onion:0.25 pepper:0.25 beefbroth:2 cheese:0.25",[
 "Brown the beef with the diced onion and pepper until 160°F, about 8 minutes. Drain the fat.",
 "Add the tomatoes, broth, 2 cups of water, paprika, salt and the uncooked macaroni and bring to a simmer.",
 "Cover and cook, stirring often, until the pasta is tender, 12 to 15 minutes. Top with cheese."],cuisine="American")
pasta("Classic beef lasagna","pasta:0.5 groundbeef marinara ricotta:0.75 mozz parmesan:0.25 eggs:0.0625",[
 "Heat the oven to 375°F. Cook the lasagna noodles 2 minutes less than the package says.",
 "Brown the beef until 160°F and drain. Stir in the marinara. Mix the ricotta with the egg and parmesan.",
 "Layer sauce, noodles, ricotta and mozzarella in a 9x13 dish, 3 times, ending with sauce and mozzarella.",
 "Cover with foil and bake 25 minutes, uncover and bake 15 more, until bubbly. Rest 15 minutes before cutting."],tags="oven",minutes=75)
pasta("Turkey lasagna","pasta:0.5 groundturkey marinara ricotta:0.75 mozz spinach:0.25 eggs:0.0625",[
 "Heat the oven to 375°F. Cook the lasagna noodles 2 minutes less than the package says.",
 "Brown the turkey until 165°F and stir in the marinara. Mix the ricotta with the egg and chopped spinach.",
 "Layer sauce, noodles, ricotta and mozzarella in a 9x13 dish, 3 times, ending with sauce and mozzarella.",
 "Cover with foil and bake 25 minutes, uncover and bake 15 more, until bubbly. Rest 15 minutes before cutting."],tags="oven",minutes=75)
pasta("Skillet lasagna","pasta:0.5 groundbeef marinara ricotta:0.5 mozz:0.5",[
 "Brown the beef until 160°F, about 8 minutes. Drain the fat.","Add the marinara, 3 cups of water for each pound of pasta and the broken noodles. Cover and simmer, stirring often, until tender, about 15 minutes.",
 "Dot with spoonfuls of ricotta, sprinkle with mozzarella and cover until melted."])
pasta("Beef stuffed shells","pasta:0.5 groundbeef ricotta:0.75 mozz marinara spinach:0.25",[
 "Heat the oven to 375°F. Cook the jumbo shells 2 minutes less than the package says.",
 "Brown the beef until 160°F, drain, and mix with the ricotta, chopped spinach and half the mozzarella.",
 "Spread half the marinara in a baking dish, fill the shells and set them in, then top with the rest of the sauce and cheese.",
 "Cover and bake 25 minutes, then uncover and bake 10 more."],tags="oven",minutes=60)
pasta("Baked chicken penne","pasta rotisserie:0.6 marinara mozz parmesan:0.25",[
 "Heat the oven to 375°F. Cook the penne 2 minutes less than the package says.","Mix the pasta with the marinara, chopped chicken and half the mozzarella in a baking dish.",
 "Top with the rest of the mozzarella and the parmesan and bake until bubbly, about 20 minutes."],tags="oven",minutes=40)
pasta("Southern chicken spaghetti","pasta:0.75 rotisserie:0.6 creamchicken:0.75 rotel:0.75 cheese:1 chickenbroth:0.3",[
 "Heat the oven to 350°F. Cook the spaghetti 2 minutes less than the package says.",
 "Mix the soup, tomatoes with green chiles, broth and half the cheese, then the pasta and chopped chicken.",
 "Spread in a baking dish, top with the rest of the cheese and bake until bubbly, about 25 minutes."],cuisine="Southern",tags="oven",minutes=45)
pasta("Pizza pasta bake","pasta groundbeef marinara mozz pepper:0.5 mushrooms:0.25",[
 "Heat the oven to 375°F. Cook the pasta 2 minutes less than the package says.","Brown the beef with the sliced pepper and mushrooms until 160°F and drain.",
 "Mix with the marinara, the pasta and half the mozzarella in a baking dish, top with the rest and bake until bubbly, about 20 minutes."],tags="oven",minutes=45)
pasta("Buffalo chicken pasta","pasta rotisserie:0.6 buffalo:0.75 creamcheese ranch:0.25 cheese:0.5",[
 "Cook the pasta.","Melt the cream cheese with the buffalo sauce and ranch over low heat until smooth.",
 "Stir in the chopped chicken and half the cheese, toss with the pasta and top with the rest."],cuisine="American",keeps=3,freezes=False)
pasta("BBQ chicken pasta","pasta rotisserie:0.6 bbq:0.5 cheese:0.5 milk:0.25 corn:0.5",[
 "Cook the pasta, adding the corn for the last 2 minutes.","Warm the chopped chicken with the BBQ sauce and milk.",
 "Toss with the pasta and corn and stir in the cheese."],cuisine="Southern",freezes=False)
pasta("Philly cheesesteak pasta","pasta groundbeef pepper onion:0.5 mozz:0.5 milk:0.25 worcestershire:0.25",[
 "Cook the pasta.","Brown the beef with the sliced peppers and onion until 160°F, about 10 minutes, and drain the fat.",
 "Stir in the Worcestershire, milk and cheese until creamy, then toss with the pasta."],cuisine="American",freezes=False)
pasta("Swedish meatball noodles","eggnoodles meatballs:0.75 beefbroth:1 sourcream:0.5 worcestershire:0.25",[
 "Cook the egg noodles.","Simmer the frozen meatballs in the broth and Worcestershire, covered, until hot through (165°F), about 15 minutes.",
 "Turn off the heat and stir in the sour cream.","Toss with the noodles."],cuisine="American",keeps=3,freezes=False)
pasta("Meatball marinara bake","pasta meatballs:0.75 marinara mozz:0.75",[
 "Heat the oven to 375°F. Cook the pasta 2 minutes less than the package says.","Mix the pasta, frozen meatballs and marinara in a baking dish.",
 "Top with the mozzarella, cover and bake 25 minutes, then uncover and bake until bubbly and the meatballs are 165°F, about 10 more."],tags="oven",minutes=50)
pasta("Turkey meatball spaghetti","pasta groundturkey breadcrumbs:0.5 eggs:0.125 parmesan:0.25 marinara garlic",[
 "Heat the oven to 400°F. Mix the turkey with the breadcrumbs, egg, parmesan, garlic and Italian herbs and roll into 1 1/2-inch balls.",
 "Bake on a lined sheet pan until 165°F inside, 15 to 18 minutes.","Warm the meatballs in the marinara and cook the spaghetti.",
 "Toss the pasta with some sauce and top with the meatballs."],tags="oven",minutes=45)
pasta("Cajun turkey pasta","pasta groundturkey pepper:0.5 onion:0.25 rotel:0.5 milk:0.25",[
 "Cook the pasta.","Brown the turkey with the diced pepper and onion until 165°F, about 8 minutes, with Cajun seasoning or paprika.",
 "Stir in the tomatoes with green chiles and milk and simmer 3 minutes, then toss with the pasta."],cuisine="Southern",freezes=False)
pasta("Chicken pesto tortellini","tortellini chickenbreast:0.6 pesto:0.5 tomato:0.5",[
 "Cook the tortellini.","Cook the chicken in bites in oil in batches until 165°F, about 6 minutes.","Toss with the tortellini, pesto and chopped tomato."],freezes=False)
pasta("Beef tortellini bake","tortellini groundbeef:0.75 marinara mozz:0.5",[
 "Heat the oven to 375°F. Cook the tortellini 1 minute less than the package says.","Brown the beef until 160°F, drain, and stir in the marinara.",
 "Mix with the tortellini in a baking dish, top with the mozzarella and bake until bubbly, about 20 minutes."],tags="oven",minutes=40)
pasta("Chicken tortellini alfredo","tortellini rotisserie:0.6 alfredo spinach:0.5",[
 "Cook the tortellini.","Warm the alfredo sauce with the chopped chicken and spinach until the spinach wilts and it's hot (165°F).",
 "Toss with the tortellini."],keeps=3,freezes=False)
pasta("Creamy taco turkey pasta","pasta groundturkey taco:1 salsa:1 creamcheese:1 cheese:0.25",[
 "Cook the pasta.","Brown the turkey until 165°F, about 8 minutes, and add the taco seasoning with a splash of water.",
 "Stir in the salsa and cream cheese until creamy, then toss with the pasta and top with cheese."],cuisine="Mexican",keeps=3,freezes=False)
pasta("Tomato basil chicken pasta","pasta chickenbreast:0.6 tomato cannedtom:0.5 garlic parmesan:0.25",[
 "Cook the pasta.","Cook the chicken in bites in oil in batches until 165°F, about 6 minutes.",
 "Add the garlic, chopped fresh tomato, canned tomatoes and dried basil and simmer 8 minutes.","Toss with the pasta and top with parmesan."])
pasta("Lemon chicken orzo","orzo chickenbreast:0.6 lemon:0.5 spinach:0.5 parmesan:0.25 chickenbroth:0.75 garlic",[
 "Cook the chicken in bites in oil in batches until 165°F, about 6 minutes. Set aside.",
 "Toast the orzo in the pan 2 minutes with the garlic, then add the broth and water to cover and simmer, stirring, until tender, about 10 minutes.",
 "Stir in the spinach, lemon juice, parmesan and the chicken."],cuisine="Mediterranean",freezes=False)
pasta("Greek chicken orzo","orzo chickenbreast:0.6 lemon:0.5 tomato:0.5 cucumber:0.5 feta:0.5",[
 "Cook the orzo, drain and rinse with cold water.","Season the chicken with oregano, garlic and lemon and cook in bites in oil until 165°F, about 6 minutes.",
 "Toss the orzo with the chicken, the rest of the lemon juice and a little olive oil. Add the tomato, cucumber and feta when you eat it."],cuisine="Greek",freezes=False)
pasta("Taco beef orzo skillet","orzo groundbeef taco:1 rotel:0.75 corn:0.5 cheese:0.25 beefbroth:2",[
 "Brown the beef until 160°F, about 8 minutes, and drain the fat.","Add the orzo, taco seasoning, tomatoes with green chiles, broth and 2 cups of water. Simmer, stirring, until the orzo is tender, about 12 minutes.",
 "Stir in the corn and top with cheese."],cuisine="Mexican")
pasta("Turkey orzo with spinach","orzo groundturkey spinach:0.5 cannedtom:0.5 chickenbroth:0.75 parmesan:0.25",[
 "Brown the turkey until 165°F, about 8 minutes.","Add the orzo, tomatoes and broth and simmer, stirring, until tender, about 12 minutes.",
 "Stir in the spinach and top with parmesan."],cuisine="Italian")
pasta("Beef and broccoli lo mein","pasta groundbeef broccoli soy:1 brownsugar:0.5 garlic",[
 "Cook the spaghetti and drain.","Brown the beef with the garlic until 160°F, about 8 minutes, and drain.",
 "Add the broccoli and a splash of water, cover and cook 4 minutes.","Add the spaghetti, soy sauce and brown sugar and toss until hot."],cuisine="Asian")
pasta("Sesame chicken noodles","pasta chickenbreast:0.6 soy:1 sesameoil:0.5 honey:0.25 greenonion:0.25 sesameseeds:0.25",[
 "Cook the spaghetti, drain and rinse.","Cook the chicken in bites in oil in batches until 165°F, about 6 minutes.",
 "Whisk the soy sauce, sesame oil and honey and toss with the noodles and chicken.","Top with green onion and sesame seeds. Eat warm or cold."],cuisine="Asian",freezes=False)
pasta("Spicy peanut turkey noodles","noodles groundturkey pb:0.5 soy:0.5 sriracha:0.25 lime:0.25 cabbage:0.5",[
 "Soak or cook the rice noodles as the package says.","Brown the turkey until 165°F, about 8 minutes.",
 "Whisk the peanut butter, soy sauce, sriracha, lime juice and a little hot water into a sauce.","Toss the noodles, turkey and shredded cabbage with the sauce."],cuisine="Thai",freezes=False)
pasta("Chicken ramen stir-fry","ramen chickenbreast:0.6 stirfryveg:0.5 soy:0.75 eggs:0.25",[
 "Cook the ramen noodles 2 minutes and drain. Skip the seasoning packets.","Stir-fry the sliced chicken in oil in batches until 165°F, about 6 minutes.",
 "Add the frozen vegetables for 4 minutes, push aside and scramble the eggs until set.","Add the noodles and soy sauce and toss 1 minute."],cuisine="Asian",freezes=False)
pasta("Teriyaki chicken noodles","pasta chicken:0.75 teriyaki:1 stirfryveg:0.5",[
 "Cook the spaghetti and drain.","Cut the chicken thighs into bites and cook in oil in batches until 165°F, 8 to 10 minutes.",
 "Add the frozen vegetables for 4 minutes, then the teriyaki sauce.","Toss with the noodles."],cuisine="Japanese",freezes=False)
pasta("Thai red curry chicken noodles","noodles chicken:0.75 coconut:0.75 redcurry:0.5 pepper:0.5",[
 "Soak or cook the rice noodles as the package says. Many Thai curry pastes contain shrimp paste or fish sauce, so check the label if that matters to you.",
 "Cook the chicken in bites in oil until browned, then stir in the curry paste for 1 minute.",
 "Add the coconut milk and sliced pepper and simmer until the chicken is 165°F, about 8 minutes.","Toss with the noodles."],cuisine="Thai",freezes=False)
pasta("Yakisoba-style chicken noodles","pasta chickenbreast:0.6 cabbage:0.5 carrots:0.25 soy:0.75 ketchup:0.5 worcestershire:0.75",[
 "Cook the spaghetti and drain.","Stir-fry the sliced chicken in oil in batches until 165°F, about 6 minutes.",
 "Add the cabbage and carrots for 4 minutes.","Add the noodles, soy sauce, ketchup and Worcestershire and toss until coated."],cuisine="Japanese",freezes=False)
pasta("Chicken stroganoff","eggnoodles chickenbreast:0.6 mushrooms:0.5 onion:0.25 chickenbroth:0.5 sourcream:0.5",[
 "Cook the egg noodles.","Cook the chicken in bites in oil in batches until 165°F, about 6 minutes. Set aside.",
 "Cook the mushrooms and onion 6 minutes, add the broth and simmer 5 minutes.","Off the heat, stir in the sour cream and chicken and toss with the noodles."],cuisine="American",keeps=3,freezes=False)
pasta("Turkey stroganoff","eggnoodles groundturkey mushrooms:0.5 onion:0.25 chickenbroth:0.5 sourcream:0.5",[
 "Cook the egg noodles.","Brown the turkey with the mushrooms and onion until 165°F, about 8 minutes.",
 "Add the broth and simmer 5 minutes.","Off the heat, stir in the sour cream and toss with the noodles."],cuisine="American",keeps=3,freezes=False)
pasta("Pesto turkey pasta","pasta groundturkey pesto:0.6 spinach:0.5 parmesan:0.25",[
 "Cook the pasta.","Brown the turkey until 165°F, about 8 minutes.","Stir in the spinach until wilted, then the pesto.","Toss with the pasta and top with parmesan."],freezes=False)
pasta("Ranch chicken pasta","pasta rotisserie:0.6 ranchmix:1 creamcheese:1 milk:0.25 broccoli:0.5",[
 "Cook the pasta, adding the broccoli for the last 3 minutes.","Melt the cream cheese with the milk and ranch seasoning over low heat until smooth.",
 "Stir in the chopped chicken until hot (165°F) and toss with the pasta."],cuisine="American",keeps=3,freezes=False)
pasta("Enchilada chicken pasta","pasta rotisserie:0.6 enchsauce:1.5 cheese:0.5 blackbeans:0.5 corn:0.5",[
 "Cook the pasta.","Warm the chopped chicken, beans and corn in the enchilada sauce until hot (165°F).",
 "Toss with the pasta and stir in the cheese."],cuisine="Mexican")
pasta("Salsa verde chicken pasta","pasta rotisserie:0.6 salsaverde:1 creamcheese:1 corn:0.5",[
 "Cook the pasta.","Melt the cream cheese with the salsa verde over low heat until smooth.",
 "Stir in the chopped chicken and corn until hot (165°F) and toss with the pasta."],cuisine="Mexican",keeps=3,freezes=False)

# ---------- Desserts ----------
def dessert(name, ings, steps, minutes=20, tags="", keeps=4, freezes=False):
    add([None, name, "dessert", minutes, tags, ings, steps, keeps, freezes])
dessert("No-bake cheesecake cups","creamcheese:2 sugar:0.5 graham:0.5 berries:0.33 butter:0.375",[
 "Crush the graham crackers, mix with the melted butter and press a spoonful into each cup.",
 "Beat the cream cheese with the sugar and a splash of milk or lemon juice until smooth, and spoon it over.",
 "Top with thawed berries and chill at least 2 hours."],15)
dessert("Banana pudding cups","pudding milk:0.5 banana:0.4 wafers:0.4",[
 "Whisk the pudding mix with the cold milk as the box says, about 2 minutes.","Layer wafers, sliced banana and pudding in cups.",
 "Chill at least 1 hour so the wafers soften."],15)
dessert("Chocolate chip cookies","flour:2.25 butter:1 sugar:0.375 brownsugar:0.75 eggs:0.0625 chips:1",[
 "Heat the oven to 350°F and line 2 baking sheets.","Beat the soft butter with both sugars, then the egg and a splash of vanilla if you have it.",
 "Stir in the flour, 1/2 teaspoon baking soda and a pinch of salt, then the chocolate chips.",
 "Scoop onto the sheets and bake until golden at the edges, 10 to 12 minutes."],30,"oven",5,True)
dessert("Oatmeal raisin cookies","oats:0.43 flour:1.5 butter:0.875 brownsugar:0.75 sugar:0.25 eggs:0.0625 raisins:0.33",[
 "Heat the oven to 350°F and line 2 baking sheets.","Beat the soft butter with both sugars, then the egg.",
 "Stir in the flour, oats, 1/2 teaspoon baking soda, cinnamon and a pinch of salt, then the raisins.",
 "Scoop onto the sheets and bake until golden, 11 to 13 minutes."],30,"oven",5,True)
dessert("Snickerdoodles","flour:2.75 butter:1 sugar:0.8 eggs:0.0625",[
 "Heat the oven to 375°F and line 2 baking sheets.","Beat the soft butter with most of the sugar, then the egg.",
 "Stir in the flour, 1 teaspoon cream of tartar or baking powder, 1/2 teaspoon baking soda and a pinch of salt.",
 "Roll into balls, roll in the rest of the sugar mixed with cinnamon, and bake until set, 9 to 11 minutes."],30,"oven",5,True)
dessert("Blondies","flour:2 butter:1 brownsugar:2 eggs:0.0625 chips:0.5",[
 "Heat the oven to 350°F and grease an 8x8 pan.","Stir the melted butter with the brown sugar, then the egg and a splash of vanilla.",
 "Stir in the flour, a pinch of salt and the chocolate chips and spread in the pan.","Bake until golden and just set, 25 to 30 minutes. Cool before cutting."],40,"oven",4,True)
dessert("Cherry dump cake","cakemix:2 cherryfill:1.5 butter:1.5",[
 "Heat the oven to 350°F.","Spread the cherry pie filling in a 9x13 dish and sprinkle the dry cake mix evenly over it.",
 "Drizzle with the melted butter and bake until golden and bubbly, 40 to 45 minutes."],50,"oven",4,True)
dessert("Peach cobbler dump cake","cakemix:2 peaches:1.5 butter:1.5",[
 "Heat the oven to 350°F.","Pour the peaches with their juice into a 9x13 dish and sprinkle the dry cake mix and cinnamon over them.",
 "Drizzle with the melted butter and bake until golden, 40 to 45 minutes."],50,"oven",4,True)
dessert("Apple dump cake","cakemix:2 applefill:1.5 butter:1.5",[
 "Heat the oven to 350°F.","Spread the apple pie filling in a 9x13 dish and sprinkle the dry cake mix and cinnamon over it.",
 "Drizzle with the melted butter and bake until golden and bubbly, 40 to 45 minutes."],50,"oven",4,True)
dessert("No-bake chocolate oat cookies","sugar:2 butter:1 milk:0.0625 cocoa:0.5 pb:0.55 oats:0.87",[
 "Bring the sugar, butter, milk and cocoa to a rolling boil and boil 1 minute.","Take it off the heat and stir in the peanut butter, then the oats.",
 "Drop spoonfuls onto wax paper and let them set, about 30 minutes."],15,"",5,True)
dessert("Kettle corn","popcorn:1 sugar:0.5 oil:1.3",[
 "Pop it in 2 batches. Heat half the oil in a large pot with 3 kernels over medium-high heat until they pop.","Add half the kernels and half the sugar, cover and shake the pot constantly as it pops.",
 "When popping slows to 2 seconds apart, pour onto a sheet pan and salt lightly. Repeat with the rest and let it cool."],15,"",5)
dessert("Chocolate-dipped bananas","banana:0.5 chips:1",[
 "Cut the bananas in half and push a stick or fork into each piece. Freeze 30 minutes.",
 "Melt the chocolate chips in the microwave in 30-second bursts, stirring.","Dip the bananas, set on wax paper and freeze until firm."],45,"",7,True)
dessert("Frozen yogurt berry bark","yogurt:0.75 berries:0.5 honey:0.5",[
 "Stir the honey into the yogurt and spread it on a lined sheet pan.","Scatter the berries over it and freeze until firm, about 3 hours.",
 "Break into pieces and keep in the freezer."],10,"",7,True)
dessert("Banana bread","flour:3 banana:0.375 sugar:0.75 eggs:0.0625 butter:0.75",[
 "Heat the oven to 350°F and grease a loaf pan.","Mash the bananas, then stir in the melted butter, sugar, egg and a splash of vanilla.",
 "Stir in the flour, 1 teaspoon baking soda and a pinch of salt.","Bake until a toothpick comes out clean, 55 to 65 minutes. Cool before slicing."],75,"oven",4,True)
dessert("Lemon bars","flour:2.25 butter:1 sugar:1.25 eggs:0.1875 lemon:1.125",[
 "Heat the oven to 350°F. Mix the flour with the soft butter and a quarter of the sugar and press into an 8x8 pan. Bake 18 minutes.",
 "Whisk the eggs with the rest of the sugar, the lemon juice and zest and 2 tablespoons of flour.",
 "Pour over the hot crust and bake until set, 20 to 22 minutes. Chill, then cut."],60,"oven",4)
dessert("S'mores bars","graham:0.75 butter:0.75 chips:1 marshmallows:1.2 sugar:0.25",[
 "Heat the oven to 350°F. Mix the crushed graham crackers with the melted butter and sugar and press into an 8x8 pan.",
 "Bake 8 minutes, then sprinkle with the chocolate chips and marshmallows.","Bake until the marshmallows puff and turn golden, 5 to 7 minutes. Cool before cutting."],25,"oven",4)
dessert("Jello poke cake","cakemix:2 gelatin:0.5 eggs:0.1875 oil:1.47",[
 "Bake the cake in a 9x13 pan as the box says and let it cool 15 minutes.","Poke holes all over with a fork.",
 "Stir the gelatin mix into 1 cup of boiling water until dissolved, add 1/2 cup cold water and pour over the cake.","Chill at least 3 hours."],50,"oven",4)
dessert("Brownie pudding cups","browniemix:2 eggs:0.125 oil:1.47 pudding:0.5 milk:0.25",[
 "Bake the brownies as the box says and let them cool, then cut into small cubes.",
 "Whisk the pudding mix with the cold milk as the box says.","Layer the brownie cubes and pudding in cups and chill."],45,"oven",4)
dessert("Blueberry muffins","muffinmix:1.5 eggs:0.0625 milk:0.0625 oil:0.37 berries:0.25",[
 "Heat the oven as the box says and line a muffin tin.","Stir the mix with the eggs, milk and oil or water as the box says, then fold in the berries.",
 "Bake as the box says, until a toothpick comes out clean."],30,"oven",4,True)
dessert("Cinnamon roll bites","cinnrolls:1",[
 "Heat the oven as the can says and grease a baking dish.","Cut each roll into quarters and toss them into the dish.",
 "Bake until golden, 15 to 18 minutes, then drizzle with the icing from the can."],25,"oven",3)
dessert("Berry shortcake cups","cakemix:2 eggs:0.1875 oil:1.47 berries:0.5 heavycream:1 sugar:0.25",[
 "Bake the cake in a 9x13 pan as the box says and let it cool, then cut into cubes.",
 "Thaw the berries with the sugar. Whip the cream until soft peaks form.","Layer cake, berries and cream in cups and chill."],50,"oven",3)

# ---------- Distinct dishes that replace near-duplicates, plus the last additions ----------
add([None,"Ginger scallion chicken bowls","bowl",25,"Asian","chicken:0.75 greenonion:0.75 garlic soy:0.75 sesameoil:0.25 rice broccoli",[
 "Cook the rice.","Cut the chicken thighs into bites and cook them in oil over medium-high heat in batches until 165°F, 8 to 10 minutes.",
 "Add the broccoli and a splash of water, cover and cook until crisp-tender, about 4 minutes.",
 "Stir together the sliced green onions, garlic, 1 teaspoon of ground ginger, the soy sauce and sesame oil, toss with the chicken and spoon over the rice."],4,True])
add([None,"Air fryer karaage-style chicken bowls","bowl",40,"Japanese af","chicken:0.75 soy:0.75 garlic flour:1 rice cabbage:0.5 lemon:0.25",[
 "Cut the chicken thighs into 2-inch pieces and toss with the soy sauce, garlic and 1 teaspoon of ground ginger. Let sit 15 minutes.","Cook the rice.",
 "Toss the chicken in the flour, shake off the extra, and spray or brush with oil.",
 "Air fry at 400°F in a single layer, in batches, until crisp and 165°F inside, 12 to 15 minutes, shaking halfway. Or bake on a rack at 425°F, about 20 minutes.",
 "Serve over the rice with shredded cabbage and lemon wedges."],4,True])
for prot, temp, drain in [("groundbeef","160°F"," Drain the fat."),("groundturkey","165°F","")]:
    label = "beef" if prot == "groundbeef" else "turkey"
    add([None,f"Larb-style {label} bowls","bowl",20,"Thai",f"{prot} lime onion:0.25 cilantro:0.25 jalapeno:0.25 soy:0.5 rice cucumber:0.5",[
     "Cook the rice.",f"Brown the {label} in a large pan, breaking it up, until {temp}, about 8 minutes.{drain}",
     "Off the heat, stir in the lime juice, soy sauce, thin-sliced onion, sliced jalapeño, chopped cilantro and a pinch of chili flakes.",
     "Spoon over the rice. Add sliced cucumber when you eat it."],4,False])
    add([None,f"{label.capitalize()} fried rice","bowl",30,"Asian",f"{prot} rice eggs:0.25 peas:0.5 carrots:0.25 soy:0.75 greenonion:0.25 garlic",[
     "Cook the rice a day ahead if you can and chill it. Cold rice fries best.",
     f"Brown the {label} with the garlic in a large pan until {temp}, about 8 minutes.{drain} Set aside.",
     "Scramble the eggs in a little oil until just set and set aside.",
     "Stir-fry the diced carrots and peas in oil 3 minutes, then add the rice and cook until hot and a little crisp, about 5 minutes.",
     f"Stir in the {label}, eggs and soy sauce and top with green onion."],4,True])
add([None,"Coconut lime chicken bowls","bowl",30,"Thai","chicken:0.75 coconut:0.75 lime:0.5 garlic pepper:0.5 cilantro:0.25 rice",[
 "Cook the rice.","Cut the chicken thighs into bites and brown them in oil over medium-high heat in batches, about 6 minutes.",
 "Add the sliced peppers and garlic for 3 minutes, then the coconut milk and lime juice, and simmer until the chicken is 165°F and the sauce thickens a little, about 8 minutes.",
 "Stir in the chopped cilantro and spoon over the rice."],4,True])
for name, prot, cook in [
  ("Pollo asado-style bowls","chicken:0.75","Cook the chicken thighs in a hot oiled pan, 5 to 6 minutes per side, until charred and 165°F. Rest 5 minutes and chop."),
  ("Carne asada-style bowls","sirloin","Sear the steak in a very hot oiled pan, 3 to 5 minutes per side, until 145°F. Rest 5 minutes, then slice thin against the grain.")]:
    meat = "chicken thighs" if "chicken" in prot else "steak"
    add([None,name,"bowl",45,"Mexican",f"{prot} orangejuice:0.25 lime:0.5 garlic rice pintos:0.5 onion:0.25 cilantro:0.25 salsa:0.25",[
     f"Mix the orange juice, lime juice, garlic, chili powder, cumin, oregano and salt, and coat the {meat}. Let it sit 30 minutes, or overnight in the fridge.",
     "Cook the rice.",cook,"Warm the beans.",
     f"Top the rice with the {'chicken' if 'chicken' in prot else 'steak'} and beans. Add chopped onion, cilantro and salsa when you eat it."],4,True])
add([None,"Chicken mole-style bowls","bowl",40,"Mexican","chicken:0.75 cannedtom:0.5 cocoa:0.25 pb:0.25 onion:0.25 garlic chickenbroth:0.25 rice",[
 "Cook the rice.","Cook the diced onion and garlic in oil for 5 minutes, then stir in 2 tablespoons of chili powder, 1 teaspoon of cumin and 1/2 teaspoon of cinnamon for 1 minute.",
 "Add the tomatoes, broth, cocoa and peanut butter and simmer 5 minutes. Blend it smooth if you like.",
 "Add the chicken thighs in bites, cover and simmer until 165°F, about 15 minutes.","Spoon over the rice."],4,True])
add([None,"Beef calabacitas bowls","bowl",30,"Mexican","groundbeef zucchini corn:0.5 rotel:0.5 onion:0.25 cheese:0.25 rice",[
 "Cook the rice.","Brown the beef with the diced onion until 160°F, about 8 minutes. Drain the fat and season with cumin, chili powder and salt.",
 "Add the diced zucchini, corn and tomatoes with green chiles and cook until the zucchini is tender, about 8 minutes.",
 "Top with the cheese, cover until melted, and spoon over the rice."],4,True])
add([None,"Taco salad bowls","bowl",20,"Mexican lc","groundbeef taco:1 lettuce:0.5 tomato:0.5 cheese:0.5 salsa:0.25 sourcream:0.25",[
 "Brown the beef until 160°F, about 8 minutes. Drain the fat and add the taco seasoning and water as the packet says.",
 "Pack the beef on its own.","Add chopped lettuce, tomato, cheese, salsa and sour cream when you eat it."],4,True])
add([None,"Arroz con pollo","bowl",50,"Mexican","chicken:0.75 rice onion:0.25 pepper:0.5 garlic cannedtom:0.5 peas:0.5 chickenbroth:0.75",[
 "Season the chicken thighs with cumin, paprika, oregano and salt and brown them in oil in a large pot, 4 minutes per side. Set aside.",
 "Cook the diced onion and pepper 5 minutes, then the garlic and rice for 2 minutes.",
 "Add the tomatoes and broth plus enough water to make 1 3/4 cups of liquid for each cup of rice. Lay the chicken on top, cover and simmer on low until the rice is tender and the chicken is 165°F, about 25 minutes.",
 "Scatter the peas on top, cover 5 minutes, then fluff."],4,True])
add([None,"Italian sausage-style turkey, peppers and rice","bowl",30,"Italian","groundturkey pepper onion:0.5 marinara:0.25 garlic rice parmesan:0.25",[
 "Cook the rice.","Brown the turkey with the garlic, 1 teaspoon of fennel seed or Italian seasoning, a pinch of chili flakes and salt until 165°F, about 8 minutes.",
 "Add the sliced peppers and onions and cook until soft, 8 to 10 minutes.","Stir in the marinara, spoon over the rice and top with parmesan."],4,True])
add([None,"Pesto chicken quinoa bowls","bowl",30,"Italian","chickenbreast:0.6 quinoa pesto:0.5 tomato:0.5 mozz:0.25 spinach:0.5",[
 "Rinse the quinoa and cook it as the package says, about 15 minutes.","Cut the chicken into bites and cook in oil over medium-high heat in batches until 165°F, about 6 minutes.",
 "Toss the chicken and quinoa with the pesto and stir in the spinach until it wilts.","Add chopped tomato and mozzarella when you eat it."],4,False])
add([None,"Moroccan-spiced chicken and chickpea bowls","bowl",40,"Mediterranean","chicken:0.75 chickpeas:0.5 carrots:0.5 onion:0.25 raisins:0.25 cannedtom:0.5 garlic rice",[
 "Cook the rice.","Cook the diced onion and sliced carrots in oil 6 minutes. Add the garlic, 2 teaspoons of cumin, 1 teaspoon of paprika and 1/2 teaspoon of cinnamon for 1 minute.",
 "Add the chicken thighs in bites, the tomatoes, drained chickpeas, raisins and 1/2 cup of water. Cover and simmer until the chicken is 165°F and the carrots are tender, about 20 minutes.",
 "Spoon over the rice."],4,True])
add([None,"Spiced beef and rice (hashweh-style)","bowl",35,"Mediterranean","groundbeef rice onion:0.25 chickenbroth:0.75 yogurt:0.25 cucumber:0.5",[
 "Brown the beef with the diced onion in a large pot until 160°F, about 8 minutes. Drain the fat.",
 "Stir in 1 teaspoon each of cinnamon, allspice or cumin, and black pepper, then the rice, for 2 minutes.",
 "Add the broth and enough water to make 2 cups of liquid for each cup of rice. Cover and simmer on low until tender, about 20 minutes.",
 "Serve with the yogurt and chopped cucumber."],4,True])
add([None,"Chicken sweet potato hash bowls","bowl",35,"American oven","chicken:0.75 sweetpot:0.75 pepper:0.5 onion:0.25 garlic",[
 "Heat the oven to 425°F. Cube the sweet potatoes, toss with oil, smoked paprika and salt, and roast until tender, about 25 minutes.",
 "Cut the chicken thighs into bites and cook them in oil over medium-high heat in batches until 165°F, 8 to 10 minutes.",
 "Add the diced pepper, onion and garlic and cook 5 minutes.","Toss everything together."],4,True])
add([None,"Cheesy ranch chicken and broccoli","bowl",20,"American lc","chickenbreast:0.6 broccoli ranchmix:1 cheese:0.5",[
 "Cut the chicken into bites and cook in oil over medium-high heat in batches until 165°F, about 6 minutes.",
 "Add the broccoli and a splash of water, cover and cook until tender, about 5 minutes.","Sprinkle with the ranch seasoning and cheese and cover until melted."],4,True])
add([None,"Turkey lettuce wrap bowls","bowl",25,"Asian","groundturkey mushrooms:0.5 hoisin:0.75 soy:0.25 garlic greenonion:0.25 rice lettuce:0.25",[
 "Cook the rice.","Brown the turkey with the garlic until 165°F, about 8 minutes.",
 "Add the finely chopped mushrooms and cook 4 minutes, then stir in the hoisin and soy sauce.",
 "Spoon over the rice and top with green onion. Wrap bites in lettuce leaves when you eat it."],4,True])
add([None,"Chicken adobo bowls","bowl",50,"Asian ip","chicken:0.75 soy:1 vinegar:1 garlic:2 brownsugar:0.25 rice greenbeans",[
 "Put the chicken thighs, soy sauce, vinegar, smashed garlic, brown sugar, 2 bay leaves if you have them, 1 teaspoon of black pepper and 1/2 cup of water in a large pot.",
 "Bring to a boil, then cover and simmer until the chicken is tender and 165°F, about 30 minutes.",
 "Uncover and simmer 10 minutes more to thicken the sauce. Cook the rice and steam the green beans meanwhile.",
 "Chop the chicken and serve over the rice with the sauce.",
 "Instant Pot: cook everything from step 1 on High pressure for 10 minutes, natural release 10 minutes, check it's 165°F, then use Sauté to thicken the sauce."],5,True])
add([None,"Pot roast and potato bowls","bowl",480,"American sc ip","chuck:0.75 potatoes carrots:0.5 onion:0.5 beefbroth garlic",[
 "Season the chuck roast with salt and pepper and brown it on all sides in oil, about 8 minutes.",
 "Put the potatoes and carrots in chunks and the sliced onions in the slow cooker, set the roast on top, and add the garlic, broth and 1 tablespoon of Worcestershire if you have it.",
 "Cook on low 8 to 9 hours or high 5 hours, until the beef shreds easily.","Shred the beef and pack it with the vegetables and some of the juices.",
 "Instant Pot: brown the roast on Sauté, add the broth and onions and cook on High pressure for 60 minutes with a 15-minute natural release. Add the potatoes and carrots and cook on High pressure 5 minutes more, then quick release."],4,True])
add([None,"Red beans and rice with turkey","bowl",40,"Southern","groundturkey kidney:0.75 onion:0.25 pepper:0.5 celery:0.25 garlic chickenbroth:0.25 rice",[
 "Cook the rice.","Brown the turkey with the diced onion, pepper and celery until 165°F, about 8 minutes. Add the garlic, Cajun seasoning or paprika, thyme and a pinch of cayenne.",
 "Add the kidney beans with their liquid and the broth and simmer 20 minutes, mashing some of the beans to thicken it.","Spoon over the rice."],4,True])
add([None,"Loco moco bowls","bowl",35,"American","groundbeef rice eggs:0.5 beefbroth onion:0.25 flour:0.25 soy:0.25 worcestershire:0.25",[
 "Cook the rice.","Shape the beef into 8 patties and cook in a hot pan, 4 minutes per side, until 160°F. Set aside.",
 "Cook the sliced onion in the drippings 5 minutes, stir in the flour for 1 minute, then whisk in the broth, soy sauce and Worcestershire and simmer until thick, about 5 minutes.",
 "Pack the rice, patties and gravy. Fry an egg to put on top when you eat it."],4,True])
add([None,"Loaded potato chicken bowls","bowl",40,"American oven","potatoes chickenbreast:0.6 broccoli:0.5 cheese:0.5 sourcream:0.25 greenonion:0.25",[
 "Heat the oven to 425°F. Dice the potatoes, toss with oil and salt, and roast until golden, about 30 minutes.",
 "Cut the chicken into bites, season with garlic powder and paprika, and cook in oil in batches until 165°F, about 6 minutes.","Steam the broccoli.",
 "Top the potatoes with the chicken, broccoli and cheese. Add sour cream and green onion when you eat it."],4,False])
add([None,"Garlic butter steak bites and potatoes","bowl",40,"American oven","sirloin potatoes butter:0.5 garlic:1.5 greenbeans",[
 "Heat the oven to 425°F. Dice the potatoes, toss with oil and salt, and roast until golden, about 30 minutes.",
 "Cut the steak into 1-inch cubes, pat dry and season with salt and pepper.","Sear in a very hot oiled pan in batches until browned and 145°F, 3 to 4 minutes per batch.",
 "Lower the heat, add the butter and minced garlic for 1 minute, and toss the steak and potatoes in it.","Steam the green beans and pack everything together."],4,True])

pasta("Chicken broccoli mac and cheese","pasta:0.75 rotisserie:0.6 broccoli:0.5 butter:0.5 flour:0.5 milk:0.5 cheese:1.25",[
 "Cook the pasta, adding the broccoli for the last 3 minutes, and drain.",
 "Melt the butter, whisk in the flour for 1 minute, then slowly whisk in the milk and simmer, stirring, until thick, about 5 minutes.",
 "Off the heat, stir in the cheese until smooth and season with salt and pepper.","Stir in the pasta, broccoli and chopped chicken until hot (165°F)."],cuisine="American",keeps=3,freezes=False)
pasta("Chicken fajita pasta","pasta chickenbreast:0.6 pepper onion:0.25 taco:1 creamcheese:1 milk:0.125 cheese:0.25",[
 "Cook the pasta.","Cut the chicken into strips and cook in oil in batches until 165°F, about 6 minutes. Set aside.",
 "Cook the sliced peppers and onion until soft, 6 to 8 minutes, then stir in the taco seasoning, cream cheese and milk until creamy.",
 "Toss with the pasta and chicken and top with cheese."],cuisine="Mexican",keeps=3,freezes=False)
pasta("Lemon ricotta chicken pasta","pasta chickenbreast:0.6 ricotta:0.75 lemon:0.5 peas:0.5 parmesan:0.25 garlic",[
 "Cook the pasta, adding the peas for the last 2 minutes. Save 1 cup of the water.",
 "Cut the chicken into bites and cook in oil in batches until 165°F, about 6 minutes, adding the garlic at the end.",
 "Mix the ricotta with the lemon zest and juice, parmesan, salt and pepper.","Toss the hot pasta with the ricotta mixture, chicken and enough pasta water to make it creamy."],keeps=3,freezes=False)
pasta("Cincinnati-style chili spaghetti","pasta groundbeef cannedtom:0.75 onion:0.25 cocoa:0.25 kidney:0.5 cheese:0.5",[
 "Brown the beef with the diced onion until 160°F, about 8 minutes. Drain the fat.",
 "Stir in 2 tablespoons of chili powder, 1 teaspoon each of cinnamon and cumin, the cocoa, the tomatoes and 1 cup of water. Simmer 20 minutes.",
 "Add the drained kidney beans for the last 5 minutes.","Cook the spaghetti and serve the chili over it, topped with cheese."],cuisine="American",minutes=40)
pasta("Pastitsio-style beef bake","pasta:0.75 groundbeef cannedtom:0.5 onion:0.25 butter:0.5 flour:0.5 milk:0.5 parmesan:0.5 eggs:0.125",[
 "Heat the oven to 375°F. Cook the pasta 2 minutes less than the package says and drain.",
 "Brown the beef with the diced onion until 160°F, drain, and simmer with the tomatoes, 1 teaspoon of cinnamon and salt for 10 minutes.",
 "Melt the butter, whisk in the flour for 1 minute, then slowly whisk in the milk and simmer until thick. Off the heat, whisk in half the parmesan, then the beaten eggs.",
 "Layer half the pasta, all the meat and the rest of the pasta in a 9x13 dish, pour the sauce over and sprinkle with the rest of the parmesan.",
 "Bake until golden and set, about 40 minutes. Rest 15 minutes before cutting."],cuisine="Greek",tags="oven",minutes=80)
pasta("Gochujang beef noodles","pasta groundbeef gochujang:0.5 soy:0.5 honey:0.5 sesameoil:0.25 greenonion:0.25 cucumber:0.5",[
 "Cook the spaghetti and drain, saving 1/2 cup of the water.","Brown the beef until 160°F, about 8 minutes, and drain the fat.",
 "Stir in the gochujang, soy sauce, honey and sesame oil, then toss with the noodles, adding pasta water to loosen.",
 "Top with green onion. Add sliced cucumber when you eat it."],cuisine="Korean",minutes=25)
pasta("Chicken pasta primavera","pasta chickenbreast:0.6 zucchini pepper:0.5 tomato:0.5 garlic parmesan:0.5 butter:0.25",[
 "Cook the pasta. Save 1 cup of the water.","Cut the chicken into bites and cook in oil in batches until 165°F, about 6 minutes. Set aside.",
 "Cook the sliced zucchini and peppers in a little oil until crisp-tender, 5 minutes, then the garlic and chopped tomato for 2 minutes.",
 "Toss everything with the butter, parmesan and enough pasta water to coat."],freezes=False)
pasta("Singapore-style chicken noodles","noodles chickenbreast:0.6 curry:0.25 pepper:0.5 cabbage:0.5 soy:0.75 eggs:0.25 garlic",[
 "Soak or cook the rice noodles as the package says and drain.","Stir-fry the sliced chicken in oil in batches until 165°F, about 6 minutes. Set aside.",
 "Scramble the eggs until just set and set aside.",
 "Stir-fry the sliced pepper, cabbage and garlic 3 minutes, add the curry powder for 30 seconds, then the noodles, chicken, eggs and soy sauce, and toss until hot."],cuisine="Asian",freezes=False)
pasta("Spicy beef ramen stir-fry","ramen groundbeef cabbage:0.5 sriracha:0.25 soy:0.75 eggs:0.25 greenonion:0.25",[
 "Cook the ramen noodles 2 minutes and drain. Skip the seasoning packets.","Brown the beef until 160°F, about 7 minutes, and drain.",
 "Add the shredded cabbage for 3 minutes, push it aside and scramble the eggs until set.",
 "Add the noodles, soy sauce and sriracha and toss 1 minute. Top with green onion."],cuisine="Asian",minutes=20,freezes=False)
pasta("Turkey taco stuffed shells","pasta:0.5 groundturkey taco:1 refried:0.5 salsa cheese",[
 "Heat the oven to 375°F. Cook the jumbo shells 2 minutes less than the package says.",
 "Brown the turkey until 165°F, about 8 minutes, then stir in the taco seasoning, water as the packet says, and the refried beans.",
 "Spread half the salsa in a 9x13 dish, fill the shells with the turkey mixture and set them in.",
 "Top with the rest of the salsa and the cheese, cover and bake 20 minutes, then uncover and bake 10 more."],cuisine="Mexican",tags="oven",minutes=55)
pasta("Chicken pad see ew-style noodles","noodles chickenbreast:0.6 broccoli soy:1 brownsugar:0.5 eggs:0.25 garlic",[
 "Soak or cook the wide rice noodles as the package says and drain.","Stir-fry the sliced chicken in oil in batches until 165°F, about 6 minutes. Set aside.",
 "Stir-fry the broccoli and garlic 4 minutes, push them aside and scramble the eggs until set.",
 "Add the noodles, chicken, soy sauce and brown sugar and toss over high heat until the noodles pick up a little char, 2 to 3 minutes."],cuisine="Thai",freezes=False)
pasta("Gnocchi with turkey and spinach","gnocchi groundturkey spinach:0.5 marinara:0.5 heavycream:0.5 parmesan:0.25 garlic",[
 "Boil the gnocchi until they float, 2 to 3 minutes, and drain.","Brown the turkey with the garlic until 165°F, about 8 minutes.",
 "Stir in the marinara and cream and simmer 3 minutes, then the spinach until wilted.","Fold in the gnocchi and top with parmesan."],keeps=3,freezes=False,minutes=25)
pasta("Ravioli bake with beef","ravioli:0.625 groundbeef:0.75 marinara:0.5 mozz:0.75",[
 "Heat the oven to 375°F.","Brown the beef until 160°F, about 8 minutes, drain, and stir in the marinara.",
 "Layer the frozen ravioli, meat sauce and mozzarella in a 9x13 dish, 2 times, ending with sauce and cheese.",
 "Cover with foil and bake 30 minutes, then uncover and bake 10 to 15 more, until bubbly and the ravioli are tender."],tags="oven",minutes=55)

dessert("Chocolate wacky cake","flour:3 sugar:1 cocoa:0.5 oil:1 vinegar:0.125",[
 "Heat the oven to 350°F and grease an 8x8 pan. This cake needs no eggs, milk or butter.",
 "Whisk the flour, sugar, cocoa, 1 teaspoon of baking soda and 1/2 teaspoon of salt.",
 "Stir in the oil, vinegar, 1 teaspoon of vanilla if you have it, and 1 cup of water until smooth.",
 "Bake until a toothpick comes out clean, 30 to 35 minutes."],45,"oven",4,True)
dessert("Monkey bread","biscuits sugar:0.5 brownsugar:1.5 butter:1",[
 "Heat the oven to 350°F and grease a Bundt or 9x13 pan.","Cut each biscuit into quarters and shake them in a bag with the sugar and 2 teaspoons of cinnamon.",
 "Layer the pieces in the pan. Melt the butter with the brown sugar and pour it over.",
 "Bake until golden and cooked through, 30 to 35 minutes. Cool 10 minutes, then turn it out."],45,"oven",3,True)
dessert("Ambrosia fruit salad","fruitcocktail:1 pineapple:0.5 marshmallows:0.6 yogurt:0.25",[
 "Drain the fruit cocktail and pineapple well.","Cut the marshmallows into small pieces with oiled scissors.",
 "Fold everything with the yogurt and chill at least 1 hour."],15,"",3)
dessert("Chocolate pudding pie","graham:0.75 butter:0.75 sugar:0.25 pudding:1 milk:0.375",[
 "Mix the crushed graham crackers with the melted butter and sugar and press into a pie dish. Chill 15 minutes, or bake 8 minutes at 350°F for a firmer crust.",
 "Whisk the pudding mix with the cold milk for 2 minutes, until it starts to thicken.",
 "Pour into the crust and chill at least 3 hours. Top with whipped cream if you have it."],20,"",3)
