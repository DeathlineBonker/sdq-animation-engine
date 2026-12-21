#!/usr/bin/env node
// Render satu potongan waktu composition untuk render paralel GitHub Actions.
// Pemakaian: node render-chunk.mjs <mulai-detik> <akhir-detik> <output.mp4>
// Memakai hyperframes CLI dari node_modules lokal; potongan digabung FFmpeg
// lalu voice dimux di langkah akhir (lihat README.md).
import { execFileSync } from 'node:child_process';
import { existsSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';

const [start, end, out] = process.argv.slice(2);
if (start === undefined || end === undefined || !out) {
  console.error('usage: node render-chunk.mjs <start-sec> <end-sec> <output.mp4>');
  process.exit(2);
}
const startSec = Number(start);
const endSec = Number(end);
if (!(endSec > startSec) || startSec < 0 || endSec > 233.72) {
  console.error(`rentang tidak valid: ${start}-${end} (composition 0-233.72)`);
  process.exit(2);
}
const here = dirname(fileURLToPath(import.meta.url));
const cli = join(here, 'node_modules', '.bin', 'hyperframes');
if (!existsSync(cli)) {
  console.error('hyperframes belum terinstal; jalankan npm install dulu');
  process.exit(2);
}
console.log(`render chunk ${startSec}-${endSec}s -> ${out}`);
execFileSync(
  cli,
  [
    'render', join(here, 'scene'),
    '-o', out,
    '--no-low-memory-mode',
    '--workers', '4',
    '--start', String(startSec),
    '--end', String(endSec),
  ],
  { stdio: 'inherit', env: { ...process.env, PRODUCER_LOW_MEMORY_MODE: 'false' } },
);
