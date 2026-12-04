#!/usr/bin/env python3
r"""
profile_dataset.py
Column profiler, set up for the UCI Statlog (German Credit Data) file "german.data".

WHAT IT DOES
    Reads a data file and writes four files (never modifies the input):
      1. <name>_profile.csv : one row per column with min, Q1, median, Q3, max,
         missing count and %, zero count and %, a pattern/shape summary, and
         "worth documenting" notes.
      2. <name>_profile.md  : a readable report, one section per column, with a
         histogram for continuous numbers and a bar chart of how often each
         value occurs for categorical and coded columns.
      3. <name>_dictionary_fields_draft.csv : one row per field, with the data
         type, observed range, missing info, and a Values column such as
         "A11 = [meaning] (27.2%); A12 = [meaning] (27.5%)". The definition,
         source, and notes columns, and every [meaning], are left for YOU to write.
      4. <name>_dictionary_codes_draft.csv : one row per field + code with the
         count and %, and a blank meaning column.

HOW TO RUN (regular program run, no interactive mode)
    Option A: python profile_dataset.py "C:\path\to\german.data"
    Option B: put german.data in the same folder as this file, then press Run
              in your editor. (Or edit INPUT_FILE below to a full path.)

REQUIRES
    Python 3.8+, pandas, numpy. If they are missing, the script installs them
    itself the first time it runs.

DEFINITIONS
    missing_pct          = missing / ALL rows * 100
    zero_pct_nonmissing  = zeros / NON-MISSING values * 100 (numeric columns only)
    Q1, median, Q3       = pandas "linear" quantiles of non-missing numeric values
    IQR outlier          = value below Q1 - 1.5*IQR or above Q3 + 1.5*IQR
                           (only computed for continuous-looking numeric columns)
    shape                = each value with letters turned into A and digits into 9,
                           e.g. A11 -> A99, 1169 -> 9999. It shows the format of the
                           field, not its meaning.
    Missing tokens treated as missing: blank, ?, NA, N/A, NAN, NULL, -, --
    Possible sentinels (-9999, -999, -99, -9, -1, 99, 999, 9999, 99999) are only
    REPORTED, never converted. Nothing is guessed or filled in.
"""

import hashlib
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

# One-time setup: if pandas or numpy are missing, install them into the SAME Python
# that is running this file (so the Run button in VS Code just works), then continue.
try:
    import numpy as np
    import pandas as pd
except ImportError:
    print("Installing pandas and numpy (one time only)...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pandas", "numpy"])
    import numpy as np
    import pandas as pd

# ---------------------------------------------------------------------------
# Settings you may edit
# ---------------------------------------------------------------------------
INPUT_FILE = r"german.data"   # used when no path is given on the command line
OUTPUT_DIR = None             # None = write the results beside the input file
HAS_HEADER = False            # german.data has no header row
SEPARATOR = r"\s+"            # whitespace-separated

MISSING_TOKENS = {"", "?", "NA", "N/A", "NAN", "NULL", "-", "--"}
SENTINEL_CANDIDATES = [-9999, -999, -99, -9, -1, 99, 999, 9999, 99999]
NUMERIC_SHARE = 0.98          # a column is "numeric" if this share of values parse as numbers
LOW_CARDINALITY = 10          # numeric columns with this many distinct values or fewer
                              # are treated as coded/ordinal rather than continuous
RARE_PCT = 1.0                # values under this % of rows are called "rare"
MAX_VALUES_SHOWN = 20         # list every value if a column has this many or fewer
CODES_MAX_DISTINCT = 50       # dictionary draft lists every code for columns with
                              # this many distinct values or fewer
MEANING_PLACEHOLDER = "[meaning]"   # left for you to replace in the dictionary draft

