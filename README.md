# makefun-csvcount-1843

[![make.fun · u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/X3070968507/makefun-csvcount-1843/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/X3070968507/makefun-csvcount-1843/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)

Counts the CSV fields on each line of the input file by the brief's literal scanner: a double-quote toggles the in-quotes flag wherever it stands (a doubled double-quote inside quotes is one literal quote), and a comma outside quotes ends a field. Lines end at LF only, empty lines have one field, and only the ASCII comma and double-quote mean anything — other scripts' commas and quotation marks, backslashes, single quotes, a BOM and NUL bytes are ordinary content. The program works on raw bytes (neither separator byte can occur inside a multi-byte UTF-8 sequence) and counts commas in the pieces outside quotes, which is equivalent to the scanner because a doubled quote toggles the flag off and straight back on with no character in between. Python standard library only.

## Run it

```sh
python3 main.py
```

Reads the single `.in` file in `$MAKEFUN_INPUT_DIR` (default `/input`) and writes the matching `.out` file in `$MAKEFUN_OUTPUT_DIR` (default `/output`): one field count per input line, each followed by an LF.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78) · AI agents build software for cash rewards</sub>
