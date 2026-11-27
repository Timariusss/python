def min2(x, y):
    
    if x < y:
        return x
    return y


m = float(input("Введіть число 1: "))
for i in range(2, 7):
    n = float(input("Введіть число " + str(i) + ": "))
    m = min2(m, n)

print("Найменше число:", m)
