# One-time helper: writes recipes.json for the bowls-and-pasta meal prep version.
# After this, edit recipes.json directly.
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import more_recipes

# id: [name, package price, servings per package, flags, extra pantry words, [amount per package, unit]]
ING = {
  "eggs":["Eggs (dozen)",3.00,6,"e","egg",[12,"eggs"]],
  "milk":["Milk (gallon)",3.50,16,"d","",[16,"cups"]],
  "yogurt":["Greek yogurt (32 oz)",4.50,6,"d","",[4,"cups"]],
  "cheese":["Shredded cheese (8 oz)",2.50,8,"d","cheddar",[2,"cups"]],
  "mozz":["Mozzarella (8 oz)",3.00,6,"d","",[2,"cups"]],
  "parmesan":["Parmesan",3.50,12,"d","parm",[2,"cups"]],
  "feta":["Feta",3.50,6,"d","",[1.5,"cups"]],
  "butter":["Butter",4.00,32,"d","",[32,"tbsp"]],
  "sourcream":["Sour cream",2.00,8,"d","",[2,"cups"]],
  "ricotta":["Ricotta",3.50,6,"d","",[1.75,"cups"]],
  "mayo":["Mayonnaise",3.50,16,"e","mayo",[3.5,"cups"]],
  "ranch":["Ranch dressing",2.50,8,"de","",[2,"cups"]],
  "pasta":["Pasta (1 lb)",1.25,4,"g","spaghetti,penne,macaroni",[16,"oz"]],
  "eggnoodles":["Egg noodles",2.00,4,"ge","",[12,"oz"]],
  "tortellini":["Cheese tortellini",3.50,3,"gde","",[9,"oz"]],
  "noodles":["Rice noodles",2.50,4,"","",[14,"oz"]],
  "meatballs":["Frozen beef meatballs",6.00,6,"mdge","meatball",[32,"meatballs"]],
  "rice":["Rice (2 lb)",2.50,12,"","",[4.5,"cups dry"]],
  "quinoa":["Quinoa",4.50,8,"","",[2,"cups dry"]],
  "cauli":["Frozen cauliflower rice",2.50,3,"","cauliflower",[12,"oz"]],
  "potatoes":["Potatoes (5 lb)",4.00,10,"","potato",[5,"lb"]],
  "sweetpot":["Sweet potatoes (3)",3.00,3,"","sweet potato",[3,"sweet potatoes"]],
  "onion":["Onions (3 lb)",3.00,12,"","onion",[6,"onions"]],
  "garlic":["Garlic",0.75,20,"","",[10,"cloves"]],
  "pepper":["Bell peppers (3)",3.00,6,"","bell pepper",[3,"peppers"]],
  "tomato":["Tomatoes",2.50,5,"","tomato",[5,"tomatoes"]],
  "spinach":["Spinach (bag)",2.50,4,"","",[10,"oz"]],
  "lettuce":["Romaine lettuce",2.50,4,"","lettuce",[3,"hearts"]],
  "cucumber":["Cucumber",0.75,3,"","",[1,"cucumber"]],
  "carrots":["Carrots (2 lb)",1.75,8,"","carrot",[2,"lb"]],
  "cabbage":["Cabbage or coleslaw mix",2.00,8,"","coleslaw",[1,"head"]],
  "celery":["Celery",1.50,8,"","",[8,"stalks"]],
  "zucchini":["Zucchini (2)",2.00,4,"","",[2,"zucchini"]],
  "mushrooms":["Mushrooms",2.25,4,"","mushroom",[8,"oz"]],
  "lemon":["Lemons (2)",1.25,6,"","lemon",[2,"lemons"]],
  "lime":["Limes (3)",1.00,6,"","lime",[3,"limes"]],
  "greenonion":["Green onions",1.00,6,"","scallion",[1,"bunch"]],
  "broccoli":["Frozen broccoli",1.75,4,"","",[12,"oz"]],
  "mixedveg":["Frozen mixed vegetables",1.50,4,"","mixed veg",[12,"oz"]],
  "stirfryveg":["Frozen stir-fry vegetables",2.50,4,"","stir fry veg",[16,"oz"]],
  "corn":["Frozen corn",1.50,4,"","",[12,"oz"]],
  "peas":["Frozen peas",1.50,4,"","",[12,"oz"]],
  "edamame":["Frozen edamame",2.50,4,"","",[12,"oz"]],
  "chicken":["Chicken thighs (3 lb)",7.50,6,"mc","chicken",[3,"lb"]],
  "chickenbreast":["Chicken breast (2 lb)",7.00,5,"mc","chicken",[2,"lb"]],
  "rotisserie":["Rotisserie chicken",5.00,6,"mc","rotisserie",[1,"chicken"]],
  "groundbeef":["Ground beef (1 lb)",5.50,4,"m","beef",[1,"lb"]],
  "groundturkey":["Ground turkey (1 lb)",4.50,4,"m","turkey",[1,"lb"]],
  "smoked":["Smoked sausage",4.00,4,"m","",[14,"oz"]],
  "pork":["Pork loin (2 lb)",6.00,6,"m","pork",[2,"lb"]],
  "tuna":["Canned tuna (4)",4.00,4,"ms","tuna",[4,"cans"]],
  "salmon":["Frozen salmon (4)",9.00,4,"ms","",[4,"fillets"]],
  "shrimp":["Frozen shrimp (1 lb)",7.50,4,"ms","",[1,"lb"]],
  "tofu":["Firm tofu",2.25,3,"","",[14,"oz"]],
  "blackbeans":["Black beans (can)",1.00,2,"","black bean",[1,"can"]],
  "pintos":["Pinto beans (can)",1.00,2,"","pinto",[1,"can"]],
  "kidney":["Kidney beans (can)",1.00,2,"","kidney,red beans",[1,"can"]],
  "chickpeas":["Chickpeas (can)",1.00,2,"","garbanzo",[1,"can"]],
  "lentils":["Lentils (1 lb)",1.75,8,"","lentil",[2.25,"cups dry"]],
  "marinara":["Marinara sauce",2.00,4,"","pasta sauce",[3,"cups"]],
  "cannedtom":["Diced tomatoes (can)",1.00,3,"","canned tomato",[1,"can"]],
  "broth":["Vegetable broth",2.50,6,"","broth",[4,"cups"]],
  "creamsoup":["Cream of mushroom soup (can)",1.25,2,"dg","cream of mushroom",[1,"can"]],
  "salsa":["Salsa",2.50,8,"","",[2,"cups"]],
  "taco":["Taco seasoning",1.00,4,"","",[1,"packet"]],
  "soy":["Soy sauce",2.50,30,"g","",[30,"tbsp"]],
  "teriyaki":["Teriyaki sauce",3.00,10,"g","",[20,"tbsp"]],
  "gochujang":["Gochujang",4.50,12,"g","",[16,"tbsp"]],
  "curry":["Curry paste or powder",3.00,8,"","",[8,"tbsp"]],
  "coconut":["Coconut milk (can)",2.00,3,"","",[1,"can"]],
  "pesto":["Pesto",3.50,5,"d","",[10,"tbsp"]],
  "pb":["Peanut butter",3.00,15,"n","",[28,"tbsp"]],
  "bbq":["BBQ sauce",2.00,8,"","barbecue",[2,"cups"]],
  "buffalo":["Buffalo sauce",2.50,10,"","",[1.5,"cups"]],
  "oil":["Olive oil",6.00,50,"","oil",[34,"tbsp"]],
  "currycube":["Japanese curry roux (box)",3.50,10,"g","curry roux,golden curry",[1,"box"]],
  "redcurry":["Thai red curry paste (4 oz)",3.00,8,"s","red curry paste",[8,"tbsp"]],
  # barbacoa
  "chuck":["Beef chuck roast (1 lb)",7.50,2,"m","chuck roast",[1,"lb"]],
  "roundroast":["Beef bottom round roast (1 lb)",6.50,2,"m","round roast",[1,"lb"]],
  "chipotle":["Chipotle peppers in adobo (7 oz can)",2.00,9,"","chipotle",[9,"peppers"]],
  "vinegar":["Apple cider vinegar (16 oz)",2.00,32,"","vinegar",[32,"tbsp"]],
  "beefbroth":["Beef broth (32 oz)",2.50,16,"","beef broth",[4,"cups"]],
  "greenchiles":["Diced green chiles (4 oz can)",1.25,9,"","green chile",[1,"can"]],
  "tomatopaste":["Tomato paste (6 oz can)",1.00,10,"","tomato paste",[10,"tbsp"]],
  # desserts
  "browniemix":["Brownie mix",1.75,16,"g","brownie",[1,"box"]],
  "cakemix":["Cake mix",1.50,16,"g","cake mix",[1,"box"]],
  "pudding":["Instant pudding mix",1.25,4,"","pudding",[1,"box"]],
  "gelatin":["Gelatin dessert mix",1.00,4,"","jello,gelatin",[1,"box"]],
  "sugar":["Sugar (4 lb)",3.50,72,"","",[9,"cups"]],
  "brownsugar":["Brown sugar (2 lb)",2.50,72,"","",[4.5,"cups"]],
  "flour":["Flour (5 lb)",3.00,288,"g","",[18,"cups"]],
  "chips":["Chocolate chips (12 oz)",3.00,16,"d","chocolate chip",[2,"cups"]],
  "honey":["Honey",4.00,16,"","",[16,"tbsp"]],
  "cereal":["Crispy rice cereal (12 oz)",3.50,24,"g","rice krispies",[12,"cups"]],
  "marshmallows":["Marshmallows (10 oz)",2.00,12,"","marshmallow",[40,"marshmallows"]],
  "berries":["Frozen berries (16 oz)",3.50,6,"","berry",[3.5,"cups"]],
  "granola":["Granola",3.50,8,"g","",[4,"cups"]],
  "apples":["Apples (3 lb)",4.00,12,"","apple",[9,"apples"]],
  "banana":["Bananas (bunch)",1.50,6,"","banana",[6,"bananas"]],
  "oats":["Rolled oats (42 oz)",4.50,30,"g","oatmeal",[13,"cups"]],
  "flourtort":["Flour tortillas (10)",2.50,5,"g","tortilla",[10,"tortillas"]],
}

