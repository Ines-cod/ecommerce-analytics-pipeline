from pyspark.sql import SparkSession
from pyspark.sql.functions import col, size, when

spark = SparkSession.builder \
    .appName("Funnel Conversion Analysis") \
    .getOrCreate()

sessions = spark.read.option("multiline", "true").json("sessions_0.json")
transactions = spark.read.option("multiline", "true").json("transactions.json")

session_funnel = sessions.select(
    "session_id",
    "user_id",
    "conversion_status",
    "viewed_products"
).withColumn(
    "viewed_product_stage",
    when(size(col("viewed_products")) > 0, 1).otherwise(0)
).withColumn(
    "cart_stage",
    when(col("conversion_status").isin("abandoned", "converted"), 1).otherwise(0)
)

completed_transactions = transactions.filter(
    col("status") == "completed"
).select(
    "session_id"
).dropna().dropDuplicates()

funnel = session_funnel.join(
    completed_transactions,
    "session_id",
    "left"
).withColumn(
    "purchase_stage",
    when(completed_transactions.session_id.isNotNull(), 1).otherwise(0)
)

total_sessions = funnel.count()
viewed_products = funnel.filter(col("viewed_product_stage") == 1).count()
cart_sessions = funnel.filter(col("cart_stage") == 1).count()
purchased_sessions = funnel.filter(col("purchase_stage") == 1).count()

print("FUNNEL CONVERSION ANALYSIS")
print("--------------------------")
print(f"Total sessions analyzed: {total_sessions}")
print(f"Sessions with product views: {viewed_products}")
print(f"Sessions with cart activity: {cart_sessions}")
print(f"Sessions with completed purchase: {purchased_sessions}")

print("\nCONVERSION RATES")
print("----------------")
print(f"Product view rate: {round((viewed_products / total_sessions) * 100, 2)}%")
print(f"Cart conversion rate: {round((cart_sessions / viewed_products) * 100, 2)}%")
print(f"Purchase conversion rate: {round((purchased_sessions / cart_sessions) * 100, 2)}%")

spark.stop()