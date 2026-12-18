
from pyspark.sql.functions import *

# Read Silver tables

silver_products_df = spark.table("workspace.default.silver_products")

silver_users_df = spark.table("workspace.default.silver_users")

silver_carts_df = spark.table("workspace.default.silver_carts")


# Check cart product data

silver_carts_df.select(
    "id",
    "userId",
    "products.id"
).display()


# Flatten products array using explode

exploded_carts_df = silver_carts_df.select(
    col("id").alias("cart_id"),
    col("userId"),
    explode("products").alias("product")
)

display(exploded_carts_df)


# Extract product columns

products_flat_df = exploded_carts_df.select(
    col("cart_id"),
    col("userId"),
    col("product.id").alias("product_id"),
    col("product.title").alias("product_name"),
    col("product.price").alias("price"),
    col("product.quantity").alias("quantity"),
    col("product.total").alias("total")
)

display(products_flat_df)


# Join products with users

users_carts_df = products_flat_df.join(
    silver_users_df,
    products_flat_df.userId == silver_users_df.id,
    "inner"
)

display(users_carts_df)

users_carts_df.orderBy("userId").display()


# Join with Silver products

u = users_carts_df.alias("u")
p = silver_products_df.alias("p")

gold_df = u.join(
    p,
    col("u.product_id") == col("p.id"),
    "inner"
)

display(gold_df)

gold_df.orderBy("userId").display()

gold_df.printSchema()


# Select final Gold columns

final_gold_df = gold_df.select(
    col("u.cart_id"),
    col("u.userId"),
    col("u.product_id"),
    col("u.product_name"),
    col("u.price"),
    col("u.quantity"),
    col("u.total"),
    col("u.address.city").alias("city"),
    col("u.address.country").alias("country"),
    col("u.age")
)

display(final_gold_df)

print("Total records:", final_gold_df.count())
print("Total columns:", len(final_gold_df.columns))


# Save Gold table

final_gold_df.write.format("delta") \
    .mode("overwrite") \
    .saveAsTable("workspace.default.gold_ecommerce")


# Verify Gold table

gold_check_df = spark.table("workspace.default.gold_ecommerce")

print("Total records:", gold_check_df.count())
print("Total columns:", len(gold_check_df.columns))

display(gold_check_df)


# Product analysis - Highest quantity

product_analysis_df = final_gold_df.groupBy("product_name") \
    .agg(sum("quantity").alias("total_quantity")) \
    .orderBy(col("total_quantity").desc())

display(product_analysis_df)


# Country analysis - Highest total cart value

country_analysis_df = final_gold_df.groupBy("country") \
    .agg(
        sum("total").alias("total_cart_value")
    ) \
    .orderBy(col("total_cart_value").desc())

display(country_analysis_df)


# City analysis - Highest number of cart items

city_analysis_df = final_gold_df.groupBy("city") \
    .agg(count("product_id").alias("total_cart_items")) \
    .orderBy(col("total_cart_items").desc())

city_analysis_df.display()


# Average user age by country

age_analysis_df = silver_users_df.groupBy(
    col("address.country").alias("country")
).agg(
    avg("age").alias("average_age")
).orderBy(
    col("average_age").desc()
)

age_analysis_df.display()


# Category analysis - Total quantity

p = silver_products_df.alias("p")
g = final_gold_df.alias("g")

category_df = g.join(
    p,
    col("g.product_id") == col("p.id"),
    "inner"
)

category_df.display()


category_analysis_df = category_df.groupBy(
    col("p.category")
).agg(
    sum("g.quantity").alias("total_quantity")
).orderBy(
    col("total_quantity").desc()
)

display(category_analysis_df)