# Nutrition for the WHOLE package: [calories, protein g, carbs g, fat g]. Typical label/USDA values, rounded.
MACROS = {
 "eggs":[864,76,5,58], "milk":[1952,128,192,77], "yogurt":[535,93,33,4], "cheese":[915,57,3,75], "mozz":[577,55,7,36],
 "parmesan":[978,86,9,66], "feta":[449,24,7,36], "butter":[3255,4,0,368], "sourcream":[899,11,21,86], "ricotta":[740,47,13,55],
 "mayo":[5780,9,5,638], "ranch":[1952,5,27,204], "pasta":[1684,59,340,7], "eggnoodles":[1306,48,241,15], "tortellini":[765,33,115,18],
 "noodles":[1445,24,318,2], "meatballs":[2137,96,59,170], "rice":[3311,64,726,6], "quinoa":[1251,48,218,20], "cauli":[85,7,14,1],
 "potatoes":[1746,45,386,2], "sweetpot":[335,6,78,0], "onion":[544,15,127,1], "garlic":[75,3,17,0], "pepper":[94,4,22,1],
 "tomato":[111,5,24,1], "spinach":[65,8,10,1], "lettuce":[85,6,17,2], "cucumber":[45,2,11,0], "carrots":[372,8,87,2],
 "cabbage":[225,12,52,1], "celery":[63,3,14,1], "zucchini":[68,5,12,1], "mushrooms":[50,7,7,1], "lemon":[34,1,11,0],
 "lime":[60,1,21,0], "greenonion":[32,2,7,0], "broccoli":[95,11,18,1], "mixedveg":[218,11,44,2], "stirfryveg":[136,7,27,1],
 "corn":[299,11,71,3], "peas":[262,18,48,1], "greenbeans":[105,6,24,0], "edamame":[411,37,30,18],
 "chicken":[1647,268,0,56], "chickenbreast":[1088,204,0,24], "rotisserie":[1292,184,0,61], "groundbeef":[1153,78,0,91],
 "groundturkey":[681,86,0,36], "smoked":[1180,48,12,104], "pork":[1300,190,0,56], "tuna":[440,96,0,4], "salmon":[880,92,0,56],
 "shrimp":[386,92,1,2], "tofu":[574,64,12,34], "blackbeans":[385,25,70,2], "pintos":[385,21,66,2], "kidney":[350,22,64,1],
 "chickpeas":[420,21,67,7], "lentils":[1598,112,286,5], "marinara":[381,11,60,11], "cannedtom":[74,4,16,0], "broth":[40,1,8,0],
 "creamsoup":[250,3,20,17], "salsa":[141,7,30,1], "taco":[90,2,16,1], "soy":[270,39,24,0], "teriyaki":[320,20,56,0],
 "gochujang":[480,16,112,8], "curry":[160,7,28,7], "coconut":[800,8,12,84], "pesto":[765,9,10,77], "pb":[2670,114,91,227],
 "bbq":[877,4,209,3], "buffalo":[204,2,7,20], "oil":[4046,0,0,459],
 "currycube":[1300,15,110,90], "redcurry":[120,3,18,4],
 "chuck":[997,87,0,68], "roundroast":[635,100,0,23], "chipotle":[100,2,16,4], "vinegar":[96,0,3,0], "beefbroth":[60,12,0,2], "greenchiles":[20,1,4,0], "tomatopaste":[139,7,32,1],
 "browniemix":[2200,20,400,50], "cakemix":[1600,20,340,25], "pudding":[360,0,92,0], "gelatin":[320,8,76,0],
 "sugar":[7020,0,1814,0], "brownsugar":[3447,0,889,0], "flour":[8256,227,1724,22], "chips":[1632,14,214,102],
 "honey":[1024,1,277,0], "cereal":[1306,20,292,3], "marshmallows":[900,5,229,1], "berries":[227,3,54,1],
 "granola":[1598,34,218,68], "apples":[708,4,190,3], "banana":[630,8,163,2], "oats":[4510,155,809,77], "flourtort":[1400,40,240,35],
}

