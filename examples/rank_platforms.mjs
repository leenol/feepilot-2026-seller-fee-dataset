import { readFileSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = dirname(fileURLToPath(import.meta.url));
const dataPath = resolve(__dirname, '..', 'data', '2026-platform-fees.json');
const payload = JSON.parse(readFileSync(dataPath, 'utf-8'));

const priceArg = process.argv[2] || '100';
const validPrices = ['25', '50', '100', '250', '500', '1000'];
const key = validPrices.includes(priceArg) ? priceArg : '100';

const ranked = [...payload.platforms].sort(
  (a, b) => a.benchmarksUsd[key].totalFees - b.benchmarksUsd[key].totalFees
);

console.log(`\nFeePilot 2026 Fee Ranking on $${key} USD (verified ${payload.verifiedDate}):\n`);
for (const [idx, p] of ranked.entries()) {
  const b = p.benchmarksUsd[key];
  console.log(
    `${String(idx + 1).padStart(2, ' ')}. ${p.name.padEnd(36)} Fee: $${b.totalFees
      .toFixed(2)
      .padStart(6)} (${b.effectiveFeePct.toFixed(2).padStart(5)}%) | Keep: $${b.netKeep.toFixed(2)}`
  );
}
