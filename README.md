# Cart Meal Planner (Android)

Your meal planner as an Android app. GitHub builds the APK for you, so you don't need anything installed on your computer.

## 1. Put this project on GitHub

1. Sign in at github.com and create a new repository (for example `cart-meal-planner`). It can be private.
2. On the new repo's page, choose **uploading an existing file**.
3. Drag in everything from this folder, **including the `.github` folder**. It holds the build instructions, and on some computers it's hidden: on a Mac press Cmd+Shift+. in Finder, and on Windows turn on View > Hidden items.
4. Click **Commit changes**.

## 2. Get the APK

1. Open the repo's **Actions** tab. A "Build APK" run starts on its own and takes about 5 minutes.
2. When it shows a green check, open the run and download **cart-meal-planner-apk** under Artifacts.
3. It downloads as a .zip. Unzip it to get `cart-meal-planner.apk`.

If the run didn't start, go to Actions > Build APK > **Run workflow**.

## 3. Install it on your phone

1. Copy the APK to your phone, or download it there directly from GitHub.
2. Open it. Android will ask you to allow installs from that app (your browser or Files). Allow it.
3. Tap **Install**. Play Protect may warn about an unknown app. That's normal for apps you build yourself.

## 4. Using it

The app is free and works without any setup. It builds plans from 100+ built-in budget recipes, with estimated prices.

**Optional AI:** open **AI settings** at the bottom, paste an Anthropic API key (from console.anthropic.com), and pick a model. That turns on fridge photos, AI-made plans and recipes for AI meals. The app asks before every AI use and shows the cost.

## Making changes

Edit `www/index.html` (the app) or `www/recipes.js` (the recipes and prices) on GitHub. Every save to `main` builds a fresh APK. Download it from the repo's Releases page and install it over the old one. Your settings and last plan are kept.

## Notes

- This is a debug build, which is fine for your own phone but not for the Play Store.
- Keep the repo private if you ever put anything personal in it. Your API key is never stored in the code.
