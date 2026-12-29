/* Recipe list: checks a list (the built-in one or the one downloaded from GitHub)
   and gets it ready for the planner. A recipe or ingredient with a mistake is
   skipped, so one bad entry can't break the app. */
const DIET_OK = {
  "Vegetarian": f => !f.includes("m"),
  "Vegan": f => !/[mde]/.test(f),
  "Dairy-free": f => !f.includes("d"),
  "Gluten-free": f => !f.includes("g")
};
function buildData(json) {
  const errors = [], ING = {}, RECIPES = [], BYID = {};
  const src = json && typeof json === "object" ? json : {};
  for (const [id, v] of Object.entries(src.ingredients || {})) {
    if (!/^[a-z0-9]+$/.test(id) || !Array.isArray(v) || typeof v[0] !== "string" || !(+v[1] > 0) || !(+v[2] > 0) || (v[3] != null && !/^[mscdegn]*$/.test(v[3]))) { errors.push("ingredient " + id); continue; }
    ING[id] = [v[0].slice(0, 80), +v[1], +v[2], v[3] || "", typeof v[4] === "string" ? v[4].slice(0, 80) : ""];
  }
  for (const r of Array.isArray(src.recipes) ? src.recipes : []) {
    try {
      if (!r || typeof r.id !== "string" || !/^[a-z0-9-]{1,80}$/.test(r.id) || BYID[r.id]) throw 0;
      if (typeof r.name !== "string" || !r.name.trim()) throw 0;
      const meals = String(r.meals || "");
      if (!/^[bld]{1,3}$/.test(meals)) throw 0;
      const mins = +r.minutes;
      if (!(mins > 0 && mins < 2000)) throw 0;
      const items = String(r.ingredients || "").trim().split(/\s+/).map(s => {
        const [id, q] = s.split(":"), n = q == null ? 1 : +q;
        if (!ING[id] || !(n > 0 && n < 50)) throw 0;
        return { id, q: n };
      });
      const steps = (Array.isArray(r.steps) ? r.steps : []).filter(s => typeof s === "string" && s.trim()).map(s => s.trim().slice(0, 600));
      if (!items.length || !steps.length) throw 0;
      const flags = items.map(x => ING[x.id][3]).join("");
      const tags = new Set(String(r.tags || "").split(/\s(?=[A-Z]|hp\b|lc\b|sc\b|af\b|mw\b|oven\b)/).map(s => s.trim()).filter(Boolean));
      if (flags.includes("c")) tags.add("Chicken");
      if (flags.includes("s")) tags.add("Seafood");
      const rec = { id: r.id, name: r.name.trim().slice(0, 80), meals, mins, tags, items, flags, steps };
      RECIPES.push(rec);
      BYID[r.id] = rec;
    } catch (e) {
      errors.push("recipe " + (r && r.name ? r.name : "?"));
    }
  }
  return { ING, RECIPES, BYID, errors, updated: typeof src.updated === "string" ? src.updated : "" };
}
