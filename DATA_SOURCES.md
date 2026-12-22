# Data sources

Exported from the **Sources** tab of each workbook. Dates are filing or as-of dates.

## Combined stock report (`AMZN_Combined_Stock_Report.xlsx`)

| Input | Value | Source | Date |
|---|---|---|---|
| Market price | 269.62 | https://ca.finance.yahoo.com/quote/AMZN/ | Dec 21, 2026 |
| Risk-free rate | 5.02% | https://dailyletter.us/story/10-year-treasury-yield-closes-5-02-percent-chicago-fed-index-falls-minus-0 | Dec 21, 2026 |
| Raw beta | 1.46 | https://stockanalysis.com/stocks/amzn/statistics/ | Dec 18, 2026 |
| Implied ERP | 4.62% | https://pages.stern.nyu.edu/~adamodar/New_Home_Page/home.htm | Dec 1, 2026 |
| Base balance sheet / LTM financials | TTM revenue 797,455; EBIT 104,366; debt 204,173 | https://www.sec.gov/Archives/edgar/data/1018724/000101872426000040/amzn-20260930.htm | Sep 30, 2026 |
| Dilution instruments | 10,813.138 shares + 223.3 RSUs | https://www.sec.gov/Archives/edgar/data/1018724/000101872426000040/amzn-20260930.htm | Oct 29, 2026 |
| Cash & short-term investments | 94,226 | https://www.sec.gov/Archives/edgar/data/1018724/000101872426000040/amzn-20260930.htm | Oct 29, 2026 |
| EBITDA, normalized | 160,074 | AMZN_Comparable_Companies.xlsx, Inputs and Sources, Adjustment Build | Dec 21, 2026 |
| Net income for P/E, normalized | 81,912 | AMZN_Comparable_Companies.xlsx, Inputs and Sources, Adjustment Build | Dec 21, 2026 |
| Non-operating investments at Sep 30 (after tax) | 243,834 | https://www.sec.gov/Archives/edgar/data/1018724/000101872426000040/amzn-20260930.htm | Oct 29, 2026 |
| Elapsed-period cash (part of Inputs B44) | -21,340.10 | Scenarios, base case Year 1 × Inputs B43 | Dec 21, 2026 |
| Convertible notes issued Dec 4 (part of Inputs B44) | -1,425 | https://www.sec.gov/Archives/edgar/data/0001018724/000110465926134848/tm2631152d1_ex99-2.htm | Dec 4, 2026 |
| Anthropic stake re-marked to market (part of Inputs B44) | 214,593.70 | https://www.sec.gov/Archives/edgar/data/0002130357/000162828026074944/anthropicpbc-424b4.htm | Dec 21, 2026 |
| Anthropic share price | 148.50 | https://finance.yahoo.com/quote/ANT/ | Dec 21, 2026 |
| Tax rate | 23.00% | AMZN_DCF.xlsx, Sources row 28 | Dec 11, 2026 |
| Pre-tax cost of debt | 0.06 | https://www.sec.gov/Archives/edgar/data/1018724/000101872426000040/amzn-20260930.htm | Oct 29, 2026 |
| Terminal beta and WACC fade | 1.0; fade on | AMZN_DCF.xlsx, WACC C20 | Dec 11, 2026 |
| Revenue paths | Bear / base / bull | AMZN_DCF.xlsx, Revenue Build | Dec 11, 2026 |
| Year 1 revenue check | 892,970 | https://businessquant.com/stocks/amzn/estimates/ | Dec 21, 2026 |
| Margin, D&A, capex and working capital paths | Scenarios grids | AMZN_DCF.xlsx, Operating Forecast | Dec 11, 2026 |
| Terminal growth and RONIC | 2.5 / 3.0 / 3.5%; 12 / 15 / 18% | AMZN_DCF.xlsx, Sources row 30 | Dec 11, 2026 |
| Scenario probabilities and decision basis | 25 / 50 / 25; Expected | AMZN_DCF.xlsx, Case Inputs B24 | Dec 11, 2026 |
| Peer prices | MSFT 458.76, GOOGL 290.16, META 722.49, WMT 121.66, COST 1,030.56 | https://www.marketalleys.com/post/marketalleys-closing-tape-2026-12-21 | Dec 21, 2026 |
| Peer fundamentals | See Comps rows 7–11 | AMZN_Comparable_Companies.xlsx, Inputs and Sources, Adjustment Build | Dec 21, 2026 |
| Alphabet non-operating investments | 240,330.90 | https://www.sec.gov/Archives/edgar/data/1652044/000165204426000084/goog-20260930.htm | Dec 21, 2026 |
| Five years of statements | 75 figures | AMZN_Financial_Ratios.xlsx | Dec 20, 2026 |
| Blend and method weights | 50/50 DCF–Comps; 50/50/0 multiples | Combined Stock Report Template defaults | Dec 21, 2026 |
| Tie to the house DCF | Identical: \$215.49 | AMZN_DCF.xlsx, Case Review B9:B12 | Dec 21, 2026 |
| Gap to the house Comps | \$239.63 vs. \$243.51 | AMZN_Comparable_Companies.xlsx, Inputs and Sources, Case Review B9 | Dec 21, 2026 |

