import math


def circle_length(r):
  
    return 2 * math.pi * r


def square_perimeter(a):
  
    return 4 * a


def triangle_perimeter(a, b, c):
  
    return a + b + c


choice = int(input("Введіть 1 (кола), 2 (квадрати) або 3 (трикутники): "))
total = 0

if choice == 1:
    for i in range(1, 4):
        r = float(input("Радіус кола " + str(i) + ": "))
        total += circle_length(r)
    print("Сума довжин трьох кіл:", total)
elif choice == 2:
    for i in range(1, 4):
        a = float(input("Сторона квадрата " + str(i) + ": "))
        total += square_perimeter(a)
    print("Сума периметрів трьох квадратів:", total)
elif choice == 3:
    for i in range(1, 4):
        print("Трикутник", i)
        a = float(input("  Сторона a: "))
        b = float(input("  Сторона b: "))
        c = float(input("  Сторона c: "))
        total += triangle_perimeter(a, b, c)
    print("Сума периметрів трьох трикутників:", total)
else:
    print("Потрібно ввести 1, 2 або 3")
