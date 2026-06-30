from pyspark.sql import SparkSession
from pyspark.sql.functions import explode, col

spark = SparkSession.builder \
    .appName("Spark SQL Ecommerce Analytics") \
    .getOrCreate()

transactions = spark.read.option("multiline", "true").json("transactions.json")
products = spark.read.option("multiline", "true").json("products.json")

items = transactions.select(
    "transaction_id",
    "user_id",
    "timestamp",
    explode("items").alias("item")
).select(
    "transaction_id",
    "user_id",
    "timestamp",
    col("item.product_id").alias("product_id"),
    col("item.quantity").alias("quantity"),
    col("item.subtotal").alias("subtotal")
)

items.createOrReplaceTempView("transaction_items")
products.createOrReplaceTempView("products")

query = """
SELECT
    p.category_id,
    COUNT(DISTINCT ti.transaction_id) AS number_of_transactions,
    SUM(ti.quantity) AS total_units_sold,
    ROUND(SUM(ti.subtotal), 2) AS total_revenue
FROM transaction_items ti
LEFT JOIN products p
ON ti.product_id = p.product_id
GROUP BY p.category_id
ORDER BY total_revenue DESC
LIMIT 10
"""

result = spark.sql(query)
result.show(truncate=False)

spark.stop()