## DCF model (`AMZN_DCF.xlsx`)

| Input | Value | Source | Date |
|---|---|---|---|
| Share price | 269.62 | https://ca.finance.yahoo.com/quote/AMZN/ | Dec 21, 2026 |
| Diluted shares outstanding | 11,036.44 | https://www.sec.gov/Archives/edgar/data/1018724/000101872426000040/amzn-20260930.htm | Oct 29, 2026 |
| Cash & equivalents | 114,226 | https://www.sec.gov/Archives/edgar/data/1018724/000101872426000040/amzn-20260930.htm | Oct 29, 2026 |
| Debt & financing claims | 179,952 | https://www.sec.gov/Archives/edgar/data/1018724/000101872426000040/amzn-20260930.htm | Oct 29, 2026 |
| Base-year revenue (last 12 months) | 797,455 | https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/ | Oct 29, 2026 |
| Risk-free rate | 5.02% | https://dailyletter.us/story/10-year-treasury-yield-closes-5-02-percent-chicago-fed-index-falls-minus-0 | Dec 21, 2026 |
| Beta | 1.46 | https://stockanalysis.com/stocks/amzn/ | Dec 18, 2026 |
| Equity risk premium | 4.62% | https://pages.stern.nyu.edu/adamodar/New_Home_Page/home.htm | Dec 1, 2026 |
| Cost of debt (pretax) | 6.00% | https://www.sec.gov/Archives/edgar/data/1018724/000101872426000040/amzn-20260930.htm | Oct 29, 2026 |
| TTM EBIT | 104,366 | https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/ | Oct 29, 2026 |
| North America revenue | 460,255 | https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/ | Oct 29, 2026 |
| International revenue | 175,818 | https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/ | Oct 29, 2026 |
| AWS revenue | 161,382 | https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/ | Oct 29, 2026 |
| Finance leases | 14,495 | https://www.sec.gov/Archives/edgar/data/1018724/000101872426000040/amzn-20260930.htm | Oct 29, 2026 |
| Financing obligations | 9,726 | https://www.sec.gov/Archives/edgar/data/1018724/000101872426000040/amzn-20260930.htm | Oct 29, 2026 |
| Nonoperating assets | 243,834 | https://www.sec.gov/Archives/edgar/data/1018724/000101872426000040/amzn-20260930.htm | Oct 29, 2026 |
| TTM D&A | 79,353 | https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/ | Oct 29, 2026 |
| TTM SBC | 19,873 | https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/ | Oct 29, 2026 |
| TTM net capex | 210,657 | https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/ | Oct 29, 2026 |
| Analyst target | 326.65 | https://stockanalysis.com/stocks/amzn/forecast/ | Dec 10, 2026 |
| Capex consensus 2027 | 286,000 | https://advisor.morganstanley.com/atlantic-legacy-group/documents/field/a/at/atlantic-legacy-group/AM_-_NovEconDeck.pdf | Nov 8, 2026 |
| Cash reserve | 20,000 | https://www.sec.gov/Archives/edgar/data/1018724/000101872426000040/amzn-20260930.htm | Oct 29, 2026 |
| Revenue path | 3 segments | https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/ | Oct 29, 2026 |
| Margin path | Segment-specific | https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/ | Oct 29, 2026 |
| Tax rate | 23.00% | https://www.sec.gov/Archives/edgar/data/1018724/000101872426000040/amzn-20260930.htm | Oct 29, 2026 |
| Reinvestment | Shared D&A/capex path | https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/ | Oct 29, 2026 |
| Terminal growth and returns | 2.5%-3.5%; 12%-18% | https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/ | Oct 29, 2026 |
| Peer multiple | 14.70 | https://sheaco.com/wp-content/uploads/2026/11/Quarterly-Software-Market-Review-Q3-2026.pdf | Sep 30, 2026 |
| Consensus sales CY27 | 961,600 | https://www.trefis.com/data/companies/amzn?from=SPAX-2026-06-05 |  |
| Aligned revenue consensus | 892,970 | https://businessquant.com/stocks/amzn/estimates/ | Dec 21, 2026 |
| FY2027 revenue consensus | 960,560 | https://finance.yahoo.com/quote/AMZN/analysis/ |  |
| FY2027 EPS consensus | 10.69 | https://finance.yahoo.com/quote/AMZN/analysis/ |  |
| MSFT forward multiples | 14.1x EV/EBITDA; 22x PE | https://www.qddresearch.com/us/msft/ |  |
| GOOGL forward multiples | 10.9x EV/EBITDA; 18.3x PE | https://www.qddresearch.com/us/googl/ |  |
| ORCL forward multiples | 7.9x EV/EBITDA; 11.9x PE | https://www.qddresearch.com/us/orcl/ |  |
| WMT forward multiples | 19.8x EV/EBITDA; 38.8x PE | https://www.qddresearch.com/us/wmt/ |  |
| COST forward multiples | 28.9x EV/EBITDA; 46.7x PE | https://www.qddresearch.com/us/cost/ |  |
| Market price | 269.62 | https://ca.finance.yahoo.com/quote/AMZN/ | Dec 21, 2026 |
| Convertible notes, Dec 4 | -1,425 | https://www.sec.gov/Archives/edgar/data/0001018724/000110465926134848/tm2631152d1_ex99-2.htm | Dec 4, 2026 |
| Anthropic stake re-marked to market | 214,593.70 | https://www.sec.gov/Archives/edgar/data/0002130357/000162828026074944/anthropicpbc-424b4.htm | Dec 21, 2026 |
| Anthropic share price | 148.50 | https://finance.yahoo.com/quote/ANT/ | Dec 21, 2026 |

