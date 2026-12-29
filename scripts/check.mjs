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
  const d = ctx.d, n = { b: 0, l: 0, d: 0 };
  d.RECIPES.forEach(r => { for (const m of r.meals) n[m]++; });
  if (d.errors.length) fail(`recipes.json has mistakes in: ${d.errors.join(", ")}`);
  if (!/^\d{4}-\d\d-\d\d/.test(json.updated || "")) fail(`recipes.json needs "updated" as a date like 2026-12-29`);
  console.log(`Recipes: ${d.RECIPES.length} (breakfast ${n.b}, lunch ${n.l}, dinner ${n.d}), ingredients: ${Object.keys(d.ING).length}`);
} catch (e) { fail(`recipes.json couldn't be read: ${e.message}`); }
if (failed) process.exit(1);
console.log("Page scripts and recipes look fine.");
