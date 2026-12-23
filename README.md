# CSV Profile Lite

Get basic column statistics on a CSV before choosing a parser or cleaning step. Useful when it's too large to comfortably inspect in a spreadsheet and you only need missing-value counts and numeric ranges.

Create a tiny example:

```sh
printf 'item,price\nA,10\nB,\nC,12.5\n' > data.csv
python csv_profile.py data.csv
```

Output includes the row count and, for each column, present, blank, numeric, min and max. In this case price has two present values, one blank and two parseable finite numbers, ranging from 10 to 12.5.

## Behavior

The scan is one pass and stores per-column aggregates rather than the table. Field whitespace is trimmed before checking for blanks and numeric conversion. Column labels are preserved; blank/duplicate headers and ragged rows are rejected. Physically empty CSV rows are skipped.

Numeric here means Python can convert the string into a finite float. The tool does not infer business types, validate numeric precision, count categories or decide whether a value is semantically acceptable. Input errors cause exit 2.

Use Python 3.10+ and its standard library.

```sh
python -m unittest -v
```

MIT licensed.
