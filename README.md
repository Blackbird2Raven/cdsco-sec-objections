# cdsco-sec-objections

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24899415.svg)](https://doi.org/10.5281/zenodo.24899415)

A small, **zero-dependency** command-line lookup over **India's CDSCO Subject Expert
Committee (SEC) decisions** — what the committee approved, queried, deferred or
rejected, and the objections it raised — built from the committees' **public
meeting minutes**.

Every clinical-trial and new-drug application in India goes before a CDSCO SEC. The
committees' recommendations are public, patterned and predictable — but scattered
across hundreds of unsearchable PDFs. This tool makes that record greppable from a
terminal, and each result links back to the original CDSCO minute.

> **This repo ships a 2025 sample (~1,100 decisions).** The full multi-year record,
> updated weekly with the committee's verbatim wording, is browsable free — no account,
> no upload: **https://yantika.com/explorer.html**

## Findings from the full record
- [What objections does CDSCO raise most often?](https://yantika.com/resources/most-common-cdsco-objections.html):
  objection types ranked by how many SEC decisions raise them, with the committee's own wording.
- [Does CDSCO reject clinical trials in India?](https://yantika.com/resources/does-cdsco-reject-clinical-trials.html):
  how SEC decisions break down by outcome (approved, approved with conditions, sent back,
  deferred, not recommended).

Both pages are computed from the full multi-year record and updated as new minutes are published.

## By therapeutic area

For each area, what the SEC most often asks for (with the committee's own words) and where industry trials ran in India (sites, states and ethics committees from CTRI):

- [Oncology](https://yantika.com/readiness/oncology.html)
- [Vaccines](https://yantika.com/readiness/vaccine.html)
- [Diabetes and endocrine](https://yantika.com/readiness/diabetes-and-endocrine.html)
- [Cardiology and renal](https://yantika.com/readiness/cardiology-and-renal.html)
- [Neurology and psychiatry](https://yantika.com/readiness/neurology-and-psychiatry.html)
- [Infectious disease](https://yantika.com/readiness/infectious-disease.html)
- [Respiratory](https://yantika.com/readiness/respiratory.html)
- [Gastroenterology and hepatology](https://yantika.com/readiness/gastroenterology-and-hepatology.html)
- [Pain and rheumatology](https://yantika.com/readiness/pain-and-rheumatology.html)
- [Dermatology](https://yantika.com/readiness/dermatology.html)
- [Women's health and urology](https://yantika.com/readiness/womens-health-and-urology.html)
- [Ophthalmology](https://yantika.com/readiness/ophthalmology.html)

## Install

No dependencies. Python 3.8+.

```bash
git clone https://github.com/Blackbird2Raven/cdsco-sec-objections
cd cdsco-sec-objections
python cdsco_sec.py --stats
```

## Usage

```bash
# dataset summary (counts, date range, top objections)
python cdsco_sec.py --stats

# decisions in one area with a given outcome
python cdsco_sec.py --area Oncology --outcome rejected_or_not_recommended

# everything where the committee asked for Indian/local data
python cdsco_sec.py --objection indian_representation_local_data --limit 5

# by sponsor, as JSON
python cdsco_sec.py --sponsor "Dr. Reddy" --json

# free-text over drug/proposal + summary
python cdsco_sec.py --text pembrolizumab
```

Outcomes: `approved`, `approved_with_conditions`, `further_information_required`,
`deferred_or_other`, `rejected_or_not_recommended`, `insufficient_text`.

Objection type keys are listed in [`objection_taxonomy.json`](objection_taxonomy.json)
(with definitions and frequencies).

## Data

- `cdsco_sec_decisions.jsonl` — one decision per line (sponsor, drug, date, area,
  outcome, objection types, a short recommendation excerpt, and the source PDF URL).
- `objection_taxonomy.json` — the 14 objection categories, plain-language
  definitions, and how often each appears.

The full dataset (CSV + JSONL + dataset card) is also published on
[Hugging Face](https://huggingface.co/) and [Kaggle](https://www.kaggle.com/)
(search "Yantika CDSCO SEC").

## Provenance & limitations

Underlying facts (decisions, sponsors, dates, recommendation text) are from **public
CDSCO SEC minutes**. The **labels, summaries and objection taxonomy are analysis by
[Yantika](https://yantika.com/)**, produced by AI models and quote-checked against the
source text. This is **not** an official or national statistic, and **not** regulatory
or legal advice. Not affiliated with CDSCO or ICMR. One decision can carry several
objection types; `insufficient_text` marks minutes too terse to classify.

## Citation

Yantika (2026). *CDSCO Subject Expert Committee decisions and objections, India (2025 sample).* Zenodo. https://doi.org/10.5281/zenodo.24899415

## License

The Yantika-added layer (labels, summaries, taxonomy) is **CC BY 4.0** — use it freely
with attribution and a link to https://yantika.com/. The underlying minutes are public
records of the Government of India. See [LICENSE](LICENSE).
