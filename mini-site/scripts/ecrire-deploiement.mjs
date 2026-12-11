import { execFileSync } from 'node:child_process';
import { writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';

const project = new URL('../', import.meta.url);
const commit = process.env.GITHUB_SHA || execFileSync('git', ['rev-parse', 'HEAD'], { cwd: fileURLToPath(project), encoding: 'utf8' }).trim();
if (!/^[0-9a-f]{40}$/.test(commit)) throw new Error('Identifiant de commit invalide.');
writeFileSync(new URL('dist/deploiement.json', project), JSON.stringify({
  commit,
  run_id: process.env.GITHUB_RUN_ID || null,
  repository: process.env.GITHUB_REPOSITORY || 'elhisse-CLPrepas/atelier-cercle-des-diamants',
}, null, 2) + '\n');
