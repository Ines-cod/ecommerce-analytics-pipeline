from pyspark.sql import SparkSession
from pyspark.sql.functions import explode, col

spark = SparkSession.builder \
    .appName("Product Affinity Analysis") \
    .getOrCreate()

transactions = spark.read.option("multiline", "true").json("transactions.json")

items = transactions.select(
    col("transaction_id"),
    explode("items").alias("item")
)

products = items.select(
    "transaction_id",
    col("item.product_id").alias("product_id")
)

pairs = products.alias("a").join(
    products.alias("b"),
    (col("a.transaction_id") == col("b.transaction_id")) &
    (col("a.product_id") < col("b.product_id"))
)

affinity = pairs.groupBy(
    col("a.product_id").alias("product_a"),
    col("b.product_id").alias("product_b")
).count().orderBy(col("count").desc())

affinity.show(20, truncate=False)

spark.stop()