# csv-dedupe-23c99a96-v5-20261219

[![make.fun · u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/miuoas47-gif/csv-dedupe-23c99a96-v5-20261219/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/miuoas47-gif/csv-dedupe-23c99a96-v5-20261219/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

A short Node program that deduplicates a CSV file in a single pass: the header is printed once, exact duplicate data rows are removed keeping the first occurrence in original order, and every output line ends with a newline. It reads `/input/<id>.in` and writes `/output/<id>.out`, using one read, one `Set` lookup per row, and one write — no dependencies.

Running `main.py` writes that Node program text to `$MAKEFUN_OUTPUT_DIR/entry.txt` (or `/output/entry.txt` when the variable is unset).

## Run it

```sh
python3 main.py
```

---

Built for [make.fun](https://make.fun/?ref=6gvkzysc).
