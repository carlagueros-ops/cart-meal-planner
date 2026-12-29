# Chipotle-style burrito bowls, bibimbap and katsu curry for Bulk Mania. Imported by build_recipes.py.
# Proteins: chicken, ground turkey or beef only. Every burrito bowl has meat, rice, beans, salsa,
# guacamole, cheese and sour cream.
import re

# ---------- New ingredients: [name, package price, servings per package, flags, pantry words, [amount, unit]] ----------
ING_ADD = {
  "avocado":["Avocados (4)",3.50,8,"","avocado,guacamole,guac",[4,"avocados"]],
  "quesofresco":["Queso fresco (10 oz)",3.00,8,"d","queso fresco,cotija",[10,"oz"]],
  "brownrice":["Brown rice (2 lb)",2.50,12,"","brown rice",[4.5,"cups dry"]],
  "beansprouts":["Bean sprouts (12 oz)",2.00,4,"","bean sprout",[12,"oz"]],
}
# Nutrition for the whole package: [calories, protein g, carbs g, fat g]
MACROS_ADD = {"avocado":[908,11,47,84], "quesofresco":[800,50,10,60], "brownrice":[3430,81,707,30], "beansprouts":[102,10,20,1]}
EXTRA_ADD = {}

R = []
def merge(*parts):
    """Join ingredient lists, adding up an ingredient that shows up more than once."""
    q = {}
    for p in parts:
        for tok in p.split():
            i, _, n = tok.partition(":")
            q[i] = q.get(i, 0) + (float(n) if n else 1.0)
    return " ".join(i if abs(n - 1) < 1e-9 else f"{i}:{round(n, 4):g}" for i, n in q.items())