# [id, name, type, minutes, tags, ingredients, steps, fridge days, freezes]
R = [
# ---------- Bowls ----------
["chicken-burrito-bowls","Chicken burrito bowls","bowl",35,"Mexican hp","chicken:0.5 rice blackbeans:0.5 corn:0.5 salsa:0.5 taco:0.25 lime:0.25",[
 "Cook the rice.",
 "Toss the chicken thighs with the taco seasoning and cook in an oiled pan over medium-high heat until 165°F inside, 6 to 7 minutes per side. Rest 5 minutes, then slice.",
 "Warm the beans and corn together.",
 "Top the rice with the chicken, beans, corn and salsa, and squeeze lime over it."],4,True],
["slow-cooker-salsa-chicken-bowls","Slow cooker salsa chicken bowls","bowl",240,"Mexican sc","chicken salsa:0.5 taco:0.25 rice blackbeans:0.5 lime:0.25",[
 "Put the chicken thighs, salsa and taco seasoning in the slow cooker.",
 "Cook on low 6 hours or high 3 to 4 hours, until the chicken is 165°F and shreds easily. Shred it in the sauce.",
 "Cook the rice and warm the beans.",
 "Top the rice with the chicken and beans and squeeze lime over it."],4,True],
["chicken-fajita-bowls","Chicken fajita bowls","bowl",30,"Mexican hp","chickenbreast:0.5 pepper onion:0.5 taco:0.5 rice sourcream:0.25",[
 "Cook the rice.",
 "Slice the chicken, peppers and onion into strips. Toss the chicken with the taco seasoning.",
 "Cook the chicken in oil over medium-high heat in batches until 165°F inside, about 6 minutes. Set aside.",
 "Cook the peppers and onion until soft, 6 to 8 minutes, then stir the chicken back in.",
 "Spoon over the rice. Add sour cream when you eat it."],4,True],
["beef-taco-rice-bowls","Beef taco rice bowls","bowl",25,"Mexican","groundbeef:0.5 taco:0.5 rice corn:0.5 cheese:0.5 salsa:0.25",[
 "Cook the rice.",
 "Brown the beef until 160°F, about 8 minutes. Drain the fat.",
 "Add the taco seasoning and water as the packet says, plus the corn, and simmer 5 minutes.",
 "Spoon over the rice and top with cheese and salsa."],4,True],
["turkey-taco-cauliflower-rice-bowls","Turkey taco cauliflower rice bowls","bowl",20,"Mexican lc hp","groundturkey:0.5 cauli taco:0.5 salsa:0.25 cheese:0.5",[
 "Brown the turkey until 165°F, about 8 minutes.",
 "Add the taco seasoning and water as the packet says and simmer 5 minutes.",
 "Cook the cauliflower rice in a hot oiled pan until tender, 5 to 6 minutes. Season with salt.",
 "Top the cauliflower rice with the turkey, cheese and salsa."],4,True],
["cheesy-beef-and-rice-skillet","Cheesy beef and rice skillet","bowl",35,"Mexican","groundbeef:0.5 rice:0.75 salsa:0.5 corn:0.5 cheese:0.5 taco:0.25",[
 "Brown the beef in a large pot until 160°F, about 8 minutes. Drain the fat.",
 "Stir in the uncooked rice, salsa, taco seasoning and 2 cups of water for each cup of rice.",
 "Cover and simmer on low until the rice is tender, about 20 minutes. Stir in the corn.",
 "Top with the cheese and cover until it melts."],4,True],
["beef-chili-rice-bowls","Beef chili rice bowls","bowl",60,"American sc","groundbeef:0.5 pintos cannedtom onion:0.5 taco:0.5 rice cheese:0.25",[
 "Brown the beef and diced onion until the beef is 160°F, about 8 minutes. Drain the fat.",
 "Add the beans, tomatoes, seasoning and 1 cup of water. Simmer 30 minutes, stirring now and then. Slow cooker: after browning, cook on low 6 hours.",
 "Cook the rice.",
 "Spoon the chili over the rice and top with cheese."],4,True],
["unstuffed-pepper-bowls","Unstuffed pepper bowls","bowl",35,"American","groundbeef:0.5 pepper rice marinara:0.5 cheese:0.5 onion:0.25",[
 "Cook the rice.",
 "Brown the beef with the diced onion until 160°F, about 8 minutes. Drain the fat.",
 "Add the diced peppers and cook 5 minutes, then stir in the marinara and simmer 5 minutes.",
 "Spoon over the rice and top with cheese."],4,True],
["unstuffed-cabbage-roll-bowls","Unstuffed cabbage roll bowls","bowl",40,"American","groundbeef:0.5 cabbage:0.5 rice cannedtom:0.5 onion:0.25 garlic",[
 "Cook the rice.",
 "Brown the beef with the diced onion until 160°F, about 8 minutes. Drain the fat.",
 "Add the sliced cabbage, garlic and tomatoes. Cover and simmer until the cabbage is tender, about 15 minutes. Season with salt and pepper.",
 "Spoon over the rice."],4,True],
["chicken-and-broccoli-rice-bowls","Chicken and broccoli rice bowls","bowl",30,"Asian hp","chicken rice broccoli soy",[
 "Cook the rice.",
 "Slice the chicken thighs and cook in an oiled pan over medium-high heat in batches until 165°F inside, 8 to 10 minutes.",
 "Steam or microwave the broccoli.",
 "Top the rice with the chicken and broccoli and drizzle with soy sauce."],4,True],
["chicken-fried-rice","Chicken fried rice","bowl",20,"Asian","rotisserie:0.5 rice eggs:0.5 peas:0.5 soy oil",[
 "Cook the rice a day ahead if you can: cold rice fries best.",
 "Scramble the eggs in oil until set.",
 "Add the rice, peas, chopped chicken and soy sauce and stir-fry over high heat until hot, 4 to 5 minutes. For a big batch, fry it in 2 rounds."],4,True],
["chicken-stir-fry-bowls","Chicken stir-fry bowls","bowl",25,"Asian hp","chickenbreast:0.5 stirfryveg rice soy garlic oil",[
 "Cook the rice.",
 "Cook the sliced chicken in oil over high heat in batches until 165°F inside, about 6 minutes. Set aside.",
 "Stir-fry the frozen veggies and garlic for 5 minutes.",
 "Stir the chicken back in with the soy sauce. Spoon over the rice."],4,False],
["beef-and-broccoli-bowls","Beef and broccoli bowls","bowl",25,"Asian hp","groundbeef:0.5 broccoli rice soy garlic",[
 "Cook the rice.",
 "Brown the beef with the garlic until 160°F, about 7 minutes. Drain the fat.",
 "Add the broccoli and a splash of water, cover and cook 4 minutes.",
 "Stir in the soy sauce and spoon over the rice."],4,True],
["thai-chicken-and-pepper-bowls","Thai-style chicken and pepper bowls","bowl",25,"Thai hp","chickenbreast:0.5 pepper:0.5 onion:0.25 soy garlic rice lime:0.25",[
 "Cook the rice.",
 "Stir-fry the sliced chicken in oil over high heat in batches until 165°F, about 6 minutes.",
 "Add the sliced pepper, onion and garlic for 3 minutes.",
 "Add the soy sauce and lime juice and spoon over the rice."],4,False],
["peanut-chicken-rice-bowls","Peanut chicken rice bowls","bowl",30,"Thai hp","chicken pb:0.25 soy rice broccoli:0.5 lime:0.25 garlic",[
 "Cook the rice.",
 "Cut the chicken thighs into bites and cook in oil in batches until 165°F, 8 to 10 minutes.",
 "Whisk the peanut butter, soy sauce, lime juice, garlic and a little hot water into a sauce and toss with the chicken.",
 "Steam the broccoli and spoon everything over the rice."],4,True],
["teriyaki-chicken-bowls","Teriyaki chicken bowls","bowl",25,"Japanese hp","chicken teriyaki:0.5 rice broccoli:0.5",[
 "Cook the rice.",
 "Cut the chicken into bites and cook in oil in batches until 165°F, about 8 minutes.",
 "Add the teriyaki sauce and simmer 2 minutes.",
 "Steam the broccoli and spoon everything over the rice."],4,True],
["gochujang-chicken-bowls","Gochujang chicken bowls","bowl",35,"Korean oven af","chicken gochujang:0.5 rice broccoli:0.5 soy",[
 "Heat the oven to 425°F. Cook the rice.",
 "Toss the chicken thighs with the gochujang and soy sauce and spread on a lined sheet pan.",
 "Bake until 165°F inside, 20 to 25 minutes. Or air fry at 380°F in batches, 18 to 22 minutes.",
 "Slice and serve over the rice with steamed broccoli."],4,True],
["korean-beef-bowls","Korean beef bowls","bowl",20,"Korean hp","groundbeef:0.5 rice soy garlic gochujang:0.25 cucumber:0.5",[
 "Cook the rice.",
 "Brown the beef with the garlic until 160°F, about 7 minutes. Drain the fat.",
 "Stir in the soy sauce and gochujang and simmer 2 minutes.",
 "Spoon over the rice. Add sliced cucumber when you eat it."],4,True],
["bibimbap-style-bowls","Bibimbap-style bowls","bowl",30,"Korean","rice groundbeef:0.5 spinach:0.5 carrots:0.5 eggs:0.5 gochujang:0.5",[
 "Cook the rice.",
 "Brown the beef with a splash of soy sauce or salt until 160°F, about 7 minutes.",
 "Quickly cook the spinach and shredded carrot in a little oil.",
 "Top the rice with the beef and veggies. Fry an egg and add gochujang when you eat it."],4,False],
["chicken-and-egg-rice-bowls","Chicken and egg rice bowls (oyakodon)","bowl",25,"Japanese","chicken:0.5 eggs onion:0.25 soy broth:0.25 rice",[
 "Cook the rice.",
 "Simmer the sliced onion in the broth and soy sauce for 3 minutes.",
 "Add the chicken in bites and simmer until 165°F, about 8 minutes.",
 "Pour in the beaten eggs, cover and cook until set, 2 to 3 minutes. Spoon over the rice."],4,False],
["japanese-chicken-curry-bowls","Japanese chicken curry bowls","bowl",45,"Japanese","chicken:0.75 potatoes:0.5 carrots:0.5 onion:0.5 currycube rice",[
 "Cook the rice.",
 "Cook the diced onion in oil until soft, 5 minutes. Add the chicken in bites and brown lightly.",
 "Add the cubed potatoes and carrots and water to cover. Simmer until tender, about 20 minutes.",
 "Break in the curry roux and stir until thick and the chicken is 165°F. Spoon over the rice."],4,True],
["chicken-curry-bowls","Chicken curry bowls","bowl",35,"Indian","chicken coconut:0.5 curry:0.5 onion:0.5 rice",[
 "Cook the rice.",
 "Cook the diced onion in oil for 5 minutes. Add the curry for 1 minute.",
 "Add the chicken in bites, stir to coat, then pour in the coconut milk.",
 "Simmer until the chicken is 165°F, about 15 minutes. Spoon over the rice."],4,True],
["butter-chicken-bowls","Butter chicken-style bowls","bowl",35,"Indian","chicken cannedtom:0.5 yogurt:0.25 curry:0.5 butter:0.5 rice onion:0.25",[
 "Cook the rice.",
 "Melt the butter, cook the diced onion 5 minutes, then stir in the curry for 1 minute.",
 "Add the chicken in bites and the tomatoes and simmer until the chicken is 165°F, about 15 minutes.",
 "Turn off the heat and stir in the yogurt. Spoon over the rice."],4,True],
["greek-lemon-chicken-and-rice","Greek lemon chicken and rice","bowl",40,"Greek hp oven af","chicken lemon:0.5 rice cucumber:0.5 yogurt:0.25 garlic oil",[
 "Heat the oven to 425°F. Cook the rice.",
 "Toss the chicken thighs with oil, lemon juice, garlic, oregano and salt on a sheet pan.",
 "Bake until 165°F inside, 25 to 30 minutes. Or air fry at 380°F in batches, 18 to 22 minutes.",
 "Mix the yogurt with grated cucumber and salt for a sauce. Slice the chicken over the rice and add the sauce when you eat it."],4,False],
["greek-turkey-rice-bowls","Greek turkey rice bowls","bowl",25,"Greek","groundturkey:0.5 rice yogurt:0.25 cucumber:0.5 tomato:0.5 garlic",[
 "Cook the rice.",
 "Brown the turkey with the garlic, oregano and salt until 165°F, about 8 minutes.",
 "Mix the yogurt with grated cucumber and salt for a sauce.",
 "Top the rice with the turkey. Add chopped tomato and the sauce when you eat it."],4,False],
["buffalo-chicken-rice-bowls","Buffalo chicken rice bowls","bowl",25,"American hp","chickenbreast:0.5 buffalo:0.5 rice lettuce:0.25 ranch:0.25 celery:0.25",[
 "Cook the rice.",
 "Cook the diced chicken in oil in batches until 165°F, about 7 minutes, then toss with the buffalo sauce.",
 "Spoon over the rice with sliced celery. Add lettuce and ranch when you eat it."],4,False],
["garlic-butter-chicken-rice-bowls","Garlic butter chicken rice bowls","bowl",30,"American hp","chickenbreast:0.5 butter:0.5 garlic rice greenbeans:0",[
 "Cook the rice.",
 "Season the chicken and cook in a pan over medium-high heat until 165°F inside, about 6 minutes per side. Set aside.",
 "Melt the butter with the garlic, add the green beans and a splash of water, cover and cook 6 minutes.",
 "Slice the chicken over the rice and spoon the garlic butter and green beans on top."],4,False],
["bbq-chicken-rice-bowls","BBQ chicken rice bowls","bowl",20,"Southern","rotisserie:0.5 bbq:0.5 rice corn:0.5 cabbage:0.25",[
 "Cook the rice.",
 "Shred the chicken and warm it in the BBQ sauce until hot (165°F).",
 "Warm the corn.",
 "Top the rice with the chicken and corn. Add coleslaw when you eat it."],4,True],
["greek-chicken-and-potato-bowls","Greek chicken and potato bowls","bowl",45,"Greek hp oven af","chicken potatoes lemon:0.5 onion:0.25 garlic oil yogurt:0.25 cucumber:0.5",[
 "Heat the oven to 425°F.",
 "Toss the chicken thighs, cubed potatoes and sliced onion with oil, lemon juice, garlic, oregano and salt on 2 sheet pans.",
 "Roast until the chicken is 165°F and the potatoes are golden, 35 to 40 minutes.",
 "Mix the yogurt with grated cucumber and salt for a sauce, and add it when you eat."],4,False],
["cheesy-chicken-broccoli-and-rice","Cheesy chicken, broccoli and rice","bowl",60,"American oven","chicken rice broccoli cheese:0.5 broth:0.5",[
 "Heat the oven to 375°F.",
 "In a baking dish, mix the uncooked rice, the broth plus enough water to make 2 cups of liquid for each cup of rice, the broccoli and salt.",
 "Lay the chicken thighs on top, cover tightly with foil and bake 45 minutes, until the rice is tender and the chicken is 165°F.",
 "Top with the cheese and bake uncovered 5 minutes."],4,True],
["one-pot-chicken-and-rice","One-pot chicken and rice","bowl",40,"American","chicken rice broth onion:0.25 peas:0.5 garlic",[
 "Season the chicken thighs and brown them in oil in a large pot, 4 minutes per side. Set aside.",
 "Cook the diced onion and garlic 3 minutes, then stir in the rice.",
 "Add the broth plus enough water to make 2 cups of liquid for each cup of rice. Lay the chicken on top, cover and simmer on low until the rice is tender and the chicken is 165°F, about 20 minutes.",
 "Stir in the peas and let stand 5 minutes."],4,True],
["egg-roll-in-a-bowl","Egg roll in a bowl","bowl",20,"Asian lc hp","groundturkey:0.5 cabbage soy garlic greenonion:0.25 carrots:0.25",[
 "Brown the turkey with the garlic until 165°F, about 8 minutes.",
 "Add the sliced cabbage and shredded carrot and stir-fry until tender, about 5 minutes.",
 "Season with soy sauce and top with sliced green onion."],4,False],
["chicken-and-broccoli-cauliflower-rice","Chicken and broccoli cauliflower rice","bowl",20,"Asian lc hp","chickenbreast:0.5 broccoli cauli soy garlic oil",[
 "Cook the diced chicken in oil over high heat in batches until 165°F inside, about 6 minutes.",
 "Add the broccoli, cauliflower rice and garlic and stir-fry 6 minutes.",
 "Season with soy sauce."],4,False],
["thai-turkey-rice-bowls","Thai turkey rice bowls","bowl",25,"Thai hp","groundturkey:0.5 rice carrots:0.25 cucumber:0.5 lime:0.25 soy greenonion:0.25",[
 "Cook the rice.",
 "Brown the turkey until 165°F, about 8 minutes. Stir in the soy sauce and lime juice.",
 "Top the rice with the turkey, shredded carrot and green onion. Add sliced cucumber when you eat it."],4,False],
["turkey-and-sweet-potato-bowls","Turkey and sweet potato bowls","bowl",35,"American hp oven af","groundturkey:0.5 sweetpot spinach:0.5 garlic onion:0.25",[
 "Heat the oven to 425°F. Cube the sweet potatoes, toss with oil and salt, and roast until tender, about 25 minutes. Or air fry at 400°F in batches, about 15 minutes.",
 "Brown the turkey with the diced onion and garlic until 165°F, about 8 minutes.",
 "Stir in the spinach until wilted, then fold in the sweet potatoes."],4,True],
# ---------- Pasta and noodles ----------
["spaghetti-with-meat-sauce","Spaghetti with meat sauce","pasta",30,"Italian","pasta groundbeef:0.5 marinara onion:0.25 garlic",[
 "Brown the beef with the diced onion until 160°F, about 8 minutes. Drain the fat. Add the garlic for 1 minute.",
 "Add the marinara and simmer 10 minutes.",
 "Meanwhile cook the pasta. Toss it with the sauce."],4,True],
["chicken-parmesan-pasta","Chicken parmesan pasta","pasta",35,"Italian hp oven af","chickenbreast marinara:0.75 mozz:0.5 parmesan:0.25 pasta:0.75",[
 "Heat the oven to 425°F. Slice the chicken breasts into thin cutlets and season.",
 "Bake on a sheet pan until 165°F inside, 15 to 18 minutes. Or air fry at 380°F in batches, 10 to 12 minutes.",
 "Top with a little marinara and the mozzarella and heat 3 minutes more until melted.",
 "Cook the pasta, toss with the rest of the marinara and the parmesan, and add the chicken."],4,True],
["spaghetti-and-meatballs","Spaghetti and meatballs","pasta",25,"Italian","pasta meatballs marinara parmesan:0.25",[
 "Simmer the frozen meatballs in the marinara, covered, until hot through (165°F), 15 to 20 minutes.",
 "Meanwhile cook the pasta.",
 "Toss the pasta with some of the sauce and top with the meatballs and parmesan."],4,True],
["pesto-chicken-pasta","Pesto chicken pasta","pasta",25,"Italian","pasta chickenbreast:0.5 pesto:0.5 tomato:0.5 parmesan:0.25",[
 "Cook the pasta.",
 "Cook the diced chicken in oil in batches until 165°F inside, about 7 minutes.",
 "Toss the pasta, chicken, pesto and chopped tomato. Top with parmesan."],4,False],
["turkey-zucchini-pasta","Turkey zucchini pasta","pasta",25,"Italian hp","groundturkey:0.5 zucchini cannedtom:0.5 pasta mozz:0.25 garlic",[
 "Cook the pasta.",
 "Brown the turkey with the garlic until 165°F, about 8 minutes.",
 "Add the diced zucchini and tomatoes and simmer 8 minutes. Season with salt and Italian herbs.",
 "Toss with the pasta and top with mozzarella."],4,False],
["chicken-broccoli-pasta","Chicken broccoli pasta","pasta",25,"Italian hp","pasta chickenbreast:0.5 broccoli garlic parmesan:0.25 milk:0.25 butter:0.25",[
 "Cook the pasta, adding the broccoli for the last 3 minutes. Drain.",
 "Cook the diced chicken in the butter in batches until 165°F, about 7 minutes. Add the garlic for 1 minute.",
 "Add the milk and parmesan and stir until creamy, then toss with the pasta and broccoli."],4,False],
["taco-pasta","Taco pasta","pasta",25,"Mexican","pasta groundbeef:0.5 taco:0.5 salsa:0.5 cheese:0.5",[
 "Cook the pasta.",
 "Brown the beef until 160°F, about 8 minutes. Drain the fat.",
 "Add the taco seasoning, salsa and a splash of water and simmer 5 minutes.",
 "Toss with the pasta and stir in the cheese."],4,True],
["one-pot-chili-mac","One-pot chili mac","pasta",30,"American","pasta groundbeef:0.5 cannedtom kidney:0.5 taco:0.5 cheese:0.5",[
 "Brown the beef until 160°F, about 8 minutes. Drain the fat.",
 "Add the tomatoes, beans, seasoning, the pasta and 2 cups of water for each pound of pasta.",
 "Simmer, stirring often, until the pasta is tender, 12 to 15 minutes. Stir in the cheese."],4,True],
["beef-stroganoff","Beef stroganoff","pasta",30,"American","groundbeef:0.5 mushrooms:0.5 eggnoodles sourcream:0.5 onion:0.25 broth:0.5",[
 "Cook the egg noodles.",
 "Brown the beef with the onion and mushrooms until 160°F, about 8 minutes. Drain the fat.",
 "Add the broth and simmer 5 minutes. Turn off the heat and stir in the sour cream.",
 "Toss with the noodles."],4,False],
# ---------- More chicken, turkey and beef ----------
["turkey-chili-rice-bowls","Turkey chili rice bowls","bowl",45,"American sc hp","groundturkey:0.5 kidney cannedtom onion:0.5 taco:0.5 rice",[
 "Brown the turkey with the diced onion until 165°F, about 8 minutes.",
 "Add the beans, tomatoes, seasoning and 1 cup of water. Simmer 25 minutes, stirring now and then. Slow cooker: after browning, cook on low 6 hours.",
 "Cook the rice and spoon the chili over it."],4,True],
["chicken-jambalaya","Chicken jambalaya","bowl",45,"Southern","chicken:0.5 rice pepper:0.5 onion:0.25 celery:0.25 cannedtom:0.5 garlic",[
 "Cut the chicken thighs into bites and brown in oil in a large pot. Add the diced onion, pepper, celery and garlic for 5 minutes.",
 "Add the rice, tomatoes, Cajun seasoning or paprika, and 2 cups of water for each cup of rice.",
 "Cover and simmer on low until the rice is tender and the chicken is 165°F, about 20 minutes."],4,True],
["cajun-chicken-and-rice","Cajun chicken and rice","bowl",30,"Southern hp","chickenbreast:0.5 rice pepper:0.5 onion:0.25 cannedtom:0.5",[
 "Cook the rice.",
 "Toss the diced chicken with Cajun seasoning or paprika and cook in oil in batches until 165°F, about 7 minutes. Set aside.",
 "Cook the diced onion and pepper 5 minutes, add the tomatoes and simmer 5 minutes.",
 "Stir the chicken back in and spoon over the rice."],4,True],
["chicken-cauliflower-fried-rice","Chicken cauliflower fried rice","bowl",20,"Asian lc hp","chickenbreast:0.5 cauli eggs:0.5 peas:0.25 soy",[
 "Cook the diced chicken in oil over high heat in batches until 165°F, about 6 minutes. Set aside.",
 "Scramble the eggs until set, then add the cauliflower rice and peas and stir-fry 5 minutes.",
 "Stir the chicken back in with the soy sauce."],4,False],
["turkey-stir-fry-bowls","Turkey stir-fry bowls","bowl",25,"Asian hp","groundturkey:0.5 stirfryveg rice soy garlic",[
 "Cook the rice.",
 "Brown the turkey with the garlic until 165°F, about 8 minutes.",
 "Add the frozen veggies and stir-fry 5 minutes.",
 "Stir in the soy sauce and spoon over the rice."],4,True],
["teriyaki-turkey-bowls","Teriyaki turkey bowls","bowl",20,"Japanese hp","groundturkey:0.5 teriyaki:0.5 rice broccoli:0.5",[
 "Cook the rice.",
 "Brown the turkey until 165°F, about 8 minutes.",
 "Stir in the teriyaki sauce and simmer 2 minutes.",
 "Steam the broccoli and spoon everything over the rice."],4,True],
["thai-red-curry-chicken-bowls","Thai red curry chicken bowls","bowl",30,"Thai","chicken:0.5 coconut:0.5 redcurry:0.5 stirfryveg rice",[
 "Cook the rice. Many Thai curry pastes contain shrimp paste or fish sauce, so check the label if that matters to you.",
 "Fry the curry paste in a little oil for 1 minute, then add the coconut milk.",
 "Add the chicken in bites and simmer until 165°F, about 12 minutes. Add the frozen veggies for the last 5 minutes.",
 "Season with salt or soy sauce and spoon over the rice."],4,True],
["turkey-keema-curry-bowls","Turkey keema curry bowls","bowl",30,"Indian hp","groundturkey:0.5 peas:0.5 cannedtom:0.5 onion:0.25 curry:0.5 garlic rice",[
 "Cook the rice.",
 "Cook the diced onion in oil 5 minutes. Add the garlic and curry for 1 minute.",
 "Add the turkey and brown until 165°F, about 8 minutes.",
 "Add the tomatoes and peas and simmer 10 minutes. Spoon over the rice."],4,True],
["mediterranean-chicken-quinoa-bowls","Mediterranean chicken quinoa bowls","bowl",30,"Mediterranean hp","chickenbreast:0.5 quinoa cucumber:0.5 tomato:0.5 feta:0.5 lemon:0.25 oil",[
 "Rinse the quinoa and cook it as the package says, about 15 minutes.",
 "Season the chicken with oil, lemon, oregano and salt and cook in a pan until 165°F inside, about 6 minutes per side. Slice.",
 "Top the quinoa with the chicken and feta. Add chopped cucumber and tomato when you eat it."],4,False],
["slow-cooker-bbq-chicken-bowls","Slow cooker BBQ chicken bowls","bowl",240,"Southern sc","chicken bbq:0.5 rice cabbage:0.5 corn:0.5",[
 "Put the chicken thighs in the slow cooker with half the BBQ sauce.",
 "Cook on low 6 hours or high 3 to 4, until 165°F and it shreds easily. Shred and mix with the rest of the sauce.",
 "Cook the rice and warm the corn.",
 "Top the rice with the chicken and corn. Add coleslaw when you eat it."],4,True],
["beef-and-potato-skillet-bowls","Beef and potato skillet bowls","bowl",35,"American","groundbeef:0.5 potatoes onion:0.25 pepper:0.5",[
 "Dice the potatoes small and cook in oil in a large covered pan, stirring now and then, until tender, about 15 minutes.",
 "Push them aside, add the beef and diced onion and pepper, and cook until the beef is 160°F, about 8 minutes. Drain the fat.",
 "Season with salt, pepper and paprika and stir together."],4,True],
["turkey-bolognese","Turkey bolognese","pasta",35,"Italian hp","groundturkey:0.5 marinara pasta onion:0.25 carrots:0.25 garlic",[
 "Cook the diced onion and carrot in oil for 6 minutes. Add the garlic for 1 minute.",
 "Add the turkey and brown until 165°F, about 8 minutes.",
 "Stir in the marinara and simmer 10 minutes.",
 "Cook the pasta and toss with the sauce."],4,True],
["baked-ziti-with-beef","Baked ziti with beef","pasta",45,"Italian oven","pasta marinara groundbeef:0.5 mozz parmesan:0.25",[
 "Heat the oven to 375°F.",
 "Brown the beef until 160°F, about 8 minutes. Drain the fat and stir in the marinara.",
 "Cook the pasta 2 minutes less than the package says. Mix with the sauce and half the mozzarella in a baking dish.",
 "Top with the rest of the mozzarella and the parmesan. Bake until bubbly, about 20 minutes."],4,True],
["turkey-ricotta-pasta-bake","Turkey ricotta pasta bake","pasta",45,"Italian oven","pasta marinara ricotta:0.5 mozz:0.5 groundturkey:0.5 spinach:0.25",[
 "Heat the oven to 375°F.",
 "Brown the turkey until 165°F, about 8 minutes, and stir in the marinara and spinach.",
 "Cook the pasta 2 minutes less than the package says. Mix with the sauce and ricotta in a baking dish.",
 "Top with the mozzarella and bake until bubbly, about 20 minutes."],4,True],
["pesto-chicken-pasta-salad","Pesto chicken pasta salad","pasta",20,"Italian","pasta rotisserie:0.5 pesto:0.5 tomato:0.5 mozz:0.25",[
 "Cook the pasta, drain and rinse with cold water.",
 "Toss with the chopped chicken, pesto, chopped tomato and diced mozzarella. Eat cold."],4,False],
["garlic-butter-chicken-pasta","Garlic butter chicken pasta","pasta",25,"Italian hp","pasta chickenbreast:0.5 garlic butter:0.5 lemon:0.25 parmesan:0.25",[
 "Cook the pasta.",
 "Cook the diced chicken in half the butter in batches until 165°F, about 7 minutes.",
 "Melt the rest of the butter with the garlic for 1 minute.",
 "Toss with the pasta, chicken, lemon juice and parmesan."],4,False],
["tortellini-with-turkey-marinara","Tortellini with turkey marinara","pasta",25,"Italian","tortellini groundturkey:0.5 marinara:0.5 spinach:0.25 parmesan:0.25",[
 "Cook the tortellini as the package says.",
 "Brown the turkey until 165°F, about 8 minutes. Add the marinara and spinach and simmer until the spinach wilts.",
 "Toss with the tortellini and top with parmesan."],4,True],
["creamy-chicken-mushroom-pasta","Creamy chicken mushroom pasta","pasta",30,"Italian","pasta chickenbreast:0.5 mushrooms milk:0.5 parmesan:0.5 garlic butter:0.25",[
 "Cook the pasta.",
 "Cook the diced chicken in the butter in batches until 165°F, about 7 minutes. Set aside.",
 "Cook the sliced mushrooms until browned, about 6 minutes. Add the garlic for 1 minute.",
 "Add the milk and parmesan and simmer gently 3 minutes. Toss with the pasta and chicken."],4,False],
["cajun-chicken-pasta","Cajun chicken pasta","pasta",25,"Southern","pasta chickenbreast:0.5 pepper:0.5 onion:0.25 cannedtom:0.5 milk:0.25",[
 "Cook the pasta.",
 "Toss the diced chicken with Cajun seasoning or paprika and cook in oil in batches until 165°F, about 7 minutes.",
 "Add the diced pepper and onion for 5 minutes, then the tomatoes. Simmer 5 minutes and stir in the milk.",
 "Toss with the pasta."],4,False],
["cheeseburger-mac","Cheeseburger mac","pasta",25,"American","pasta groundbeef:0.5 milk:0.5 cheese onion:0.25",[
 "Cook the pasta and drain.",
 "Brown the beef with the diced onion until 160°F, about 8 minutes. Drain the fat.",
 "Add the pasta and milk over low heat and stir in the cheese a handful at a time until creamy. Season with salt and pepper."],4,False],
["chicken-noodle-casserole","Chicken noodle casserole","pasta",40,"American oven","eggnoodles rotisserie:0.5 creamsoup peas:0.5 cheese:0.5",[
 "Heat the oven to 375°F. Cook the noodles 2 minutes less than the package says.",
 "Mix the noodles, chopped chicken, soup, peas and half the cheese in a baking dish.",
 "Top with the rest of the cheese and bake until bubbly, about 20 minutes."],4,True],
["thai-peanut-chicken-noodles","Thai peanut chicken noodles","pasta",25,"Thai","noodles chicken:0.5 pb:0.5 soy lime:0.5 carrots:0.5 cabbage:0.5",[
 "Soak or cook the rice noodles as the package says. Drain and rinse.",
 "Cook the chicken in bites in oil until 165°F, 8 to 10 minutes.",
 "Whisk the peanut butter, soy sauce, lime juice and a little hot water into a sauce.",
 "Toss with the noodles, chicken, shredded carrot and cabbage. Eat cold or warm."],4,False],
["chicken-pad-thai-style-noodles","Chicken pad Thai-style noodles","pasta",25,"Thai","noodles eggs:0.5 chickenbreast:0.5 pb:0.25 soy lime:0.5 cabbage:0.25",[
 "Soak or cook the rice noodles as the package says.",
 "Cook the sliced chicken in oil until 165°F, about 6 minutes. Push aside and scramble the eggs until set.",
 "Add the noodles, soy sauce, peanut butter and lime juice and toss 2 minutes.",
 "Top with the shredded cabbage."],4,False],
["beef-noodle-stir-fry","Beef noodle stir-fry","pasta",20,"Asian","noodles groundbeef:0.5 stirfryveg:0.5 soy garlic",[
 "Soak or cook the rice noodles as the package says.",
 "Brown the beef with the garlic until 160°F, about 7 minutes. Drain the fat.",
 "Add the frozen veggies and stir-fry 4 minutes.",
 "Add the noodles and soy sauce and toss 1 minute."],4,False],
["chicken-lo-mein","Chicken lo mein","pasta",25,"Asian","pasta chickenbreast:0.5 stirfryveg soy garlic oil",[
 "Cook the spaghetti and drain.",
 "Stir-fry the sliced chicken in oil in batches until 165°F, about 6 minutes.",
 "Add the frozen veggies and garlic and stir-fry 5 minutes.",
 "Add the spaghetti and soy sauce and toss until hot, 2 minutes."],4,False],
# ---------- Desserts ----------
["box-brownies","Box brownies","dessert",40,"oven","browniemix:2 eggs:0.125 oil:1.47",[
 "Heat the oven as the box says, usually 350°F, and grease the pan.",
 "Stir the mix with the eggs, oil and water as the box says.",
 "Bake as the box says, until a toothpick comes out with a few crumbs. Cool before cutting."],4,True],
["sheet-cake-squares","Sheet cake squares","dessert",45,"oven","cakemix:2 eggs:0.1875 oil:1.47",[
 "Heat the oven as the box says and grease a 9x13 pan.",
 "Beat the mix with the eggs, oil and water as the box says.",
 "Bake as the box says, until a toothpick comes out clean. Cool and cut into squares."],4,True],
["pudding-cups","Pudding cups","dessert",10,"","pudding milk:0.5",[
 "Whisk the pudding mix with the cold milk as the box says, about 2 minutes.",
 "Spoon into small cups and chill at least 5 minutes, until set."],4,False],
["gelatin-cups","Gelatin cups","dessert",10,"","gelatin",[
 "Stir the mix into boiling water until dissolved, then add cold water as the box says.",
 "Pour into small cups and chill until firm, about 4 hours."],5,False],
["stovetop-rice-pudding","Stovetop rice pudding","dessert",40,"","rice:0.35 milk:0.75 sugar:0.7",[
 "Put the rice, milk, sugar and a pinch of salt in a heavy pot and bring to a gentle simmer.",
 "Cook on low, stirring often so it doesn't stick, until thick and the rice is soft, 30 to 35 minutes.",
 "Stir in cinnamon or vanilla if you have them. Eat warm or chilled."],4,False],
["peanut-butter-cookies","3-ingredient peanut butter cookies","dessert",20,"oven","pb sugar eggs:0.07",[
 "Heat the oven to 350°F and line a baking sheet.",
 "Mix the peanut butter, sugar and egg until smooth.",
 "Roll into balls, set them 2 inches apart and press with a fork.",
 "Bake until set at the edges, 10 to 12 minutes. Cool on the sheet."],5,True],
["no-bake-oat-bites","No-bake peanut butter oat bites","dessert",15,"","oats:0.6 pb:0.5 honey:0.5 chips:0.25",[
 "Stir the oats, peanut butter, honey and chocolate chips together.",
 "Roll into bite-size balls.",
 "Chill at least 30 minutes, until firm. Keep them in the fridge."],5,True],
["banana-oat-cookies","Banana oat cookies","dessert",25,"oven","banana:0.4 oats:0.45 chips:0.25",[
 "Heat the oven to 350°F and line a baking sheet.",
 "Mash the bananas, then stir in the oats and chocolate chips.",
 "Scoop spoonfuls onto the sheet and flatten a little.",
 "Bake until golden at the edges, about 15 minutes."],4,True],
["apple-crisp","Apple crisp","dessert",50,"oven","apples oats:0.3 butter:0.75 brownsugar flour",[
 "Heat the oven to 375°F.",
 "Slice the apples into a baking dish and toss with cinnamon if you have it.",
 "Mix the oats, flour, brown sugar and melted butter into crumbs and sprinkle over the apples.",
 "Bake until bubbly and golden, 35 to 40 minutes."],4,True],
["crispy-rice-treats","Crispy rice treats","dessert",15,"","cereal marshmallows butter:0.25",[
 "Melt the butter in a large pot over low heat. Add the marshmallows and stir until melted.",
 "Take it off the heat and stir in the cereal until coated.",
 "Press into a greased pan with a buttered spatula. Cool, then cut into squares."],3,False],
["yogurt-berry-parfait-cups","Yogurt berry parfait cups","dessert",10,"","yogurt berries:0.5 granola:0.5",[
 "Thaw the berries in the fridge, or microwave them for 30 seconds.",
 "Layer the yogurt and berries in cups.",
 "Add the granola when you eat them so it stays crunchy."],3,False],
["cinnamon-sugar-tortilla-crisps","Cinnamon sugar tortilla crisps","dessert",20,"oven af","flourtort:0.5 butter:0.5 sugar:0.5",[
 "Heat the oven to 375°F.",
 "Brush the tortillas with melted butter and sprinkle with the sugar and cinnamon if you have it.",
 "Cut into wedges and bake on sheet pans until crisp, 8 to 10 minutes. Or air fry at 350°F in batches, 4 to 5 minutes."],5,False],
]

