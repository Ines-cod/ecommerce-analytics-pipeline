from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("PaymentAnalytics").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")

transactions = spark.read.option("multiline", "true").json("transactions.json")

transactions.createOrReplaceTempView("transactions")

print("=== Average Order Value and Revenue by Payment Method ===")

spark.sql("""
    SELECT
        payment_method,
        COUNT(*) AS num_orders,
        ROUND(AVG(total), 2) AS avg_order_value,
        ROUND(SUM(total), 2) AS total_revenue
    FROM transactions
    WHERE status = 'completed'
    GROUP BY payment_method
    ORDER BY total_revenue DESC
""").show(truncate=False)

spark.stop()