from pyspark.sql import SparkSession
from pyspark.sql.functions import col, date_format, sum as spark_sum

spark = SparkSession.builder.appName("CohortAnalysis").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")

users = spark.read.option("multiline", "true").json("users.json")
transactions = spark.read.option("multiline", "true").json("transactions.json")

users = users.dropna(subset=["user_id", "registration_date"])
transactions = transactions.dropna(subset=["transaction_id", "user_id", "timestamp"])
transactions = transactions.filter(col("status") == "completed")

users_cohort = users.withColumn(
    "cohort",
    date_format(col("registration_date"), "yyyy-MM")
)

transactions_month = transactions.withColumn(
    "txn_month",
    date_format(col("timestamp"), "yyyy-MM")
)

joined = transactions_month.join(
    users_cohort.select("user_id", "cohort"),
    on="user_id",
    how="inner"
)

cohort_summary = joined.groupBy("cohort", "txn_month") \
    .agg(spark_sum("total").alias("cohort_revenue")) \
    .orderBy("cohort", "txn_month")

print("=== Cohort Spending Over Time ===")
cohort_summary.show(30, truncate=False)

spark.stop()