def add(name, minutes, tags, ings, steps, keeps, freezes):
    R.append([re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-"), name, "bowl", minutes, tags, ings, steps, keeps, freezes])

# ---------- Chipotle-style burrito bowls ----------
RICE = {
  "white": ("rice cilantro:0.25 lime:0.25", "Cook the rice, then fold in the lime juice, chopped cilantro and a pinch of salt."),
  "brown": ("brownrice cilantro:0.25 lime:0.25", "Cook the brown rice as the bag says (about 40 minutes), then fold in the lime juice, chopped cilantro and a pinch of salt."),
  "red": ("rice tomatopaste:0.25 onion:0.125 garlic:0.5 chickenbroth:0.5",
          "For red rice, soften some diced onion in oil for 3 minutes, add the rice and toast it 2 minutes, then stir in the tomato paste and garlic. "
          "Add the broth plus enough water to make the liquid the rice bag calls for, cover and cook on low until tender, about 18 minutes."),
}
BEANS = {"black": ("blackbeans:0.5", "black beans"), "pinto": ("pintos:0.5", "pinto beans")}
FRESH = "onion:0.125 jalapeno:0.25 cilantro:0.125 lime:0.125"
SALSA = {
  "pico": ("tomato:0.5 " + FRESH, "For the pico de gallo, mix the diced tomatoes with diced onion, minced jalapeño, chopped cilantro, a squeeze of lime and salt.", "pico de gallo"),
  "corn": ("corn:0.5 " + FRESH, "For the corn salsa, char the corn in a hot dry pan for about 5 minutes, then mix it with diced onion, minced jalapeño, chopped cilantro, a squeeze of lime and salt.", "corn salsa"),
  "pineapple": ("pineapple:0.5 " + FRESH, "For the pineapple salsa, chop the drained pineapple and mix it with diced onion, minced jalapeño, chopped cilantro, a squeeze of lime and salt.", "pineapple salsa"),
  "verde": ("salsaverde:0.5", "", "salsa verde"),
  "red": ("salsa:0.5", "", "red salsa"),
}
GUAC = ("avocado lime:0.25 onion:0.125 cilantro:0.125",
        "For the guacamole, mash the avocados with lime juice, a little diced onion, chopped cilantro and salt. Press plastic wrap right onto it so it stays green.")
CHEESE = {"jack": ("cheese", "shredded cheese"), "fresco": ("quesofresco", "crumbled queso fresco")}

def burrito(name, minutes, tags, meat, meat_steps, label, rice="white", beans="black", salsa="pico", cheese="jack", beans_cooked=False):
    # rice=None: the meat steps cook the rice too (Instant Pot), so only its ingredients are added here
    r_ing, r_step = RICE[rice] if rice else (RICE["white"][0], "")
    b_ing, b_label = BEANS[beans]
    s_ing, s_step, s_label = SALSA[salsa]
    c_ing, c_label = CHEESE[cheese]
    steps = ([r_step] if r_step else []) + list(meat_steps)
    if not beans_cooked:
        steps.append(f"Warm the {b_label} in their liquid with a pinch of cumin and salt.")
    if s_step: steps.append(s_step)
    steps += [GUAC[1],
              f"Build the bowls: rice, beans, {label}, {s_label}, sour cream, {c_label} and guac. "
              "For meal prep, pack the salsa, sour cream and guac on the side and add them after reheating; the rest freezes."]
    add(name, minutes, ("Mexican " + tags).strip(), merge(meat, r_ing, b_ing, s_ing, GUAC[0], c_ing, "sourcream:0.5"), steps, 3, True)

ADOBO = "Mash the chipotles with the garlic, a little oil, cumin, oregano and salt."
CHICKEN_SEAR = "Cook the thighs in a hot oiled skillet or grill pan, 5 to 6 minutes per side, until 165°F. Rest 5 minutes, then chop."
STEAK_SEAR = "Sear the steak in a very hot oiled skillet, 3 to 5 minutes per side, until 145°F. Rest 5 minutes, then dice it small."

burrito("Loaded adobo chicken burrito bowls", 45, "af", "chicken:0.75 chipotle:0.375 garlic",
        [ADOBO + " Coat the chicken thighs and let them sit 30 minutes, or overnight in the fridge.",
         CHICKEN_SEAR + " Or air fry at 380°F, 16 to 20 minutes."], "adobo chicken")
burrito("Adobo chicken burrito bowls with corn salsa", 55, "af", "chicken:0.75 chipotle:0.375 garlic",
        [ADOBO + " Coat the chicken thighs and let them sit 30 minutes, or overnight in the fridge.",
         CHICKEN_SEAR + " Or air fry at 380°F, 16 to 20 minutes."], "adobo chicken", rice="brown", beans="pinto", salsa="corn")
burrito("Loaded steak burrito bowls", 40, "", "sirloin chipotle:0.375 garlic",
        [ADOBO + " Coat the steak and let it sit 30 minutes, or overnight in the fridge.", STEAK_SEAR], "steak")
burrito("Steak burrito bowls with salsa verde", 50, "", "sirloin chipotle:0.375 garlic",
        [ADOBO + " Coat the steak and let it sit 30 minutes, or overnight in the fridge.", STEAK_SEAR], "steak",
        rice="brown", beans="pinto", salsa="verde", cheese="fresco")
burrito("Loaded barbacoa burrito bowls", 315, "sc ip", "chuck:0.75 chipotle:0.375 garlic:1.5 lime:0.5 vinegar:0.25 beefbroth:0.25 onion:0.125",
        ["Blend the chipotles, garlic, lime juice, vinegar, broth, cumin, oregano and salt into a sauce.",
         "Put the chuck roast in 3-inch chunks in the slow cooker with some diced onion, pour the sauce over and cook on low 8 hours or high 5, until it shreds easily. Shred it in the juices.",
         "Instant Pot: cook on High pressure for 60 minutes, then natural release 15 minutes."], "barbacoa", beans="pinto", cheese="fresco")
burrito("Loaded chicken al pastor burrito bowls", 45, "", "chicken:0.75 pineapple:0.5 chipotle:0.25 orangejuice:0.25 garlic vinegar:0.125",
        ["Blend the chipotles, garlic, orange juice, vinegar, a splash of the pineapple juice, chili powder, cumin, oregano and salt. Coat the chicken thighs and let them sit 30 minutes, or overnight in the fridge.",
         "Cook the thighs in a hot oiled skillet, 5 to 6 minutes per side, until 165°F, then chop. Sear the drained pineapple in the same pan until browned, about 4 minutes, and toss it with the chicken."],
        "al pastor chicken and pineapple", salsa="verde")
burrito("Loaded carne asada burrito bowls", 45, "", "sirloin orangejuice:0.25 lime:0.5 garlic cilantro:0.125",
        ["Mix the orange juice, lime juice, garlic, a little chopped cilantro, oil, cumin and salt. Marinate the steak 30 minutes to 4 hours in the fridge.", STEAK_SEAR],
        "carne asada", salsa="corn")
burrito("Loaded chicken tinga burrito bowls", 35, "", "rotisserie:0.75 chipotle:0.25 cannedtom:0.375 onion:0.25 garlic:0.5",
        ["Cook the sliced onion in oil until soft, 5 minutes. Add the garlic, chopped chipotles, tomatoes, oregano and a splash of water, and simmer 10 minutes. Blend it smooth if you like.",
         "Stir in the shredded rotisserie chicken and simmer until thick and hot (165°F), about 5 minutes."], "chicken tinga", cheese="fresco")
burrito("Loaded honey chipotle chicken burrito bowls", 40, "", "chicken:0.75 chipotle:0.25 honey:0.5 lime:0.25 garlic",
        ["Mash the chipotles with the garlic, honey, lime juice, a little oil, cumin and salt. Coat the chicken thighs and let them sit 15 minutes.",
         "Cook the thighs in a hot oiled skillet, 5 to 6 minutes per side, until 165°F and caramelized, then chop."], "honey chipotle chicken", salsa="corn")
burrito("Loaded chili-lime chicken burrito bowls", 50, "", "chickenbreast:0.6 lime:0.5 garlic:0.5",
        ["Toss the chicken breast, cut in bites, with the lime juice, garlic, a little oil, chili powder, cumin and salt. Let it sit 15 minutes.",
         "Cook the chicken in a hot oiled skillet in batches until browned and 165°F, about 6 minutes."], "chili-lime chicken", rice="brown", beans="pinto")
burrito("Loaded pollo asado burrito bowls", 45, "oven af", "chicken:0.75 orangejuice:0.25 lime:0.25 garlic chipotle:0.125",
        ["Mix the orange juice, lime juice, garlic, a minced chipotle, a little oil, cumin, oregano, paprika and salt. Marinate the chicken thighs 30 minutes to overnight in the fridge.",
         "Roast on a lined sheet pan at 425°F until charred at the edges and 165°F, 20 to 25 minutes, then chop. Or air fry at 380°F, 16 to 20 minutes."],
        "pollo asado", beans="pinto", salsa="red", cheese="fresco")
burrito("Loaded chicken fajita burrito bowls", 35, "", "chicken:0.75 taco pepper:0.75 onion:0.5",
        ["Slice the chicken thighs into strips and toss with the taco seasoning and a little oil.",
         "Cook the chicken in a hot skillet in batches until 165°F, 6 to 8 minutes, and set it aside. Cook the sliced peppers and onion in the same pan until soft and charred at the edges, 6 to 8 minutes, then toss with the chicken."],
        "chicken fajitas")
burrito("Loaded steak fajita burrito bowls", 35, "", "sirloin chipotle:0.25 lime:0.25 garlic:0.5 pepper:0.75 onion:0.5",
        ["Mash the chipotles with the garlic, lime juice, a little oil, cumin and salt, and toss with the steak sliced in thin strips.",
         "Sear the steak in a very hot skillet in batches until 145°F, 2 to 3 minutes per batch, and set it aside. Cook the sliced peppers and onion in the same pan until soft and charred, 6 to 8 minutes, then toss with the steak."],
        "steak fajitas", beans="pinto", salsa="red")
burrito("Loaded beef taco burrito bowls", 30, "", "groundbeef taco",
        ["Brown the beef in a large pan, breaking it up, until 160°F, about 8 minutes. Drain the fat, add the taco seasoning and water as the packet says, and simmer 5 minutes."],
        "taco beef", beans="pinto", salsa="red")
burrito("Loaded turkey taco burrito bowls", 50, "", "groundturkey taco",
        ["Brown the turkey in a large pan, breaking it up, until 165°F, about 8 minutes. Add the taco seasoning and water as the packet says, and simmer 5 minutes."],
        "taco turkey", rice="brown")
burrito("Chipotle turkey burrito bowls with corn salsa", 30, "", "groundturkey chipotle:0.25 rotel:0.375 garlic:0.5",
        ["Brown the turkey with the garlic, breaking it up, until 165°F, about 8 minutes. Stir in the chopped chipotles, the tomatoes with green chiles and a pinch of cumin, and simmer until thick, about 5 minutes."],
        "chipotle turkey", salsa="corn", cheese="fresco")
burrito("Chipotle beef burrito bowls with red rice", 40, "", "groundbeef chipotle:0.25 tomatopaste:0.125 garlic:0.5",
        ["Brown the beef with the garlic, breaking it up, until 160°F, about 8 minutes. Drain the fat, stir in the chopped chipotles, tomato paste, cumin and a splash of water, and simmer 5 minutes."],
        "chipotle beef", rice="red", beans="pinto")
burrito("Loaded salsa verde chicken burrito bowls", 195, "sc ip", "chicken:0.75 salsaverde",
        ["Put the chicken thighs in the slow cooker with cumin and salt, pour the salsa verde over and cook on low 6 hours or high 3, until 165°F and tender. Shred it in the sauce.",
         "Instant Pot: cook with 1/4 cup of water on High pressure for 10 minutes, natural release 10 minutes, then shred."],
        "salsa verde chicken", beans="pinto", salsa="verde", cheese="fresco")
burrito("Loaded cilantro-lime chicken burrito bowls", 40, "", "chickenbreast:0.6 lime:0.5 cilantro:0.125 garlic:0.5",
        ["Mix the lime juice, garlic, a little chopped cilantro, oil, cumin and salt, and coat the chicken breasts. Let them sit 15 minutes.",
         "Cook in a hot oiled skillet, 5 to 7 minutes per side, until 165°F. Rest 5 minutes and slice."], "cilantro-lime chicken", salsa="corn")
burrito("Loaded chicken carnitas burrito bowls", 50, "oven", "chicken:0.75 orangejuice:0.25 lime:0.25 onion:0.25 garlic",
        ["Put the chicken thighs in a pot with the orange juice, lime juice, the onion in quarters, smashed garlic, cumin, oregano, salt and 1/2 cup of water. Cover and simmer until 165°F and tender, about 25 minutes.",
         "Shred the chicken, spread it on a sheet pan with a few spoonfuls of the cooking liquid and broil until crisp at the edges, 4 to 6 minutes."],
        "chicken carnitas", salsa="verde")
burrito("Instant Pot loaded chicken burrito bowls", 40, "ip", "chicken:0.75 taco:0.5 salsa:0.75 chickenbroth:0.5",
        ["On Sauté, brown the chicken thighs, cut in bites, with the taco seasoning in a little oil for 3 minutes.",
         "Pour in the broth and scrape up the browned bits, then add the rinsed rice, the salsa and the drained beans in layers without stirring, so nothing burns on the bottom. Cook on High pressure for 10 minutes, natural release 10 minutes, and check the chicken is 165°F. Fill the pot no more than halfway; a big batch may need an 8-quart pot or 2 rounds.",
         "Fold in the lime juice and chopped cilantro."],
        "chicken", rice=None, beans_cooked=True)
burrito("Sheet-pan chicken fajita burrito bowls", 50, "oven", "chickenbreast:0.6 pepper:0.75 onion:0.5 lime:0.5 garlic:0.5",
        ["Heat the oven to 425°F. Toss the sliced chicken breast, peppers and onion with the lime juice, garlic, oil, chili powder, cumin and salt.",
         "Spread on 2 lined sheet pans and roast until the chicken is 165°F and the vegetables are charred at the edges, 20 to 25 minutes."],
        "chicken and peppers", rice="brown", beans="pinto", salsa="corn", cheese="fresco")
burrito("Double-meat burrito bowls with chicken and steak", 45, "", "chicken:0.4 sirloin:0.5 chipotle:0.375 garlic",
        [ADOBO + " Coat the chicken thighs and the steak and let them sit 30 minutes.",
         "Cook the thighs in a hot oiled skillet, 5 to 6 minutes per side, until 165°F, and sear the steak 3 to 5 minutes per side until 145°F. Rest 5 minutes, then chop both."],
        "chicken and steak")
burrito("Steak burrito bowls with pineapple salsa", 35, "", "sirloin garlic:0.5 lime:0.25",
        ["Rub the steak with the garlic, a little oil, chili powder, cumin and salt.",
         "Sear in a very hot skillet, 3 to 5 minutes per side, until 145°F. Squeeze lime over it, rest 5 minutes and dice."],
        "chili-rubbed steak", salsa="pineapple", cheese="fresco")
burrito("Honey chipotle turkey burrito bowls", 50, "", "groundturkey chipotle:0.25 honey:0.375 lime:0.25 garlic:0.5",
        ["Brown the turkey with the garlic, breaking it up, until 165°F, about 8 minutes. Stir in the chopped chipotles, honey, lime juice, cumin and a splash of water, and simmer until glossy, 3 minutes."],
        "honey chipotle turkey", rice="brown", beans="pinto")
burrito("Red rice chicken burrito bowls", 40, "", "chicken:0.75 taco",
        ["Toss the chicken thighs, cut in bites, with the taco seasoning and a little oil, then cook in a hot skillet in batches until browned and 165°F, 8 to 10 minutes."],
        "taco chicken", rice="red", salsa="red", cheese="fresco")
burrito("Slow cooker chipotle beef burrito bowls", 315, "sc", "roundroast:0.75 chipotle:0.375 cannedtom:0.375 onion:0.25 garlic",
        ["Put the beef roast in the slow cooker with the sliced onion, garlic, chopped chipotles, tomatoes, cumin, oregano and salt. Cook on low 8 hours or high 5, until it shreds easily.",
         "Shred the beef in the sauce."], "chipotle beef", rice="brown", salsa="corn")
burrito("Quick rotisserie chicken burrito bowls", 25, "", "rotisserie:0.75 lime:0.25",
        ["Pull the rotisserie chicken off the bone and warm it in a pan with a splash of water, the lime juice, cumin and chili powder until hot (165°F)."], "chicken")
burrito("Salsa verde turkey burrito bowls", 30, "", "groundturkey salsaverde:0.75",
        ["Brown the turkey, breaking it up, until 165°F, about 8 minutes. Stir in the salsa verde and a pinch of cumin, and simmer 5 minutes."],
        "salsa verde turkey", beans="pinto", salsa="corn", cheese="fresco")

# ---------- Bibimbap ----------
NAMUL = {
  "spinach": ("spinach:0.5", "Blanch the spinach 30 seconds, rinse in cold water, squeeze it dry and toss with a little sesame oil, garlic and salt."),
  "sprouts": ("beansprouts:0.5", "Boil the bean sprouts 2 minutes, drain and toss with a little sesame oil and salt."),
  "carrots": ("carrots:0.25", "Sauté the carrots, cut in thin matchsticks, in a little oil with a pinch of salt for 2 minutes."),
  "zucchini": ("zucchini:0.5", "Sauté the zucchini, cut in thin matchsticks, in a little oil with a pinch of salt for 2 minutes."),
  "mushrooms": ("mushrooms:0.5", "Sauté the sliced mushrooms in a little oil with a splash of soy sauce until browned, about 4 minutes."),
  "cucumber": ("cucumber:0.375", "Cut the cucumber in thin matchsticks."),
}
BIB_SAUCE = ("gochujang:0.75 sesameoil:0.5 brownsugar:0.25 garlic:0.5",
             "Stir the gochujang, sesame oil, brown sugar, garlic and a splash of water into a sauce.")
BIB_EGG = ("eggs:0.5", "Fry an egg for each bowl when you eat it. For meal prep, make jammy eggs instead: boil 7 minutes, cool in ice water and peel; they keep 4 days.")

def bibimbap(name, minutes, tags, meat, meat_step, label, veg, base="rice"):
    if base == "rice":
        b_ing, b_step = "rice", "Cook the rice."
    elif base == "crispy":
        b_ing, b_step = "rice", "Cook the rice. Heat the oven to 450°F, spread the rice on 2 well-oiled sheet pans, press it flat and bake until crisp and golden underneath, 20 to 25 minutes."
    else:
        b_ing, b_step = "cauli", "Cook the cauliflower rice in a hot oiled pan until tender, 5 to 6 minutes, and season with salt."
    steps = [b_step] + [NAMUL[v][1] for v in veg] + [meat_step, BIB_SAUCE[1], BIB_EGG[1],
             f"Arrange the vegetables and {label} over the {'cauliflower rice' if base == 'cauli' else 'rice'}, add the egg, and top with the sauce, sesame seeds and green onion."]
    ings = merge(meat, b_ing, *[NAMUL[v][0] for v in veg], BIB_SAUCE[0], BIB_EGG[0], "sesameseeds:0.25 greenonion:0.25")
    add(name, minutes, ("Korean " + tags).strip(), ings, steps, 3, False)

bibimbap("Bulgogi beef bibimbap", 50, "", "sirloin soy:0.75 brownsugar:0.5 sesameoil:0.25 garlic",
         "Slice the steak paper-thin (freezing it 20 minutes first makes this easy) and marinate 15 minutes in the soy sauce, brown sugar, sesame oil, garlic and black pepper. Sear in a very hot pan in batches until browned and cooked through, 1 to 2 minutes per batch.",
         "bulgogi beef", ["spinach", "sprouts", "carrots", "zucchini"])
bibimbap("Gochujang chicken bibimbap", 45, "", "chicken:0.75 gochujang:0.375 honey:0.375 soy:0.25 garlic:0.5",
         "Mix the gochujang, honey, soy sauce and garlic. Cook the chicken thighs, cut in bites, in a hot oiled pan until 165°F, 8 to 10 minutes, then stir in the sauce and cook until sticky, 2 minutes.",
         "gochujang chicken", ["spinach", "carrots", "mushrooms", "cucumber"])
bibimbap("Chicken bulgogi bibimbap", 45, "", "chickenbreast:0.6 soy:0.75 brownsugar:0.5 sesameoil:0.25 garlic",
         "Slice the chicken breast thin and marinate 15 minutes in the soy sauce, brown sugar, sesame oil and garlic. Cook in a hot oiled pan in batches until 165°F, about 5 minutes.",
         "chicken", ["spinach", "sprouts", "carrots", "zucchini"])
bibimbap("Ground turkey bibimbap", 40, "", "groundturkey soy:0.5 brownsugar:0.25 sesameoil:0.25 garlic",
         "Brown the turkey with the garlic, breaking it up, until 165°F, about 8 minutes. Stir in the soy sauce, brown sugar and sesame oil and cook 2 minutes.",
         "turkey", ["spinach", "carrots", "zucchini", "cucumber"])
bibimbap("Sheet-pan crispy rice bibimbap", 55, "oven", "groundbeef soy:0.5 brownsugar:0.25 sesameoil:0.25 garlic",
         "Brown the beef with the garlic, breaking it up, until 160°F, about 8 minutes. Drain the fat, stir in the soy sauce, brown sugar and sesame oil and cook 2 minutes.",
         "beef", ["spinach", "sprouts", "carrots", "cucumber"], base="crispy")
bibimbap("Spicy beef and mushroom bibimbap", 40, "", "groundbeef gochujang:0.25 soy:0.25 garlic",
         "Brown the beef with the garlic, breaking it up, until 160°F, about 8 minutes. Drain the fat, stir in the gochujang, soy sauce and a splash of water and cook 2 minutes.",
         "spicy beef", ["spinach", "carrots", "mushrooms", "zucchini"])
bibimbap("Turkey bibimbap with cauliflower rice", 35, "", "groundturkey soy:0.5 sesameoil:0.25 garlic",
         "Brown the turkey with the garlic, breaking it up, until 165°F, about 8 minutes. Stir in the soy sauce and sesame oil and cook 2 minutes.",
         "turkey", ["spinach", "sprouts", "carrots", "zucchini"], base="cauli")

# ---------- Katsu curry and Japanese curry ----------
CURRY = ("currycube onion:0.5 carrots:0.25 potatoes:0.25", [
  "For the curry, cook the sliced onions in oil until soft and lightly golden, about 8 minutes. Add the carrots and potatoes in bite-size chunks and the water the curry box calls for, and simmer until tender, about 15 minutes.",
  "Turn off the heat, stir in the curry roux until it melts, then simmer on low, stirring, until thick, about 5 minutes. Curry roux has wheat, and some brands have soy or milk, so check the box if that matters."])
PANKO = "Toast the panko in a pan with a few spoonfuls of oil, stirring, until golden, 3 to 4 minutes."
KATSU_PREP = "For meal prep, keep the katsu apart from the curry and re-crisp it at 400°F in the oven or air fryer for 5 to 8 minutes."

def katsu(name, minutes, tags, ings, katsu_steps, freezes=False):
    steps = list(katsu_steps) + CURRY[1] + ["Slice the katsu and serve it over the rice with the curry.", KATSU_PREP]
    add(name, minutes, ("Japanese " + tags).strip(), merge(ings, CURRY[0], "rice"), ["Cook the rice."] + steps, 4, freezes)

katsu("Baked chicken katsu curry", 50, "oven af", "chickenbreast:0.6 flour eggs:0.1875 breadcrumbs:1.5",
      ["Heat the oven to 425°F and set a rack on a lined sheet pan. " + PANKO,
       "Pound the chicken breasts to an even 1/2 inch. Season with salt and pepper, dust with flour, dip in beaten egg, then press into the toasted panko.",
       "Bake on the rack until 165°F inside, 15 to 20 minutes. Or air fry at 380°F in batches, 10 to 12 minutes."])
katsu("Crispy chicken thigh katsu curry", 50, "", "chicken:0.75 flour eggs:0.1875 breadcrumbs:1.5",
      ["Season the boneless chicken thighs with salt and pepper, dust with flour, dip in beaten egg and press into the panko.",
       "Shallow-fry in 1/2 inch of oil at 350°F, 4 to 5 minutes per side, until golden and 165°F. Drain on a rack."])
katsu("Beef menchi katsu curry", 55, "oven af", "groundbeef onion:0.25 eggs:0.1875 breadcrumbs:1.875 flour",
      ["Cook the finely diced onion in a little oil until soft, 5 minutes, and let it cool.",
       "Mix the beef with the onion, 1 egg, a handful of the panko, salt, pepper and a pinch of nutmeg. Shape 8 to 10 oval patties about 3/4 inch thick and chill 15 minutes.",
       "Heat the oven to 425°F and set a rack on a lined sheet pan. " + PANKO,
       "Dust the patties with flour, dip in the rest of the beaten egg and coat with the toasted panko. Bake on the rack until 160°F inside, 18 to 22 minutes. Or air fry at 380°F, 12 to 15 minutes."])
katsu("Turkey menchi katsu curry", 55, "oven af", "groundturkey onion:0.25 eggs:0.1875 breadcrumbs:1.875 flour",
      ["Cook the finely diced onion in a little oil until soft, 5 minutes, and let it cool.",
       "Mix the turkey with the onion, 1 egg, a handful of the panko, salt, pepper and a pinch of nutmeg. Shape 8 to 10 oval patties about 3/4 inch thick and chill 15 minutes.",
       "Heat the oven to 425°F and set a rack on a lined sheet pan. " + PANKO,
       "Dust the patties with flour, dip in the rest of the beaten egg and coat with the toasted panko. Bake on the rack until 165°F inside, 18 to 22 minutes. Or air fry at 380°F, 12 to 15 minutes."])
katsu("Steak katsu curry", 45, "", "sirloin flour eggs:0.1875 breadcrumbs:1.5",
      ["Pound the steak to 1/2 inch and cut it into 8 pieces. Season with salt and pepper, dust with flour, dip in beaten egg and press into the panko.",
       "Shallow-fry in 1/2 inch of oil at 375°F until golden and 145°F, about 2 minutes per side. Rest on a rack 3 minutes."])

add("Japanese beef curry bowls", 120, "Japanese sc ip", "chuck:0.75 currycube onion:0.75 carrots:0.375 potatoes:0.375 rice", [
  "Brown the beef chuck, cut in 1 1/2-inch chunks, in oil in batches. Add the sliced onions and cook until soft, about 8 minutes.",
  "Add the water the curry box calls for, cover and simmer until the beef is tender, about 1 1/2 hours. Add the carrots and potatoes in chunks for the last 20 minutes.",
  "Turn off the heat, stir in the curry roux until it melts, then simmer on low, stirring, until thick, about 5 minutes. Curry roux has wheat, and some brands have soy or milk, so check the box if that matters.",
  "Cook the rice and spoon the curry over it.",
  "Slow cooker: put the browned beef, onions, carrots, potatoes and water in and cook on low 8 hours, then stir in the roux for the last 30 minutes.",
  "Instant Pot: cook on High pressure for 30 minutes, natural release 10 minutes, then stir in the roux on Sauté."], 4, True)
add("Japanese ground beef curry bowls", 30, "Japanese", "groundbeef currycube:0.75 onion:0.5 carrots:0.25 peas:0.5 ketchup:0.25 rice", [
  "Cook the rice.",
  "Brown the beef with the finely diced onion and grated carrots, breaking it up, until 160°F, about 10 minutes. Drain the fat.",
  "Add the peas and 2 1/2 cups of water and simmer 5 minutes. Turn off the heat, stir in the curry roux and ketchup until melted, then simmer until thick, about 3 minutes. Curry roux has wheat, and some brands have soy or milk, so check the box if that matters.",
  "Spoon over the rice."], 4, True)
add("Japanese ground turkey curry bowls", 40, "Japanese", "groundturkey currycube onion:0.5 carrots:0.25 potatoes:0.25 rice", [
  "Cook the rice.",
  "Brown the turkey with the sliced onions, breaking it up, until 165°F, about 8 minutes.",
  "Add the carrots and potatoes in small chunks and the water the curry box calls for, and simmer until tender, about 15 minutes.",
  "Turn off the heat, stir in the curry roux until it melts, then simmer on low, stirring, until thick, about 5 minutes. Curry roux has wheat, and some brands have soy or milk, so check the box if that matters.",
  "Spoon over the rice."], 4, True)
add("Hamburg steak curry bowls", 45, "Japanese", merge("groundbeef onion:0.25 eggs:0.0625 breadcrumbs:0.375", CURRY[0], "rice"), [
  "Cook the rice.",
  "Soften some finely diced onion in a little oil and let it cool. Mix it with the beef, egg, panko, salt, pepper and a pinch of nutmeg, and shape 8 oval patties.",
  "Sear the patties in a hot oiled pan, 3 to 4 minutes per side, then cover and cook on low until 160°F, about 5 minutes more.",
  CURRY[1][0].replace("cook the sliced onions", "cook the rest of the onion, sliced,"), CURRY[1][1],
  "Serve the patties over the rice with the curry."], 4, True)