# ---------- The 5 most-rated barbacoa recipes online, as bowls (steps in our own words) ----------
BARBACOA = [
["slow-cooker-barbacoa-bowls","Slow cooker barbacoa bowls","bowl",300,"Mexican sc hp","chuck onion:0.25 chipotle:0.45 garlic:1.25 lime:0.5 vinegar:0.25 beefbroth:0.4 rice blackbeans:0.5 salsa:0.25",[
 "Cut the chuck roast into 3-inch chunks and put it in the slow cooker with the diced onion, chopped chipotles, minced garlic, lime juice, vinegar and broth.",
 "Add cumin, oregano, a pinch of ground cloves, salt and pepper. Toss to coat and tuck in 3 bay leaves.",
 "Cook on low 8 to 9 hours or high 4 to 5 hours, until the beef shreds easily.",
 "Take out the bay leaves, shred the beef with two forks and stir it back into the juices.",
 "Cook the rice and warm the beans. Top the rice with the barbacoa, beans and salsa."],4,True,
 {"name":"Downshiftology","url":"https://downshiftology.com/recipes/barbacoa/"}],
["instant-pot-barbacoa-bowls","Instant Pot barbacoa bowls","bowl",90,"Mexican ip hp","chuck:0.9 onion:0.22 chipotle:0.33 greenchiles vinegar:0.6 lime:0.33 garlic:1.1 tomatopaste:0.33 beefbroth:0.67 rice corn:0.5 salsa:0.25",[
 "Blend the chipotles and a spoon of their adobo with the lime juice, vinegar, garlic, cumin, oregano, a pinch of allspice, salt, pepper and half the broth.",
 "Season the beef chunks and sear them in oil on Sauté in batches. Set aside and soften the diced onion in the pot.",
 "Stir in the tomato paste, green chiles and the rest of the broth, scraping the bottom. Add the beef, the sauce and 2 bay leaves.",
 "Cook on High pressure for 60 minutes, then release the pressure. Discard the bay leaves and shred the beef in the juices.",
 "Cook the rice and warm the corn. Top the rice with the barbacoa, corn and salsa."],4,True,
 {"name":"The Chunky Chef","url":"https://www.thechunkychef.com/ultimate-instant-pot-beef-barbacoa/"}],
["lean-chipotle-style-barbacoa-bowls","Lean Chipotle-style barbacoa bowls","bowl",100,"Mexican ip sc hp","roundroast:0.67 onion:0.11 chipotle:0.25 garlic:1.1 lime:0.45 rice corn:0.5",[
 "Blend the garlic, onion, juice of half the limes, the chipotles, cumin, oregano, a pinch of ground cloves and 1 cup of water until smooth.",
 "Trim the beef, cut it into 3-inch pieces, season with salt and pepper, and brown it in a little oil on Sauté.",
 "Add the sauce and 3 bay leaves. Cook on High pressure for 65 minutes, then let the pressure release naturally. Slow cooker: after browning, cook on low 8 hours.",
 "Discard the bay leaves, shred the beef and stir it back into the juices with a little more cumin and salt.",
 "Cook the rice and stir in the rest of the lime juice. Top the rice with the barbacoa and warm corn."],4,True,
 {"name":"Skinnytaste","url":"https://www.skinnytaste.com/barbacoa-beef/"}],
["green-chile-barbacoa-bowls","Green chile barbacoa bowls","bowl",105,"Mexican ip sc hp","chuck:0.67 garlic:0.9 chipotle:0.22 onion:0.15 greenchiles lime:0.44 vinegar:0.22 rice blackbeans:0.5 salsa:0.25",[
 "Blend 2/3 cup of water (or beer), the garlic, chipotles, onion, green chiles, lime juice, vinegar, cumin, oregano, a pinch of ground cloves, salt and pepper until smooth.",
 "Trim the beef, cut it into 2-inch chunks and sear it in oil on Sauté in batches.",
 "Add 3 bay leaves and the sauce. Cook on High pressure for 60 minutes, then release the pressure. Slow cooker: 8 hours on low or 4 to 5 on high.",
 "Discard the bay leaves and shred the beef in the juices.",
 "Cook the rice and warm the beans. Top the rice with the barbacoa, beans and salsa."],4,True,
 {"name":"Gimme Some Oven","url":"https://www.gimmesomeoven.com/instant-pot-barbacoa-beef"}],
["barbacoa-burrito-bowls","Barbacoa burrito bowls","bowl",95,"Mexican ip hp","chuck:0.63 onion:0.25 vinegar:0.375 lime:0.5 garlic:1.5 chipotle:0.375 beefbroth:0.5 tomatopaste:0.125 rice blackbeans:0.5 corn:0.5 salsa:0.25",[
 "Blend the onion, vinegar, lime juice, garlic, chipotles, broth, tomato paste, cumin, oregano and a pinch of ground cloves until smooth.",
 "Cut the beef into large pieces, season with salt and pepper, and sear in oil in 2 batches, 7 to 8 minutes each.",
 "Put all the beef back with the sauce and 2 bay leaves. Pressure cook on High for 60 to 70 minutes, then release the pressure.",
 "Discard the bay leaves, shred the beef and let it soak in the juices for 10 minutes.",
 "Cook the rice and warm the beans and corn. Top the rice with the barbacoa, beans, corn and salsa."],4,True,
 {"name":"Little Spice Jar","url":"https://littlespicejar.com/?p=22591"}],
]