# Column names for german.data, in file order (UCI attribute number in comments)
GERMAN_COLUMNS = [
    "checking_account_status",      # 1  qualitative (A11-A14)
    "duration_months",              # 2  numeric
    "credit_history",               # 3  qualitative (A30-A34)
    "purpose",                      # 4  qualitative (A40-A410)
    "credit_amount",                # 5  numeric
    "savings_account_bonds",        # 6  qualitative (A61-A65)
    "present_employment_since",     # 7  qualitative (A71-A75)
    "installment_rate_pct_income",  # 8  numeric
    "personal_status_and_sex",      # 9  qualitative (A91-A95)
    "other_debtors_guarantors",     # 10 qualitative (A101-A103)
    "present_residence_since",      # 11 numeric
    "property",                     # 12 qualitative (A121-A124)
    "age_years",                    # 13 numeric
    "other_installment_plans",      # 14 qualitative (A141-A143)
    "housing",                      # 15 qualitative (A151-A153)
    "existing_credits_this_bank",   # 16 numeric
    "job",                          # 17 qualitative (A171-A174)
    "people_liable_maintenance",    # 18 numeric
    "telephone",                    # 19 qualitative (A191-A192)
    "foreign_worker",               # 20 qualitative (A201-A202)
    "class_label",                  # 21 1 = good, 2 = bad
]

# Columns that deserve an extra documentation note (edit freely)
TARGET_COLUMNS = {"class_label"}
SENSITIVE_COLUMNS = {"personal_status_and_sex", "age_years", "foreign_worker"}


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def shape_of(value):
    """Letters -> A, digits -> 9. Shows the format of a value, not its meaning."""
    return re.sub(r"\d", "9", re.sub(r"[A-Za-z]", "A", value))


def natural_key(v):
    return (len(v), v)


def fmt_num(x):
    if x is None or (isinstance(x, float) and np.isnan(x)):
        return ""
    if float(x).is_integer():
        return f"{int(x):,}"
    return f"{x:,.2f}"


def clean_column(raw):
    """Return (cleaned series with NaN where missing, missing count, token text)."""
    s = raw.fillna("").astype(str).str.strip()
    upper = s.str.upper()
    is_missing = upper.isin(MISSING_TOKENS)
    tokens = upper[is_missing].value_counts()
    token_text = "; ".join(
        f"{'<blank>' if k == '' else k}={v}" for k, v in tokens.items()
    )
    cleaned = s.mask(is_missing)
    return cleaned, int(is_missing.sum()), token_text


def skew_text(skew):
    if skew is None or np.isnan(skew):
        return "skew not computed"
    if skew > 1:
        return "strongly right-skewed (long upper tail)"
    if skew > 0.5:
        return "moderately right-skewed"
    if skew < -1:
        return "strongly left-skewed (long lower tail)"
    if skew < -0.5:
        return "moderately left-skewed"
    return "roughly symmetric"


def text_histogram(values, bins=10, width=30):
    counts, edges = np.histogram(values, bins=bins)
    peak = counts.max() or 1
    lines = []
    for c, lo, hi in zip(counts, edges[:-1], edges[1:]):
        bar = "#" * int(round(width * c / peak))
        lines.append(f"{lo:>12,.1f} to {hi:>12,.1f} | {c:>6} {bar}")
    return lines


def value_summary(cleaned, denom, kind):
    """Text list of values and counts (all of them if few, else the top few).
    Percentages are of NON-MISSING values."""
    vc = cleaned.dropna().value_counts()
    if vc.empty:
        return ""
    if len(vc) <= MAX_VALUES_SHOWN:
        if kind == "numeric_coded_or_ordinal":
            items = sorted(vc.items(), key=lambda kv: float(kv[0]))
        else:
            items = sorted(vc.items(), key=lambda kv: natural_key(kv[0]))
        label = "all values"
    else:
        items = list(vc.head(10).items())
        label = f"top 10 of {len(vc)}"
    text = "; ".join(f"{k}={v} ({v / denom * 100:.1f}%)" for k, v in items)
    return f"[{label}] {text}"


