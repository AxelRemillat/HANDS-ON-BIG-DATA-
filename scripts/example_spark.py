from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("HelloBigData") \
    .getOrCreate()

data = [("Alice", 30), ("Bob", 25), ("Charlie", 35)]
df = spark.createDataFrame(data, ["name", "age"])

df.show()
df.printSchema()

spark.stop()