## Comparable companies (`AMZN_Comparable_Companies.xlsx`)

| Input | Value | Source | Date |
|---|---|---|---|
| AMZN: share price | \$269.62 | https://ca.finance.yahoo.com/quote/AMZN/ | Dec 21, 2026 |
| AMZN: 12-month revenue, EBITDA, net income | 797,455 / 183,719 / 134,779 | https://www.sec.gov/Archives/edgar/data/1018724/000101872426000040/amzn-20260930.htm | Oct 29, 2026 |
| AMZN: shares, debt, cash, other claims, investments | 10,945.1 / 217,173 / 125,801 / 0 / 458,428 | https://www.sec.gov/Archives/edgar/data/1018724/000101872426000040/amzn-20260930.htm | Oct 29, 2026 |
| AMZN: one-off adjustments (EBITDA and net income) | -23,645 / -52,867 | https://www.sec.gov/Archives/edgar/data/1018724/000101872426000040/amzn-20260930.htm | Oct 29, 2026 |
| MSFT: share price | \$458.76 | https://www.marketalleys.com/post/marketalleys-closing-tape-2026-12-21 | Dec 21, 2026 |
| MSFT: 12-month revenue, EBITDA, net income | 346,445 / 205,322 / 142,631 | https://www.sec.gov/Archives/edgar/data/0000789019/000119312526436133/msft-20260930.htm | Oct 28, 2026 |
| MSFT: shares, debt, cash, other claims, investments | 7,446.2 / 106,454 / 64,509 / 0 / 37,808 | https://www.sec.gov/Archives/edgar/data/0000789019/000119312526436133/msft-20260930.htm | Oct 28, 2026 |
| MSFT: one-off adjustments (EBITDA and net income) | 0 / -11,223 | https://www.sec.gov/Archives/edgar/data/0000789019/000119312526436133/msft-20260930.htm | Oct 28, 2026 |
| GOOGL: share price | \$290.16 | https://www.marketalleys.com/post/marketalleys-closing-tape-2026-12-21 | Dec 21, 2026 |
| GOOGL: 12-month revenue, EBITDA, net income | 471,098 / 184,971 / 235,310 | https://www.sec.gov/Archives/edgar/data/1652044/000165204426000084/goog-20260930.htm | Oct 28, 2026 |
| GOOGL: shares, debt, cash, other claims, investments | 12,406.0 / 129,823 / 265,098 / 22,367 / 240,331 | https://www.sec.gov/Archives/edgar/data/1652044/000165204426000084/goog-20260930.htm | Oct 28, 2026 |
| GOOGL: one-off adjustments (EBITDA and net income) | 4,600 / -102,621 | https://www.sec.gov/Archives/edgar/data/1652044/000165204426000084/goog-20260930.htm | Oct 28, 2026 |
| META: share price | \$722.49 | https://www.marketalleys.com/post/marketalleys-closing-tape-2026-12-21 | Dec 21, 2026 |
| META: 12-month revenue, EBITDA, net income | 241,605 / 104,300 / 75,249 | https://www.sec.gov/Archives/edgar/data/0001326801/000162828026066773/meta-20260930.htm | Oct 22, 2026 |
| META: shares, debt, cash, other claims, investments | 2,577.2 / 83,666 / 82,449 / 11,415 / 32,624 | https://www.sec.gov/Archives/edgar/data/0001326801/000162828026066773/meta-20260930.htm | Oct 22, 2026 |
| META: one-off adjustments (EBITDA and net income) | 13,470 / 1,387 | https://www.sec.gov/Archives/edgar/data/0001326801/000162828026066773/meta-20260930.htm | Oct 22, 2026 |
| WMT: share price | \$121.66 | https://finance.yahoo.com/quote/WMT/ | Dec 21, 2026 |
| WMT: 12-month revenue, EBITDA, net income | 745,179 / 48,858 / 20,878 | https://www.sec.gov/Archives/edgar/data/0000104169/000010416926000174/wmt-20261031.htm | Dec 1, 2026 |
| WMT: shares, debt, cash, other claims, investments | 7,939.5 / 64,292 / 13,432 / 6,538 / 4,486 | https://www.sec.gov/Archives/edgar/data/0000104169/000010416926000174/wmt-20261031.htm | Dec 1, 2026 |
| WMT: one-off adjustments (EBITDA and net income) | 181 / 2,709 | https://www.sec.gov/Archives/edgar/data/0000104169/000010416926000174/wmt-20261031.htm | Dec 1, 2026 |
| COST: share price | \$1,030.56 | https://finance.yahoo.com/quote/COST/ | Dec 21, 2026 |
| COST: 12-month revenue, EBITDA, net income | 311,614 / 14,880 / 9,739 | https://www.sec.gov/Archives/edgar/data/909832/000090983226000185/cost-20261122.htm | Dec 17, 2026 |
| COST: shares, debt, cash, other claims, investments | 444.1 / 7,574 / 9,884 / 0 / 0 | https://www.sec.gov/Archives/edgar/data/909832/000090983226000185/cost-20261122.htm | Dec 17, 2026 |
| COST: one-off adjustments (EBITDA and net income) | -378 / -392 | https://www.sec.gov/Archives/edgar/data/909832/000090983226000185/cost-20261122.htm | Dec 17, 2026 |
| EPS growth estimates (all companies) | see Inputs row 20 | Prior version of this comps model, which cites StockAnalysis.com / S&P Global | Nov 27, 2026 |
| AMZN fiscal 2025 depreciation and interest | 41,860 | https://s2.q4cdn.com/299287126/files/doc_financials/2026/ar/Amazon-2025-Annual-Report.pdf | Feb 6, 2026 |
| META fiscal 2025 D&A and finance leases | 18,616 / 1,184 | https://www.sec.gov/Archives/edgar/data/1326801/000162828026003942/meta-20251231.htm | Jan 29, 2026 |
| WMT fiscal 2026 results | 713,163 | https://www.sec.gov/Archives/edgar/data/0000104169/000010416926000091/wmtfy26annualreport-final.pdf | Apr 24, 2026 |
| COST fiscal 2026 results and leases | 303,154 / 1,413 | https://www.sec.gov/Archives/edgar/data/0000909832/000090983226000093/cost-20260830.htm | Oct 7, 2026 |
| D&A definition check, peers | no change needed | https://www.sec.gov/Archives/edgar/data/0000789019/000119312526436133/msft-20260930.htm | Oct 28, 2026 |
| 12-month EBITDA tie-out to StockAnalysis | within 2% | Prior version of this comps model, which cites StockAnalysis.com / S&P Global | Nov 27, 2026 |
| GOOGL fiscal 2025 operating income and interest | 129,039 | https://s206.q4cdn.com/479360582/files/doc_financials/2025/q4/GOOG-10-K-2025.pdf | Feb 4, 2026 |
| MSFT OpenAI adjustment | 4,963 | https://www.sec.gov/Archives/edgar/data/0000789019/000119312526427876/d62902dars.pdf | Oct 28, 2026 |
| META legal charge and tax rate | 9,890 | https://finviz.com/news/405782/meta-reports-third-quarter-2026-results | Oct 21, 2026 |
| COST underlying growth and refunds | 289 | https://www.benzinga.com/content/64063421/costco-wholesale-q1-2027-earnings-call-transcript | Dec 11, 2026 |
| Method weights | 50 / 50 / 0 | Prior version of this comps model, which cites StockAnalysis.com / S&P Global | Nov 27, 2026 |
| Pending deals (not adjusted) | n/a | https://www.sec.gov/Archives/edgar/data/1018724/000101872426000040/amzn-20260930.htm | Oct 29, 2026 |
| AMZN: inputs vs AMZN_DCF.xlsx (reconciliation) | cash 125,801 vs 94,226; shares 10,945.1 vs 11,036.4; debt 217,173 vs 204,173 | AMZN_DCF.xlsx, Sources rows 5, 6 and 25 | Dec 21, 2026 |
| One-off sweep, all four quarters | see Adjustment Build | https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Fourth-Quarter-Results/default.aspx | Feb 5, 2026 |
| META legal accruals and Q2 charges | 19,881 | https://www.sec.gov/Archives/edgar/data/0001326801/000162828026066773/meta-20260930.htm | Oct 21, 2026 |
| MSFT Anthropic gain and retirement program | 3,200 | https://www.microsoft.com/en-us/investor/earnings/fy-2026-q4/press-release-webcast | Jul 29, 2026 |
| P/E and stakes in other companies | +15.62 a share | Derived from Inputs rows 7–19 | Dec 21, 2026 |
| AMZN: investments, corrected and re-marked | 458,428 | https://www.sec.gov/Archives/edgar/data/0002130357/000162828026074944/anthropicpbc-424b4.htm | Dec 21, 2026 |
| GOOGL: investments on the same basis | 240,331 | https://www.sec.gov/Archives/edgar/data/1652044/000165204426000084/goog-20260930.htm | Dec 21, 2026 |
| Convertible notes, Dec 4 | 13,000 | https://www.sec.gov/Archives/edgar/data/0001018724/000110465926134848/tm2631152d1_ex99-2.htm | Dec 4, 2026 |

