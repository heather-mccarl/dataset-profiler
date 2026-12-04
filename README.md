# dataset-profiler

Point it at a data file. Get back a column-by-column profile and a **draft data dictionary** with the meanings left blank for a human to fill in.

Built for the first hour with an unfamiliar dataset, the part where you need to know what you actually received before you write a line of analysis.

```bash
python profile_dataset.py path/to/yourfile.data
```

---

## What it writes

Four files, next to the input. The input itself is never modified.

| File | What's in it |
|---|---|
| `<name>_profile.csv` | One row per column: min, Q1, median, Q3, max, missing count and %, zero count and %, a value-shape summary, and "worth documenting" notes |
| `<name>_profile.md` | A readable report, one section per column, with histograms for continuous numbers and frequency bars for categorical and coded columns |
| `<name>_dictionary_fields_draft.csv` | One row per field: data type, observed range, missing info, and a Values column like `A11 = [meaning] (27.4%)`. Definition, source, notes, and every `[meaning]` are left blank for you |
| `<name>_dictionary_codes_draft.csv` | One row per field and code, with count, %, and a blank meaning column |

## Design principles

The point of a profiler is to tell you the truth about your data, so it refuses to be helpful in the ways that cause trouble later.

- **Never modifies the input.** Read-only, always.
- **Never guesses a meaning.** Every `[meaning]` is left blank. A plausible-looking definition that nobody verified is worse than an obvious gap.
- **Reports sentinels, never converts them.** Values like `-9999`, `-999`, `-1`, `99999` get flagged as *possible* sentinel codes. Whether they mean "missing" is a question for whoever owns the data, not for a script.
- **Shows format separately from meaning.** Every value is reduced to a shape, letters to `A` and digits to `9`, so `A11` becomes `A99` and `1169` becomes `9999`. Inconsistent formats in a column show up immediately.
- **Hashes the input.** Every report records the SHA256 of the file it profiled, so you can tell later whether a report matches the data in front of you.

## Definitions it uses

- `missing_pct` = missing / **all** rows x 100
- `zero_pct_nonmissing` = zeros / **non-missing** values x 100, numeric columns only
- Q1, median, Q3 = pandas linear quantiles of non-missing numeric values
- IQR outlier = below Q1 - 1.5 x IQR or above Q3 + 1.5 x IQR, continuous-looking numeric columns only
- Missing tokens: blank, `?`, `NA`, `N/A`, `NAN`, `NULL`, `-`, `--`

## Running it

**From the command line**

```bash
python profile_dataset.py "C:\path\to\yourfile.data"
```

**From an editor's Run button**

Put the data file in the same folder as the script, or set `INPUT_FILE` near the top. No command line needed.

Requires Python 3.8+, pandas, and numpy. If pandas or numpy are missing, the script installs them into the same interpreter that's running it and carries on.

## Configuring it for your own file

The settings block near the top of the script is meant to be edited:

```python
INPUT_FILE   = r"german.data"   # used when no path is given
HAS_HEADER   = False            # does row 1 hold column names?
SEPARATOR    = r"\s+"           # whitespace; use "," for CSV, "\t" for TSV
LOW_CARDINALITY = 10            # numeric columns with <= this many distinct
                                # values are treated as coded, not continuous
RARE_PCT        = 1.0           # values under this % are flagged as rare
```

It ships configured for the worked example below, including that file's column names and a `SENSITIVE_COLUMNS` set that flags fields deserving extra documentation care. Replace those lists with your own, or empty them.

## Worked example

[`examples/german-credit/`](examples/german-credit/) holds the full output from a run against the **Statlog (German Credit Data)** set from the UCI Machine Learning Repository: 1,000 rows, 21 columns, coded categorical values like `A11` and `A143` with no header row.

The raw data is not redistributed here. Download `german.data` from [the UCI repository](https://archive.ics.uci.edu/dataset/144/statlog+german+credit+data) and run the script against it to reproduce these files.

Start with [`german_profile.md`](examples/german-credit/german_profile.md) to see what the readable report looks like.

## Why this exists

Most profiling tools optimize for a pretty HTML report you look at once. This one optimizes for the artifact you actually need on a real project: a data dictionary somebody has to maintain, with the gaps visible instead of papered over.

## License

MIT. See [LICENSE](LICENSE).
