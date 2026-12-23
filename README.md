# CSV Profile Lite

Produce a JSON column profile from a CSV using Python 3.10+ and its standard library.

```
python csv_profile.py data.csv
python -m unittest -v
```

For each column the tool reports nonblank values, blanks, parseable finite numbers, and their range. Cell whitespace is trimmed. It rejects duplicate headers and ragged input because these otherwise lead to misleading profiles. Blank rows are skipped by Python's CSV parser. Profiles measure lexical numeric conversion, not semantic type correctness. The scan is single pass and stores only per-column aggregates (no category counts).

MIT licensed. Issues and contributions welcome.
