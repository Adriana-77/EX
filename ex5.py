import time


def climb_recursive(n):

    if n == 1:
        return 1

    if n == 2:
        return 2

    return climb_recursive(n - 1) + climb_recursive(n - 2)


def climb_iterative(n):

    if n == 1:
        return 1

    if n == 2:
        return 2

    a = 1
    b = 2

    for i in range(3, n + 1):
        c = a + b
        a = b
        b = c

    return b


numbers = [10, 20, 30, 35]

for n in numbers:

    start = time.time()
    result1 = climb_recursive(n)
    time1 = time.time() - start

    start = time.time()
    result2 = climb_iterative(n)
    time2 = time.time() - start

    print("n =", n)
    print("Рекурсія:", result1, time1)
    print("Ітерація:", result2, time2)
    print()