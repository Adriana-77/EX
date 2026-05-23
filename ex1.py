def find_product(products, target):

    for i in range(len(products)):
        if products[i] == target:
            return i + 1

    return -1


products = [
    "Ноутбук",
    "Миша",
    "Клавіатура",
    "Монітор",
    "Навушники"
]

target = input("Введіть назву товару: ")

result = find_product(products, target)

if result == -1:
    print("Товар не знайдено")
else:
    print("Товар знайдено на позиції", result)