def value_bars(cleaned, kind, width=30):
    """Text bar chart of how a categorical or coded column is distributed.
    Percentages are of NON-MISSING values. Bar length is relative to the most
    common value, so the biggest group always gets the full-length bar."""
    vc = cleaned.dropna().value_counts()
    total = int(vc.sum())
    if vc.empty or total == 0:
        return []
    other_n, other_kinds = 0, 0
    if len(vc) > MAX_VALUES_SHOWN:
        other_n = int(vc.iloc[MAX_VALUES_SHOWN:].sum())
        other_kinds = len(vc) - MAX_VALUES_SHOWN
        vc = vc.head(MAX_VALUES_SHOWN)
    if kind == "numeric_coded_or_ordinal":
        items = sorted(vc.items(), key=lambda kv: float(kv[0]))
    else:
        items = sorted(vc.items(), key=lambda kv: natural_key(kv[0]))
    peak = max(int(c) for _, c in items) or 1
    label_w = max(len(str(k)) for k, _ in items)
    lines = []
    if other_n:
        lines.append(f"Distribution of the {MAX_VALUES_SHOWN} most common values "
                     f"(% of non-missing; bars scaled to the largest):")
    else:
        lines.append("Distribution (% of non-missing; bars scaled to the largest):")
    for k, c in items:
        c = int(c)
        bar = "#" * max(1, int(round(width * c / peak)))
        lines.append(f"{str(k):<{label_w}} | {c:>6,} {c / total * 100:>5.1f}% {bar}")
    if other_n:
        lines.append(f"{other_kinds} other values, {other_n:,} rows combined "
                     f"({other_n / total * 100:.1f}%)")
    return lines


