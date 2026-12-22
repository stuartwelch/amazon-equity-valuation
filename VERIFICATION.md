# Verification

Checked December 22, 2026, on the files in this repository.

| Test | Result |
|---|---|
| Full recalculation in a second spreadsheet engine (LibreOffice) against saved Excel values | 0 differences |
| Formula errors (#REF!, #DIV/0!, #VALUE!, #N/A) | 0 |
| Scenario values (base value for comparables) rebuilt in Python from the model inputs | Match to 4 decimals |
| Macros, external links, cell comments | None |
| Confidential or personal financial data | None found |

## Independent rebuild

The scripts in [`verification/`](verification/) reimplement the discounting and value math without calling any Excel formula. They read the forecast drivers from the workbook, so they test the calculation and not the judgment behind the assumptions. For the combined report, ratio analyzer and screener, only the recalculation and error tests were run.

```
AMZN_DCF.xlsx WACC rebuilt 11.3064% | workbook 11.3064%
   Bear  rebuilt $96.7275 | workbook $96.7275 | difference -0.000000
   Base  rebuilt $210.0824 | workbook $210.0824 | difference -0.000000
   Bull  rebuilt $345.0835 | workbook $345.0835 | difference +0.000000
AMZN comps medians [27.13, 17.13, 6.89] base 243.5139 243.513896475133 P/E value 203.03 EV/EBITDA value 284.0
```

To rerun: `pip install openpyxl`, then `python verification/<script>.py`.

## Inputs traced to the filing

A sample of key inputs was compared with the source document. All agreed.

| Item | Filing value |
|---|---:|
| Shares outstanding, Oct 21, 2026 | 10,813.138mm |
| Net sales, nine months 2026 / 2025 | \$584,069mm / \$503,538mm |
| Operating income, nine months 2026 / 2025 | \$79,389mm / \$54,998mm |
| Cash / marketable securities | \$55,783mm / \$58,443mm |
| Long-term debt | \$173,125mm |
| D&A, trailing 12 months | \$79,353mm |

Source: [Amazon Form 10-Q, quarter ended Sep 30, 2026](https://www.sec.gov/Archives/edgar/data/1018724/000101872426000040/amzn-20260930.htm)

Other inputs, including market estimates, rely on the source log and were not all re-traced.
