# Procurement Invoice Line Tax Reconciler

**GOVIND AI LABS — Govind Singh Kushwah**

Reconcile fictional invoice subtotal, line-level tax rounding and declared invoice totals in integer cents.

## Quick Start

Python 3.10+; standard library only.

```sh
python main.py examples/input.json
python -m unittest discover -s tests -v
```

## Scope and Limitations

Nonnegative integer cents and basis points. Half-up tax rounding per line; not tax advice or a jurisdiction-specific calculation. Use synthetic data only.

## Research Context and Attribution

- [Janu-Chaudhary/chardi-contracts](https://github.com/Janu-Chaudhary/chardi-contracts) — register #131, reported license: unknown; research reference only.
- [ConorsCode/open-fedspend-data](https://github.com/ConorsCode/open-fedspend-data) — register #133, reported license: MIT; research reference only.

Independently written with AI assistance. No upstream repository code, assets, models or datasets copied or bundled. Upstream licenses remain unchanged. Original contribution: MIT, as authorized by the repository owner.

## Verification

See TEST_REPORT.txt. Remote GitHub CI not verified.

Original contribution: MIT (see LICENSE). Upstream licenses and attribution remain unchanged.
