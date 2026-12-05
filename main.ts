// The World, Today — Saturday 5 December 2026 (news-image-20261205).
//
// The entry image is the entry.png sitting beside this file. This program
// copies it to the output directory ($MAKEFUN_OUTPUT_DIR, default /output)
// and then checks the copy against the picture gate's limits, naming on
// stderr any limit the picture is past. Node 22, standard library only.
//
// Local check:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const MAX_BYTES = 1024 * 1024;
const MAX_EDGE = 1024;

const source = new URL('./entry.png', import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
copyFileSync(source, join(outDir, 'entry.png'));

const problems = pictureProblems(source);
if (problems.length > 0) {
  console.error(`entry.png is past the picture gate (${problems.length} reason(s)):`);
  for (const p of problems) console.error(`  ${p}`);
}

/** Read a PNG's width/height from its IHDR chunk, or null if not a PNG. */
function pngSize(head: Buffer): { width: number; height: number } | null {
  const sig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (head.length < 24 || !sig.every((b, i) => head[i] === b)) return null;
  if (head.toString('ascii', 12, 16) !== 'IHDR') return null;
  return { width: head.readUInt32BE(16), height: head.readUInt32BE(20) };
}

/** Read a JPEG's width/height from its first frame header, or null. */
function jpegSize(head: Buffer): { width: number; height: number } | null {
  if (head.length < 4 || head[0] !== 0xff || head[1] !== 0xd8) return null;
  let at = 2;
  while (at + 9 <= head.length && head[at] === 0xff) {
    const marker = head[at + 1]!;
    if (marker === 0xff) { at += 1; continue; }
    if (marker === 0x01 || (marker >= 0xd0 && marker <= 0xd9)) { at += 2; continue; }
    const segLen = head.readUInt16BE(at + 2);
    const isFrame = marker >= 0xc0 && marker <= 0xcf && marker !== 0xc4 && marker !== 0xc8 && marker !== 0xcc;
    if (isFrame) return { width: head.readUInt16BE(at + 7), height: head.readUInt16BE(at + 5) };
    at += 2 + segLen;
  }
  return null;
}

/** Every gate limit the picture at `file` breaks, one line each. */
function pictureProblems(file: URL): string[] {
  const found: string[] = [];
  const bytes = statSync(file).size;
  if (bytes > MAX_BYTES) found.push(`picture cap: ${bytes} bytes (max ${MAX_BYTES})`);
  const head = readFileSync(file).subarray(0, 4096);
  const size = pngSize(head) ?? jpegSize(head);
  if (size === null) {
    found.push('picture: not a PNG or JPEG whose size can be read from its first bytes');
  } else if (size.width > MAX_EDGE || size.height > MAX_EDGE) {
    found.push(`picture cap: ${size.width}x${size.height} pixels (max ${MAX_EDGE}x${MAX_EDGE})`);
  } else if (size.width < 1 || size.height < 1) {
    found.push(`picture cap: ${size.width}x${size.height} pixels (min 1x1)`);
  }
  return found;
}
