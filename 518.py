refrigerator = {
    "apple": "a healthy fruit",
    "milk": "a dairy drink",
    "cheese": "a dairy product",
    "eggs": "a source of protein",
    "butter": "a dairy product"
}

print("=== Програма-Холодильник ===")

product_name = input("Введіть назву продукту (наприклад, 'milk'): ").lower()

if product_name in refrigerator:
    print(f"{product_name} is {refrigerator[product_name]}")
else:
    print(f"{product_name} wasn't found in the fridge")