# ---------------------------------------------------------------------------
# Profile one column
# ---------------------------------------------------------------------------
def profile_column(name, position, raw, n_rows):
    cleaned, missing_n, token_text = clean_column(raw)
    nonmissing = n_rows - missing_n
    out = {
        "column": name,
        "position": position,
        "kind": "",
        "rows": n_rows,
        "non_missing": nonmissing,
        "missing_n": missing_n,
        "missing_pct": round(missing_n / n_rows * 100, 2) if n_rows else 0.0,
        "missing_tokens_found": token_text,
        "distinct": int(cleaned.nunique()),
    }
    notes = []
    extra_md = []

    if nonmissing == 0:
        out["kind"] = "empty"
        out["shape_summary"] = "no non-missing values"
        out["document_notes"] = "Entirely missing: confirm whether the column is needed"
        return out, extra_md

    num = pd.to_numeric(cleaned, errors="coerce")
    parsed = int(num.notna().sum())
    is_numeric = (parsed / nonmissing) >= NUMERIC_SHARE
    distinct = out["distinct"]

    # Pattern / shape of the stored text
    shapes = cleaned.dropna().map(shape_of).value_counts()
    top_shapes = "; ".join(
        f"{s} ({c / nonmissing * 100:.1f}%)" for s, c in shapes.head(3).items()
    )
    out["shape_top3"] = top_shapes

    mode_val = cleaned.dropna().value_counts().index[0]
    mode_n = int(cleaned.dropna().value_counts().iloc[0])
    out["mode"] = mode_val
    out["mode_pct"] = round(mode_n / nonmissing * 100, 2)

    if is_numeric:
        x = num.dropna()
        non_numeric_n = nonmissing - parsed
        out["non_numeric_values"] = non_numeric_n
        q1, med, q3 = x.quantile([0.25, 0.5, 0.75])
        out.update({
            "min": x.min(), "q1": q1, "median": med, "q3": q3, "max": x.max(),
            "mean": round(x.mean(), 4),
            "std": round(x.std(), 4) if len(x) > 1 else np.nan,
        })
        zero_n = int((x == 0).sum())
        neg_n = int((x < 0).sum())
        out["zero_n"] = zero_n
        out["zero_pct_nonmissing"] = round(zero_n / len(x) * 100, 2)
        out["negative_n"] = neg_n
        all_int = bool((x == np.floor(x)).all())
        out["all_integers"] = all_int

        low_card = distinct <= LOW_CARDINALITY
        out["kind"] = "numeric_coded_or_ordinal" if low_card else "numeric_continuous"

        skew = x.skew() if len(x) >= 3 and x.std() > 0 else np.nan
        out["skew"] = round(skew, 3) if not np.isnan(skew) else np.nan

        outliers = None
        if not low_card and (q3 - q1) > 0:
            iqr = q3 - q1
            lo, hi = q1 - 1.5 * iqr, q3 + 1.5 * iqr
            outliers = int(((x < lo) | (x > hi)).sum())
            out["outliers_iqr_n"] = outliers

        if distinct == 1:
            out["shape_summary"] = f"constant: every value is {fmt_num(x.iloc[0])}"
        elif low_card:
            out["shape_summary"] = (
                f"{distinct} distinct numeric values from {fmt_num(x.min())} to "
                f"{fmt_num(x.max())}; most common {mode_val} ({out['mode_pct']}%)"
            )
        else:
            out["shape_summary"] = (
                f"{'integers' if all_int else 'decimals'} from {fmt_num(x.min())} to "
                f"{fmt_num(x.max())}; {skew_text(skew)}; {distinct} distinct values; "
                f"{outliers if outliers is not None else 0} IQR outliers"
            )
            extra_md.append("Histogram (10 equal-width bins):")
            extra_md += ["    " + line for line in text_histogram(x.values)]

        # Sentinel candidates: reported, never converted
        sentinels = []
        for v in SENTINEL_CANDIDATES:
            n = int((x == v).sum())
            if n and (v == x.max() or v == x.min()):
                sentinels.append(f"{v} (n={n}, is the {'max' if v == x.max() else 'min'})")
        out["possible_sentinels"] = "; ".join(sentinels)

        # Documentation notes (numeric)
        notes.append("Define unit and valid range")
        if low_card:
            notes.append("Define the meaning of each coded value")
        if zero_n:
            notes.append(f"{zero_n} zeros: real value or placeholder?")
        if neg_n:
            notes.append(f"{neg_n} negative values: valid?")
        if outliers:
            notes.append(f"{outliers} IQR outliers: confirm they are real")
        if non_numeric_n:
            notes.append(f"{non_numeric_n} non-numeric values in a numeric column")
        if sentinels:
            notes.append("Possible sentinel value(s): " + "; ".join(sentinels))
    else:
        out["kind"] = "categorical_code_or_text"
        lengths = cleaned.dropna().str.len()
        vc = cleaned.dropna().value_counts()
        rare = int((vc / nonmissing * 100 < RARE_PCT).sum())
        lowered = cleaned.dropna().str.lower().nunique()
        out["rare_values_n"] = rare
        out["shape_summary"] = (
            f"{distinct} distinct values; most common {mode_val} ({out['mode_pct']}%); "
            + (f"text length {int(lengths.min())}; " if lengths.min() == lengths.max()
               else f"text length {int(lengths.min())} to {int(lengths.max())}; ") +
            f"{rare} rare (<{RARE_PCT:g}%)"
        )
        notes.append("Define every code in plain language")
        if distinct > MAX_VALUES_SHOWN:
            notes.append(f"{distinct} distinct values: consider grouping or a lookup table")
        if rare:
            notes.append(f"{rare} rare value(s): check for typos or unused codes")
        if lowered < distinct:
            notes.append("Values differ only by upper/lower case")
        if distinct == 1:
            notes.append("Constant column")

    out["value_summary"] = value_summary(cleaned, nonmissing, out["kind"])

    # Value counts kept for the dictionary draft files (every value, in code order)
    out["_codes"] = []
    if out["kind"] in ("categorical_code_or_text", "numeric_coded_or_ordinal") \
            and distinct <= CODES_MAX_DISTINCT:
        vc_all = cleaned.dropna().value_counts()
        if out["kind"] == "numeric_coded_or_ordinal":
            ordered = sorted(vc_all.items(), key=lambda kv: float(kv[0]))
        else:
            ordered = sorted(vc_all.items(), key=lambda kv: natural_key(kv[0]))
        out["_codes"] = [(str(k), int(c), c / nonmissing * 100) for k, c in ordered]

    # Bar chart of the distribution for categorical and coded columns
    # (continuous numeric columns already get a histogram above)
    if out["kind"] in ("categorical_code_or_text", "numeric_coded_or_ordinal") and distinct > 1:
        if extra_md:
            extra_md.append("")
        extra_md += value_bars(cleaned, out["kind"])

    if missing_n:
        notes.insert(0, f"{missing_n} missing ({out['missing_pct']}%): document how missing is shown")
    if token_text:
        notes.append("Placeholder tokens present: " + token_text)
    if name in TARGET_COLUMNS:
        notes.append("Target/label: document each value's meaning, and whether the source "
                     "explains how and by whom labels were assigned")
    if name in SENSITIVE_COLUMNS:
        notes.append("Sensitive/protected attribute: note any fair-lending relevance and "
                     "how it is encoded")
    out["document_notes"] = " | ".join(notes)
    return out, extra_md


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
CSV_COLUMNS = [
    "column", "position", "kind", "rows", "non_missing", "missing_n", "missing_pct",
    "missing_tokens_found", "distinct", "min", "q1", "median", "q3", "max", "mean",
    "std", "zero_n", "zero_pct_nonmissing", "negative_n", "outliers_iqr_n", "skew",
    "all_integers", "non_numeric_values", "mode", "mode_pct", "rare_values_n",
    "shape_top3", "shape_summary", "value_summary", "possible_sentinels",
    "document_notes",
]


