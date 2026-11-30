# Do Late Deliveries Drive Bad Reviews? An Olist E-Commerce Analysis

SQL and Python analysis of about 100,000 orders from a Brazilian online marketplace (2016-2018), focused on one business question:

> **Does late delivery lead to poor customer reviews, and where is the lateness concentrated: by region or by seller?**

## Key findings

| | Orders | Avg. review score | Bad reviews (1-2 stars) |
|---|---|---|---|
| **Delivered late** | 7,661 | **2.57** | **54.1%** |
| **Delivered on time** | 88,163 | **4.29** | **9.2%** |

1. **Late delivery is strongly linked to bad reviews.** A late order averages about 1.7 stars less than an on-time one, and more than half of late orders get a bad review, against roughly 1 in 11 for on-time orders.
2. **8.11% of delivered orders arrive after the promised date** (7,826 of 96,478), with an average delivery time of 12.6 days.
3. **Lateness varies a lot by customer state.** The highest rates are in Alagoas (23.9%), Maranhao (19.7%) and Piaui (16.0%), where average delivery takes 19-25 days. Sao Paulo, which has 42% of all orders, sits at 5.9% with an 8.8-day average.
4. **The damage happens at the order level, not the state level.** Average review scores across states only range from 3.83 to 4.25. A customer in a "late" state whose order arrives on time is usually satisfied; a customer in Sao Paulo whose order is late usually is not.
5. **Lateness is concentrated in a small group of sellers.** Among the 425 sellers with at least 50 delivered orders, the worst 10% (42 sellers) account for **45.6% of all late orders**. The worst individual seller delivered 30.1% of its orders late.

## Charts

![Average review score: late vs on-time](images/reviews_late_vs_ontime.png)

![Late deliveries by customer state](images/late_by_state.png)

![Distribution of seller lateness](images/seller_late_distribution.png)

## Recommendations

1. **Make delivery promises more realistic in high-lateness states.** The northeastern states (AL, MA, PI, CE, SE, BA) show both long delivery times and high late rates. Adding a buffer to the estimated delivery date there (and testing the effect) would turn many "late" deliveries into "on time" ones without changing logistics.
2. **Focus seller management on the worst offenders.** Because 42 sellers produce almost half of the late orders, monitoring a late-rate threshold and coaching or restricting the worst sellers would remove a large share of the problem at low cost.
3. **Warn customers early when an order is going to be late.** Late orders receive bad reviews 54% of the time. Proactive communication is a low-cost way to test whether that rate can be reduced. This is a hypothesis to test, not something this analysis proves.

## Methodology and decisions

- **Scope:** delivered orders only (97.02% of all orders). 8 delivered orders had no delivery date and were excluded.
- **Definition of "late":** the order was delivered after the estimated delivery date shown to the customer.
- **Duplicate reviews:** 551 extra review rows exist (99,224 reviews for 98,673 orders). Inspecting them showed repeat reviews arrive days or weeks after the first, often with a different score. The **latest review per order** is used (SQL window function), so no order is counted twice. 768 orders have no review and drop out of review comparisons, which is why the late-order count in the review table (7,661) is lower than the 7,826 total.
- **Minimum sample sizes:** states with fewer than 200 delivered orders and sellers with fewer than 50 are excluded so percentages are not driven by tiny samples.
- **Join safety:** seller-level metrics use `COUNT(DISTINCT order_id)` because an order can contain several items, and joining items to payments directly would double-count revenue and orders.

## Limitations

- This shows **association, not proven causation.** Late orders may also differ in product type, distance or carrier.
- The data has no carrier information, so lateness cannot be split between seller and logistics.
- Data covers 2016-2018 and one marketplace, so patterns may not hold today.
- Seller analysis covers 425 of about 3,000 sellers (those with 50+ orders).

## Project structure

```
sql/      numbered SQL queries (01 to 09)
src/      Python scripts: loading, query runner, charts
images/   charts used in this README
data/     raw CSVs and the SQLite database (not tracked in git)
```

## Tools

Python (pandas, matplotlib), SQL on SQLite (joins, CTEs, window functions, aggregation).

## How to run

1. Download **Brazilian E-Commerce Public Dataset by Olist** from Kaggle and place the 9 CSV files in `data/raw/`.
2. Load them into SQLite:
   ```bash
   py src/load_to_sqlite.py
   ```
3. Run any query, for example:
   ```bash
   py src/run_query.py sql/05_late_vs_ontime_reviews.sql
   ```
4. Recreate the charts:
   ```bash
   py src/plot_reviews.py
   py src/plot_states.py
   py src/plot_sellers.py
   ```

Requires Python 3 with `pandas` and `matplotlib`.

## Data source

Olist Brazilian E-Commerce Public Dataset on Kaggle, licensed **CC BY-NC-SA 4.0** (non-commercial use with attribution). The raw data is not included in this repository.

## Author

Mahmoud Mosaad, CS student. GitHub: [mahmoud-mosaad-dev](https://github.com/mahmoud-mosaad-dev)
