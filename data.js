/* Recipe list: checks a list (the built-in one or the one downloaded from GitHub)
   and gets it ready for the app. A recipe or ingredient with a mistake is skipped,
   so one bad entry can't break the app. */
const DIET_OK = {
  "Dairy-free": f => !f.includes("d"),
  "Gluten-free": f => !f.includes("g")
};
const PROTEINS = {
  "Chicken": ["chicken", "chickenbreast", "rotisserie", "groundchicken"],
  "Ground turkey": ["groundturkey"],
  "Beef": ["groundbeef", "meatballs", "chuck", "roundroast", "sirloin", "flank", "ribeye", "brisket"],
  "Pork": ["pork", "groundpork", "porkshoulder", "porksirloin"]
};
const num = (x, lo, hi) => typeof x === "number" && isFinite(x) && x >= lo && x <= hi;
function buildData(json) {
  const errors = [], ING = {}, RECIPES = [], BYID = {};
  const src = json && typeof json === "object" ? json : {};
  for (const [id, v] of Object.entries(src.ingredients || {})) {
    if (!/^[a-z0-9]+$/.test(id) || !Array.isArray(v) || typeof v[0] !== "string" || !num(v[1], 0.01, 500) || !num(v[2], 0.01, 1000) || (v[3] != null && !/^[mscdegnf]*$/.test(v[3]))) { errors.push("ingredient " + id); continue; }
    const unit = Array.isArray(v[5]) && num(v[5][0], 0.01, 10000) && typeof v[5][1] === "string" ? [v[5][0], v[5][1].slice(0, 20)] : null;
    const mac = Array.isArray(v[6]) && v[6].length === 4 && v[6].every(n => num(n, 0, 100000)) ? v[6].slice() : null;
    const more = typeof v[7] === "string" && /^[tfyzk]*$/.test(v[7]) ? v[7] : "";
    ING[id] = [v[0].slice(0, 80), v[1], v[2], v[3] || "", typeof v[4] === "string" ? v[4].slice(0, 80) : "", unit, mac, more];
  }
  for (const r of Array.isArray(src.recipes) ? src.recipes : []) {
    try {
      if (!r || typeof r.id !== "string" || !/^[a-z0-9-]{1,80}$/.test(r.id) || BYID[r.id]) throw 0;
      if (typeof r.name !== "string" || !r.name.trim()) throw 0;
      if (!["bowl", "pasta", "dessert"].includes(r.type)) throw 0;
      if (!num(r.minutes, 1, 2000)) throw 0;
      const items = String(r.ingredients || "").trim().split(/\s+/).map(s => {
        const [id, q] = s.split(":"), n = q == null ? 1 : +q;
        if (!ING[id] || !(n > 0 && n < 50)) throw 0;
        return { id, q: n };
      });
      const steps = (Array.isArray(r.steps) ? r.steps : []).filter(s => typeof s === "string" && s.trim()).map(s => s.trim().slice(0, 700));
      if (!items.length || !steps.length) throw 0;
      const flags = [...new Set(items.map(x => ING[x.id][3] + ING[x.id][7]).join(""))].join("");
      const tags = new Set(String(r.tags || "").split(/\s(?=[A-Z]|hp\b|lc\b|sc\b|ip\b|af\b|oven\b)/).map(s => s.trim()).filter(Boolean));
      const proteins = Object.keys(PROTEINS).filter(p => items.some(x => PROTEINS[p].includes(x.id)));
      /* Estimated macros for one serving */
      let mac = [0, 0, 0, 0], known = true;
      for (const x of items) {
        const m = ING[x.id][6];
        if (!m) { known = false; continue; }
        for (let k = 0; k < 4; k++) mac[k] += x.q / ING[x.id][2] * m[k];
      }
      const rec = {
        id: r.id, name: r.name.trim().slice(0, 80), type: r.type, mins: r.minutes, tags, items, flags, steps, proteins,
        keeps: num(r.keeps, 1, 7) ? Math.round(r.keeps) : 4, freezes: r.freezes === true,
        macros: known ? mac.map(Math.round) : null,
        source: r.source && typeof r.source.name === "string" && /^https:\/\/[^\s"<>]+$/.test(r.source.url || "") ? { name: r.source.name.slice(0, 60), url: r.source.url.slice(0, 300) } : null
      };
      RECIPES.push(rec);
      BYID[r.id] = rec;
    } catch (e) {
      errors.push("recipe " + (r && r.name ? r.name : "?"));
    }
  }
  return { ING, RECIPES, BYID, errors, updated: typeof src.updated === "string" ? src.updated : "" };
}
