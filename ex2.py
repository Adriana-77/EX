def search_dictionary(dictionary, word):

    left = 0
    right = len(dictionary) - 1

    while left <= right:

        middle = (left + right) // 2

        if dictionary[middle][0] == word:
            return dictionary[middle][1]

        if dictionary[middle][0] < word:
            left = middle + 1
        else:
            right = middle - 1

    return "Слово не знайдено"


dictionary = [
    ("алгоритм", "послідовність дій"),
    ("дані", "інформація для обробки"),
    ("масив", "набір елементів"),
    ("цикл", "повторення команд")
]

word = input("Введіть слово: ")

print(search_dictionary(dictionary, word))