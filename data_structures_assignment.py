#TASK 1

# Step 1: Create list
products = ["serum", "bbcream", "pixel6a", "jeevanjyoti", "chair", "table"]

# Step 2: Create tuple for one product
sample_product = ("Serum", 299, "Skincare")

# Step 3: Print second and last product
print("Second product:", products[1])
print("Last product:", products[-1])

# Step 4: Append new products
x = input("Enter 1st product: ")
y = input("Enter 2nd product: ")

products.append(x)
products.append(y)

print("Updated products list:", products)

#TASK 2



categories = ["skincare", "makeup", "android phone", "pharmacy", "furniture", "furniture"]

categories_set = set(categories)
print("Set of categories:", categories_set)

item = input("Enter new category to add: ")
categories_set.add(item)

print("Updated category set:", categories_set)

check_item = input("Enter category to check existence: ")

print(check_item in categories_set)

print("Total number of unique categories:", len(categories_set))


# TASK 3

# Step 1: Create dictionary with at least 6 products
price_dict = {
    "pixel 6a": 30000,
    "table": 5000,
    "Eyedrop": 200,
    "Bottle": 300,
    "Jacket": 2000,
    "Ring": 1000
}

# Step 2: Add a new product
price_dict["Pen"] = 50

# Step 3: Update price of an existing product
price_dict["Jacket"] = 3000

# Step 4: Remove a product safely
name = input("Enter product name to remove: ")

if name in price_dict:
    price_dict.pop(name)
    print(f"{name} removed successfully.")
else:
    print("Product does not exist.")

# Step 5: Print average price
if len(price_dict) > 0:
    avg = sum(price_dict.values()) / len(price_dict)
    print("Average price of all products:", avg)
else:
    print("Dictionary is empty. Cannot calculate average.")

# Step 6 (Extra): Find product with max and min price
if len(price_dict) > 0:
    max_product = max(price_dict, key=price_dict.get)
    min_product = min(price_dict, key=price_dict.get)

    print("Product with maximum price:", max_product, "->", price_dict[max_product])
    print("Product with minimum price:", min_product, "->", price_dict[min_product])

# TASK 4
catalog = []

for product_name, category in zip(products, categories):
    price = price_dict.get(product_name, 0)  
    catalog.append((product_name, price, category))

print("Catalog:")
for item in catalog:
    print(item)



category_to_products = {}

for product, price, category in catalog:
    if category not in category_to_products:
        category_to_products[category] = []
    category_to_products[category].append(product)

print("\nCategory to Products Mapping:")
for category, product_list in category_to_products.items():
    print(category, ":", product_list)


max_category = None
max_count = 0

for category, product_list in category_to_products.items():
    if len(product_list) > max_count:
        max_count = len(product_list)
        max_category = category

print("\nCategory with Maximum Products:", max_category)

if max_category is not None:
    print("Products in that category:", category_to_products[max_category])
else:
    print("No categories found.")