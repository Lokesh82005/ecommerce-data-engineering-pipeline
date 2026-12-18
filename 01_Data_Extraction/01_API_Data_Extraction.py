
import requests
import json



products_url = "https://dummyjson.com/products"

all_products = []
skip = 0
limit = 30

while True:
    response = requests.get(
        products_url,
        params={"limit": limit, "skip": skip}
    )

    response.raise_for_status()
    data = response.json()

    products = data["products"]
    all_products.extend(products)

    skip += limit

    if skip >= data["total"]:
        break

print("Total products extracted:", len(all_products))


# Save products as JSON
products_path = "/Volumes/workspace/default/my_files/Ecommerce_Project/Bronze/products/products.json"

with open(products_path, "w") as file:
    json.dump(all_products, file, indent=4)

print("Total products saved:", len(all_products))

# 2. USER DATA EXTRACTION


users_url = "https://dummyjson.com/users"

all_users = []
skip = 0
limit = 30

while True:
    response = requests.get(
        users_url,
        params={"limit": limit, "skip": skip}
    )

    response.raise_for_status()
    data = response.json()

    users = data["users"]
    all_users.extend(users)

    skip += limit

    if skip >= data["total"]:
        break

print("Total users extracted:", len(all_users))


# Save users as JSON
users_path = "/Volumes/workspace/default/my_files/Ecommerce_Project/Bronze/users/users.json"

with open(users_path, "w") as file:
    json.dump(all_users, file, indent=4)

print("Total users saved:", len(all_users))



# 3. CART DATA EXTRACTION


carts_url = "https://dummyjson.com/carts"

all_carts = []
skip = 0
limit = 30

while True:
    response = requests.get(
        carts_url,
        params={"limit": limit, "skip": skip}
    )

    response.raise_for_status()
    data = response.json()

    carts = data["carts"]
    all_carts.extend(carts)

    skip += limit

    if skip >= data["total"]:
        break

print("Total carts extracted:", len(all_carts))


# Save carts as JSON
carts_path = "/Volumes/workspace/default/my_files/Ecommerce_Project/Bronze/carts/carts.json"

with open(carts_path, "w") as file:
    json.dump(all_carts, file, indent=4)

print("Total carts saved:", len(all_carts))

# 4. FINAL EXTRACTION SUMMARY


print("\n========== EXTRACTION SUMMARY ==========")
print("Products:", len(all_products))
print("Users:", len(all_users))
print("Carts:", len(all_carts))
print("========================================")
