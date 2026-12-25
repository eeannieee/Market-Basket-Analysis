# Market Basket Analysis | Grocery Association Rules

> Independent educational recreation using **6,000 simulated grocery baskets**. Includes Power BI-ready CSVs, a reproducible rules script and a static preview. It does not include a completed `.pbix` file.

![Analysis preview](analysis-preview.png)

## Objective
Identify products frequently bought together, quantify associations and create a basis for cross-selling and merchandising hypotheses.

## Files
| File | Description |
|---|---|
| `grocery_transactions.csv` | 28,792 item-level records across 6,000 simulated baskets |
| `association_rules.csv` | 380 directed pair-level rules, with support, confidence and lift |
| `calculate_rules.py` | Recompute the rules using the transactions file; standard Python only |
| `analysis-preview.png` | Static visualization generated from the supplied data, not a Power BI screenshot |
| `POWER_BI_SETUP.md` | Steps to build and save a Power BI report |

## Methodology
For rule A → B:
- Support = baskets containing A and B / total baskets.
- Confidence = baskets containing A and B / baskets containing A.
- Lift = confidence / support(B). Values above 1 indicate positive association.

These are pairwise association rules, not causal relationships. Baskets and patterns are simulated, not actual grocery customer data.

## Run the analysis
Run `python calculate_rules.py` to regenerate the association-rule CSV. Or open Power BI Desktop, import both CSVs, and follow `POWER_BI_SETUP.md`.

## Attribution
The concept is inspired by the publicly accessible [Market Basket Analysis of Groceries using Power BI](https://github.com/shivangdwivediii/Market-Basket-Analysis). No original PBIX, code, images or dataset from that repository are redistributed here. This is an independent AI-assisted educational recreation.