## Financial ratio analyzer, FY2021 to FY2025 (`AMZN_Financial_Ratios.xlsx`)

| Input | Value | Source | Date |
|---|---|---|---|
| Income statement FY2021 | Revenue 469,822; COGS 272,344; EBIT 24,879; interest 1,809; NI 33,364; diluted shares 10,296 | https://www.sec.gov/Archives/edgar/data/1018724/000101872424000008/amzn-20231231.htm | Feb 2, 2024 |
| Balance sheet FY2021 | Assets 420,549; CA 161,580; inventory 32,640; CL 142,266; equity 138,245; cash 36,220 | https://www.sec.gov/Archives/edgar/data/1018724/000101872423000004/amzn-20221231.htm | Feb 3, 2023 |
| Cash flow FY2021 | OCF 46,327; net capex 55,396 | https://www.sec.gov/Archives/edgar/data/1018724/000101872424000008/amzn-20231231.htm | Feb 2, 2024 |
| Debt FY2021 | 75,031 | https://www.sec.gov/Archives/edgar/data/1018724/000101872423000004/amzn-20221231.htm | Feb 3, 2023 |
| Income statement FY2022 | Revenue 513,983; COGS 288,831; EBIT 12,248; interest 2,367; NI -2,722; diluted shares 10,189 | https://www.sec.gov/Archives/edgar/data/1018724/000101872424000008/amzn-20231231.htm | Feb 2, 2024 |
| Balance sheet FY2022 | Assets 462,675; CA 146,791; inventory 34,405; CL 155,393; equity 146,043; cash 53,888 | https://www.sec.gov/Archives/edgar/data/1018724/000101872424000008/amzn-20231231.htm | Feb 2, 2024 |
| Cash flow FY2022 | OCF 46,752; net capex 58,321 | https://www.sec.gov/Archives/edgar/data/1018724/000101872424000008/amzn-20231231.htm | Feb 2, 2024 |
| Debt FY2022 | 93,932 | https://www.sec.gov/Archives/edgar/data/1018724/000101872424000008/amzn-20231231.htm | Feb 2, 2024 |
| Income statement FY2023 | Revenue 574,785; COGS 304,739; EBIT 36,852; interest 3,182; NI 30,425; diluted shares 10,492 | https://www.sec.gov/Archives/edgar/data/1018724/000101872426000004/amzn-20251231.htm | Feb 6, 2026 |
| Balance sheet FY2023 | Assets 527,854; CA 172,351; inventory 33,318; CL 164,917; equity 201,875; cash 73,387 | https://www.sec.gov/Archives/edgar/data/1018724/000101872424000008/amzn-20231231.htm | Feb 2, 2024 |
| Cash flow FY2023 | OCF 84,946; net capex 48,133 | https://www.sec.gov/Archives/edgar/data/1018724/000101872426000004/amzn-20251231.htm | Feb 6, 2026 |
| Debt FY2023 | 79,064 | https://www.sec.gov/Archives/edgar/data/1018724/000101872424000008/amzn-20231231.htm | Feb 2, 2024 |
| Income statement FY2024 | Revenue 637,959; COGS 326,288; EBIT 68,593; interest 2,406; NI 59,248; diluted shares 10,721 | https://www.sec.gov/Archives/edgar/data/1018724/000101872426000004/amzn-20251231.htm | Feb 6, 2026 |
| Balance sheet FY2024 | Assets 624,894; CA 190,867; inventory 34,214; CL 179,431; equity 285,970; cash 78,779 | https://www.sec.gov/Archives/edgar/data/1018724/000101872426000004/amzn-20251231.htm | Feb 6, 2026 |
| Cash flow FY2024 | OCF 115,877; net capex 77,658 | https://www.sec.gov/Archives/edgar/data/1018724/000101872426000004/amzn-20251231.htm | Feb 6, 2026 |
| Debt FY2024 | 68,393 | https://www.sec.gov/Archives/edgar/data/1018724/000101872426000004/amzn-20251231.htm | Feb 6, 2026 |
| Income statement FY2025 | Revenue 716,924; COGS 356,414; EBIT 79,975; interest 2,274; NI 77,670; diluted shares 10,827 | https://www.sec.gov/Archives/edgar/data/1018724/000101872426000004/amzn-20251231.htm | Feb 6, 2026 |
| Balance sheet FY2025 | Assets 818,042; CA 229,083; inventory 38,325; CL 218,005; equity 411,065; cash 86,810 | https://www.sec.gov/Archives/edgar/data/1018724/000101872426000004/amzn-20251231.htm | Feb 6, 2026 |
| Cash flow FY2025 | OCF 139,514; net capex 128,320 | https://www.sec.gov/Archives/edgar/data/1018724/000101872426000004/amzn-20251231.htm | Feb 6, 2026 |
| Debt FY2025 | 81,137 | https://www.sec.gov/Archives/edgar/data/1018724/000101872426000004/amzn-20251231.htm | Feb 6, 2026 |
| Share price | 264.38 | https://stockanalysis.com/stocks/amzn/statistics/ | Dec 18, 2026 |
| Share price cross-check | 264.38 | https://www.sec.gov/Archives/edgar/data/947263/000114036126048967/ef20088275_424b2.htm | Dec 18, 2026 |
| Benchmarks | Template defaults | Financial Ratio Analyzer Template v2.3.0 | Feb 6, 2026 |
| Other income (expense), net FY2025 | \$15,229mm | https://www.sec.gov/Archives/edgar/data/1018724/000101872426000004/amzn-20251231.htm | Feb 6, 2026 |

