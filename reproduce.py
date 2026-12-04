"""Synthetic exact-match citation contract checks. No model or network calls."""
from pathlib import Path
from collections import Counter
import csv
import json

ROOT = Path(__file__).resolve().parent

def classify(claim, records):
    triple, citations = claim.get('triple'), claim.get('citations')
    if not isinstance(triple, list) or len(triple) != 3 or not all(isinstance(v, str) and v.strip() for v in triple):
        return 'invalid', 'Expected three non-empty strings.'
    if not isinstance(citations, list) or not citations or not all(isinstance(c, str) and c in records for c in citations):
        return 'invalid', 'A citation is missing or references an unknown record.'
    if any(triple in records[c] for c in citations):
        return 'supported', 'Exact triple occurs in at least one cited record.'
    if any(triple in rows for rows in records.values()):
        return 'mis-cited', 'Exact triple occurs only outside the cited records.'
    return 'unsupported', 'No supplied record contains the exact triple.'

def main():
    records = json.loads((ROOT / 'records.json').read_text())
    claims = json.loads((ROOT / 'claims.json').read_text())
    expected = json.loads((ROOT / 'expected.json').read_text())
    if not records or not claims or len({c['id'] for c in claims}) != len(claims):
        raise ValueError('Provide non-empty records and claims with unique IDs.')
    if set(expected) != {c['id'] for c in claims}:
        raise ValueError('Expected verdict IDs must match claim IDs.')
    rows = []
    for claim in claims:
        verdict, reason = classify(claim, records)
        rows.append({'claim_id': claim['id'], 'verdict': verdict, 'reason': reason})
        if verdict != expected[claim['id']]:
            raise AssertionError(f"Unexpected verdict for {claim['id']}: {verdict}")
    out = ROOT / 'actual'
    out.mkdir(exist_ok=True)
    with (out / 'report.csv').open('w', newline='', encoding='utf-8') as stream:
        writer = csv.DictWriter(stream, fieldnames=['claim_id', 'verdict', 'reason'])
        writer.writeheader()
        writer.writerows(rows)
    summary = {'claims': len(rows), 'records': len(records), 'counts': dict(sorted(Counter(r['verdict'] for r in rows).items()))}
    (out / 'summary.json').write_text(json.dumps(summary, indent=2) + '\n')
    print(json.dumps(summary))

if __name__ == '__main__':
    main()
