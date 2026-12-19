#!/usr/bin/env python3
"""Write the CSV-dedupe Node program to entry.txt."""

import os
from pathlib import Path

ENTRY = r"""// CSV dedupe: one read, one pass, one write.
// Usage: node main.mjs <id> (reads /input/<id>.in)
import fs from 'node:fs';

const id = process.argv[2] ?? 'input';
const text = fs.readFileSync(`/input/${id}.in`, 'utf8');
const lines = text.split('\n');
if (lines.at(-1) === '') lines.pop(); // trailing empty line

const stripCR = s => s.endsWith('\r') ? s.slice(0, -1) : s;
const seen = new Set();
const out = lines.length ? [stripCR(lines[0])] : [];

// Data rows only: whole-line, first occurrence wins, order kept.
// Header prints even if a row equals it; blank rows count too.
for (let i = 1; i < lines.length; i++) {
  const row = stripCR(lines[i]);
  if (!seen.has(row)) { seen.add(row); out.push(row); }
}

fs.mkdirSync('/output', { recursive: true });
fs.writeFileSync(`/output/${id}.out`, out.length ? out.join('\n') + '\n' : '');
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
