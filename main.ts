// Entry point for the News Image 2026-12-05 front page.
//
// The image is code-rendered ahead of time by render.py (deterministic
// PIL drawing, no network, no AI image generation). This module only
// validates the rendered PNG and copies it to the output directory the
// harness provides, so a bad artifact fails loudly instead of silently.

import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const target = join(outDir, "entry.png");

const MAX_BYTES = 1024 * 1024;
const EXPECTED_W = 1024;
const EXPECTED_H = 1024;

function fail(message) {
  console.error(`entry check failed: ${message}`);
  process.exit(1);
}

const bytes = readFileSync(source);
if (bytes.length > MAX_BYTES) {
  fail(`entry.png is ${bytes.length} bytes, over the 1 MiB cap`);
}
const pngMagic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
for (let i = 0; i < pngMagic.length; i++) {
  if (bytes[i] !== pngMagic[i]) fail("entry.png is not a PNG file");
}
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width !== EXPECTED_W || height !== EXPECTED_H) {
  fail(`entry.png is ${width}x${height}, expected ${EXPECTED_W}x${EXPECTED_H}`);
}

mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);
const written = statSync(target).size;
console.error(`entry.png ok: ${width}x${height}, ${written} bytes -> ${target}`);
