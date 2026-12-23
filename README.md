# rag-citation-checks

Twelve controlled citation checks across three invented records, with inputs, runner and every verdict available to reproduce.

## Run

Python 3.10 or newer, in a fresh virtual environment:

```
python reproduce.py
```

Results are written to `actual/` and checked against `expected/`. The run exits with an error if a check fails. A passing run prints:

```
{"claims": 12, "records": 3, "counts": {"invalid": 2, "mis-cited": 3, "supported": 4, "unsupported": 3}}
```

## Read more

- Walkthrough: https://thompsonaxiomata.com/resources/rag-citation-checks
- Docs: https://thompsonaxiomata.com/docs/ontology/query-sparql-rag
- Learn: https://learn.thompsonaxiomata.com/tracks/nlp-and-practical-llms/rag-and-grounding-basics/

All data is invented for teaching. Scope, limits and provenance are in [README.txt](README.txt). MIT licensed; see [LICENSE.txt](LICENSE.txt).

Made by [Thompson Axiomata](https://thompsonaxiomata.com/).

## Verify saved results

After running `python reproduce.py`, run `python -m unittest -v` from the repository root. The tests compare the summary and all twelve CSV rows, including verdict reasons against [the expected outputs](expected/). CSV parsing keeps the comparison independent of platform line endings.
