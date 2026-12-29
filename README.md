# European KYB Company Verification Starter Kit (FR · NO · FI · CZ · EU VAT · LEI)

Verify European legal entities directly against **official national open government business registries** under one consistent JSON schema:

- **France INSEE SIRENE / RNE** (15M+ companies · SIREN, SIRET, FR VAT, directors, financials)
- **Norway Brønnøysundregistrene (BRREG)** (1M+ companies · Org.nr, MVA VAT, board, bankruptcy flags)
- **Finland PRH / YTJ v3** (800k+ companies · Y-tunnus, FI VAT, Prepayment Tax Register)
- **Czech Ministry of Finance ARES v3** (3M+ companies · IČO, CZ DIČ VAT, Jednatel board, insolvency)
- **EU VIES VAT Validator** & **Global GLEIF LEI**

### Companion Links
- **Free offline EU VAT, SIREN, Y-tunnus & ICO Format Checker:** [logiover.com/tools/eu-vat-format-checker/](https://logiover.com/tools/eu-vat-format-checker/)
- **Full EU KYB Comparison Guide (2026):** [logiover.com/guides/nordic-central-europe-kyb-api-comparison-2026/](https://logiover.com/guides/nordic-central-europe-kyb-api-comparison-2026/)
- **Official Python SDK:** `pip install logiover` ([PyPI](https://pypi.org/project/logiover/))
- **75-Tool MIT MCP Server (Claude & Cursor):** [github.com/logiover/logiover-mcp-server](https://github.com/logiover/logiover-mcp-server)

## Usage

```bash
pip install logiover
export RAPIDAPI_KEY="your_rapidapi_key"
python verify_eu_kyb.py
```