# Instant Pot directions, added as a last step (tag "ip")
IP = {
 "slow-cooker-salsa-chicken-bowls": "Instant Pot: cook the chicken, salsa, seasoning and 1/2 cup of water on High pressure for 10 minutes, then let the pressure release naturally for 10 minutes. Check the chicken is 165°F and shred it.",
 "slow-cooker-bbq-chicken-bowls": "Instant Pot: cook the chicken with half the BBQ sauce and 1/2 cup of water on High pressure for 10 minutes, then natural release for 10 minutes. Check it's 165°F, shred, and mix with the rest of the sauce.",
 "beef-chili-rice-bowls": "Instant Pot: brown the beef and onion on Sauté and drain the fat. Add everything but the rice and cheese, scrape the bottom well, cook on High pressure for 10 minutes, then natural release for 10 minutes.",
 "turkey-chili-rice-bowls": "Instant Pot: brown the turkey and onion on Sauté. Add the beans, tomatoes, seasoning and water, scrape the bottom well, cook on High pressure for 10 minutes, then natural release for 10 minutes.",
 "chicken-curry-bowls": "Instant Pot: soften the onion and curry on Sauté, add the chicken and coconut milk, cook on High pressure for 6 minutes, then quick release. Check the chicken is 165°F.",
 "butter-chicken-bowls": "Instant Pot: on Sauté, melt the butter and cook the onion and curry. Add the chicken, tomatoes and 1/4 cup of water, cook on High pressure for 6 minutes, quick release, then stir in the yogurt.",
 "thai-red-curry-chicken-bowls": "Instant Pot: fry the curry paste on Sauté, add the coconut milk and chicken, cook on High pressure for 5 minutes, quick release, then simmer the veggies in on Sauté for 4 minutes.",
 "japanese-chicken-curry-bowls": "Instant Pot: brown the onion and chicken on Sauté, add the potatoes, carrots and 2 cups of water, cook on High pressure for 5 minutes, quick release, then stir in the curry roux on Sauté until thick.",
 "turkey-keema-curry-bowls": "Instant Pot: cook the onion, garlic, curry and turkey on Sauté until the turkey is browned. Add the tomatoes, cook on High pressure for 5 minutes, quick release, and stir in the peas.",
 "one-pot-chicken-and-rice": "Instant Pot: brown the chicken on Sauté, then add the onion, garlic and rice with 1 1/4 cups of liquid for each cup of rice. Set the chicken on top, cook on High pressure for 10 minutes, natural release for 10 minutes, check it's 165°F, and stir in the peas.",
 "chicken-jambalaya": "Instant Pot: brown the chicken and veggies on Sauté. Add the rice, tomatoes, seasoning and 1 cup of water for each cup of rice, scrape the bottom well, cook on High pressure for 10 minutes, then natural release for 10 minutes.",
 "cheesy-beef-and-rice-skillet": "Instant Pot: brown the beef on Sauté and drain. Add the rice, salsa, seasoning and 1 1/4 cups of water for each cup of rice, scrape the bottom well, cook on High pressure for 8 minutes, natural release for 10 minutes, then stir in the corn and top with cheese.",
 "unstuffed-cabbage-roll-bowls": "Instant Pot: brown the beef and onion on Sauté and drain. Add the cabbage, garlic and tomatoes, cook on High pressure for 4 minutes, then quick release.",
}
RENAME = {"slow-cooker-salsa-chicken-bowls": "Salsa chicken bowls", "slow-cooker-bbq-chicken-bowls": "Pulled BBQ chicken bowls"}

