# Worked example: Statlog (German Credit Data)

Output from running `profile_dataset.py` against `german.data` from the
[UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/144/statlog+german+credit+data).

1,000 rows, 21 columns, no header row, whitespace separated, with coded
categorical values (`A11`, `A143`, and so on) that mean nothing without a
dictionary. A good test of what the profiler is for.

| File | What it shows |
|---|---|
| `german_profile.md` | The readable report. Start here. |
| `german_profile.csv` | The same profile as one row per column |
| `german_dictionary_fields_draft.csv` | Draft dictionary, one row per field, meanings blank |
| `german_dictionary_codes_draft.csv` | Draft dictionary, one row per field and code, meanings blank |

The raw `german.data` file is not included. Download it from UCI and run the
script to reproduce all four outputs.

Note what the drafts do **not** contain: any guess at what `A11` means. UCI
publishes those definitions, and the profiler could have been wired to look
them up. It isn't, on purpose. The blanks are the deliverable.