def values_cell(codes, distinct, kind):
    """One-cell text for the dictionary's Values column: code = [meaning] (share)."""
    if kind not in ("categorical_code_or_text", "numeric_coded_or_ordinal"):
        return ""
    if not codes:
        return f"[{distinct} distinct values: too many to list, see the profile]"
    shown = codes
    extra = ""
    if len(codes) > MAX_VALUES_SHOWN:
        shown = sorted(sorted(codes, key=lambda t: -t[1])[:MAX_VALUES_SHOWN],
                       key=lambda t: natural_key(t[0]))
        rest = len(codes) - len(shown)
        rest_n = sum(c for _, c, _ in codes) - sum(c for _, c, _ in shown)
        extra = f"; plus {rest} other values ({rest_n:,} rows)"
    return "; ".join(f"{k} = {MEANING_PLACEHOLDER} ({pct:.1f}%)" for k, _, pct in shown) + extra


def data_type_text(p):
    kind = p["kind"]
    if kind == "categorical_code_or_text":
        return "text / code"
    if kind == "numeric_coded_or_ordinal":
        return "numeric code"
    if kind == "numeric_continuous":
        return "integer" if p.get("all_integers") else "decimal number"
    return kind


def write_dictionary_drafts(md_sections, out_dir, stem):
    """Two starter files for the data dictionary. Numbers come from the data;
    definitions and meanings are left blank for you to write."""
    field_rows, code_rows = [], []
    for p, _ in md_sections:
        codes = p.get("_codes", [])
        rng = ""
        if p["kind"] == "numeric_continuous":
            rng = f"{fmt_num(p['min'])} to {fmt_num(p['max'])} (observed)"
        if p["missing_n"]:
            miss = f"{p['missing_n']} missing ({p['missing_pct']}%)"
            if p.get("missing_tokens_found"):
                miss += f", shown as {p['missing_tokens_found']}"
        else:
            miss = "none missing in this file"
        field_rows.append({
            "field": p["column"],
            "position": p["position"],
            "definition": "",
            "data_type": data_type_text(p),
            "range_observed": rng,
            "values_meaning_and_share": values_cell(codes, p["distinct"], p["kind"]),
            "missing_in_this_file": miss,
            "source": "",
            "notes": "",
        })
        for k, c, pct in codes:
            code_rows.append({
                "field": p["column"], "code": k, "meaning": "",
                "count": c, "pct_of_nonmissing": round(pct, 2),
            })
    f_path = out_dir / f"{stem}_dictionary_fields_draft.csv"
    c_path = out_dir / f"{stem}_dictionary_codes_draft.csv"
    pd.DataFrame(field_rows).to_csv(f_path, index=False, encoding="utf-8-sig")
    pd.DataFrame(code_rows, columns=["field", "code", "meaning", "count",
                                     "pct_of_nonmissing"]).to_csv(
        c_path, index=False, encoding="utf-8-sig")
    return f_path, c_path


def read_input(path):
    header = 0 if HAS_HEADER else None
    for enc in ("utf-8-sig", "latin-1"):
        try:
            df = pd.read_csv(path, sep=SEPARATOR, header=header, dtype=str,
                             keep_default_na=False, encoding=enc)
            break
        except UnicodeDecodeError:
            continue
    else:
        raise SystemExit("Could not decode the file as UTF-8 or Latin-1.")
    if not HAS_HEADER:
        if df.shape[1] == len(GERMAN_COLUMNS):
            df.columns = GERMAN_COLUMNS
        else:
            print(f"WARNING: expected {len(GERMAN_COLUMNS)} columns but found "
                  f"{df.shape[1]}. Using generic names. Make sure you are using "
                  f"german.data, not german.data-numeric.")
            df.columns = [f"col_{i:02d}" for i in range(1, df.shape[1] + 1)]
    return df


