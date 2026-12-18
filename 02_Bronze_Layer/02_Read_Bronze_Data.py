

# BRONZE LAYER - READ RAW JSON DATA


# 1. READ PRODUCTS DATA

products_path = "/Volumes/workspace/default/my_files/Ecommerce_Project/Bronze/products/products.json"

products_df = spark.read.option("multiLine", "true").json(products_path)

display(products_df)

products_df.printSchema()

print("Total products:", products_df.count())


# Save products as Bronze Delta table

products_df.write.format("delta") \
    .mode("overwrite") \
    .saveAsTable("workspace.default.bronze_products")


# Verify products Bronze table

bronze_products_df = spark.table("workspace.default.bronze_products")

print("Total Bronze products:", bronze_products_df.count())

display(bronze_products_df)


# 2. READ USERS DATA


users_path = "/Volumes/workspace/default/my_files/Ecommerce_Project/Bronze/users/users.json"

users_df = spark.read.option("multiLine", "true").json(users_path)

display(users_df)

users_df.printSchema()

print("Total users:", users_df.count())


# Save users as Bronze Delta table

users_df.write.format("delta") \
    .mode("overwrite") \
    .saveAsTable("workspace.default.bronze_users")


# Verify users Bronze table

bronze_users_df = spark.table("workspace.default.bronze_users")

print("Total Bronze users:", bronze_users_df.count())

display(bronze_users_df)


# 3. READ CARTS DATA


carts_path = "/Volumes/workspace/default/my_files/Ecommerce_Project/Bronze/carts/carts.json"

carts_df = spark.read.option("multiLine", "true").json(carts_path)

display(carts_df)

carts_df.printSchema()

carts_df.select("products.id").display()

print("Total carts:", carts_df.count())


# Save carts as Bronze Delta table

carts_df.write.format("delta") \
    .mode("overwrite") \
    .saveAsTable("workspace.default.bronze_carts")


# Verify carts Bronze table

bronze_carts_df = spark.table("workspace.default.bronze_carts")

print("Total Bronze carts:", bronze_carts_df.count())

display(bronze_carts_df)



# 4. BRONZE LAYER SUMMARY


print("\n========== BRONZE LAYER SUMMARY ==========")

print("Products:", bronze_products_df.count())
print("Users:", bronze_users_df.count())
print("Carts:", bronze_carts_df.count())

print("==========================================")
