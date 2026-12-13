# Provenance

Retrieved 13 December 2026 from the BLS LN (CPS) database. Checksums in `SHA256SUMS`.

- `ln-series-selected.tsv`: the 40 rows of https://download.bls.gov/pub/time.series/ln/ln.series for the not-seasonally-adjusted monthly employment-population ratios used here (women and men, all ages and by age group). Five columns, in order: series_id, periodicity_code, series_title, begin_year, end_year.
- `ln-employment-population-ratio-data.tsv`: the rows of https://download.bls.gov/pub/time.series/ln/ln.data.1.AllData (394 MB, published 4 December 2026) for those series: series_id, year, period (M01–M12 months, M13 annual average), value, footnote.

The extract was made by streaming the full file and keeping rows whose series_id is in the list. The build uses only the M13 annual averages. 2026 has no annual average yet and is left out. "55 yrs. & over" was extracted but is not used, because it overlaps 55-64 and 65+.

BLS blocks requests without a User-Agent that identifies the requester; the files were fetched with a descriptive User-Agent.

Build: `python3 scripts/build.py`.
