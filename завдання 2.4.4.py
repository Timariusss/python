def perimeter(a, b):
   
    return 2 * (a + b)


def area(a, b):
  
    return a * b


for i in range(1, 4):
    print("Прямокутник", i)
    a = float(input("  Довжина першої сторони: "))
    b = float(input("  Довжина другої сторони: "))
    print("  Периметр:", perimeter(a, b))
    print("  Площа:", area(a, b))
