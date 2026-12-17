# Fastest CSV Dedupe Sprint in Node

[![make.fun](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/c/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/jackrichies/csv-dedupe-node/rank.svg)](https://make.fun/c/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/jackrichies/csv-dedupe-node/reward.svg)](https://make.fun/c/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

Entry for the [make.fun bounty](https://make.fun/c/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96):
one short Node program, `main.mjs`, that reads a CSV file from
`/input/<id>.in` and writes the deduplicated CSV to `/output/<id>.out`.

How it stays fast and correct:

- One synchronous read, one pass, one write — no streaming overhead,
  no per-row allocation beyond the line strings themselves.
- Rows are compared as whole lines through a single `Set`; the set's
  size grows only when a row is new, so each row costs one hash lookup
  and duplicates drop out while first occurrences keep their order.
- The header seeds the set, so it prints exactly once, unchanged, and
  a repeated header line in the data never prints again.
- A single trailing empty line is ignored; every output line ends
  with a newline. CRLF input keeps its bytes untouched.

`main.py` writes the entry program to `/output/entry.txt`.
