Thompson Axiomata technical evidence: rag-citation-checks

Evidence type: synthetic worked example. Version 1, December 2, 2026.
Prepared with AI assistance and checked by executable fixture assertions.
No customer records, measured customer benefits or independently reviewed accuracy claims.

REPRODUCE (Python 3.10 or newer)
Create and activate an isolated Python environment, then run from this extracted folder:
python reproduce.py

The runner uses local files and writes regenerated results to actual/.
expected/ contains the outputs produced during preparation. RDF blank-node identifiers
and serialization order may differ; compare semantic/query results, not Turtle byte order.
The runner exits with an error if its expected counts or answer checks fail.
For an exploratory change, update your expectations explicitly; keep this frozen copy.
Installing dependencies needs internet access. Running the examples does not call a model or service.

LIMITATIONS
This is a deterministic checker contract example with hand-written structured claims. It does not generate answers, extract claims from prose, judge paraphrases or establish model accuracy. A supported verdict means exact presence in at least one cited record, not that every citation supports the claim. Unsupported means absent from the supplied fixture, not necessarily false.

PROVENANCE
All business data, record IDs and claims are invented teaching fixtures.
The architecture fixture is the accepted output of the schema-to-ontology example.
manifest-sha256.json records the packaged source and expected-output hashes.

LICENSE
Original example code, fixtures and documentation: MIT; see LICENSE.txt.
Third-party libraries retain their own licenses and are installed separately.
