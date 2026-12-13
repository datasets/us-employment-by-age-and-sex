"""Build data/employment-rate-by-age-and-sex.csv from the archived BLS CPS (LN) extracts."""
import csv, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
A = ROOT / "archive"

series = {}
for row in csv.reader(open(A / "ln-series-selected.tsv"), delimiter="\t"):
    sid, title = row[0].strip(), row[2]
    m = re.match(r"\(Unadj\) Employment-Population Ratio - (?:(.+?), )?(Men|Women)$", title)
    assert m, title
    age, sex = m.group(1) or "16 yrs. & over", m.group(2).lower()
    if age == "55 yrs. & over":
        continue  # overlaps 55-64 and 65+
    r = re.match(r"(\d+)-(\d+) yrs\.$", age) or re.match(r"(\d+) yrs\. & over$", age)
    lo = int(r.group(1))
    hi = int(r.group(2)) if r.lastindex == 2 else None
    label = f"{lo}-{hi}" if hi else f"{lo}+"
    series[sid] = (label, lo, hi, sex)

values = {}
for row in csv.reader(open(A / "ln-employment-population-ratio-data.tsv"), delimiter="\t"):
    sid, year, period, value = row[0].strip(), int(row[1]), row[2], row[3].strip()
    if sid in series and period == "M13":  # BLS annual average
        label, lo, hi, sex = series[sid]
        values.setdefault((year, label, lo, hi), {})[sex] = float(value)

rows = []
for (year, label, lo, hi), v in sorted(values.items(), key=lambda kv: (kv[0][0], kv[0][2], kv[0][3] or 999)):
    assert set(v) == {"women", "men"}, (year, label)
    rows.append({"year": year, "age_group": label, "age_from": lo, "age_to": hi if hi else "",
                 "women": v["women"], "men": v["men"]})

with open(ROOT / "data/employment-rate-by-age-and-sex.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader(); w.writerows(rows)
print(len(rows), "rows;", min(r["year"] for r in rows), "-", max(r["year"] for r in rows))
