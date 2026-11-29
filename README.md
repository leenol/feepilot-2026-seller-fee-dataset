# 2026 Online Seller, Marketplace & Payment Fee Dataset

Verified, machine-readable **2026 fee benchmarks** across **30 US/global platforms**, **30 international local-currency calculators (UK £, Canada C$, Australia A$, EU €)**, and a structured **2026 Fee Change Log** — maintained by the [FeePilot Research Desk](https://026114.xyz/about/).

- **Interactive 30-Platform Matrix:** https://026114.xyz/2026-fee-matrix/
- **2026 Official Fee Change Log:** https://026114.xyz/fee-updates/
- **Side-by-Side Profit Comparator:** https://026114.xyz/compare/
- **Last Full Policy Audit:** November 2026

---

## Why This Dataset Exists

Most marketplace fee tables floating around blogs and spreadsheets are years out of date (many still list PayPal at 2.9% or forget eBay bills commission on buyer sales tax). Every benchmark in this repository is generated directly from an automated unit-tested TypeScript fee engine covering real step functions and thresholds:

- **Poshmark** `$15` jump (`$2.95` flat vs `20%`) & **Poshmark Canada** `C$3.95` / `C$20` + provincial GST/HST on fees
- **eBay US** `$10` fixed-fee step (`$0.30` vs `$0.40`), `13.6%` standard rate, and `$7,500` high-value tier
- **Airbnb** `15.5%` Host-Only rollout (including cleaning fee deduction)
- **Depop US/UK** `0%` organic selling commission (payment processing only) & **Mercari US** flat `10%` reset
- **Upwork** variable `0%–15%` contracts & **Patreon** flat `10%` standard tier (`$3` micro-pledge cliff)
- **TCGplayer** `$75` per-item commission cap & **Reverb** `$500` selling fee cap
- **USPS 2026** DIM weight divisor `139` above 1 cubic foot (`1,728 cu in`) & **IRS 2026** `$184,500` Social Security wage base

---

## Files Included

| File | Description |
| --- | --- |
| `data/2026-platform-fees.json` | All 30 US/global platforms with headline rates, exact formulas, primary official documentation URLs, and pre-computed fees + reverse gross-up prices at `$25`, `$50`, `$100`, `$250`, `$500`, and `$1,000`. |
| `data/2026-platform-fees.csv` | Flat spreadsheet-ready version of the 30-platform benchmark table for Excel, Google Sheets, DuckDB, or pandas. |
| `data/2026-regional-fees.json` | 30 localized UK (`£`), Canada (`C$`), Australia (`A$`), and EU (`€`) fee structures including VAT/GST-on-fees flags and cross-border card markups. |
| `data/2026-fee-changelog.json` | Structured log of major 2025–2026 fee shifts (before rule, current rule, real dollar impact, and primary official URL). |
| `examples/rank_platforms.py` | Zero-dependency Python 3 script to rank platforms by lowest fee at any benchmark ticket size. |
| `examples/rank_platforms.mjs` | Zero-dependency Node.js CLI script for quick terminal lookups. |

---

## Quick Start

### Python 3 (Zero Dependencies)

```bash
python examples/rank_platforms.py --price 100
python examples/rank_platforms.py --price 50 --category resale
```

### Node.js 18+ (Zero Dependencies)

```bash
node examples/rank_platforms.mjs 100
```

---

## Need Reverse Target-Profit Pricing or Custom Tax/Shipping Inputs?

Flat benchmark tables assume clean orders (`$0` shipping, `$0` buyer sales tax, `$0` COGS). For real orders with shipping labels, buyer sales tax assessed on fees, Offsite Ads, Promoted Listings, or reverse pricing to hit a target margin, use the live interactive calculators:

- [Etsy 2026 Fee Calculator](https://026114.xyz/calculators/etsy-fee-calculator/)
- [eBay 2026 Fee Calculator](https://026114.xyz/calculators/ebay-fee-calculator/)
- [Stripe 2026 Fee & Gross-Up Calculator](https://026114.xyz/calculators/stripe-fee-calculator/)
- [PayPal Business 2026 Fee Calculator](https://026114.xyz/calculators/paypal-fee-calculator/)
- [Amazon FBA 2026 Profit Calculator](https://026114.xyz/calculators/amazon-fba-fee-calculator/)
- [Airbnb 15.5% Host-Only Calculator](https://026114.xyz/calculators/airbnb-host-fee-calculator/)
- [2026 US 1099 Self-Employment Tax Estimator](https://026114.xyz/tools/us-1099-freelance-tax-calculator/)
- [2026 USPS / UPS / FedEx DIM Weight Calculator](https://026114.xyz/tools/dimensional-weight-calculator/)

---

## Reporting a Fee Update

Marketplace terms shift frequently. If you spot a rate change or new category cap, open an Issue or PR with the official help-center link and effective date — or send it via https://026114.xyz/contact/.

## License & Citation

- **Example scripts (`examples/`):** MIT License
- **Benchmark datasets (`data/`):** CC-BY-4.0 — free for commercial, editorial, and research use. Attribution link appreciated:

```markdown
Source: FeePilot 2026 Seller & Payment Fee Dataset (https://026114.xyz/2026-fee-matrix/)
```
