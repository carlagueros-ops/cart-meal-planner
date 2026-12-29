# Bulk Mania (Android)

Cheap bulk meal prep. Pick how many servings, your budget and your store, and see
which bowl and pasta dishes cost the least to make, with a shopping list, amounts
for the batch, steps, storage tips and estimated macros. Free, from a built-in recipe
list. AI is optional.

About 425 dishes (bowls, pasta and noodles, with chicken, ground turkey, beef or pork),
including Chipotle-style burrito bowls, bibimbap, katsu curry and 81 bowls from the blogs on
[Punchfork's bowl list](https://www.punchfork.com/recipes/bowl), each made the way the original
recipe makes it and linked back to it. Tap **Pork** under Protein to see only pork dishes, or
type `no pork` (and `no bacon`) in the must-haves box to leave pork out. Swipe a dish sideways to hide it and the next-cheapest one
moves up to take its place. **Undo** brings it back, and **Bring back hidden dishes**
at the bottom of the list brings them all back. Hidden dishes stay hidden until then.

Type must-haves and foods to skip in plain words, like `chicken, rice, no mushrooms`
or `chicken or turkey`. A food on its own is a must-have, and every must-have has to
be in the dish. The line under the box shows what the app understood.

## Prep: buying and cooking

Check **Buy and prepare** on any dish to send it to the **Prep** tab (the folder tabs at the
top of the page). Uncheck it to take it back out and pick another; **Undo** puts it back.
In Prep, each dish shows its shopping list for the servings and store you picked. Type the
shelf price over any item while you shop and the dish total and the total for everything
update as you type. Your prices are kept for that store and used for the same item in your
other Prep dishes. Clear a price to go back to the estimate. **Amounts and steps** opens the
recipe for cooking.

## The farm and holiday decorations

The muscle chicken stands in front of a red barn on a farm: by day in light mode, under the
moon and stars in dark mode. Around holidays the app decorates it by itself, from the phone's
date: Christmas (Dec 1 to 26), New Year's (Dec 27 to Jan 2), Valentine's (Feb 7 to 14),
St. Patrick's (Mar 10 to 17), Easter (the week before Easter Sunday), the 4th of July
(Jun 28 to Jul 5), Halloween (Oct 17 to 31) and Thanksgiving (the week of Thanksgiving).
To preview one, add `#holiday=christmas` (or `newyear`, `valentines`, `stpatricks`, `easter`,
`july4`, `halloween`, `thanksgiving`) to the page address.

## Install (first time only)

1. On your phone, open the **Releases** page of this repo and tap **bulk-mania.apk**.
2. Open it and allow installs from your browser or Files when Android asks.
3. Tap **Install**. Play Protect may warn about an unknown app, which is normal
   for an app you built yourself.

If an older version (Cart Meal Planner or Bulk Mania) is already on the phone and Android says the app
isn't installed, uninstall the old one first (long-press its icon > Uninstall).
Each APK build is signed with a new throwaway key, so a new APK can't install
over an old one. You'll rarely need one, because the app updates itself.

## Updates

The app updates itself, like Fast Food Deals:

- **New versions:** every change pushed to `main` is built and published to the
  `app-pages` branch. When the app opens, it downloads the new version and shows
  **App update ready > Use it now**. If you don't tap it, it switches the next
  time you open the app. If a version fails to start, it goes back to the last
  one that worked and skips the broken one.
- **Recipes:** `recipes.json` in this repo is the recipe list. The app downloads
  it each time it opens, so new or edited recipes show up without an app update.
  The app keeps the last list it got, so it works offline.

You only need a new APK if the app says **The newest version needs a new APK**, or
to get a new home-screen icon or launch screen, which only change with a new APK.

## Adding recipes

Edit `recipes.json` on GitHub and commit. Each recipe is one line:

```json
{"id":"my-chili-bowls","name":"My chili bowls","type":"bowl","minutes":45,"tags":"American sc ip","ingredients":"groundbeef:0.5 kidney cannedtom onion:0.5 rice","steps":["First step.","Second step."],"keeps":4,"freezes":true}
```

- `id`: unique, lowercase letters, numbers and dashes.
- `type`: `bowl` or `pasta`.
- `tags`: a cuisine as named in the app, plus `hp` high protein, `lc` low carb,
  `sc` slow cooker, `ip` Instant Pot, `af` air fryer, `oven` needs an oven.
- `keeps`: days in the fridge. `freezes`: `true` or `false`.
- `source` (optional): `{"name": "Site", "url": "https://..."}` to credit the recipe
  a dish is based on.
- `ingredients`: ids from the `ingredients` list, each with servings per person
  (`:0.5` is half a serving, no number means 1). Add a new ingredient there as
  `"id": ["Name (size)", package price, servings per package, flags, pantry words,
  [amount in a package, unit], [calories, protein, carbs, fat in the whole package]]`.
  The unit is used for the batch amounts and the nutrition for the macros.
  Flags: `m` meat or fish, `s` seafood, `c` chicken, `d` dairy, `e` egg,
  `g` gluten, `n` peanut. The diet filters depend on them.

A recipe with a mistake is skipped by the app. The build also checks the file and
fails with a message saying what's wrong.

## Optional AI

Open **AI settings** at the bottom of the app and paste an Anthropic API key
(from console.anthropic.com). That turns on fridge photos, AI-made plans and
recipes for AI meals. The app asks before every AI use and shows the cost.

## Files

- `www/`: the app pages (`index.html`, `data.js`, `updater.js`).
- `recipes.json`: recipes and prices, built by `scripts/build_recipes.py`, `scripts/more_recipes.py`
  and `scripts/new_bowls.py` (burrito bowls, bibimbap, katsu curry), and
  `scripts/punchfork_bowls.py` (the Punchfork bowls: original amounts per serving, steps in our
  own words, a link to each original).
- `scripts/`: build checks and publishing.
- `icon/`: the logo. `python3 icon/art.py` draws the chicken and the Android icon and launch
  screen layers, and `node icon/render.mjs` turns those into the PNGs in `icon/android/res`,
  which the build copies into the app. `python3 icon/scene.py` draws the app header: the
  chicken, the farm by day and night, and the holiday decorations in `www/deco/`.
- `www/fonts/`: Big Shoulders, Big Shoulders Stencil and Rubik (SIL Open Font License).
