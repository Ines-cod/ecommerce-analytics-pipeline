from pyspark.sql import SparkSession
from pyspark.sql.functions import col, explode, sum as spark_sum, count

spark = SparkSession.builder \
    .appName("Ecommerce Spark Batch Analysis") \
    .getOrCreate()

transactions = spark.read.option("multiline", "true").json("transactions.json")
products = spark.read.option("multiline", "true").json("products.json")

items = transactions.select(
    col("transaction_id"),
    col("user_id"),
    explode(col("items")).alias("item")
)

sales = items.select(
    col("transaction_id"),
    col("user_id"),
    col("item.product_id").alias("product_id"),
    col("item.quantity").alias("quantity"),
    col("item.subtotal").alias("subtotal")
)

product_sales = sales.groupBy("product_id").agg(
    spark_sum("quantity").alias("total_quantity_sold"),
    spark_sum("subtotal").alias("total_revenue"),
    count("transaction_id").alias("transaction_count")
)

product_details = products.select("product_id", "name", "category_id")

result = product_sales.join(product_details, "product_id", "left") \
    .orderBy(col("total_revenue").desc())

result.show(10, truncate=False)

#result.coalesce(1).write.mode("overwrite").option("header", "true").csv("spark_jobs/output_product_sales")

spark.stop()