import requests
import random

response2 = requests.get("https://product.azon.130-17-2-195.sslip.io//api/v1/categories", timeout=10)
data = response2.json()

categories = list()
for names in data:
    categories.append(names["name"])

category = random.choice(categories)

result = []
for k in data:
    for n in k.values():
        if n == category:
            result.append(k)

category_id = result[0]["id"]

print(category_id)

