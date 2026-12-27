// Rafena link check — paste into javascript_tool on a tab already on https://www.rafena.com/
//
// WHY THIS EXISTS (27 Dec 2026): the obvious check — fetch the page and look for
// "העמוד לא נמצא" in the body — marks EVERY page on the site as dead, because that
// string ships inside the site's JS bundle on every page, live ones included.
// On 27 Dec that false positive flagged all 10 links before it was caught.
// Judge a page by its <title>, never by a substring of the body.
//
// Returns one compact line per path plus a SELFTEST verdict. If SELFTEST is not
// "ok", the check is broken — do not trust the results and do not use the links.

const NOT_FOUND_TITLE = "העמוד לא נמצא";
const CONTROL = "/this-page-does-not-exist-" + Date.now() + "/";

async function probe(p) {
  try {
    const r = await fetch(p, { redirect: "follow" });
    const t = await r.text();
    const m = t.match(/<title[^>]*>([\s\S]*?)<\/title>/i);
    const title = m ? m[1].trim() : "";
    const dead = r.status !== 200 || title.includes(NOT_FOUND_TITLE);
    return { p, status: r.status, title: title.slice(0, 60), dead };
  } catch (e) {
    return { p, status: 0, title: "ERR " + e.message, dead: true };
  }
}

// PATHS: replace with the paths this run wants to link to.
const PATHS = [
  "/personal-cbd-guide/",
  "/adviser-program/",
  "/advisors/",
  "/information-hub/",
  "/success-stories/",
  "/cbd-products/pets/",
  "/cbd-products/humans/",
  "/quality/",
  "/transparency/",
];

const results = [];
for (const p of PATHS) results.push(await probe(p));
const ctl = await probe(CONTROL);

// The control is a path that cannot exist. If it does not come back dead, the
// check cannot tell live pages from dead ones and its output is meaningless.
const selftest = ctl.dead ? "ok" : "BROKEN - control path was judged live";

[
  "SELFTEST: " + selftest + " (control " + ctl.status + " / " + ctl.title + ")",
  ...results.map(r => (r.dead ? "DEAD " : "LIVE ") + r.p + " | " + r.status + " | " + r.title),
].join("\n");
