from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("SchemaCheck").getOrCreate()

transactions = spark.read.option("multiline", "true").json("transactions.json")

transactions.printSchema()

spark.stop()