# Cart Meal Planner (Android)

Enter a budget, a store, how many people and days, and get meals with a priced
grocery list. Free, from a built-in recipe list. AI is optional.

## Install (first time only)

1. On your phone, open the **Releases** page of this repo and tap **cart-meal-planner.apk**.
2. Open it and allow installs from your browser or Files when Android asks.
3. Tap **Install**. Play Protect may warn about an unknown app, which is normal
   for an app you built yourself.

If an older Cart Meal Planner is already on the phone and Android says the app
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

You only need a new APK if the app says **The newest version needs a new APK**.

## Adding recipes

Edit `recipes.json` on GitHub and commit. Each recipe is one line:

```json
{"id":"my-chili","name":"My chili","meals":"d","minutes":45,"tags":"American Soups sc","ingredients":"groundbeef:0.5 kidney cannedtom onion:0.5","steps":["First step.","Second step."]}
```

- `id`: unique, lowercase letters, numbers and dashes.
- `meals`: `b` breakfast, `l` lunch, `d` dinner, or several like `ld`.
- `tags`: a cuisine and cravings as named in the app, plus `hp` high protein,
  `lc` low carb, `sc` slow cooker, `af` air fryer, `mw` microwave, `oven`.
- `ingredients`: ids from the `ingredients` list, each with servings per person
  (`:0.5` is half a serving, no number means 1). Add a new ingredient there as
  `"id": ["Name (size)", package price, servings per package, flags, pantry words]`.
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
- `recipes.json`: recipes and prices.
- `scripts/`: build checks and publishing.
