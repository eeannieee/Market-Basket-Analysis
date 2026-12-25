# Build the Power BI report

1. Open Power BI Desktop → Home → Get data → Text/CSV. Import `grocery_transactions.csv` and `association_rules.csv`, using the file names as table names. Set Basket_ID, Item, Antecedent and Consequent as Text; Joint_Baskets as Whole number; Support, Confidence and Lift as Decimal number.
2. Do **not** create a many-to-many relationship between the two tables. Transaction visuals and rule visuals are separate; a rule-table slicer only filters the rule visuals.
3. Create the following measures on `grocery_transactions`:

```DAX
Total Baskets = DISTINCTCOUNT(grocery_transactions[Basket_ID])
Total Item Records = COUNTROWS(grocery_transactions)
Unique Items = DISTINCTCOUNT(grocery_transactions[Item])
```

4. Create a measure on `association_rules`:

```DAX
Rule Count = COUNTROWS(association_rules)
```

5. Add card visuals for Total Baskets, Total Item Records, Unique Items, and Rule Count.
6. Add a bar chart with Item on the category axis and Total Baskets as value; sort descending.
7. Add a table with Antecedent, Consequent, Joint_Baskets, Support, Confidence and Lift; format Support and Confidence as percentages, set fields to Don't summarize, sort by Lift descending.
8. Add a scatter chart with Support (X), Confidence (Y), Lift (size), and a unique rule label (`Antecedent & " → " & Consequent`, calculated column) as Details/Values. Set numeric fields to Don't summarize where supported.
9. Add slicers for Antecedent and Consequent. Use the filters pane to set Lift > 1 and Support ≥ 0.04 if you want to prioritize stronger supported rules. Filters affect rule visuals, not transaction KPIs.
10. Add a text box that says **SIMULATED DATA — 6,000 BASKETS**. Save as `Market_Basket_Analysis.pbix`, capture a dashboard screenshot, and upload both to your GitHub repository alongside these source files. Replace the static preview with your own Power BI screenshot if desired.

Note: the original linked GitHub project contains a separate Power BI dashboard. If you choose to use it rather than this recreation, fork the source repository and retain credit and any original licensing notices; confirm permissions if republishing outside a fork.
