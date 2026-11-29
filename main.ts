// news-image-20261128 — entry copier.
// Copies entry.png (28 November 2026 world news in one image) into the
// output directory. Pure Node.js standard library, zero dependencies.
import { copyFileSync, mkdirSync, existsSync, statSync } from "node:fs";
import { join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const here = resolve(fileURLToPath(new URL(".", import.meta.url)));
const source = join(here, "entry.png");
const outDir = resolve(process.env.MAKEFUN_OUTPUT_DIR || "/output");

if (!existsSync(source)) {
  console.error(`entry.png not found next to main.ts (looked in ${here})`);
  process.exit(1);
}

mkdirSync(outDir, { recursive: true });
const dest = join(outDir, "entry.png");
copyFileSync(source, dest);

const bytes = statSync(dest).size;
console.log(`Copied entry.png (${bytes} bytes) to ${dest}`);
