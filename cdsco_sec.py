#!/usr/bin/env python3
"""cdsco-sec: a tiny, zero-dependency lookup over India's CDSCO Subject Expert
Committee (SEC) decisions — what the committee approved, queried or rejected, and
the objections it raised, from its public meeting minutes.

Data: cdsco_sec_decisions.jsonl (bundled). Full interactive explorer, with the
committee's verbatim wording and source links: https://yantika.com/explorer.html

Examples:
  python cdsco_sec.py --stats
  python cdsco_sec.py --area Oncology --outcome rejected_or_not_recommended
  python cdsco_sec.py --objection indian_representation_local_data --limit 5
  python cdsco_sec.py --sponsor "Dr. Reddy" --json
  python cdsco_sec.py --text pembrolizumab
"""
import argparse
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "cdsco_sec_decisions.jsonl"
TAX = HERE / "objection_taxonomy.json"


def load():
    if not DATA.exists():
        sys.exit(f"missing {DATA.name} (keep it next to this script)")
    return [json.loads(l) for l in DATA.read_text(encoding="utf-8").splitlines() if l.strip()]


def match(r, a):
    if a.area and a.area.lower() not in (r.get("therapeutic_area") or "").lower():
        return False
    if a.outcome and a.outcome != r.get("outcome"):
        return False
    if a.sponsor and a.sponsor.lower() not in (r.get("sponsor") or "").lower():
        return False
    if a.objection and a.objection.lower() not in (r.get("objection_types") or "").lower():
        return False
    if a.text:
        hay = (r.get("drug_or_proposal", "") + " " + r.get("summary", "")).lower()
        if a.text.lower() not in hay:
            return False
    return True


def stats(recs):
    print(f"decisions        : {len(recs):,}")
    dates = sorted(r.get("meeting_date", "") for r in recs if r.get("meeting_date"))
    if dates:
        print(f"meeting dates    : {dates[0]} to {dates[-1]}")
    print("\noutcomes:")
    for k, v in Counter(r.get("outcome") for r in recs).most_common():
        print(f"  {v:5,}  {k}")
    print("\ntop objection types:")
    oc = Counter()
    for r in recs:
        for o in (r.get("objection_types") or "").split("|"):
            if o:
                oc[o] += 1
    labels = {}
    if TAX.exists():
        labels = {t["objection_type"]: t["label"] for t in json.loads(TAX.read_text(encoding="utf-8"))}
    for k, v in oc.most_common(10):
        print(f"  {v:5,}  {labels.get(k, k)}")
    print("\nFull explorer: https://yantika.com/explorer.html")


def main():
    p = argparse.ArgumentParser(description="Lookup over CDSCO SEC decisions (data: yantika.com).")
    p.add_argument("--area", help="therapeutic area contains")
    p.add_argument("--outcome", help="exact outcome (e.g. rejected_or_not_recommended)")
    p.add_argument("--sponsor", help="sponsor/applicant contains")
    p.add_argument("--objection", help="objection type key contains (see objection_taxonomy.json)")
    p.add_argument("--text", help="drug/proposal or summary contains")
    p.add_argument("--limit", type=int, default=20)
    p.add_argument("--json", action="store_true", help="print full matching records as JSON")
    p.add_argument("--stats", action="store_true", help="print dataset summary and exit")
    a = p.parse_args()

    recs = load()
    if a.stats:
        stats(recs)
        return
    hits = [r for r in recs if match(r, a)]
    print(f"{len(hits):,} match(es)" + (f", showing {a.limit}" if len(hits) > a.limit else ""))
    shown = hits[: a.limit]
    if a.json:
        print(json.dumps(shown, indent=2, ensure_ascii=False))
        return
    for r in shown:
        objs = (r.get("objection_labels") or "").replace("|", ", ") or "—"
        print(f"\n[{r.get('outcome')}] {r.get('meeting_date')} · {r.get('therapeutic_area')}")
        print(f"  {r.get('sponsor')} — {r.get('drug_or_proposal')}")
        print(f"  objections: {objs}")
        if r.get("cdsco_source_url"):
            print(f"  source: {r['cdsco_source_url']}")


if __name__ == "__main__":
    main()
