transactions = [
    {"item": "Apple", "quantity": 4, "price": 0.50},
    {"item": "BANANA", "quantity": 6, "price": 0.30},
    {"item": "Orange", "quantity": 3, "price": 0.80},
]


# The following for loop will get the items and the overall price
# IE. Apple: 3.0
for i in transactions:
    print(i.get("item"),":", round(i.get("quantity") * i.get("price"),2))
