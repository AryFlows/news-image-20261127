// Frost Front Page — 27 November 2026 news image entry (Node 22, stdlib only).
// The entry image is the entry.png built by build_image.py and shipped beside
// this file; this program places a copy of it at the grader's output path.
//
// Local check: mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
// A plain file copy: the same input bytes always produce the same output.
copyFileSync(join(here, 'entry.png'), join(outDir, 'entry.png'));