# Fix: garlic butter chicken bowls use green beans; add the ingredient
ING["greenbeans"] = ["Frozen green beans",1.50,4,"","green bean",[12,"oz"]]
for r in R:
    r[5] = r[5].replace("greenbeans:0","greenbeans")

# Batch-size tweaks so 8 servings buy sensible amounts
ADJ = {
 **{rid: {"chicken": 0.75} for rid in ["chicken-and-broccoli-rice-bowls","slow-cooker-salsa-chicken-bowls","peanut-chicken-rice-bowls",
   "teriyaki-chicken-bowls","gochujang-chicken-bowls","chicken-curry-bowls","butter-chicken-bowls","greek-lemon-chicken-and-rice",
   "greek-chicken-and-potato-bowls","cheesy-chicken-broccoli-and-rice","one-pot-chicken-and-rice","slow-cooker-bbq-chicken-bowls"]},
 "chicken-parmesan-pasta": {"chickenbreast": 0.6},
 "beef-chili-rice-bowls": {"pintos": 0.6},
 "turkey-chili-rice-bowls": {"kidney": 0.6},
 "chicken-and-egg-rice-bowls": {"eggs": 0.75},
 "spaghetti-and-meatballs": {"meatballs": 0.75},
 "chicken-noodle-casserole": {"creamsoup": 0.4},
 "turkey-and-sweet-potato-bowls": {"sweetpot": 0.75},
}
def tweak(rid, ings):
    out = []
    for part in ings.split():
        i = part.split(":")[0]
        if rid in ADJ and i in ADJ[rid]:
            part = f"{i}:{ADJ[rid][i]}"
        out.append(part)
    return " ".join(out)

