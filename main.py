"""Writes the entry: a short Node program, main.mjs, that deduplicates CSV rows."""

ENTRY = """// main.mjs - CSV dedupe in one pass: one read, one Set, one write.
import { readFileSync, readdirSync, writeFileSync } from 'node:fs';

const input = readdirSync('/input').find((name) => name.endsWith('.in'));
const lines = readFileSync(`/input/${input}`, 'utf8').split('\\n');
if (lines.at(-1) === '') lines.pop(); // ignore a single trailing empty line

const [header, ...rows] = lines;
const seen = new Set([header]); // the header prints once, never repeats
const kept = header === undefined ? [] : [header];
let unique = seen.size;
for (const row of rows) {
  seen.add(row); // whole-line compare; size grows only for a new row
  if (seen.size > unique) {
    unique++;
    kept.push(row);
  }
}
const output = kept.length ? kept.join('\\n') + '\\n' : '';
writeFileSync(`/output/${input.slice(0, -3)}.out`, output);
"""

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
