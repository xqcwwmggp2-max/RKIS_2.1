try:
    n1 = int(input("введите первое число: "))
    n2 = int(input("введите второе число: "))

    sum = n1+n2

    print(f"сумма {n1} и {n2} равна: {sum}")
except ValueError:
    print("вводи число!")