def main():
    path = Path(sys.argv[1] if len(sys.argv) > 1 else INPUT_FILE).expanduser()
    if not path.is_absolute() and len(sys.argv) <= 1:
        # A plain file name is looked for next to this script, not wherever VS Code
        # happens to be opened.
        path = Path(__file__).resolve().parent / path
    if not path.is_file():
        raise SystemExit(f"Input file not found: {path}")
    out_dir = Path(OUTPUT_DIR) if OUTPUT_DIR else path.parent
    out_dir.mkdir(parents=True, exist_ok=True)

    df = read_input(path)
    n_rows, n_cols = df.shape
    dup_rows = int(df.duplicated().sum())

    rows, md_sections = [], []
    for i, col in enumerate(df.columns, start=1):
        prof, extra = profile_column(col, i, df[col], n_rows)
        rows.append(prof)
        md_sections.append((prof, extra))

    profile = pd.DataFrame(rows).reindex(columns=CSV_COLUMNS)
    csv_path = out_dir / f"{path.stem}_profile.csv"
    md_path = out_dir / f"{path.stem}_profile.md"
    profile.to_csv(csv_path, index=False, encoding="utf-8-sig")

    # ---- Markdown report ----
    L = []
    L.append(f"# Profile of {path.name}\n")
    L.append(f"- File SHA256: `{sha256_of(path)}`")
    L.append(f"- Rows: {n_rows:,}   Columns: {n_cols}")
    L.append(f"- Exact duplicate rows: {dup_rows}")
    L.append(f"- Columns with any missing value: {int((profile['missing_n'] > 0).sum())}")
    L.append("")
    L.append("## Overview")
    L.append("")
    L.append("| # | Column | Kind | Missing % | Distinct | Summary |")
    L.append("|---|--------|------|-----------|----------|---------|")
    for p, _ in md_sections:
        L.append(f"| {p['position']} | {p['column']} | {p['kind']} | {p['missing_pct']} | "
                 f"{p['distinct']} | {p.get('shape_summary', '')} |")
    L.append("")
    L.append("## Column detail")
    for p, extra in md_sections:
        L.append("")
        L.append(f"### {p['position']}. {p['column']}  ({p['kind']})")
        L.append("")
        L.append(f"- Missing: {p['missing_n']} ({p['missing_pct']}%)"
                 + (f"; tokens: {p['missing_tokens_found']}" if p.get('missing_tokens_found') else ""))
        if p["kind"].startswith("numeric"):
            L.append(f"- Min {fmt_num(p['min'])} | Q1 {fmt_num(p['q1'])} | Median {fmt_num(p['median'])} "
                     f"| Q3 {fmt_num(p['q3'])} | Max {fmt_num(p['max'])}")
            L.append(f"- Mean {p['mean']} | Std {p['std']} | Skew {p.get('skew', '')}")
            L.append(f"- Zeros: {p['zero_n']} ({p['zero_pct_nonmissing']}% of non-missing) | "
                     f"Negatives: {p['negative_n']}")
        L.append(f"- Shape: {p.get('shape_summary', '')}")
        if p.get("shape_top3"):
            L.append(f"- Value formats (A=letter, 9=digit): {p['shape_top3']}")
        if p.get("value_summary"):
            L.append(f"- Values (% of non-missing): {p['value_summary']}")
        if p.get("possible_sentinels"):
            L.append(f"- Possible sentinels: {p['possible_sentinels']}")
        L.append(f"- To document: {p.get('document_notes', '')}")
        if extra:
            L.append("")
            L.append("```")
            L += extra
            L.append("```")
    md_path.write_text("\n".join(L) + "\n", encoding="utf-8")

    fields_path, codes_path = write_dictionary_drafts(md_sections, out_dir, path.stem)

    # ---- Console summary (column-level counts only) ----
    print(f"Profiled {n_rows:,} rows x {n_cols} columns from {path.name}")
    print(f"Wrote: {csv_path}")
    print(f"Wrote: {md_path}")
    print(f"Wrote: {fields_path}")
    print(f"Wrote: {codes_path}")
    kinds = Counter(profile["kind"])
    print("Column kinds: " + ", ".join(f"{k}={v}" for k, v in kinds.items()))
    flagged = profile[profile["missing_n"] > 0]["column"].tolist()
    print("Columns with missing values: " + (", ".join(flagged) if flagged else "none"))


if __name__ == "__main__":
    main()
