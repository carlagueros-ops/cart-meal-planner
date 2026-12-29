// Fails the build if a page script has a syntax error, or recipes.json has a mistake.
import fs from "node:fs";
import vm from "node:vm";
const dir = "www";
let failed = false;
const fail = msg => { failed = true; console.error(msg); };
const compile = (code, name) => {
  try { new vm.Script(code, { filename: name }); } catch (e) { fail(`Syntax error in ${name}: ${e.message}`); }
};
for (const f of fs.readdirSync(dir)) if (f.endsWith(".js")) compile(fs.readFileSync(`${dir}/${f}`, "utf8"), f);
const html = fs.readFileSync(`${dir}/index.html`, "utf8");
[...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].forEach((m, i) => compile(m[1], `index.html inline script ${i + 1}`));
for (const m of html.matchAll(/<script src="([^"]+)"><\/script>/g)) {
  if (!fs.existsSync(`${dir}/${m[1]}`)) fail(`index.html loads ${m[1]}, which is missing`);
}
try {
  const json = JSON.parse(fs.readFileSync("recipes.json", "utf8"));
  const ctx = { json };
  vm.runInNewContext(fs.readFileSync(`${dir}/data.js`, "utf8") + ";this.d = buildData(json);", ctx);
  const d = ctx.d, n = { bowl: 0, pasta: 0, dessert: 0 };
  d.RECIPES.forEach(r => { n[r.type]++; });
  const noMacros = d.RECIPES.filter(r => !r.macros).map(r => r.name);
  if (noMacros.length) fail(`No macros for: ${noMacros.join(", ")} (an ingredient is missing nutrition)`);
  if (d.errors.length) fail(`recipes.json has mistakes in: ${d.errors.join(", ")}`);
  if (!/^\d{4}-\d\d-\d\d/.test(json.updated || "")) fail(`recipes.json needs "updated" as a date like 2026-12-29`);
  console.log(`Recipes: ${d.RECIPES.length} (bowls ${n.bowl}, pasta ${n.pasta}, desserts ${n.dessert}), ingredients: ${Object.keys(d.ING).length}`);
} catch (e) { fail(`recipes.json couldn't be read: ${e.message}`); }
if (failed) process.exit(1);
console.log("Page scripts and recipes look fine.");