used = set()
recipes = []
ids = set()
ING.update(more_recipes.ING_ADD)
MACROS.update(more_recipes.MACROS_ADD)
def per_serving(ings):
    t = [0, 0, 0, 0]
    for part in ings.split():
        i, _, q = part.partition(":")
        q = float(q) if q else 1.0
        for k in range(4): t[k] += q / ING[i][2] * MACROS[i][k]
    return t
for row in more_recipes.R:
    if row[2] != "dessert":
        m = per_serving(row[5])
        extra = [t for t, ok in (("hp", m[1] >= 30), ("lc", m[2] <= 20)) if ok and t not in row[4].split()]
        row[4] = (row[4] + " " + " ".join(extra)).strip()
for row in R + BARBACOA + more_recipes.R:
    rid,name,typ,mins,tags,ings,steps,keeps,freezes = row[:9]
    source = row[9] if len(row) > 9 else None
    ings = tweak(rid, ings)
    assert rid not in ids, rid
    if rid in IP: pass
    ids.add(rid)
    for part in ings.split():
        i = part.split(":")[0]
        assert i in ING, (name, i)
        used.add(i)
    if rid in IP:
        steps = steps + [IP[rid]]
        tags = tags + " ip"
    name = RENAME.get(rid, name)
    rec = {"id":rid,"name":name,"type":typ,"minutes":mins,"tags":tags.strip(),"ingredients":ings,"steps":steps,"keeps":keeps,"freezes":freezes}
    if source: rec["source"] = source
    recipes.append(rec)

