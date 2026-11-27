def modulus(x):

    if x < 0:
        return -x
    return x


a = float(input("Введіть перше число: "))
b = float(input("Введіть друге число: "))
c = float(input("Введіть третє число: "))

s = modulus(a) + modulus(b) + modulus(c)
print("Сума модулів:", s)
