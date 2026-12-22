# E-commerce analytics with PySpark

Where do shoppers leave the purchase journey? Which products do they buy together? This project uses simulated shopping sessions and transactions to explore both questions.

| Conversion funnel | Products bought together |
| --- | --- |
| ![Conversion funnel](Conversion_Funnel.png) | ![Product pairs](Product_Affinity.png) |

## How the analysis works

[Conversion funnel](spark_jobs/funnel_conversion_analysis.py) counts sessions with product views, inferred cart activity and completed purchases. A cart is inferred from an abandoned or converted session. The job deduplicates completed transaction session IDs before joining them to sessions, so multiple purchases in a session count once.

[Product affinity](spark_jobs/product_affinity.py) expands each basket into individual items and joins items on transaction ID. Ordering the product IDs keeps A–B and B–A from being counted twice. The result ranks the 20 most frequent pairs by count. Popular products can dominate this ranking, so frequency alone does not establish a stronger-than-expected association.

## Try the basket analysis

From the repository root, with a working local PySpark and Java environment, run

```sh
spark-submit --master 'local[2]' spark_jobs/product_affinity.py
```

This job reads the included `transactions.json` and prints product IDs and pair counts. It does not require a live database.

## Reproduce the funnel

The funnel job expects `sessions_0.json`, which is generated locally. Run [the generator](dataset_generator.py) in a disposable copy with its Python dependencies installed. It also rewrites the transaction and catalogue files. Keep the generated sessions and transactions from the same run together.

```sh
python -m pip install numpy Faker
python dataset_generator.py
spark-submit --master 'local[2]' spark_jobs/funnel_conversion_analysis.py
```

The current funnel covers the first session file only. Check the number of generated files before interpreting the totals as a full dataset.

## Explore further

- [MongoDB batch loader](mongodb/load_mongodb.py) and [HBase loader](hbase/hbase_load.py)
- [Customer segments](Customer_Segments.png) and [revenue by category](Top_Revenue_Categories.png)
- [Full project report](report/E-commerce%20Big%20Data%20Analytics%20Final%20Project%20Report.pdf)