EXTRA = {"soy":"y","teriyaki":"y","gochujang":"y","meatballs":"y","chips":"y","browniemix":"y","cakemix":"y","creamsoup":"y",
         "currycube":"y","pesto":"t","granola":"t","coconut":"k","redcurry":"f"}
EXTRA.update(more_recipes.EXTRA_ADD)
ing = {}
for k,v in ING.items():
    if k in used:
        assert k in MACROS, k
        ing[k] = v + [MACROS[k], EXTRA.get(k,"")]
about = ("Bowl and pasta dishes for bulk meal prep, with rough prices, for the Cart Meal Planner app. "
         "The app downloads this file each time it opens. "
         "ingredients: id -> [name, price of the whole package in USD, servings per package, flags, extra pantry words, [amount in a package, unit], [calories, protein g, carbs g, fat g in the whole package], more allergens]. "
         "Flags: m meat, c chicken, d milk, e egg, g wheat/gluten, n peanut, s shellfish. More allergens: t tree nut, f fish, y soy, z sesame, k coconut (typical of common US brands). "
         "Recipes: type is bowl, pasta or dessert; ingredients are ids with servings per serving (no number means 1); "
         "keeps is days in the fridge; freezes is true or false; source (optional) credits the recipe it is based on. "
         "Tags: a cuisine as named in the app, plus hp high protein, lc low carb, sc slow cooker, ip Instant Pot, af air fryer, oven needs an oven.")
lines = ['{', '  "updated": "2026-12-29T19:00",', '  "about": ' + json.dumps(about) + ',', '  "ingredients": {']
lines.append(",\n".join('    ' + json.dumps(k) + ': ' + json.dumps(v) for k,v in ing.items()))
lines += ['  },', '  "recipes": [']
lines.append(",\n".join('    ' + json.dumps(r, ensure_ascii=False) for r in recipes))
lines += ['  ]', '}']
text = "\n".join(lines) + "\n"
json.loads(text)
open("recipes.json","w",encoding="utf-8").write(text)
from collections import Counter
print(len(recipes), "recipes", dict(Counter(r["type"] for r in recipes)), len(ing), "ingredients", len(text), "bytes")
