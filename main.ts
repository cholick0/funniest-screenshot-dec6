// Funniest Screenshot On Your Phone — make.fun entry program (Node 22).
//
// The entry is one phone screenshot: an Alarm app captured at 06.07, after
// seven escalating alarms (05.00 "Bangun" ... 06.00 "Ya sudah. Ngopi dulu.")
// all failed, with a just-arrived message from Mama and a 1% battery.
// tools/make_entry.py draws it; this program ships the finished PNG.
//
// It copies assets/entry.png to <output>/entry.png, where the output
// directory is MAKEFUN_OUTPUT_DIR locally and /output in the grader.
// The output directory itself is never created or removed; stale files
// inside it are cleared one by one. The PNG is validated against the
// gate caps (whole PNG, at most 1 MiB, at most 1024x1024) before writing,
// so the program refuses exactly what the scorer would refuse.

import { copyFileSync, existsSync, readdirSync, readFileSync, rmSync, statSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const repoDir = fileURLToPath(new URL('.', import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const MAX_BYTES = 1_048_576;
const MAX_DIM = 1024;

function fail(message: string): never {
  console.error(`error: ${message}`);
  process.exit(1);
}

function pngSize(buf: Buffer): { width: number; height: number } {
  const magic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (buf.length < 33 || magic.some((b, i) => buf[i] !== b)) fail('entry asset is not a PNG');
  if (buf.toString('ascii', 12, 16) !== 'IHDR') fail('entry asset has no IHDR chunk');
  // A whole PNG ends with the IEND chunk; a truncated file would pass the
  // header checks above and still be refused by the gate.
  const tail = buf.subarray(buf.length - 12);
  if (tail.readUInt32BE(0) !== 0 || tail.toString('ascii', 4, 8) !== 'IEND') {
    fail('entry asset is truncated: no IEND chunk at the end');
  }
  return { width: buf.readUInt32BE(16), height: buf.readUInt32BE(20) };
}

const assetPath = join(repoDir, 'assets', 'entry.png');
if (!existsSync(assetPath)) fail(`missing ${assetPath}`);
const bytes = readFileSync(assetPath);
if (bytes.length > MAX_BYTES) fail(`entry.png is ${bytes.length} bytes, over the 1 MiB cap`);
const { width, height } = pngSize(bytes);
if (width > MAX_DIM || height > MAX_DIM) fail(`entry.png is ${width}x${height}, over the 1024x1024 cap`);

if (!existsSync(outDir)) fail(`output directory ${outDir} does not exist`);
for (const name of readdirSync(outDir)) {
  rmSync(join(outDir, name), { recursive: true, force: true });
}
const dest = join(outDir, 'entry.png');
copyFileSync(assetPath, dest);
const written = statSync(dest).size;
console.log(`entry.png written: ${width}x${height}, ${written} bytes`);
