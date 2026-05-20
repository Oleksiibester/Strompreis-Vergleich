/**
 * scripts/update-sitemap.js
 * Erzeugt /public/sitemap.xml aus statischen Routen + Markdown-Content.
 * Drafts (draft: true im Frontmatter) werden ausgeschlossen.
 *
 * Node 18+ erforderlich. Kein npm-Install nötig.
 * Lauf: node scripts/update-sitemap.js
 */

import fs from "node:fs";
import path from "node:path";

const SITE_URL = process.env.SITE_URL || "https://strompreis-vergleich.de";
const ROOT = process.cwd();

// Öffentliche Routen, die immer in der Sitemap erscheinen
const STATIC_ROUTES = [
  "/",
  "/blog/",
  "/faq/",
  "/stromanbieter-wechseln/",
  "/stromtarif-vergleich/",
  "/stromkosten-senken/",
  "/oekostrom-vergleich/",
  "/stromanbieter-bei-umzug/",
  "/grundversorgung-wechseln/",
  "/stromtarif-verstehen/",
  "/arbeitspreis-grundpreis/",
  "/preisgarantie-strom/",
  "/bonus-stromtarif/",
  "/stromverbrauch-kwh/",
  "/ueber-uns/",
  "/redaktion/",
  "/affiliate-hinweis/",
  "/impressum/",
  "/datenschutz/",
];

const CONTENT_DIR = path.join(ROOT, "content", "blog");

function readFrontmatter(fileContent) {
  const match = fileContent.match(/^---\n([\s\S]*?)\n---/);
  if (!match) return {};
  const obj = {};
  for (const line of match[1].split("\n")) {
    const idx = line.indexOf(":");
    if (idx === -1) continue;
    const key = line.slice(0, idx).trim();
    const val = line.slice(idx + 1).trim().replace(/^["']|["']$/g, "");
    obj[key] = val;
  }
  return obj;
}

function getBlogRoutes() {
  if (!fs.existsSync(CONTENT_DIR)) return [];
  const files = fs.readdirSync(CONTENT_DIR).filter(
    (f) => f.endsWith(".md") || f.endsWith(".mdx")
  );
  const routes = [];
  for (const file of files) {
    const full = path.join(CONTENT_DIR, file);
    const raw = fs.readFileSync(full, "utf8");
    const fm = readFrontmatter(raw);
    // Drafts ausschließen
    if (String(fm.draft || "").toLowerCase() === "true") continue;
    const slug = fm.slug || file.replace(/\.mdx?$/, "");
    routes.push({
      loc: `${SITE_URL}/blog/${slug}/`,
      lastmod: fm.updated || fm.date || new Date().toISOString().slice(0, 10),
    });
  }
  return routes;
}

function buildXml(entries) {
  const items = entries
    .map(
      (e) => `  <url>
    <loc>${e.loc}</loc>
    <lastmod>${e.lastmod}</lastmod>
  </url>`
    )
    .join("\n");
  return `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${items}
</urlset>
`;
}

const today = new Date().toISOString().slice(0, 10);
const staticEntries = STATIC_ROUTES.map((r) => ({ loc: `${SITE_URL}${r}`, lastmod: today }));
const blogEntries = getBlogRoutes();
const allEntries = [...staticEntries, ...blogEntries];

const xml = buildXml(allEntries);
const outDir = path.join(ROOT, "public");
if (!fs.existsSync(outDir)) fs.mkdirSync(outDir, { recursive: true });
const outPath = path.join(outDir, "sitemap.xml");
fs.writeFileSync(outPath, xml, "utf8");

console.log(`✓ sitemap.xml geschrieben — ${allEntries.length} URLs`);
console.log(`  → ${outPath}`);
