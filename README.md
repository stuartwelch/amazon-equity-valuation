# Amazon: a strong business at a full price

Segment-level DCF, trading comparables, five-year ratio analysis and a peer screener, joined in one stock report.

**[Project page](https://stuartwelch52.github.io/projects/amazon.html)** | **[Portfolio](https://stuartwelch52.github.io/)** | **[Methodology](METHODOLOGY.md)** | **[Data sources](DATA_SOURCES.md)** | **[Verification](VERIFICATION.md)**

## Summary

At $269.62, Amazon trades above my blended value of $227.56. The DCF gives $215.49 (probability-weighted) and the peer comparison in the report agrees on direction. The business itself is strong: 12 of 14 financial health checks pass.

| Company | Method | Price | Bear | Base | Bull | Base vs. price | Model signal | Valued |
|---|---|---:|---:|---:|---:|---:|---|---|
| Amazon (AMZN) | DCF | $269.62 | $96.73 | $210.08 | $345.08 | −22% | SELL / AVOID | Dec 21, 2026 |

The model signal uses the probability-weighted value (25% bear, 50% base, 25% bull).

## Key findings

- **What the price assumes:** The market price needs about 5.8% perpetual growth, against my 3.0%.
- **What failed:** Current ratio (1.05 against a 1.20 benchmark) and free cash flow margin (1.6% against 5.0%). Capital spending rose from $55.4bn in 2021 to $128.3bn in 2025.
- **How firm it is:** 6 of 25 tested WACC and growth combinations land above the price. The DCF decision holds under every scenario weighting tested.

## Download the workbooks

| File | Contents |
|---|---|
| [AMZN_Combined_Stock_Report.xlsx](https://github.com/Stuartwelch52/amazon-equity-valuation/raw/main/workbooks/AMZN_Combined_Stock_Report.xlsx) | Combined stock report |
| [AMZN_DCF.xlsx](https://github.com/Stuartwelch52/amazon-equity-valuation/raw/main/workbooks/AMZN_DCF.xlsx) | DCF model |
| [AMZN_Comparable_Companies.xlsx](https://github.com/Stuartwelch52/amazon-equity-valuation/raw/main/workbooks/AMZN_Comparable_Companies.xlsx) | Comparable companies |
| [AMZN_Financial_Ratios.xlsx](https://github.com/Stuartwelch52/amazon-equity-valuation/raw/main/workbooks/AMZN_Financial_Ratios.xlsx) | Financial ratio analyzer, FY2021 to FY2025 |
| [AMZN_Peers_Stock_Screener.xlsx](https://github.com/Stuartwelch52/amazon-equity-valuation/raw/main/workbooks/AMZN_Peers_Stock_Screener.xlsx) | Peer screener |

## Screenshots

**DCF projection and equity bridge**

![DCF projection and equity bridge](screenshots/AMZN_DCF_DCF.png)

**Sensitivity to WACC, growth, margin and RONIC**

![Sensitivity to WACC, growth, margin and RONIC](screenshots/AMZN_DCF_Sensitivity.png)

**Peer multiples and implied value**

![Peer multiples and implied value](screenshots/AMZN_Comparable_Companies_Comps.png)

**Five years of ratios from the 10-Ks**

![Five years of ratios from the 10-Ks](screenshots/AMZN_Financial_Ratios_Ratios.png)

## Limitations

- Terminal value is 78% of enterprise value, so long-run margin and return assumptions carry most of the answer.
- The standalone comps result is a close HOLD. Removing Walmart or Costco from the peer group turns it into a SELL.
- The stake in Anthropic is marked to a newly listed, volatile share price, which moves the equity value.
- The ratio workbook uses the Dec 18 close and the other valuations use Dec 21.

## How to use a workbook

1. Download the file and open it in Excel. Click **Enable Editing** if prompted.
2. Start on **Summary**, then **Decision** for the full reasoning.
3. Change the yellow cells on **Inputs** or **Scenarios**. Everything else updates.
4. Check **Validation** before relying on a result. **Sources** logs where each input came from.

## About

Built by Stuart Welch. [LinkedIn](https://www.linkedin.com/in/stuartwwelch/) | [Portfolio](https://stuartwelch52.github.io/)

Educational analysis based on public information. Not investment advice. Results are dated and depend on the assumptions shown.
