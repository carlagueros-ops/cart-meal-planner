// Makes www/starter.js from recipes.json: the recipe list built into the app,
// used until (and whenever) the app can't download the online list.
import fs from "node:fs";
const text = fs.readFileSync("recipes.json", "utf8");
const json = JSON.parse(text);
fs.writeFileSync("www/starter.js", "// Made from recipes.json by scripts/starter.mjs. Edit recipes.json, not this file.\nwindow.STARTER = " + JSON.stringify(json) + ";\n");
console.log(`starter.js: ${json.recipes.length} recipes`);
