# Step 1: Store Customer Orders
customers = ["Alice", "Bob", "Charlie", "Diana"]

orders = [
    ("Alice", "Laptop", 900, "Electronics"),
    ("Bob", "T-Shirt", 25, "Clothing"),
    ("Charlie", "Vacuum Cleaner", 120, "Home Essentials"),
    ("Alice", "Mouse", 20, "Electronics"),
    ("Bob", "Jeans", 45, "Clothing"),
    ("Diana", "Smartphone", 600, "Electronics"),
    ("Charlie", "Blender", 80, "Home Essentials"),
    ("Diana", "Dress", 70, "Clothing"),
]

customer_orders = {}  # Dictionary: customer name -> list of products
for name, product, price, category in orders:
    if name not in customer_orders:
        customer_orders[name] = []
    customer_orders[name].append((product, price, category))

# Step 2: Classify Products by Category
product_categories = {
    "Laptop": "Electronics",
    "Mouse": "Electronics",
    "Smartphone": "Electronics",
    "T-Shirt": "Clothing",
    "Jeans": "Clothing",
    "Dress": "Clothing",
    "Vacuum Cleaner": "Home Essentials",
    "Blender": "Home Essentials",
}

unique_categories = set(product_categories.values())
print("Available Product Categories:", unique_categories)

# Step 3: Analyze Customer Orders
customer_spending = {}
customer_classification = {}

for customer, items in customer_orders.items():
    total_spent = sum(price for _, price, _ in items)
    customer_spending[customer] = total_spent
    if total_spent > 100:
        customer_classification[customer] = "High-Value Buyer"
    elif 50 <= total_spent <= 100:
        customer_classification[customer] = "Moderate Buyer"
    else:
        customer_classification[customer] = "Low-Value Buyer"

# Step 4: Generate Business Insights
category_revenue = {}
all_products = set()
customers_with_electronics = []

for customer, items in customer_orders.items():
    for product, price, category in items:
        all_products.add(product)
        if category not in category_revenue:
            category_revenue[category] = 0
        category_revenue[category] += price
        if category == "Electronics":
            customers_with_electronics.append(customer)

# Remove duplicates from customer list
customers_with_electronics = list(set(customers_with_electronics))

# Top 3 highest-spending customers
sorted_spending = sorted(customer_spending.items(), key=lambda x: x[1], reverse=True)
top_3_customers = sorted_spending[:3]

# Step 5: Organize and Display Data
print("\nCustomer Spending Summary:")
for customer in customers:
    print(f"{customer}: ${customer_spending.get(customer,0)} - {customer_classification.get(customer,'No Purchase')}")

print("\nTotal Revenue by Category:")
for category, revenue in category_revenue.items():
    print(f"{category}: ${revenue}")

print("\nTop 3 Highest Spending Customers:")
for customer, total in top_3_customers:
    print(f"{customer}: ${total}")

# Set operations for multiple categories
category_by_customer = {}
for customer, items in customer_orders.items():
    categories = {category for _, _, category in items}
    category_by_customer[customer] = categories

multi_category_customers = [customer for customer, cats in category_by_customer.items() if len(cats) > 1]
print("\nCustomers who bought from multiple categories:", multi_category_customers)

# Common customers for electronics and clothing
electronics_customers = {customer for customer, cats in category_by_customer.items() if "Electronics" in cats}
clothing_customers = {customer for customer, cats in category_by_customer.items() if "Clothing" in cats}
common_customers = electronics_customers.intersection(clothing_customers)
print("Customers who bought both Electronics and Clothing:", list(common_customers))