## Peer screener (`AMZN_Peers_Stock_Screener.xlsx`)

| Input | Value | Source | Date |
|---|---|---|---|
| AMZN statistics | P/E 21.37; PEG 0.85 | https://stockanalysis.com/stocks/amzn/statistics/ | Dec 18, 2026 |
| AMZN TTM growth and margin | +15.35% revenue; +74.85% EPS | https://stockanalysis.com/stocks/amzn/financials/ | Sep 30, 2026 |
| AMZN debt/equity | 0.33 | https://www.sec.gov/Archives/edgar/data/1018724/000101872426000040/amzn-20260930.htm | Sep 30, 2026 |
| AMZN operating earnings | 104,366 vs 76,201 | https://stockanalysis.com/stocks/amzn/financials/?p=quarterly | Sep 30, 2026 |
| MSFT statistics | P/E 23.61; PEG 1.16 | https://stockanalysis.com/stocks/msft/statistics/ | Dec 18, 2026 |
| MSFT TTM growth and margin | +17.91% revenue; +36.21% EPS | https://stockanalysis.com/stocks/msft/financials/ | Sep 30, 2026 |
| MSFT debt/equity | 0.23 | https://www.sec.gov/Archives/edgar/data/789019/000119312526436133/msft-20260930.htm | Sep 30, 2026 |
| MSFT operating earnings | 163,191 vs 135,937 | https://stockanalysis.com/stocks/msft/financials/?p=quarterly | Sep 30, 2026 |
| GOOGL statistics | P/E 14.77; PEG 0.73 | https://stockanalysis.com/stocks/googl/statistics/ | Dec 18, 2026 |
| GOOGL TTM growth and margin | +22.21% revenue; +88.79% EPS | https://stockanalysis.com/stocks/googl/financials/ | Sep 30, 2026 |
| GOOGL debt/equity | 0.19 | https://www.sec.gov/Archives/edgar/data/1652044/000165204426000084/goog-20260930.htm | Sep 30, 2026 |
| GOOGL operating earnings | 156,976 vs 124,077 | https://stockanalysis.com/stocks/googl/financials/income-statement/ | Sep 30, 2026 |
| META statistics | P/E 24.30; PEG 1.92 | https://stockanalysis.com/stocks/meta/statistics/ | Dec 18, 2026 |
| META TTM growth and margin | +27.52% revenue; +29.57% EPS | https://stockanalysis.com/stocks/meta/financials/ | Sep 30, 2026 |
| META debt/equity | 0.31 | https://www.sec.gov/Archives/edgar/data/0001326801/000162828026066773/meta-20260930.htm | Sep 30, 2026 |
| META operating earnings | 91,270 vs 81,895 | https://stockanalysis.com/stocks/meta/financials/income-statement/ | Sep 30, 2026 |
| WMT price | 121.78 | https://stockanalysis.com/stocks/wmt/history/ | Dec 18, 2026 |
| WMT statistics | ROE 20.55%; PEG 4.21 | https://stockanalysis.com/stocks/wmt/statistics/ | Nov 27, 2026 |
| WMT TTM growth and margin | +5.99% revenue; -8.41% EPS | https://stockanalysis.com/stocks/wmt/financials/ | Oct 31, 2026 |
| WMT debt/equity | 0.60 | https://www.sec.gov/Archives/edgar/data/0000104169/000010416926000168/earningsreleasefy27q3.htm | Oct 31, 2026 |
| WMT operating earnings | 30,354 vs 29,376 | https://stockanalysis.com/stocks/wmt/financials/?p=quarterly | Oct 31, 2026 |
| COST statistics | P/E 47.49; PEG 4.76 | https://stockanalysis.com/stocks/cost/statistics/ | Dec 18, 2026 |
| COST TTM growth and margin | +11.14% revenue; +17.41% EPS | https://stockanalysis.com/stocks/cost/financials/ | Nov 22, 2026 |
| COST debt/equity | 0.32 | https://www.earningswhispers.com/article/COST/2612103984 | Nov 22, 2026 |
| COST finance leases | 1,413 | https://www.sec.gov/Archives/edgar/data/0000909832/000090983226000093/cost-20260830.htm | Aug 30, 2026 |
| COST operating earnings | 11,968 vs 10,650 | https://stockanalysis.com/stocks/cost/financials/?p=quarterly | Nov 22, 2026 |
| Screener basis | GAAP P/E and PEG | StockAnalysis.com and company filings | Dec 18, 2026 |
