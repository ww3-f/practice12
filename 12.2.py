import json
with open("products.json", encoding="utf-8") as file:
    data = json.load(file)
print("Добавление нового продукта:")
name = input("Название: ")
price = int(input("Цена: "))
weight = int(input("Вес: "))
available = input("В наличии? (да/нет): ")

if available == "да":
    available = True
else:
    available = False

new_product = {
    "name": name,
    "price": price,
    "weight": weight,
    "available": available
}
data["products"].append(new_product)
with open("products.json", "w", encoding="utf-8") as file:
    json.dump(data, file, ensure_ascii=False, indent=4)

print("Продукт добавлен!")
print("\nОбновленный список:")
for product in data["products"]:
    print(product["name"], "-", product["price"], "руб.")