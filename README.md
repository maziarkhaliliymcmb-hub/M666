# M666 — Symmetric Interaction Matrix

M666 defines the 666 canonical slots for 36 genes: 630 unordered pairs plus 36 diagonal self-relations. It stores active relations sparsely; it does not pre-create 666 records.

The matrix is symmetric: (i,j) and (j,i) resolve to one slot. Relation weights and confidence must be evidence-backed.

## Run
```bash
python -m pip install -r requirements.txt
python -m pip install -e .
pytest -q
```

See `M666_SPEC.md` for the standard and `docs/integration-contract.md` for the cross-model interoperability boundary.

## Documentation quality gate
Pull requests run `docs-consistency` to verify the M666 standard, interoperability contract, database governance guidance, and local Markdown links. Implementation, schema, and migration changes require a documentation update in the same PR. This check does not infer relation weights or activate graph records.

Change trace: CHG-20261124-M36-001 (canonical record in 36OS-database).
Governance record revision: 2.
