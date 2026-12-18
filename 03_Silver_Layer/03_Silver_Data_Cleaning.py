
from pyspark.sql.functions import *

# Read Bronze products
bronze_df = spark.table("workspace.default.bronze_products")

display(bronze_df)

# Check null values
bronze_df.select([
    count(when(col(c).isNull(), 1)).alias(c)
    for c in bronze_df.columns
]).display()

# Check duplicate records
bronze_df.groupBy("id") \
    .agg(count("*").alias("total_count")) \
    .filter(col("total_count") > 1) \
    .display()

# Remove duplicates
silver_df = bronze_df.dropDuplicates(["id"])

display(silver_df)

print("Bronze count:", bronze_df.count())
print("Silver count:", silver_df.count())
print("Rows:", silver_df.count())
print("Columns:", len(silver_df.columns))
print(silver_df.columns)

# Check null values after removing duplicates
silver_df.select([
    count(when(col(c).isNull(), 1)).alias(c)
    for c in silver_df.columns
]).display()

# Fill missing brand values
silver_df = silver_df.fillna(
    "Unknown",
    subset=["brand"]
)

display(silver_df)

# Check null values again
silver_df.select([
    count(when(col(c).isNull(), 1)).alias(c)
    for c in silver_df.columns
]).display()

# Rename title column
silver_df = silver_df.withColumnRenamed("title", "product_name")

silver_df.printSchema()

# Verify columns
print(silver_df.columns)

# Save Silver products table
silver_df.write.format("delta") \
    .mode("overwrite") \
    .saveAsTable("workspace.default.silver_products")

silver_check = spark.table("workspace.default.silver_products")

print("Total records:", silver_check.count())
print("Total columns:", len(silver_check.columns))


# Read Bronze users
bronze_users_df = spark.table("workspace.default.bronze_users")

display(bronze_users_df)

# Check null values
bronze_users_df.select([
    count(when(col(c).isNull(), 1)).alias(c)
    for c in bronze_users_df.columns
]).display()

# Check duplicate users
bronze_users_df.groupBy("id") \
    .count() \
    .filter(col("count") > 1) \
    .display()

# Remove duplicate users
silver_users_df = bronze_users_df.dropDuplicates(["id"])

print("Total users:", silver_users_df.count())
print("Total columns:", len(silver_users_df.columns))

# Save Silver users table
silver_users_df.write.format("delta") \
    .mode("overwrite") \
    .saveAsTable("workspace.default.silver_users")

silver_users_check = spark.table("workspace.default.silver_users")

print("Total users:", silver_users_check.count())
print("Total columns:", len(silver_users_check.columns))


# Read Bronze carts
bronze_carts_df = spark.table("workspace.default.bronze_carts")

display(bronze_carts_df)

# Check null values
bronze_carts_df.select([
    count(when(col(c).isNull(), 1)).alias(c)
    for c in bronze_carts_df.columns
]).display()

# Check duplicate carts
bronze_carts_df.groupBy("id") \
    .count() \
    .filter(col("count") > 1) \
    .display()

# Remove duplicate carts
silver_carts_df = bronze_carts_df.dropDuplicates(["id"])

print("Total carts:", silver_carts_df.count())
print("Total columns:", len(silver_carts_df.columns))

# Save Silver carts table
silver_carts_df.write.format("delta") \
    .mode("overwrite") \
    .saveAsTable("workspace.default.silver_carts")

silver_carts_check = spark.table("workspace.default.silver_carts")

print("Total carts:", silver_carts_check.count())
print("Total columns:", len(silver_carts_check.columns))
